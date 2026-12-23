"""
Source lane — documented problems from public GitHub issue trackers.

The account's measured preference (article_interest) is problem-workaround:
avg engagement 416.5 against 77.0 for the next archetype. But the daily article
is sourced from news feeds (``trending``), and a news feed rarely carries a
real documented failure -- it carries announcements and write-ups, which is why
a third of the catalogue sits in the unframed 'other' bucket.

This module sources from where real problems live: recent, open, well-discussed
bug reports in active public repositories. Each issue is a story lead with the
facts already on the page -- what breaks, under what conditions, what the
maintainers and commenters have tried -- which is exactly the raw material a
problem-workaround article needs, with no invented failure required by the
gates.

Constraints it is built inside:
- **No new secret.** GitHub repository and issue *search* is keyless at the
  small rate this uses; ``code_techs`` already runs the same shape unauthenticated.
- **Read-only.** Nothing is ever posted to an issue. Commenting on external
  issues is refused in policy; this module only reads.
- **Deterministic, never raises.** A throttled or empty lane costs this cycle
  its bonus candidates and nothing else -- ``articles._pick_source`` falls
  through to the trending pool exactly as before.
- **Screened like every other source.** Prohibited-content, spam and off-topic
  filters run before a candidate leaves this module (OWNER RULE 2026-11-03).
"""
from __future__ import annotations

import logging
import time
from datetime import datetime, timedelta, timezone
from typing import Any
from urllib.parse import quote_plus

import requests

from . import _shared, trending

log = logging.getLogger(__name__)

_SOURCE_NAME = "github-issues"
# GitHub search allows 10 unauthenticated requests/minute. One query per cycle
# sits far inside that and needs no rate-limit machinery.
_MAX_REQUESTS = 1
_PER_PAGE = 10

# Repos that ship as products people actually run, so the problem is one a
# dev.to reader can hit in their own stack. Topic-scoped, star-floored, and
# restricted to issues labelled bug with real discussion -- a drive-by typo
# report is not a story lead.
_TOPIC_QUERIES = [
    "topic:docker label:bug state:open sort:comments-desc",
    "topic:kubernetes label:bug state:open sort:comments-desc",
    "topic:python label:bug state:open sort:comments-desc",
    "topic:react label:bug state:open sort:comments-desc",
    "topic:typescript label:bug state:open sort:comments-desc",
    "topic:rust label:bug state:open sort:comments-desc",
    "topic:postgres label:bug state:open sort:comments-desc",
]


def config() -> dict[str, Any]:
    """This lane's slice of config/strategy.json, read at call time."""
    return _shared.load_config("issue_sources", {
        "enabled": True,
        "min_comments": 4,
        "max_age_days": 30,
    })


def fetch_problem_sources() -> list[dict[str, Any]]:
    """Return screened, deduplicated issue candidates, newest discussion first.

    Shaped like ``trending`` items (title, url, source, summary, score) so the
    article pipeline treats them identically. Empty on any failure -- this lane
    is a bonus on top of the trending pool, never a requirement.
    """
    cfg = config()
    if not cfg.get("enabled", True):
        return []

    # Round-robin the topic list by day so the lane rotates subjects instead of
    # serving docker bugs forever. Deterministic: same day, same query.
    day_index = datetime.now(timezone.utc).toordinal()
    query = _TOPIC_QUERIES[day_index % len(_TOPIC_QUERIES)]

    min_comments = max(1, int(cfg.get("min_comments", 4) or 4))
    cutoff = datetime.now(timezone.utc) - timedelta(
        days=max(1, int(cfg.get("max_age_days", 30) or 30)))

    try:
        resp = requests.get(
            "https://api.github.com/search/issues",
            params={"q": query, "per_page": _PER_PAGE},
            headers={
                "Accept": "application/vnd.github+json",
                "User-Agent": "e-evolve-issue-sources (read-only research)",
            },
            timeout=20,
        )
        if resp.status_code in (403, 429, 422):
            log.info("[issue_sources] search skipped (%s)", resp.status_code)
            return []
        resp.raise_for_status()
        items = resp.json().get("items", []) or []
    except Exception as exc:
        log.info("[issue_sources] fetch failed: %s", exc)
        return []

    out: list[dict[str, Any]] = []
    seen: set[str] = set()
    for item in items:
        if not isinstance(item, dict):
            continue
        title = str(item.get("title") or "").strip()
        url = str(item.get("html_url") or "").strip()
        if not title or not url or "/pull/" in url:
            continue  # PRs are not bug reports.
        if int(item.get("comments") or 0) < min_comments:
            continue
        created = _shared.parse_dt(item.get("created_at"))
        if created is None or created < cutoff:
            continue
        key = url.split("?")[0].rstrip("/").lower()
        if key in seen:
            continue
        seen.add(key)
        body = _shared.strip_html(str(item.get("body") or ""))[:1200]
        # OWNER RULE 2026-11-03: the same screen every other source passes.
        if _shared.prohibited_category(title, body, url):
            continue
        if trending.is_spam({"title": title}) or trending.is_off_topic({"title": title}):
            continue
        out.append({
            "title": title,
            "url": url,
            "source": _SOURCE_NAME,
            "summary": body or "(no issue body; rely on the title and comments)",
            # Flat score: the archetype bonus in articles re-ranks candidates,
            # and a bug report is the archetype's native source material, so
            # this lane only needs to be eligible, not top-ranked.
            "score": 5.0,
            "labels": ["bug", "problem-workaround"],
            "posted_at": item.get("created_at"),
        })
        if len(out) >= 4:
            break
    if out:
        log.info("[issue_sources] %d documented problem(s) available", len(out))
    return out