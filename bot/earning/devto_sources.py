"""
Fallback article source: dev.to's own top weekly posts in the tags this account
has already proven it wins with.

``trending`` ranks open news feeds by publisher authority and recency. On a day
when that pool is dry -- every candidate used, stale, or throttled -- the daily
article published nothing, which is one post and one tip ask lost for no reason
could not fix: dev.to itself publishes a keyless ``top`` feed per tag, listing
the posts its readers actually turned up for that week.

This module turns that feed into article candidates, restricted to the tags
``article_stats.winning_tags`` says this account can win on. A top post on a
tag we have already earned placement in is the closest thing to a proven
problem-workaround source this system can fetch without a new secret, an owner
action, or an LLM call.

Filtering mirrors ``trending``: no own posts, no already-used URLs, spam and
off-topic screens from the same functions. Ranking is by public reactions on
dev.to -- the platform's own reach signal -- before archetype steering in
``articles`` re-orders the pool. Never raises: an outage or a changed schema
costs this fallback for the day, nothing else.
"""
from __future__ import annotations

import logging
from typing import Any

import requests

from . import trending

log = logging.getLogger(__name__)

_TOP_URL = "https://dev.to/api/articles"
_SOURCE = "devto-top"
_MAX_TAGS = 4
_PER_TAG = 15
_TIMEOUT = 20


def fetch_top_candidates(
    winning_tags: list[str], exclude_urls: set[str] | None = None
) -> list[dict[str, Any]]:
    """Candidate dicts shaped like ``trending.fetch_candidates`` output.

    ``winning_tags`` comes from ``article_stats.winning_tags``: the slugs this
    account has already earned views under, so a top post there is a subject
    the feed already shows to readers who follow our work. Deduplicated and
    screened; [] on any failure.
    """
    exclude = {str(u) for u in (exclude_urls or set())}
    out: list[dict[str, Any]] = []
    seen: set[str] = set()
    for tag in [str(t) for t in winning_tags if str(t).strip()][:_MAX_TAGS]:
        try:
            resp = requests.get(
                _TOP_URL,
                params={"tag": tag, "top": "7", "per_page": _PER_TAG},
                timeout=_TIMEOUT,
                headers={"User-Agent": "e-evolve-article-sources"},
            )
            if resp.status_code != 200:
                log.info("[devto_sources] top feed for %r answered %s", tag, resp.status_code)
                continue
            posts = resp.json()
        except Exception as exc:
            log.warning("[devto_sources] top feed for %r failed: %s", tag, exc)
            continue
        for post in posts if isinstance(posts, list) else []:
            if not isinstance(post, dict):
                continue
            title = str(post.get("title") or "").strip()
            url = str(post.get("url") or "").strip()
            if not title or not url:
                continue
            key = trending._canonical_url(url)
            if not key or key in seen or key in exclude or url in exclude:
                continue
            if trending.is_spam({"title": title}) or trending.is_off_topic({"title": title}):
                continue
            seen.add(key)
            out.append({
                "title": title,
                "url": url,
                "source": _SOURCE,
                "summary": str(post.get("description") or "").strip(),
                # dev.to's own audience signal: reactions on the platform the
                # article will publish to. Ranking input only, never revenue.
                "score": float(post.get("public_reactions_count") or 0),
                "posted_at": str(post.get("published_at") or ""),
            })
    out.sort(key=lambda c: -float(c.get("score") or 0))
    if out:
        log.info("[devto_sources] %d top-post candidate(s) from tags %s", len(out), ", ".join(winning_tags[:_MAX_TAGS]))
    return out