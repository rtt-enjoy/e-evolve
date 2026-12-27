"""
Article index -- publish this account's dev.to catalogue into the repo itself.

Every reader this project has ever had arrived through one of two doors: the
dev.to feed, or a search engine landing on an evergreen post. The feed door is
served by daily publishing. The search door leads to posts that already carry
the tip footer -- but the *index* of those posts existed nowhere except dev.to,
on a surface this project does not control and cannot cross-link from.

This writes ``docs/articles.md``: every published article, most-read first,
with the same validated tip footer ``payout`` attaches to articles. GitHub
Pages serves ``docs/``, so the page is reachable without any new account, any
new secret, and any owner action; the footer makes it a receive surface, not
just a link farm.

Design rules, matching the rest of the earning layer:

- **Deterministic. No LLM call.** It formats numbers the stats loop already
  fetched. A model writing the index could invent a title or a view count.
- **Reads data the cycle already has.** ``articles._refresh_stats`` fetches the
  published list every cycle for the interest report; this consumes the same
  list, so it costs zero additional dev.to requests and never competes with
  the rate budget that backfill and receipt_check share.
- **Never raises to the caller.** The index is a bonus surface. A failure here
  must cost nothing but a log line, exactly like the stats refresh itself.
"""
from __future__ import annotations

import logging
from pathlib import Path
from typing import Any

from . import payout

log = logging.getLogger(__name__)

_INDEX_FILE = Path("docs/articles.md")

# Keep the page bounded. The catalogue grows by roughly one post a day, so a
# cap measured in years, not cycles, still bounds the file.
_MAX_LISTED = 60


def write_index(published: list[dict]) -> dict[str, Any]:
	"""Write docs/articles.md from the fetched published-post list.

	``published`` is the list ``devto_stats.fetch_published`` returned (the same
	objects ``_refresh_stats`` already summarized), so each row carries at least
	``title``, ``url`` and ``page_views``. Returns a small report dict; never
	raises on bad input -- an unusable list writes nothing and says so.
	"""
	posts = [
		p for p in (published or [])
		if isinstance(p, dict)
		and str(p.get("title") or "").strip()
		and str(p.get("url") or "").strip()
	]
	if not posts:
		return {"written": False, "reason": "no published posts with title and url"}

	# Most-read first: a searcher landing on the index should see the posts
	# that have already proven they draw traffic, and the footer under them.
	posts.sort(key=lambda p: int(p.get("page_views") or 0), reverse=True)
	total_views = sum(int(p.get("page_views") or 0) for p in posts)

	lines = [
		"# Article index",
		"",
		"Every article this project has published on "
		"[dev.to](https://dev.to), most-read first. The writing is measured and "
		"published unattended -- see [status.json](status.json) for the live "
		"reach numbers behind this page.",
		"",
		f"{len(posts)} articles, {total_views:,} total views.",
		"",
	]
	for post in posts[:_MAX_LISTED]:
		views = int(post.get("page_views") or 0)
		title = str(post.get("title")).strip()
		url = str(post.get("url")).strip()
		lines.append(f"- [{title}]({url})" + (f" -- {views:,} views" if views else ""))
	if len(posts) > _MAX_LISTED:
		lines.append(f"- ...and {len(posts) - _MAX_LISTED} more on dev.to")
	lines.append("")

	try:
		payout_cfg = payout.config()
		footered = payout.add_footer({"body_markdown": "\n".join(lines)}, payout_cfg)
		body = str(featured := footered.get("body_markdown") or "")
	except Exception as exc:
		log.warning("[article_index] footer not attached: %s", exc)
		body = "\n".join(lines)
	# add_footer is a no-op when payout decides the footer must be omitted;
	# in that case the page is still worth writing, just without the ask.
	if not body.strip():
		body = "\n".join(lines)

	_INDEX_FILE.parent.mkdir(parents=True, exist_ok=True)
	_INDEX_FILE.write_text(body, encoding="utf-8")
	log.info("[article_index] wrote %s (%d posts, %d views total)",
			 _INDEX_FILE, len(posts), total_views)
	return {"written": True, "posts": len(posts), "total_views": total_views,
			"footer": bool(payout.has_footer(body)) if body else False}