"""
Source lane: top posts from the tags this account's readers measurably prefer.

``trending`` ranks open feeds by publisher authority and recency, which says
nothing about whether *this* audience turns up for the subject. The account's
own measured ``winning_tags`` do say that -- the best-performing post (4,388
views) is a selfhosting/privacy subject pulled far ahead of the account average.
Until now that evidence only re-ranked candidates trending had already chosen;
a quiet or off-interest trending day offered no proven-interest source at all.

This module fetches dev.to's keyless weekly-top feed per winning tag and offers
those posts as source candidates, so reader-measured subjects shape sourcing
directly. Keyless and read-only: no new secret, one request per tag, and the
same prohibited-content screening and own-post exclusion everything else here
applies. Sources are credit-linked by ``articles._ensure_attribution`` exactly
like any trending source.
"""
from __future__ import annotations

import logging
from typing import Any, Optional

import requests

from . import devto
from ._shared import prohibited_category, strip_html

log = logging.getLogger(__name__)

_API = "https://dev.to/api/articles"
_HEADERS = {"User-Agent": "e-evolve-source-research (read-only)"}
# dev.to descriptions on popular posts are usually a couple of sentences. Below
# this the model would be writing from a headline, which is exactly what
# trending.fetch_source_text exists to avoid for other feeds -- so the item is
# left out rather than sent down that path with foreign fields.
_MIN_SUMMARY_CHARS = 240
_MAX_PER_TAG = 10
_TAGS_USED = 3


def _item(post: dict) -> Optional[dict]:
	"""Map one dev.to post to a trending-shaped candidate, or None.

	Pure, so it is directly testable: prohibited screening, thin-summary
	filtering and field mapping all happen here.
	"""
	title = str(post.get("title") or "").strip()
	url = str(post.get("url") or "").strip()
	summary = strip_html(str(post.get("description") or "")).strip()
	if not title or not url or len(summary) < _MIN_SUMMARY_CHARS:
		return None
	if prohibited_category(title, summary, url):
		return None
	return {
		"title": title,
		"url": url,
		"source": "devto-tag-top",
		"summary": summary,
	}


def fetch(status: dict[str, Any]) -> list[dict]:
	"""Top weekly posts from this account's winning tags, as source candidates.

	Never raises and never returns junk on failure: a tag whose request fails
	is skipped, and an empty result leaves ``articles`` exactly as it was.
	"""
	tags = [str(t) for t in ((status.get("article_stats") or {}).get("winning_tags") or [])][:_TAGS_USED]
	if not tags:
		return []
	exclude = {str(u).rstrip("/") for u in devto.own_post_urls(status)}
	out: list[dict] = []
	seen: set[str] = set()
	for tag in tags:
		try:
			resp = requests.get(
				_API,
				params={"tag": tag, "top": 7, "per_page": _MAX_PER_TAG},
				headers=_HEADERS,
				timeout=20,
			)
			resp.raise_for_status()
			posts = resp.json()
		except Exception as exc:
			log.warning("[tag_sources] %s fetch failed: %s", tag, exc)
			continue
		for post in posts if isinstance(posts, list) else []:
			item = _item(post if isinstance(post, dict) else {})
			if not item:
				continue
			url_key = item["url"].rstrip("/")
			if url_key in exclude or url_key in seen:
				continue
			seen.add(url_key)
			out.append(item)
	if out:
		log.info("[tag_sources] %d proven-tag source candidate(s) from %s",
				 len(out), ", ".join(tags))
	return out