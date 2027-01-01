"""
Reader-comment harvest — the one signal about our own posts nobody reads yet.

``devto_stats`` counts views, reactions and comments but never reads what
readers actually WROTE. A question left in the comments is the sharpest
evidence of what depth a post lacked, which is exactly what the follow-up
lane exists to supply. This module reads the public comments on this
account's own posts and writes the open questions into status, where
``articles`` feeds them into the follow-up draft prompt.

Design rules, matching the rest of the earning layer:

- **Deterministic. No LLM call.** A question is a sentence ending in "?".
  Asking a model to summarise reader intent would invent intent.
- **Read-only and keyless.** ``GET /api/comments?a_id=<id>`` is a public
  Forem read; no secret is added. Reading comments is not commenting on
  external issues -- nothing is ever posted by this module.
- **Stops at the first throttle or failure**, like ``backfill``: the next
  hourly cycle is the retry, and dev.to throttles the shared IP on purpose.
- **Never raises.** This is an optimisation on the article path; a dev.to
  outage must not cost the day's post.
"""
from __future__ import annotations

import logging
import re
from datetime import datetime, timezone
from typing import Any

import requests

from . import _shared
from ._shared import strip_html

log = logging.getLogger(__name__)

DEFAULTS: dict[str, Any] = {
	"enabled": True,
	# Highest-traffic posts first: their comment sections hold most of the
	# readers, the same top-heavy shape the backfill module reasons about.
	"max_posts": 5,
	"max_questions": 6,
}


def config() -> dict[str, Any]:
	"""This module's slice of config/strategy.json, read at call time."""
	return _shared.load_config("reader_feedback", DEFAULTS)


def harvest(status: dict[str, Any], published: list | None) -> dict | None:
	"""Read comments on our top posts and record the open reader questions.

    ``published`` is the article list ``articles._refresh_stats`` already
    fetched this cycle, so this costs no extra authenticated call. Returns
    the written record, or None when there was nothing to read.
	"""
	try:
		cfg = config()
		if not cfg.get("enabled") or not isinstance(published, list):
			return None
		posts = sorted(
			(p for p in published if p.get("id") is not None),
			key=lambda p: int(p.get("page_views") or 0),
			reverse=True,
		)[: max(1, int(cfg.get("max_posts", 5)))]
		if not posts:
			return None

		seen = 0
		questions: list[dict[str, str]] = []
		for post in posts:
			try:
				resp = requests.get(
					"https://dev.to/api/comments",
					params={"a_id": int(post["id"]), "per_page": 30},
					timeout=20,
				)
				if resp.status_code in (403, 429):
					# Throttled: stop, keep whatever earlier posts yielded. The
					# next hourly cycle is the retry; hammering costs the IP.
					log.info("[reader_feedback] throttled at post %s; stopping", post["id"])
					break
				resp.raise_for_status()
				comments = resp.json()
			except Exception as exc:
				log.info("[reader_feedback] comments unavailable for post %s: %s", post["id"], exc)
				break
			if not isinstance(comments, list):
				continue
			seen += len(comments)
			for comment in comments:
				if not isinstance(comment, dict):
					continue
				body = strip_html(str(comment.get("body_html") or ""))
				for sentence in re.split(r"(?<=[.!?])\s+", body):
					sentence = sentence.strip()
					if sentence.endswith("?") and 15 < len(sentence) < 240:
						questions.append({
							"post": str(post.get("title") or "")[:80],
							"question": sentence,
						})

		questions = questions[: max(1, int(cfg.get("max_questions", 6)))]
		record = {
			"checked_at": datetime.now(timezone.utc).isoformat(),
			"posts_checked": len(posts),
			"comments_seen": seen,
			"open_questions": questions,
		}
		status["reader_feedback"] = record
		log.info(
			"[reader_feedback] read %d comment(s) across %d post(s); %d open question(s)",
			seen, len(posts), len(questions),
		)
		return record
	except Exception as exc:                       # pragma: no cover - defensive
		log.warning("[reader_feedback] harvest failed: %s", exc)
		return None