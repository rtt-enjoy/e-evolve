"""Reader-comment signal: what readers of our own posts asked for next.

Views say a subject drew people; comments say what those people wanted that
the post did not give them. That is the closest thing this project has to a
demand survey, it is already public on our own articles, and nothing in the
stack read it: ``devto_stats`` stops at views and reactions.

Design rules:
- **Keyless and read-only.** ``GET /api/comments?a=<id>`` is public. No new
  secret, and no write anywhere -- replying is external engagement, refused.
- **Deterministic extraction.** Question marks and request verbs, filtered by
  length. No LLM call: a model asked to summarise comments would paraphrase
  them into claims no one made.
- **Bounded and rate-aware.** At most two articles per cycle, oldest cursor
  first, and a 403/429 ends the pass for the cycle exactly as the doctrine's
  retry rule prescribes: the next hourly run is the retry.
- **Never raises.** Comments are a bonus signal; losing them must cost
  nothing but themselves.
"""
from __future__ import annotations

import logging
import re
from datetime import datetime, timezone
from typing import Any, Optional

import requests

from ._shared import strip_html

log = logging.getLogger(__name__)

_COMMENT_URL = "https://dev.to/api/comments"
_MAX_ARTICLES_PER_CYCLE = 2
_MAX_QUESTIONS_PER_ARTICLE = 3
_MAX_REQUESTS_KEPT = 12
_MIN_WORDS = 4
_MAX_CHARS = 240

# A comment sentence worth writing a follow-up about: it asks something, or
# it asks for more. Deliberately narrow -- a compliment teaches nothing.
_REQUEST_CUE = re.compile(
    r"\b(how (do|can|would) i|is there a way|any (way|chance|plans?|tips?)"
    r"|can you (cover|show|explain|write)|would you (cover|write|do)"
    r"|what about|why (does|is|do)|does (this|it) (work|also)"
    r"|please (cover|write|add|do)|next (article|post|step)|part 2"
    r"|would love (a|an|to see)|wish (this|you)|miss(ed|ing)"
    r"|looking forward|covered?)\b",
    re.IGNORECASE,
)


def _state(status: dict) -> dict:
    return status.setdefault("comment_signal", {
        "checked_ids": [],
        "requests": [],
        "last_run": None,
        "last_reason": None,
    })


def update_signal(status: dict, published: list) -> dict:
    """Read comments on the top posts and store what readers asked for.

    ``published`` is the article list ``articles._refresh_stats`` already
    fetched, so this costs no extra catalogue call -- one comments GET per
    article, capped at two per cycle on a rotating cursor through the
    highest-traffic posts.

    Returns the state dict. Never raises.
    """
    state = _state(status)
    try:
        posts = [
            p for p in (published or [])
            if p.get("id") is not None and int(p.get("page_views") or 0) > 0
        ]
        if not posts:
            state["last_reason"] = "no_posts"
            return state
        posts.sort(key=lambda p: int(p.get("page_views") or 0), reverse=True)

        # Rotate: skip the two most recently checked so coverage moves through
        # the catalogue instead of re-reading one post forever.
        done = {i for i in state.get("checked_ids", []) if i is not None}
        fresh = [p for p in posts if p["id"] not in done] or posts
        targets = fresh[:_MAX_ARTICLES_PER_CYCLE]

        found: list[str] = []
        for post in targets:
            got = _questions_for(int(post["id"]))
            state.setdefault("checked_ids", [])
            if post["id"] not in state["checked_ids"]:
                state["checked_ids"].append(post["id"])
            del state["checked_ids"][:-_MAX_REQUESTS_KEPT]
            for q in got[:_MAX_QUESTIONS_PER_ARTICLE]:
                line = f"{q} (on \"{str(post.get('title', ''))[:60]}\")"
                if line not in found:
                    found.append(line)
            if got == [] and state.get("last_reason") == "throttled":
                break

        requests: list[str] = list(state.get("requests") or [])
        for line in found:
            if line not in requests:
                requests.append(line)
        state["requests"] = requests[-_MAX_REQUESTS_KEPT:]
        state["last_run"] = datetime.now(timezone.utc).isoformat()
        state["last_reason"] = "checked" if found else "no_requests_found"
        if found:
            log.info("[comments] captured %d reader request(s)", len(found))
        return state
    except Exception as exc:                    # pragma: no cover - defensive
        log.warning("[comments] signal not updated: %s", exc)
        state["last_reason"] = f"error: {str(exc)[:120]}"
        return state


def _questions_for(article_id: int) -> list[str]:
    """Reader questions from one article's comments. [] on any failure."""
    try:
        resp = requests.get(
            _COMMENT_URL, params={"a": article_id, "per_page": 30}, timeout=15,
            headers={"Accept": "application/json", "User-Agent": "e-evolve-comment-signal"},
        )
        if resp.status_code in (403, 429):
            log.info("[comments] throttled on article %s; next cycle retries", article_id)
            return []
        resp.raise_for_status()
        rows = resp.json()
    except Exception as exc:
        log.warning("[comments] fetch failed for article %s: %s", article_id, exc)
        return []
    out: list[str] = []
    for row in rows if isinstance(rows, list) else []:
        if not isinstance(row, dict):
            continue
        text = strip_html(str(row.get("body_html") or row.get("body_text") or ""))
        out.extend(q for q in _extract_requests(text) if q not in out)
        if len(out) >= _MAX_QUESTIONS_PER_ARTICLE:
            break
    return out


def _extract_requests(text: str) -> list[str]:
    """Question- or request-shaped sentences from one comment. Pure."""
    found: list[str] = []
    for sentence in re.split(r"(?<=[.!?])\s+", text):
        sentence = sentence.strip()
        words = sentence.split()
        if not (_MIN_WORDS <= len(words) <= 40):
            continue
        if not _REQUEST_CUE.search(sentence):
            continue
        clipped = sentence[:_MAX_CHARS].rstrip()
        if not clipped.endswith(("?", ".", "!")):
            clipped += "..."
        if clipped not in found:
            found.append(clipped)
    return found


def guidance_lines(status: dict) -> list[str]:
    """Prompt-ready lines from the stored signal. Empty when we have none.

    These quote real readers, so they carry the same weight as the interest
    report and more specificity: a named question is a subject already proven
    to have an audience waiting for its answer.
    """
    signal = status.get("comment_signal") or {}
    return [str(r) for r in (signal.get("requests") or [])][:6]