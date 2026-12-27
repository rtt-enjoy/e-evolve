"""Deterministic cover images for everything published to dev.to.

A dev.to feed card renders a cover image when the article carries one. Today
every post competes as a bare text headline, while the account's own evidence
says the feed is where reach is won or lost: avg 124.6 views per post against
one outlier at 4,458. A cover is the cheapest lever on that card that needs no
new secret and no owner action.

Design rules:
- **Deterministic. No LLM call.** A model asked to "design" would drift, cost
  tokens, and occasionally produce something the tone gates would never pass.
  The palette is derived from a hash of the title; the layout is fixed.
- **No fabricated URL.** The image is written to ``docs/covers/`` and served
  from the GitHub Pages site this repo already publishes (``docs/status.json``
  is served from it today). The URL is derived from ``GITHUB_REPO``; when that
  is unset the cover is simply skipped and the post publishes exactly as
  before -- a missing cover degrades to today's behaviour, never to a 404.
- **Never raises.** A cover is a cosmetic bonus on a post that is already
  approved and about to ship; any failure here must not cost the article.
"""
from __future__ import annotations

import hashlib
import logging
import re
from pathlib import Path

log = logging.getLogger(__name__)

_COVER_DIR = Path("docs/covers")
_WIDTH, _HEIGHT = 1000, 420
# Title text is clipped to what fits three lines comfortably; dev.to truncates
# long titles in the card anyway, so matching that here keeps the art honest.
_MAX_TITLE_CHARS = 68

# Curated dark-background palettes (bg, accent, text). Picked from the palette
# the dashboard already uses so the brand reads as one thing, not random art.
_PALETTES = [
    ("#0b0f14", "#6aa6ff", "#e5edf7"),
    ("#101826", "#7ee0b8", "#e5edf7"),
    ("#1a1026", "#c79bff", "#f0e8ff"),
    ("#0f2018", "#ffd166", "#eef7f0"),
    ("#201014", "#ff8f8f", "#ffeff0"),
]


def _slug_key(title: str) -> str:
    """A stable filesystem- and URL-safe key for one title."""
    slug = re.sub(r"[^a-z0-9]+", "-", str(title or "cover").lower()).strip("-")
    digest = hashlib.sha256(slug.encode("utf-8")).hexdigest()[:8]
    return f"{(slug or 'cover')[:40]}-{digest}.svg"


def _escape(text: str) -> str:
    """XML-escape so a title containing & or < cannot break the SVG."""
    return (
        str(text)
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def _wrap(text: str, max_chars: int = 34, max_lines: int = 3) -> list[str]:
    """Word-wrap the title into at most ``max_lines`` short lines."""
    words = str(text or "").split()
    lines: list[str] = []
    current = ""
    for word in words:
        candidate = f"{current} {word}".strip()
        if len(candidate) > max_chars and current:
            lines.append(current)
            current = word
        else:
            current = candidate
        if len(lines) == max_lines:
            break
    if current and len(lines) < max_lines:
        lines.append(current)
    if len(words) > sum(len(l.split()) for l in lines):
        # Clipped: mark it so the card never implies text that is not there.
        last = lines[-1].rstrip()
        if len(last) < max_chars - 1:
            lines[-1] = last + "…"
    return lines or ["Untitled"]


def render_svg(title: str, tags: list[str] | None = None) -> str:
    """Return the SVG markup for one cover. Pure; suitable for unit tests."""
    clean = " ".join(str(title or "Untitled").split())[:_MAX_TITLE_CHARS]
    seed = int(hashlib.sha256(clean.encode("utf-8")).hexdigest(), 16)
    bg, accent, fg = _PALETTES[seed % len(_PALETTES)]
    lines = _wrap(clean)
    tag_line = " ".join(f"#{t}" for t in (tags or [])[:3])

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{_WIDTH}" '
        f'height="{_HEIGHT}" viewBox="0 0 {_WIDTH} {_HEIGHT}">',
        f'<rect width="{_WIDTH}" height="{_HEIGHT}" fill="{bg}"/>',
        f'<rect x="0" y="{_HEIGHT - 8}" width="{_WIDTH}" height="8" fill="{accent}"/>',
        f'<rect x="72" y="96" width="64" height="6" fill="{accent}"/>',
    ]
    y = 170
    for line in lines:
        parts.append(
            f'<text x="72" y="{y}" font-family="system-ui, sans-serif" '
            f'font-size="46" font-weight="700" fill="{fg}">{_escape(line)}</text>'
        )
        y += 60
    if tag_line:
        parts.append(
            f'<text x="72" y="{y + 24}" font-family="system-ui, sans-serif" '
            f'font-size="24" fill="{accent}">{_escape(tag_line)}</text>'
        )
    parts.append("</svg>")
    return "\n".join(parts)


def attach(article: dict) -> str:
    """Write the cover for ``article`` and return its public Pages URL.

    Returns "" whenever a cover is not possible: no repo configured, or any
    write failure. The caller treats "" as "publish without a cover".
    """
    try:
        repo = str(__import__("os").getenv("GITHUB_REPO", "")).strip()
        if "/" not in repo:
            return ""
        owner, _, name = repo.partition("/")
        title = str(article.get("title", ""))
        key = _slug_key(title)
        _COVER_DIR.mkdir(parents=True, exist_ok=True)
        (_COVER_DIR / key).write_text(
            render_svg(title, article.get("tags") or []), encoding="utf-8"
        )
        url = f"https://{owner}.github.io/{name}/covers/{key}"
        log.info("[covers] cover written: %s", url)
        return url
    except Exception as exc:                     # pragma: no cover - defensive
        log.warning("[covers] skipped: %s", exc)
        return ""