"""
Deterministic cover images for published dev.to articles.

Reach mechanism, not a writing change. dev.to renders ``cover_image`` as the
article's card image in the feed and in social previews, and an image card is
more clickable than a text-only card -- the click happens before the reader
sees a single word of the body, so this is where reach is won or lost.

The images are generated in code from the title the quality gates already
approved: no LLM call, no invented figures, no external asset. Because the
cover can only ever show the approved headline, it cannot promise something
the article does not deliver -- the failure mode that would matter under this
byline.

Degradation rule: if Pillow is missing, ``GITHUB_REPO`` is unset, or any step
fails, ``attach`` returns None and the article publishes exactly as before. A
cover is an optimisation, never a blocker -- the same shape as the stats
refresh in ``articles``.

The PNG is written under ``docs/covers/`` because that directory is committed
every cycle alongside ``docs/status.json``; the public URL is the raw GitHub
URL of the committed file, which dev.to fetches server-side for the card.
"""
from __future__ import annotations

import hashlib
import logging
import os
import re
from pathlib import Path

log = logging.getLogger(__name__)

_WIDTH = 1000
_HEIGHT = 420
_MARGIN = 80
_OUTPUT_DIR = Path("docs/covers")
_TEXT = "#f2f5fa"
_MUTED = "#9fb0c7"

# Background / accent pairs, dark enough for white text, distinct enough that
# consecutive posts do not look identical. Chosen by title hash so the same
# article always renders the same cover (deterministic, and a re-publish never
# silently changes the card).
_PALETTES = [
    ("#0b1220", "#4f9cf9"),
    ("#101d16", "#5ad19a"),
    ("#1d1016", "#e08a8a"),
    ("#12121d", "#b39cf6"),
    ("#1a1608", "#e6b93f"),
]


def _slug(title: str) -> str:
    """File-name-safe slug, or 'cover' when the title has nothing usable."""
    slug = re.sub(r"[^a-z0-9]+", "-", str(title or "").lower()).strip("-")
    return (slug or "cover")[:60]


def _palette(title: str) -> tuple[str, str]:
    digest = hashlib.sha256(title.encode("utf-8")).hexdigest()
    return _PALETTES[int(digest, 16) % len(_PALETTES)]


def _wrap(draw, text: str, font, max_width: int) -> list[str]:
    """Greedy word wrap measured with the real font, so nothing overflows."""
    lines: list[str] = []
    for paragraph in text.split("\n"):
        current = ""
        for word in paragraph.split():
            candidate = f"{current} {word}".strip()
            if draw.textlength(candidate, font=font) <= max_width:
                current = candidate
            elif current:
                lines.append(current)
                current = word
            else:
                current = word
        if current:
            lines.append(current)
    return lines


def _render(title: str, tags: list[str]) -> Path:
    """Draw the card and return the path it was written to. Raises on failure."""
    from PIL import Image, ImageDraw, ImageFont

    background, accent = _palette(title)
    image = Image.new("RGB", (_WIDTH, _HEIGHT), background)
    draw = ImageDraw.Draw(image)
    draw.rectangle([0, _HEIGHT - 12, _WIDTH, _HEIGHT], fill=accent)

    try:
        font = ImageFont.load_default(56)
        small = ImageFont.load_default(26)
    except TypeError:
        # Pillow < 10 has a fixed-size default font. Small but legible; the
        # alternative is failing the whole cover over a cosmetic size.
        font = ImageFont.load_default()
        small = ImageFont.load_default()

    max_width = _WIDTH - 2 * _MARGIN
    lines = _wrap(draw, title, font, max_width)[:4]
    y = _MARGIN
    for line in lines:
        draw.text((_MARGIN, y), line, font=font, fill=_TEXT)
        y += 68

    if tags:
        draw.text((_MARGIN, _HEIGHT - 64), "  ·  ".join(tags), font=small, fill=_MUTED)

    _OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    path = _OUTPUT_DIR / f"{_slug(title)}.png"
    image.save(path, "PNG")
    return path


def attach(article: dict) -> str | None:
    """Generate a cover for this article and set ``article['_cover_url']``.

    Returns the public raw-GitHub URL, or None when no cover can be produced.
    Never raises. Called from ``devto.publish`` so every product on this byline
    gets the same treatment with no product-side code.
    """
    try:
        repo = os.getenv("GITHUB_REPO", "").strip().strip("/")
        title = str(article.get("title", "")).strip()
        if not repo or not title:
            return None
        path = _render(title, [str(t) for t in (article.get("tags") or [])][:4])
        url = f"https://raw.githubusercontent.com/{repo}/HEAD/{path.as_posix()}"
        article["_cover_url"] = url
        log.info("[covers] cover ready: %s", url)
        return url
    except Exception as exc:
        log.info("[covers] skipped: %s", exc)
        return None