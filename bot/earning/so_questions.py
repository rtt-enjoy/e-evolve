"""
Keyless Stack Overflow question lane for article sourcing.

Why this exists: ``article_interest`` measures that this account's readers
turn up overwhelmingly for problem-workaround pieces (n=19, avg 422 views
vs 58 for everything else), and the single best post (4,458 views) answers
a search intent -- "how do I do X without Y". Trending news feeds supply
stories, but a real Stack Overflow question *is* the problem a reader
already searched for, asked by the same kind of reader this account writes
for, complete with the asker's own error message and code. Writing the
answer as an article is the preferred archetype at its purest.

Constraints honoured:
- Keyless and read-only. The Stack Exchange API allows unauthenticated
  requests (300/day per IP); one pagesized call per use is far inside that.
  No new secret, no owner action, and nothing is ever posted, commented or
  answered anywhere -- this is sourcing for a dev.to article only.
- Output shaped exactly like a ``trending`` candidate (title, url, summary,
  score, source), so ``articles`` ranks it through the existing pipeline:
  the archetype bonus, duplicate guards, fabrication and title gates all
  apply unchanged.
- Grounded, never invented: the question body excerpt goes into the prompt
  as ``SOURCE SUMMARY``, and the standard source-attribution section links
  the question. The article must still ADD the working fix.
"""
from __future__ import annotations

import logging
from datetime import datetime, timedelta, timezone
from typing import Any

import requests

from . import _shared

log = logging.getLogger(__name__)

_API = "https://api.stackexchange.com/2.3/questions"
_UA = {"User-Agent": "e-evolve-article-sourcing (read-only)"}

# Topic tags chosen from this account's proven reach (winning_tags) plus the
# broad tooling subjects its problem-workaround winners live in. Owner-tunable
# via config/strategy.json under [so_questions].
DEFAULTS: dict[str, Any] = {
	"enabled": True,
	"tags": [
		"python", "docker", "nginx", "git", "node.js", "bash",
		"self-hosting", "security", "ffmpeg",
	],
	"min_votes": 5,
	"max_age_days": 120,
	"per_fetch": 15,
	"max_candidates": 6,
	"summary_chars": 1200,
}


def fetch_candidates(status: dict | None = None) -> list[dict[str, Any]]:
	"""Return up to ``max_candidates`` question candidates, newest-voted first.

	Skips unanswered questions (an article needs a real fix to add), closed
	duplicates, stale questions, and anything already sourced in
	``article_history``, which the articles module maintains. Never raises: a
	failed or throttled fetch costs this lane one cycle and nothing else.
	Returns ``[]`` whenever there is nothing usable.
	"""
	cfg = _shared.load_config("so_questions", DEFAULTS)
	if not cfg.get("enabled", True):
		return []

	try:
		resp = requests.get(
			_API,
			params={
				"site": "stackoverflow",
				"tagged": ";".join(str(t) for t in cfg["tags"][:5]),
				"sort": "votes",
				"order": "desc",
				"pagesize": int(cfg["per_fetch"]),
				"min": int(cfg["min_votes"]),
				# Default filters drop the body; withbody is what grounds the draft.
				"filter": "withbody",
			},
			headers=_UA,
			timeout=20,
		)
		if resp.status_code in (400, 403, 429):
			log.info("[so_questions] skipped this cycle (%s)", resp.status_code)
			return []
		resp.raise_for_status()
		items = resp.json().get("items", [])
	except Exception as exc:
		log.warning("[so_questions] fetch failed: %s", exc)
		return []

	hist = (status or {}).get("article_history") or {}
	used = {str(u).split("?")[0].rstrip("/").lower()
			for u in hist.get("source_urls", []) if u}

	cutoff = datetime.now(timezone.utc) - timedelta(days=max(1, int(cfg["max_age_days"])))
	summary_chars = int(cfg["summary_chars"])
	out: list[dict[str, Any]] = []
	for q in items if isinstance(items, list) else []:
		if not isinstance(q, dict):
			continue
		if not q.get("is_answered"):
			continue
		if q.get("closed_reason") == "duplicate" or q.get("closed_date"):
			continue
		created = _shared.parse_dt(q.get("creation_date"))
		# creation_date arrives as epoch seconds when present.
		if created is None and q.get("creation_date") is not None:
			try:
				created = datetime.fromtimestamp(int(q["creation_date"]), timezone.utc)
			except (OverflowError, OSError, ValueError):
				created = None
		if created is not None and created < cutoff:
			continue
		title = str(q.get("title") or "").strip()
		url = str(q.get("link") or "").strip()
		if not title or not url:
			continue
		if url.split("?")[0].rstrip("/").lower() in used:
			continue
		if _shared.prohibited_category(title, q.get("body", ""), url):
			continue
		summary = _shared.strip_html(str(q.get("body") or ""))[:summary_chars]
		# Rank within the lane by demonstrated demand: votes plus answers.
		score = int(q.get("score") or 0) + int(q.get("answer_count") or 0)
		out.append({
			"title": title,
			"url": url,
			"source": "stackoverflow",
			"summary": summary or "(question body unavailable; answer from the title only)",
			"score": score,
			"labels": [str(t) for t in (q.get("tags") or [])][:5] + ["search-intent"],
			"posted_at": created.isoformat() if created else None,
		})
		if len(out) >= int(cfg["max_candidates"]):
			break

	log.info("[so_questions] %d question candidate(s)", len(out))
	return out