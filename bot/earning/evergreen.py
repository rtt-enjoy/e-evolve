"""
Evergreen refresh — keep the account's proven top pages linking forward.

``backfill`` solved Principle 3c for the *footer*: the back catalogue now asks
for support. It did nothing about the other half of the same gap: those old
pages still send every reader nowhere. The view distribution is extremely
top-heavy (one 2024 post holds about 40% of all lifetime views), and it earns
that traffic from search — exactly the kind of page where an internal link to
newer related work is the cheapest reach there is. A reader who arrived for
"Nitter alternatives in 2024" is the best possible audience for the newer post
the account wrote about the same subject, and that newer post carries the tip
footer.

Design rules, matching the rest of the earning layer:

- **Deterministic, no LLM call.** Same reasoning as ``backfill``: a model
  rewriting a post that earns real traffic can degrade it with nothing
  downstream to catch it. The only mutation is an appended link block built
  from data the dev.to API returned.
- **Never edits prose.** It appends one section. Posts with YAML front matter
  are skipped, exactly as ``backfill`` skips them — Forem re-reads title and
  tags from front matter on save and clears the tag list first.
- **Never strips the footer.** It reads the live ``body_markdown`` and writes
  it back with only the new section added, so the receive path written by
  ``backfill`` travels with the edit.
- **One post per cycle, bounded cadence.** Each top post is refreshed at most
  once per ``refresh_interval_hours``, and a post whose body already contains
  a candidate link is left alone — this cannot loop on the same edit.
"""
from __future__ import annotations

import logging
import os
from datetime import datetime, timedelta, timezone
from typing import Any

from . import devto, devto_stats
from ._shared import load_config, parse_dt

log = logging.getLogger(__name__)

DEFAULTS: dict[str, Any] = {
	"enabled": True,
	# Only pages with real traffic are worth touching. A refresh edit is not
	# free (a write against the API and a change to a live page), so posts
	# nobody reads are deliberately left out.
	"min_views": 300,
	# One refresh per top post per fortnight is plenty even for search-driven
	# pages, and it keeps this far clear of Forem's update rate limit.
	"refresh_interval_hours": 336,
	"max_links": 3,
	"history_limit": 50,
}


def config() -> dict[str, Any]:
	"""This module's slice of config/strategy.json, read at call time."""
	return load_config("evergreen", DEFAULTS)


def _state(status: dict) -> dict:
	return status.setdefault("evergreen", {
		"refreshed": {},   # post id -> ISO time of last refresh
		"updated_total": 0,
		"last_title": None,
		"last_reason": None,
	})


def _related_section(post: dict, links: list[dict]) -> str:
	"""Render the appended block. Plain markdown, sentence case, no hype."""
	lines = ["", "", "## Related reading", "", "Written more recently on this account, on subjects close to this one:", ""]
	for link in links:
		title = str(link.get("title", "")).strip() or "a newer article"
		lines.append(f"- [{title}]({link.get('url', '')})")
	return "\n".join(lines) + "\n"


def run(status: dict | None = None) -> dict:
	"""Refresh at most one high-traffic post with links to newer own posts.

	Returns an action dict and never raises. Called from the article path after
	publishing, so any failure here costs a log line and nothing else.
	"""
	status = status if isinstance(status, dict) else {}
	action: dict[str, Any] = {
		"platform": "dev.to-evergreen",
		"success": False,
		"updated": 0,
		# Reach-only lane. It adds links, not receipts.
		"estimated_usd": 0.0,
	}
	try:
		cfg = config()
		state = _state(status)
		if not cfg.get("enabled", True):
			state["last_reason"] = "disabled"
			action["_quiet"] = True
			return action

		key = (os.getenv("DEV_TO_API_KEY", "") or "").strip()
		if not key:
			state["last_reason"] = "no_key"
			action["_quiet"] = True
			return action

		posts = devto_stats.fetch_published(key)
		if not posts:
			state["last_reason"] = "no_posts"
			action["_quiet"] = True
			return action

		posts.sort(key=lambda p: int(p.get("page_views") or 0), reverse=True)
		now = datetime.now(timezone.utc)
		interval = timedelta(hours=max(1, int(cfg["refresh_interval_hours"])))
		refreshed: dict[str, str] = {
			str(k): str(v) for k, v in (state.get("refreshed") or {}).items()
		}

		checked = 0
		for post in posts:
			views = int(post.get("page_views") or 0)
			if views < int(cfg["min_views"]):
				break  # sorted descending; nothing further qualifies
			pid = post.get("id")
			if pid is None:
				continue
			checked += 1
			last = parse_dt(refreshed.get(str(pid)))
			if last is not None and now - last < interval:
				continue

			body = str(post.get("body_markdown") or "")
			if not body.strip():
				state.setdefault("skipped", {})[str(pid)] = "empty body from stats fetch"
				continue
			if devto.has_front_matter(body):
				state.setdefault("skipped", {})[str(pid)] = "front matter"
				continue

			# Newer own posts, excluding this one, that it does not already link.
			this_published = parse_dt(post.get("published_at"))
			links = []
			for other in posts:
				o_id = other.get("id")
				url = str(other.get("url") or "").strip()
				if not o_id or o_id == pid or not url or url in body:
					continue
				other_published = parse_dt(other.get("published_at"))
				if this_published and other_published and other_published <= this_published:
					continue
				links.append(other)
				if len(links) >= int(cfg["max_links"]):
					break
			if not links:
				refreshed[str(pid)] = now.isoformat()  # nothing new to add yet
				state["last_reason"] = "no_newer_links"
				continue

			new_body = body.rstrip() + _related_section(post, links)
			result = devto.update_body(int(pid), new_body, key)
			refreshed[str(pid)] = now.isoformat()
			if result.get("success"):
				state["updated_total"] = int(state.get("updated_total", 0)) + 1
				state["last_title"] = str(post.get("title", ""))[:80]
				state["last_reason"] = "updated"
				action["success"] = True
				action["updated"] = 1
				action["post_views"] = views
				action["linked_urls"] = [str(l.get("url", "")) for l in links]
				log.info("[evergreen] linked %d newer post(s) from %r (%d views)",
						 len(links), str(post.get("title", ""))[:60], views)
			else:
				state.setdefault("skipped", {})[str(pid)] = str(result.get("error", ""))[:160]
				state["last_reason"] = "update_failed"
				# One edit attempt per cycle; never hammer the update endpoint.
				break

		limit = int(cfg["history_limit"])
		state["refreshed"] = dict(sorted(refreshed.items(), key=lambda kv: kv[1])[-limit:])
		state["checked"] = checked
		state["last_run"] = now.isoformat()
		if not checked:
			state["last_reason"] = "no_post_over_min_views"
			action["_quiet"] = True
		return action
	except Exception as exc:                       # pragma: no cover - defensive
		log.warning("[evergreen] skipped: %s", exc)
		action["error"] = str(exc)[:200]
		return action