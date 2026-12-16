"""
Localization lane -- translate a proven winner into another language.

The account's reach is extremely top-heavy: one post holds roughly 40% of all
lifetime views, and the subjects readers turn up for are already measured in
``article_stats``. A faithful translation of that proven artifact is a higher-
confidence reach bet per LLM call than a fresh take on a cold trending source,
and it ships on the same publish path, so it carries the same tip footer.

Design rules, matching the rest of the earning layer:

- No new secret. Reads the account's own posts with ``DEV_TO_API_KEY``.
- No owner action. Language rotation and cadence are config, with defaults.
- Never blocks the daily article. Every failure path returns ``None`` and the
  caller falls through to the normal trending source, exactly like the
  follow-up path.
- No fabrication risk added: the translated draft passes the same
  ``_finalize`` gates as everything else, including the fabrication check, so
  a translation cannot smuggle in figures the original never had.
- A post is attempted once per language, ever. A failed translation can never
  burn the cadence slot on the same target twice.
"""
from __future__ import annotations

import logging
from datetime import datetime, timedelta, timezone
from typing import Any, Optional

from . import _shared, devto, devto_stats

log = logging.getLogger(__name__)

DEFAULTS: dict[str, Any] = {
	"enabled": True,
	# One localized post per interval. Localized posts accrue search traffic
	# slowly; a faster cadence would crowd out fresh takes on the daily slot.
	"interval_days": 14,
	# Only translate posts that have proven real reach. Below this the post is
	# not a proven winner and a fresh trending take is the better bet.
	"min_views": 300,
	# Rotated in order. Add or reorder in config/strategy.json to steer.
	"target_languages": ["es", "pt", "fr"],
	"history_limit": 50,
}

_LANG_NAMES = {"es": "Spanish", "pt": "Portuguese", "fr": "French", "de": "German", "ja": "Japanese"}


def config() -> dict[str, Any]:
	"""This module's slice of config/strategy.json, read at call time."""
	return _shared.load_config("localize", DEFAULTS)


def _state(status: dict) -> dict:
	return status.setdefault("localize", {
		"done": [],
		"attempted": {},
		"last_attempt_at": None,
		"last_reason": None,
		"last_lang": None,
		"last_title": None,
	})


def _due(state: dict, cfg: dict) -> bool:
	"""True when the cadence allows another localization attempt."""
	stamp = state.get("last_attempt_at")
	if not stamp:
		return True
	last = _shared.parse_dt(stamp)
	if last is None:
		return True
	interval = timedelta(days=max(1, int(cfg.get("interval_days", 14))))
	return datetime.now(timezone.utc) - last >= interval


def pick_target(status: dict, api_key: str) -> Optional[dict]:
	"""The highest-traffic own post worth translating, or None.

	Returns the post dict with the chosen language on ``_lang``. Reads the
	account's own published posts (same fetch ``backfill`` uses, which includes
	``body_markdown``). Skips posts with no readable body, front-matter bodies
	(same safety rule as ``backfill``), posts already localized in any
	language, and post/language pairs already attempted and failed.
	"""
	cfg = config()
	state = _state(status)
	if not cfg.get("enabled"):
		return None
	if not (api_key or "").strip():
		return None
	if not _due(state, cfg):
		return None
	languages = [str(x).strip() for x in cfg.get("target_languages", []) if str(x).strip()]
	if not languages:
		return None

	try:
		published = devto_stats.fetch_published(api_key)
	except Exception as exc:
		log.warning("[localize] stats fetch failed: %s", exc)
		return None
	if not published:
		return None

	min_views = int(cfg.get("min_views", 300))
	attempted = state.get("attempted") or {}
	done_ids = {d.get("id") for d in (state.get("done") or [])}

	# Highest-traffic first: reach per LLM call follows the view distribution,
	# which is top-heavy enough that the first eligible post is most of it.
	ranked = sorted(published, key=lambda p: int(p.get("page_views") or 0), reverse=True)
	for post in ranked:
		if int(post.get("page_views") or 0) < min_views:
			break  # sorted descending: nothing below this clears the bar
		pid = post.get("id")
		if pid is None or pid in done_ids:
			continue
		body = str(post.get("body_markdown") or "")
		if not body.strip() or devto.has_front_matter(body):
			continue
		for lang in languages:
			if f"{pid}:{lang}" in attempted:
				continue
			log.info("[localize] target: %r (%s views) into %s",
					 str(post.get("title", ""))[:60], post.get("page_views"), lang)
			return {**post, "_lang": lang}
	return None


def user_prompt(target: dict, lang: str) -> str:
	"""The translation request the post-role LLM reads."""
	name = _LANG_NAMES.get(lang, lang)
	body = str(target.get("body_markdown") or "")
	return (
		f"Translate my earlier article below into {name} for publication on "
		"dev.to, following the LOCALIZATION rules in the system prompt. "
		"Respond with the same JSON schema: title, description, body_markdown, "
		"tags. Keep the tags exactly as given.\n\n"
		f"ORIGINAL TITLE: {target.get('title', '')}\n\n"
		f"ORIGINAL ARTICLE:\n\n{body}"
	)


def record_skip(status: dict, target: dict, reason: str) -> None:
	"""Mark this post/language pair attempted and failed. Returns None always."""
	state = _state(status)
	state["last_attempt_at"] = datetime.now(timezone.utc).isoformat()
	state["attempted"][f"{target.get('id')}:{target.get('_lang')}"] = str(reason)[:160]
	state["last_reason"] = f"skipped: {reason}"
	log.info("[localize] skipped (%s)", reason)
	return None


def record_done(status: dict, target: dict, lang: str) -> None:
	"""Record a successful localization so it is never repeated."""
	state = _state(status)
	state["last_attempt_at"] = datetime.now(timezone.utc).isoformat()
	state["last_reason"] = "published"
	state["last_lang"] = lang
	state["last_title"] = str(target.get("title", ""))[:160]
	done = state.setdefault("done", [])
	done.append({
		"id": target.get("id"),
		"lang": lang,
		"title": str(target.get("title", ""))[:160],
		"url": str(target.get("url", "")),
		"at": state["last_attempt_at"],
	})
	limit = int(config().get("history_limit", 50))
	del done[:-limit]