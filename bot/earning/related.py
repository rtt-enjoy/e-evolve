"""
Internal links across the back catalogue — deterministic, no LLM.

The footer backfill finished the job it was built for: every published post
carries the ask. What it did not do is route readers anywhere. This account's
reach is extremely top-heavy — one evergreen post holds a large share of all
lifetime views — and a reader who finishes that post currently leaves with no
path to the other footered posts on the same subject.

So: the highest-traffic post that lacks the block gets a short deterministic
"More from this desk" section linking its most-read related posts (matched by
shared tag). It is an internal link table, not prose: no model call, no
rewriting, nothing that a downstream gate would need to judge. The footer is
touched by nothing here — the block is appended below whatever payout already
rendered.

Two guards copied from ``backfill``'s rules:
- A post whose body opens with YAML front matter is skipped, for the same
  Forem tag-wipe reason recorded in ``devto.has_front_matter``.
- One post per cycle. These are live posts carrying real traffic, so writes
  stay well clear of Forem's article-update rate limit and a bad cycle costs
  one post, not the catalogue.

Editing does not change ``published_at``, so nothing here re-surfaces a post;
it only gives an existing reader somewhere to go next.
"""
from __future__ import annotations

import logging
from typing import Any

from . import _shared, devto

log = logging.getLogger(__name__)

# The deterministic marker. Detection is a substring check on the live body,
# so the pass is idempotent no matter how many cycles it runs.
_MARKER = "More from this desk"

DEFAULTS: dict[str, Any] = {
	"enabled": True,
	"max_per_cycle": 1,
	# A post below this has not earned the pass yet; leave small posts alone.
	"min_target_views": 100,
	"max_links": 3,
	# A link target nobody reads would dilute the block; require some evidence.
	"min_link_views": 20,
}


def config() -> dict[str, Any]:
	return _shared.load_config("related", DEFAULTS)


def _view_count(post: dict) -> int:
	try:
		return int(post.get("page_views") or 0)
	except (TypeError, ValueError):
		return 0


def _eligible(post: dict, min_views: int) -> bool:
	"""A live post this pass may touch: old enough to matter, no block yet."""
	if post.get("id") is None:
		return False
	if _view_count(post) < min_views:
		return False
	body = str(post.get("body_markdown") or "")
	if not body.strip() or _MARKER in body:
		return False
	return not devto.has_front_matter(body)


def _related(post: dict, pool: list[dict], min_link_views: int, limit: int) -> list[dict]:
	"""Most-viewed other posts sharing at least one tag with ``post``."""
	mine = {str(t).lower() for t in (post.get("tags") or [])}
	if not mine:
		return []
	cands = [
		p for p in pool
		if p is not post
		and p.get("url")
		and _view_count(p) >= min_link_views
		and mine & {str(t).lower() for t in (p.get("tags") or [])}
	]
	cands.sort(key=_view_count, reverse=True)
	return cands[:limit]


def _block(links: list[dict]) -> str:
	lines = [
		"\n\n## More from this desk\n",
		"\nIf this was useful, these cover the same ground from a different angle:\n\n",
	]
	lines += [f"- [{p.get('title', '').strip() or p['url']}]({p['url']})\n" for p in links]
	return "".join(lines)


def run(status: dict, posts: list[dict], api_key: str, action: dict, state: dict) -> None:
	"""Append the links block to at most one high-traffic post per cycle.

	Mutates ``action`` (adds ``related_updated``) and ``state`` (reason and
totals so status.json can show what this lane did). Never raises: this is
reach work riding on a cycle that already succeeded at its main job.
	"""
	try:
		cfg = config()
		state["related_enabled"] = bool(cfg.get("enabled", True))
		if not cfg.get("enabled", True) or not api_key.strip():
			state["related_last_reason"] = "disabled" if not cfg.get("enabled", True) else "no_key"
			return

		targets = [p for p in posts if _eligible(p, int(cfg["min_target_views"]))]
		if not targets:
			state["related_last_reason"] = "nothing_to_do"
			return
		targets.sort(key=_view_count, reverse=True)
		target = targets[0]

		links = _related(
			target, posts, int(cfg["min_link_views"]), int(cfg["max_links"]))
		if not links:
			state["related_last_reason"] = "no_related"
			return

		body = str(target.get("body_markdown") or "")
		new_body = body.rstrip() + _block(links)
		result = devto.update_body(int(target["id"]), new_body, api_key.strip())
		if result.get("success"):
			state["related_last_reason"] = "updated"
			state["related_last_target"] = str(target.get("title", ""))[:120]
			state["related_updated_total"] = int(state.get("related_updated_total", 0)) + 1
			action["related_updated"] = int(action.get("related_updated", 0)) + 1
			log.info("[related] linked %s -> %d related post(s)",
					 str(target.get("title", ""))[:60], len(links))
		else:
			state["related_last_reason"] = "update_failed"
			state["related_last_error"] = str(result.get("error", ""))[:200]
	except Exception as exc:                       # pragma: no cover - defensive
		log.warning("[related] pass skipped: %s", exc)
		state["related_last_reason"] = "error"
		state["related_last_error"] = str(exc)[:200]