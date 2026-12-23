"""
Stack Overflow question source lane for the daily article.

Why this source: the account's own measured history says readers turn up for
``problem-workaround`` articles at roughly five times the rate of any other
shape (416.5 average engagement, n=19, versus 43.8-77.0 for the rest). A
trending story only sometimes is a problem; a Stack Overflow question is one
by construction, with a score and a view count that show real demand *before*
we write about it.

Keyless by design: api.stackexchange.com allows anonymous requests (a daily
per-IP quota, like every other open feed this project reads), so there is no
new secret and no owner action (Principle 2). The API is gzip-compressed;
``requests`` decompresses transparently.

Rules this lane keeps:
- Only questions with at least one answer are chosen. The article builds on a
  documented workaround, which is what keeps the fabrication gate honest: the
  model is writing around a fix that publicly exists, not inventing one.
- Closed questions are skipped: they are often duplicates or off-topic, and
  the underlying page may point the reader elsewhere.
- Attribution: question content is CC BY-SA. The article already ends with a
  '## Source' section (``articles._ensure_attribution`` guarantees it), which
  links the question -- the minimal attribution this licence asks for.
- Never raises and never blocks the daily article: any failure returns None
  and the caller falls back to the trending path untouched.
"""
from __future__ import annotations

import logging
from datetime import datetime, timezone
from typing import Optional

import requests

from . import _shared, trending

log = logging.getLogger(__name__)

_API = "https://api.stackexchange.com/2.3/questions"

# Developer tags with deep question volume, intersected at runtime with the
# tags this account has measurably won on (article_stats.winning_tags), so the
# lane prefers subjects our readers already follow. The static list is the
# fallback when the winning tags hold no Stack Overflow staple.
_TAGS = (
	"python", "docker", "nginx", "javascript", "linux", "git",
	"bash", "postgresql", "node.js", "regex",
)

# Below this the question is usually a typo or a one-off, not a widely shared
# problem worth an article.
_MIN_SCORE = 5

_TIMEOUT = 20


def _pick_tag(status: dict) -> str:
	"""The tag to query: a proven winner when one overlaps, else a daily rotation."""
	winning = [
		str(t).lower()
		for t in ((status.get("article_stats") or {}).get("winning_tags") or [])
	]
	for tag in winning:
		if tag in _TAGS:
			return tag
	yday = datetime.now(timezone.utc).timetuple().tm_yday
	return _TAGS[yday % len(_TAGS)]


def best_question(
	status: dict, used_urls: set, used_titles: set
) -> Optional[dict]:
	"""Return the highest-traffic eligible question, or None on any failure.

	Shaped like a ``trending`` candidate so the article product can consume it
	without a second code path: ``title``/``url``/``summary``/``source`` plus a
	modest ``score`` so the proven-archetype re-ranking still works on top.
	"""
	tag = _pick_tag(status)
	try:
		resp = requests.get(
			_API,
			params={
				"order": "desc",
				"sort": "activity",
				"tagged": tag,
				"site": "stackoverflow",
				"pagesize": 30,
				"filter": "withbody",
			},
			timeout=_TIMEOUT,
			headers={"User-Agent": "e-evolve-article-source"},
		)
		resp.raise_for_status()
		items = resp.json().get("items", [])
	except Exception as exc:
		log.warning("[so_sources] question fetch failed (%s): %s", tag, exc)
		return None

	best: Optional[dict] = None
	best_views = 0
	for q in items if isinstance(items, list) else []:
		title = str(q.get("title") or "").strip()
		url = str(q.get("link") or "").strip()
		if not title or not url:
			continue
		if int(q.get("score") or 0) < _MIN_SCORE:
			continue
		# A documented answer must exist to build the workaround on.
		if not int(q.get("answer_count") or 0):
			continue
		if q.get("closed_reason"):
			continue
		url_key = url.split("?")[0].rstrip("/").lower()
		if url_key and url_key in used_urls:
			continue
		title_key = trending.normalize_title(title)
		if title_key and title_key in used_titles:
			continue
		views = int(q.get("view_count") or 0)
		if views > best_views:
			best_views = views
			best = {
				"title": title,
				"url": url,
				"source": "stack-overflow",
				# A modest fixed score: this lane is chosen by the day gate, and
				# a large number would overturn publisher authority on days it
				# does not apply.
				"score": 10,
				"summary": _shared.strip_html(str(q.get("body") or ""))[:1200],
				"labels": ["stack-overflow", "question", tag],
				"views": views,
			}
	if best:
		log.info(
			"[so_sources] picked %s question (%d views): %s",
			tag, best_views, best["title"][:70],
		)
	return best