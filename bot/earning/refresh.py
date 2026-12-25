"""
Evergreen refresh — keep the traffic the account already earned.

The view distribution is extremely top-heavy: one 2024-dated post holds more
than a third of the account's lifetime views, and its title and body still
say the year it was written. Search traffic decays on exactly that signal.
Every other reach lever here adds a new post; this one maintains the readers
the account already has, which Principle 3c identified as most of the
audience.

Hard rules, mirroring ``backfill``:
- It edits at most one post per cooldown window, and only a post this bot's
  own stats say carries real traffic.
- The LLM proposes the revised body, but it never publishes unless it passes
  the shared fabrication gate, keeps the original structure (every heading and
  every URL in the old body must survive), and stays within a length band.
  A model degrading the account's best post with no gate downstream is the
  exact failure ``backfill`` was written to make impossible.
- A post whose body cannot be safely reproduced (YAML front matter) is
  skipped, for the same Forem reason ``devto.has_front_matter`` documents.
- The tip footer is guaranteed afterwards: the receive path must survive the
  edit, whatever else changes.
- Editing does not re-surface a post (Forem preserves ``published_at``); this
  refreshes what searchers find, it does not counterfeit the feed.

Reach work, not earning work: it touches no money and estimates none.
"""
from __future__ import annotations

import logging
import os
import re
from typing import Any

from . import _shared, devto, devto_stats, payout

log = logging.getLogger(__name__)

DEFAULTS: dict[str, Any] = {
	"enabled": True,
	# Only touch a post with an established readership, never yesterday's post.
	"min_age_days": 30,
	# One post per cooldown window: slow, deliberate, and bounded work on live
	# pages that already earn their traffic.
	"cooldown_hours": 336,
	"min_views": 100,
	# The revised body must stay within this band of the original word count,
	# so a refresh cannot silently delete half the article or pad it out.
	"min_length_ratio": 0.8,
	"max_length_ratio": 1.3,
	"history_limit": 20,
}

_SYSTEM = """\
You are the same senior engineer who wrote the article below, updating it so
it stays accurate for readers arriving from search this year.

Respond with ONLY a single JSON object:
{"body_markdown": "the full updated article in markdown"}

UPDATE RULES:
- Fix stale time references: a title or body naming an old year, "as of 2024",
  or "this month" must either be updated or made dateless. Prefer dateless:
  "at the time of writing" ages better than any year.
- Fix facts that have visibly rotted: a project renamed, a version pinned
  years ago, a tool the source described as new.
- Keep the article's structure. Every heading, code block, list and link must
  survive. Do not restructure, do not add or remove sections.
- Keep every URL exactly as it is, including the Source link at the end.
- Follow the VOICE and fabrication rules: never invent benchmarks, prices,
  latency, throughput, or endpoints. If a number may have changed, tell the
  reader to check the project's current docs.
- Change as little as the accuracy fix requires. This is maintenance, not a
  rewrite. Keep the tip footer, if one is present, exactly as it is.
""" + devto.VOICE


def _state(status: dict) -> dict:
	return status.setdefault("article_refresh", {
		"done_ids": [],
		"refreshed_total": 0,
		"last_run": None,
		"last_title": None,
		"last_reason": None,
	})


def _urls_in(body: str) -> set[str]:
	"""Every markdown link target in a body. The set the refresh must keep."""
	return set(re.findall(r"\]\((https?://[^)\s]+)\)", body or ""))


def _headings(body: str) -> set[str]:
	return {h.strip().lower() for h in re.findall(r"^#{2,3} (.+)$", body or "", re.MULTILINE)}


def _pick_target(posts: list[dict], state: dict, cfg: dict) -> dict | None:
	"""The highest-traffic post this window may touch. None when there is none."""
	done = {i for i in state.get("done_ids", []) if i is not None}
	eligible = []
	for post in posts:
		if post.get("id") is None or post["id"] in done:
			continue
		if int(post.get("page_views") or 0) < int(cfg["min_views"]):
			continue
		body = str(post.get("body_markdown") or "")
		if not body.strip() or devto.has_front_matter(body):
			continue
		if len(body.split()) < 300:
			continue
		stamp = _shared.parse_dt(post.get("published_at"))
		if not stamp:
			continue
		age_days = (_shared.datetime_now_utc() - stamp).days if hasattr(_shared, "datetime_now_utc") else -1
		if age_days < 0:
			from datetime import datetime, timezone
			age_days = (datetime.now(timezone.utc) - stamp).days
		if age_days < int(cfg["min_age_days"]):
			continue
		eligible.append(post)
	eligible.sort(key=lambda p: int(p.get("page_views") or 0), reverse=True)
	return eligible[0] if eligible else None


def run(llm: Any, status: dict, api_key: str) -> list[dict]:
	"""Refresh the top evergreen post when the cooldown has elapsed.

    Called from ``articles.run`` after the daily publish, so it reuses the
    same cycle, key and LLM client. Returns action dicts like every product.
    """
	status = status if isinstance(status, dict) else {}
	state = _state(status)
	action: dict[str, Any] = {
		"platform": "dev.to-refresh",
		"success": False,
		"estimated_usd": 0.0,
	}
	try:
		cfg = _shared.load_config("article_refresh", DEFAULTS)
		if not cfg.get("enabled", True):
			state["last_reason"] = "disabled"
			action["_quiet"] = True
			return []
		key = (api_key or os.getenv("DEV_TO_API_KEY", "")).strip()
		if not llm or not key:
			state["last_reason"] = "not_ready"
			action["_quiet"] = True
			return []
		waiting = _shared.hours_until_due(state, "last_run", int(cfg["cooldown_hours"]))
		if waiting > 0:
			state["last_reason"] = f"cooldown ({waiting:.0f}h left)"
			action["_quiet"] = True
			return []

		posts = devto_stats.fetch_published(key)
		if not posts:
			state["last_reason"] = "no_posts"
			action["_quiet"] = True
			return []
		target = _pick_target(posts, state, cfg)
		if not target:
			state["last_reason"] = "no_eligible_post"
			state["last_run"] = _shared.datetime_now_iso() if hasattr(_shared, "datetime_now_iso") else None
			action["_quiet"] = True
			return []

		old_body = str(target.get("body_markdown") or "")
		old_words = len(old_body.split())
		prompt = (
			"Update this published article so it stays accurate for readers "
			"arriving from search now. Follow every UPDATE RULE in the system "
			"prompt: keep the structure, every heading, every URL and the tip "
			"footer; change as little as accuracy requires. JSON only.\n\n"
			f"TITLE: {target.get('title', '')}\n\nBODY:\n{old_body}"
		)
		if hasattr(llm, "complete_json_for_role"):
			data = llm.complete_json_for_role("post", prompt, system=_SYSTEM, max_tokens=6000)
		else:
			data = llm.complete_json(prompt, system=_SYSTEM, max_tokens=6000)
		new_body = str((data or {}).get("body_markdown") or "").strip()
		if not new_body:
			state["last_reason"] = "empty_draft"
			action["error"] = "refresh returned no body"
			return [action]

		# Gates. A live post has no draft gates behind it, so these are the
		# only thing standing between the model and the account's best post.
		problems: list[str] = []
		new_words = len(new_body.split())
		if new_words < old_words * float(cfg["min_length_ratio"]):
			problems.append(f"body shrank ({old_words} -> {new_words} words)")
		if new_words > old_words * float(cfg["max_length_ratio"]):
			problems.append(f"body grew too much ({old_words} -> {new_words} words)")
		missing_urls = _urls_in(old_body) - _urls_in(new_body)
		if missing_urls:
			problems.append(f"{len(missing_urls)} link(s) dropped")
		missing_headings = _headings(old_body) - _headings(new_body)
		if missing_headings:
			problems.append(f"{len(missing_headings)} heading(s) dropped")
		problems.extend(devto.fabrication_problems(new_body))
		new_body, dropped = devto.strip_fabricated_tables(new_body)
		if dropped:
			problems.append(f"{dropped} fabricated table(s) stripped")
		if problems:
			state["last_reason"] = "gates: " + "; ".join(problems)[:120]
			action["error"] = state["last_reason"]
			return [action]

		# The receive path must survive the edit. Re-append when missing.
		payout_cfg = payout.config()
		if not payout.has_footer(new_body, payout_cfg):
			new_body = str(payout.add_footer({"body_markdown": new_body}, payout_cfg)
						   .get("body_markdown") or new_body)

		result = devto.update_body(int(target["id"]), new_body, key)
		if not result.get("success"):
			state["last_reason"] = "update_failed"
			action["error"] = str(result.get("error", ""))[:200]
			return [action]

		from datetime import datetime, timezone
		now = datetime.now(timezone.utc)
		state["last_run"] = now.isoformat()
		state["refreshed_total"] = int(state.get("refreshed_total", 0)) + 1
		state["last_title"] = target.get("title", "")
		state["last_reason"] = "refreshed"
		state.setdefault("done_ids", []).append(target["id"])
		del state["done_ids"][:-int(cfg["history_limit"])]
		action["success"] = True
		action["title"] = f"Evergreen refresh: {target.get('title', '')[:60]}"
		action["url"] = result.get("url", "")
		action["views"] = int(target.get("page_views") or 0)
		log.info("[refresh] refreshed %r (%s views)",
				 target.get("title", "")[:60], target.get("page_views"))
		return [action]
	except Exception as exc:                       # pragma: no cover - defensive
		log.warning("[refresh] skipped: %s", exc)
		state["last_reason"] = "error"
		action["error"] = str(exc)[:200]
		return [action]
"""
Wait: _pick_target uses helper names that may not exist on _shared. Replace those two hasattr fallbacks with a local clock import at module top instead.
"""