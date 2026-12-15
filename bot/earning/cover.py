"""
Deterministic cover images for published articles.

A dev.to post without a cover_image renders as plain text in the feed and on
social cards; posts with one get a real card. There is no image-generation
service here on purpose: the cover is an SVG rendered from the article's own
title, written into ``docs/covers/`` so the same commit that publishes
status.json publishes the image, and the public raw.githubusercontent URL for
that file is what dev.to is given. No new secret (GITHUB_REPO is already read
elsewhere), no LLM call, no network request at render time.

Everything here fails soft. A cover is presentation; if the repo name is
unknown, the filesystem is unwritable, or anything else goes wrong, the
article publishes exactly as it would have without one.
"""
from __future__ import annotations

import hashlib
import logging
import os
import re
from pathlib import Path

log = logging.getLogger(__name__)

_COVER_DIR = Path("docs/covers")

# Two calm, high-contrast palettes. Picked per article by title hash so the
# images are varied but stable: the same title always renders the same card.
_PALETTES = [
    ("#0b3d5c", "#1f6f8b", "#f2f7fa"),
    ("#243a5e", "#4a6fa5", "#f2f4f8"),
    ("#1d3a2f", "#3f735c", "#f1f7f3"),
    ("#3d2b3f", "#7a4e6d", "#f8f2f5"),
    ("#40301f", "#8a6d3b", "#f9f5ee"),
]


def _slug(title: str) -> str:
    """Stable filesystem-safe name for one title, plus a short hash suffix."""
    base = re.sub(r"[^a-z0-9]+", "-", str(title or "").lower()).strip("-")[:60]
    digest = hashlib.sha256(str(title or "").encode("utf-8")).hexdigest()[:8]
    return f"{base or 'cover'}-{digest}.svg"


def _lines(title: str) -> list[str]:
    """Wrap the title into at most 3 lines of ~22 characters for the SVG."""
    words = str(title or "").split()
    lines: list[str] = []
    current = ""
    for word in words:
        candidate = f"{current} {word}".strip()
        if len(candidate) > 22 and current:
            lines.append(current)
            current = word
        else:
            current = candidate
        if len(lines) == 3:
            break
    if current and len(lines) < 3:
        lines.append(current)
    return lines or ["Untitled"]


def _svg(title: str) -> str:
    """A 1000x420 cover, dev.to's recommended aspect, title text only."""
    dark, mid, light = _PALETTES[int(hashlib.sha256(str(title).encode("utf-8")).hexdigest(), 16) % len(_PALETTES)]
    lines = _lines(title)
    width = 1000
    height = 420
    top = 170 if len(lines) >= 3 else (185 if len(lines) == 2 else 210)
    spans = "".join(
        f'<text x="70" y="{top + i * 58}" '
        f'font-family="system-ui, sans-serif" font-size="44" font-weight="700" '
        f'fill="{light}">{_escape(line)}</text>\n'
        for i, line in enumerate(lines)
    )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}">\n'
        f'<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1">'
        f'<stop offset="0" stop-color="{dark}"/><stop offset="1" stop-color="{mid}"/>'
        f'</linearGradient></defs>\n'
        f'<rect width="{width}" height="{height}" fill="url(#g)"/>\n'
        f'{spans}</svg>\n'
    )


def _escape(text: str) -> str:
    return (
        str(text)
        .replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def attach(article: dict) -> str | None:
    """Render and stage a cover for this article; return its public URL or None.

    Called on the fully gated article right before ``devto.publish``. Never
    raises and never blocks a publish: any failure returns None and the post
    ships exactly as it would have without a cover.
    """
    try:
        repo = os.getenv("GITHUB_REPO", "").strip()
        if not repo or "/" not in repo:
            return None
        title = str(article.get("title") or "").strip()
        if not title:
            return None
        name = _slug(title)
        _COVER_DIR.mkdir(parents=True, exist_ok=True)
        (_COVER_DIR / name).write_text(_svg(title), encoding="utf-8")
        # /HEAD/ resolves to the default branch without this code knowing it.
        url = f"https://raw.githubusercontent.com/{repo}/HEAD/docs/covers/{name}"
        log.info("[cover] staged %s", name)
        return url
    except Exception as exc:                     # pragma: no cover - defensive
        log.warning("[cover] skipped: %s", exc)
        return None