"""
Audience-tag source lane for the daily article.

The trending feed ranks by publisher authority and recency, which says nothing
about whether THIS account's readers turn up for the subject. The account's own
reach data (``article_stats.winning_tags``) names the tags where its readers
have demonstrably shown up. This module fetches recent public dev.to articles
under those tags through the keyless dev.to API -- the same endpoint
``code_techs`` already reads -- and returns them shaped like trending
candidates, so ``articles._pick_source`` can merge them into its pool.

No secret, no LLM call, no write to dev.to. It only widens what the existing
gates and the existing publish path see. A fetch failure returns [] and the
article falls back to the trending feed exactly as before.
"""
from __future__ import annotations

import logging
from typing import Any

import requests

log = logging.getLogger(__name__)

# Public, keyless dev.to endpoint. Read-only; one request per cycle at most.
_API = "https://dev.to/api/articles"


def fetch_recent(
    tags: list[str],
    *,
    per_tag: int = 5,
    timeout: int = 20,
    exclude_urls: set[str] | None = None,
    summary_len: int = 1200,
) -> list[dict[str, Any]]:
    """Recent public dev.to posts under the account's own proven tags.

    Returns candidates shaped like trending feed items ({title, url, source,
    summary, score}) so ``articles._pick_source`` can treat them uniformly.
    Deterministic apart from dev.to's own ordering. Never raises: an empty
    result is a fallback to the trending feed, never a failed article.
    """
    exclude = exclude_urls or set()
    out: list[dict[str, Any]] = []
    seen: set[str] = set()
    for tag in [str(t).strip().lower() for t in tags if str(t).strip()][:4]:
        try:
            resp = requests.get(
                _API,
                params={"tag": tag, "per_page": max(1, int(per_tag)), "state": "fresh"},
                timeout=timeout,
                headers={"Accept": "application/json", "User-Agent": "e-evolve-source-lane"},
            )
            if resp.status_code in (403, 429):
                log.info("[source_lane] dev.to throttled (%s) on tag %s; skipping", resp.status_code, tag)
                continue
            resp.raise_for_status()
            posts = resp.json()
        except Exception as exc:
            log.info("[source_lane] tag %s fetch failed: %s", tag, exc)
            continue
        if not isinstance(posts, list):
            continue
        for post in posts:
            title = str(post.get("title") or "").strip()
            url = str(post.get("url") or "").strip().split("?")[0]
            if not title or not url or url in seen or url in exclude:
                continue
            seen.add(url)
            out.append({
                "title": title,
                "url": url,
                "source": "devto-audience",
                "summary": str(post.get("description") or "")[:summary_len],
                # Neutral score: below an edited publisher, above nothing, so
                # these candidates compete on the archetype bonus rather than
                # displacing an authoritative trending story.
                "score": 20.0,
            })
    log.info("[source_lane] %d audience-tag candidate(s)", len(out))
    return out