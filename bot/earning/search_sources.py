"""
Evergreen search-source lane for the daily article.

The account's own reach numbers say where its readers come from: the single
best post (4478 views, 36x the account average) is an evergreen
problem-workaround guide under the selfhosting/privacy tag cluster, and the
winning tags are search topics, not news topics. Yet ``articles`` sources
exclusively from the last 24 hours of trending feeds, so the one shape this
audience demonstrably turns up for is structurally unreachable.

This lane sources from a different pool: the *top* articles on dev.to itself
under this account's proven winning tags. A top article under ``selfhosting``
is by construction a subject developers are actively searching for, it arrives
with a real URL to attribute, and writing a better problem-workaround piece on
it is exactly the archetype the interest report rewards.

Constraints it keeps:
- No new secret. ``GET https://dev.to/api/articles?tag=...&top=N`` is the same
  unauthenticated endpoint ``receipt_check`` already reads every cycle.
- No LLM call. Picking a source is a ranking decision over real posts, not a
  writing job.
- Every source is a real post with a real URL, so the attribution and
  too-similar gates downstream keep working unchanged.
- The prohibited-content screen and the spam screens run on every candidate,
  because a public tag feed is an open feed like any other.
- It never blocks the daily article. Any failure returns None and the normal
  trending path runs; this lane is a second door, not a replacement.
"""
from __future__ import annotations

import logging
from datetime import datetime, timezone
from typing import Any, Optional

import requests

from . import _shared, devto, trending

log = logging.getLogger(__name__)

DEFAULTS: dict[str, Any] = {
	"enabled": True,
	# Publish from this lane every Nth UTC day, so the news lane keeps its
	# cadence and the account does not abandon timeliness entirely.
	"every_n_days": 2,
	# dev.to's ``top`` parameter: articles most interacted with over N days.
	# 7 reads as "sustained interest", not a one-day spike.
	"top_days": 7,
	"per_page": 30,
}


def config() -> dict[str, Any]:
	"""This module's slice of config/strategy.json, read at call time."""
	return _shared.load_config("evergreen_sources", DEFAULTS)


def due(now: datetime | None = None) -> bool:
	"""True on every Nth UTC day, so the lane runs on a deterministic cadence
	that review, tests and logs can all reproduce."""
	cfg = config()
	if not cfg.get("enabled", True):
		return False
	moment = now or datetime.now(timezone.utc)
	return moment.timetuple().tm_yday % max(1, int(cfg["every_n_days"])) == 0


def pick(status: dict[str, Any]) -> Optional[dict]:
	"""One unused, allowed, top-performing article under a proven winning tag.

	Returns the standard source dict ``articles._generate_article`` already
	consumes, or None when the pool is empty, throttled, or already used -- in
	which case the caller falls through to the trending lane unchanged.
	"""
	cfg = config()
	stats = status.get("article_stats") or {}
	tags = [str(t) for t in (stats.get("winning_tags") or []) if t][:3]
	if not tags:
		# A brand-new account has no evidence yet; leave sourcing to trending.
		return None

	own = {u.rstrip("/").lower() for u in devto.own_post_urls(status)}
	for tag in tags:
		try:
			resp = requests.get(
				"https://dev.to/api/articles",
				params={"tag": tag, "top": int(cfg["top_days"]), "per_page": int(cfg["per_page"])},
				headers={"User-Agent": "e-evolve-evergreen-lane read-only source research"},
				timeout=20,
			)
			if resp.status_code in (403, 429):
				# Same rule as everywhere else: the next hourly cycle is the retry.
				log.info("[evergreen] dev.to answered %s for tag %s; skipping", resp.status_code, tag)
				continue
			resp.raise_for_status()
			posts = resp.json()
		except Exception as exc:
			log.warning("[evergreen] tag %s fetch failed: %s", tag, exc)
			continue

		for post in posts if isinstance(posts, list) else []:
			title = str(post.get("title") or "").strip()
			url = str(post.get("url") or "").strip()
			if not title or not url:
				continue
			if url.rstrip("/").lower() in own:
				continue
			category = _shared.prohibited_category(title, url, post.get("description") or "")
			if category:
				log.info("[evergreen] dropped prohibited candidate (%s): %s", category, title[:70])
				continue
			if not trending.is_spam({"title": title}) and not trending.is_off_topic({"title": title}):
				summary = str(post.get("description") or "").strip()[:1200]
				return {
					"title": title,
					"url": url,
					"source": f"devto-top:{tag}",
					"summary": summary or "(no summary provided; rely on the title)",
				}
	return None