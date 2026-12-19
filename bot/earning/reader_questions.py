"""
Reader questions from the comments on this account's own dev.to posts.

The interest report (``devto_stats``) says which *shapes* of article this
audience reads. It cannot say what any individual reader wanted next. The
comments on a proven post do: they are the highest-quality demand signal this
project owns, because they are written by the exact readers who read to the
bottom of the post that carries the receive path.

Read-only, keyless, and deliberately non-blocking: a failed fetch returns an
empty list and the follow-up is written exactly as before. No LLM call here --
this is a reader, not a model.
"""
from __future__ import annotations

import re
from typing import Any

import requests

_UA = "e-evolve-reader-questions/1.0 read-only"
_MAX_QUESTIONS = 5
_MIN_LEN = 15
_MAX_LEN = 300


def fetch(article_id: Any, *, timeout: int = 15) -> list[str]:
	"""Questions readers asked in the comments on one of our posts.

	Returns [] on any failure or when there are none, so the caller can treat
	'throttled', 'no comments' and 'no questions' identically: write the
	follow-up without reader input. dev.to throttles this IP, so the first
	429 is a stop, not a retry -- the next hourly cycle is the retry.
	"""
	if not article_id:
		return []
	try:
		resp = requests.get(
			f"https://dev.to/api/articles/{int(article_id)}/comments",
			headers={
				"Accept": "application/vnd.forem.api-v1+json",
				"User-Agent": _UA,
			},
			params={"per_page": 30},
			timeout=timeout,
		)
		if resp.status_code in (403, 429):
			return []
		resp.raise_for_status()
		comments = resp.json()
	except Exception:
		return []

	questions: list[str] = []
	for comment in comments if isinstance(comments, list) else []:
		if not isinstance(comment, dict):
			continue
		body = str(comment.get("body_html") or comment.get("body_markdown") or "")
		body = re.sub(r"<[^>]+>", " ", body)
		body = re.sub(r"\s+", " ", body).strip()
		for match in re.finditer(r"[^.!?]*\?+", body):
			q = match.group(0).strip()
			if _MIN_LEN <= len(q) <= _MAX_LEN and q not in questions:
				questions.append(q)
				if len(questions) >= _MAX_QUESTIONS:
					return questions
	return questions