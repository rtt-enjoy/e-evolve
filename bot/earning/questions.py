"""
Reader-question mining from the comments on this account's own articles.

The follow-up lane already targets the post readers actually showed up for,
but it chose that subject from view counts alone. The comment section of a
proven post is the only place where readers state, in their own words, what
they still do not understand about it — which is demand measured at the
sharpest possible resolution, and exactly the problem-workaround shape this
audience demonstrably reads (best archetype by 3.5x on this account).

Read-only and deterministic: one keyless GET, no LLM call, no state written,
never raises. A throttled or failing fetch returns [] and the article cycle
proceeds exactly as before — this module can only add information, never
cost a post.
"""
from __future__ import annotations

import logging
import re
from typing import Any

import requests

log = logging.getLogger(__name__)

# A question shorter than this is usually "thanks!"; longer is a story, not
# an ask. Either bound excludes it from the prompt.
_MIN_CHARS = 30
_MAX_CHARS = 400
_MAX_QUESTIONS = 5
_TIMEOUT = 20


def for_post(api_key: str, article_id: Any) -> list[str]:
	"""Real reader questions left as comments on one of our published posts.

	``api_key`` authenticates as the account owner, which Forem requires to
	read comments on its own articles; no new secret is introduced. Returns
	[] on any failure, so an outage or a 429 costs this lane nothing.
	"""
	if not str(api_key or "").strip() or article_id is None:
		return []
	try:
		resp = requests.get(
			"https://dev.to/api/comments",
			params={"a_id": int(article_id), "per_page": 30},
			headers={
				"api-key": str(api_key).strip(),
				"Accept": "application/vnd.forem.api-v1+json",
			},
			timeout=_TIMEOUT,
		)
		# Same rule as every other dev.to read: the next hourly cycle is the
		# retry. Log and walk away.
		if resp.status_code in (403, 429):
			log.info("[questions] dev.to throttled (%s); skipping this cycle", resp.status_code)
			return []
		resp.raise_for_status()
		comments = resp.json()
	except Exception as exc:
		log.warning("[questions] comment fetch failed: %s", exc)
		return []

	out: list[str] = []
	seen: set[str] = set()
	for comment in comments if isinstance(comments, list) else []:
		if not isinstance(comment, dict):
			continue
		raw = str(comment.get("body_markdown") or comment.get("body_html") or "")
		if "?" not in raw:
			continue
		text = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", raw)).strip()
		if not (_MIN_CHARS <= len(text) <= _MAX_CHARS):
			continue
		key = text.lower()[:80]
		if key in seen:
			continue
		seen.add(key)
		out.append(text)
		if len(out) >= _MAX_QUESTIONS:
			break
	return out