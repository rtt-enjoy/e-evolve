"""
Second chance for published posts whose headline never earned a click.

Every draft this project publishes passes ``articles._title_problems`` -- a
deterministic gate that rejects vague, padded or clickbaity headlines, because
views are decided in the feed before anyone sees the body. A post that got
past the gate once, published, and then earned almost nothing has a headline
that failed in the wild instead -- but nothing ever looked at it again. The
footer backfill fixed what readers *see when they arrive*; this fixes whether
they arrive at all.

The same rules that protect the backfill hold here:

- **Never edit prose.** Only the title is sent. Body, tags, description and
  published_at are untouched by the partial PUT.
- **Never touch a post that already works.** Only posts below
  ``max_views`` lifetime views and older than ``min_age_days`` are eligible,
  so a proven post's headline -- and its search ranking and URL history -- is
  never gambled for a marginal one.
- **One rewrite per cycle**, validated by the same gate the drafts pass. If
  the new headline fails it, nothing is sent.
- **No front-matter bodies.** Same reasoning as the backfill.
- Deterministic guards, one model call, one HTTP call. Never raises.
"""
from __future__ import annotations

import logging
import os
from datetime import datetime, timedelta, timezone
from typing import Any, Optional

from . import devto, devto_stats, trending
from ._shared import load_config, parse_dt

log = logging.getLogger(__name__)

PLATFORM = "dev.to-retitle"

DEFAULTS: dict[str, Any] = {
	"enabled": True,
	# A headline has had its chance once the post is a week old; before that
	# the feed placement is still doing its work.
	"min_age_days": 7,
	# Above this, the post is proven -- its headline is part of what works and
	# stays untouched.
	"max_views": 50,
	"history_limit": 100,
}


def config() -> dict[str, Any]:
	"""This module's slice of config/strategy.json, read at call time."""
	return load_config("retitle", DEFAULTS)


def run(llm: Any, status: dict[str, Any], api_key: str = "") -> list[dict]:
	"""Retitle at most one underperforming published post per cycle.

	Called from ``articles.run`` after the daily publish attempt, so it shares
	the cycle's LLM client and dev.to key. Returns an action list like every
	other product phase; never raises.
	"""
	status = status if isinstance(status, dict) else {}
	state = status.setdefault("retitle", {
		"attempted_ids": [], "updated_total": 0, "last_reason": None,
	})
	cfg = config()
	key = (api_key or os.getenv("DEV_TO_API_KEY", "")).strip()

	if not cfg.get("enabled", True):
		state["last_reason"] = "disabled"
		return []
	if not llm or not key:
		state["last_reason"] = "no_llm_or_key"
		return []

	# Deferred import: articles imports this module at load time, so importing
	# articles here at module scope would be circular.
	from . import articles

	try:
		published = devto_stats.fetch_published(key)
	except Exception as exc:
		log.warning("[retitle] stats fetch failed: %s", exc)
		state["last_reason"] = "stats_failed"
		return []
	if not published:
		state["last_reason"] = "no_posts"
		return []

	pick = _candidate(published, state, cfg)
	if not pick:
		state["last_reason"] = "nothing_to_do"
		return []

	old_title = str(pick.get("title") or "").strip()
	problems = articles._title_problems(old_title)
	new_title = _rewrite(llm, old_title, problems)
	if not new_title:
		state["last_reason"] = "rewrite_failed"
		_record(state, pick.get("id"), cfg)
		return [{
			"platform": PLATFORM, "success": False, "skipped": True,
			"error": "no usable replacement title",
			"estimated_usd": 0.0,
		}]

	result = devto.update_title(int(pick["id"]), new_title, key)
	_record(state, pick.get("id"), cfg)
	if not result.get("success"):
		state["last_reason"] = "update_failed"
		return [{
			"platform": PLATFORM, "success": False,
			"error": str(result.get("error", ""))[:200],
			"estimated_usd": 0.0,
		}]

	state["last_reason"] = "updated"
	state["last_title"] = old_title
	state["last_new_title"] = new_title
	log.info("[retitle] %r -> %r (%s views)", old_title[:60], new_title[:60],
			 pick.get("page_views"))
	return [{
		"platform": PLATFORM, "success": True,
		"title": new_title,
		"old_title": old_title,
		"url": str(pick.get("url") or ""),
		"estimated_usd": 0.0,
	}]


def _candidate(published: list, state: dict, cfg: dict[str, Any]) -> Optional[dict]:
	"""The first post eligible for a second headline, or None."""
	from . import articles

	now = datetime.now(timezone.utc)
	min_age = timedelta(days=max(1, int(cfg["min_age_days"])))
	max_views = int(cfg["max_views"])
	attempted = {i for i in state.get("attempted_ids", []) if i is not None}

	for post in published:
		pid = post.get("id")
		if pid is None or pid in attempted:
			continue
		stamp = parse_dt(post.get("published_at"))
		if not stamp or now - stamp < min_age:
			continue
		if int(post.get("page_views") or 0) >= max_views:
			continue
		body = str(post.get("body_markdown") or "")
		if devto.has_front_matter(body):
			continue
		title = str(post.get("title") or "").strip()
		if not articles._title_problems(title):
			continue
		return post
	return None


def _rewrite(llm: Any, old_title: str, problems: list[str]) -> Optional[str]:
	"""Ask for a stronger headline; accept it only if it clears the gate."""
	from . import articles

	cfg = articles._config()
	prompt = (
		"Rewrite ONLY this published article's title so it earns clicks in the "
		"dev.to feed. It has been live for over a week with almost no views.\n\n"
		f"Current title: {old_title}\n"
		f"Problems with it: {'; '.join(problems)}\n\n"
		"Keep the subject recognisable but lead with the concrete thing at "
		"stake. Follow the TITLE rules in the system prompt exactly.\n\n"
		'Respond with ONLY this JSON: {"title": "..."}'
	)
	try:
		if hasattr(llm, "complete_json_for_role"):
			out = llm.complete_json_for_role("post", prompt, system=articles._SYSTEM, max_tokens=300)
		else:
			out = llm.complete_json(prompt, system=articles._SYSTEM, max_tokens=300)
	except Exception as exc:
		log.warning("[retitle] rewrite call failed: %s", exc)
		return None

	candidate = str((out or {}).get("title", "")).strip()
	if not candidate:
		return None
	if articles._title_problems(candidate):
		log.info("[retitle] replacement title still weak -- not sent")
		return None
	old_key = trending.normalize_title(old_title)
	new_key = trending.normalize_title(candidate)
	if not new_key or new_key == old_key:
		return None
	return candidate


def _record(state: dict, post_id: Any, cfg: dict[str, Any]) -> None:
	"""Remember the attempt so the same post is never retried every cycle."""
	if post_id is None:
		return
	ids = state.setdefault("attempted_ids", [])
	if post_id not in ids:
		ids.append(post_id)
	del ids[: -max(1, int(cfg["history_limit"]))]
	state["updated_total"] = int(state.get("updated_total", 0))