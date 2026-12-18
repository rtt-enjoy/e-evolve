"""Deterministic cover images for published articles.

A dev.to feed card and every social share render the post's cover image when
it has one and fall back to plain text when it does not. The bot's titles are
already gated hard, but a text-only card loses the click war at equal title
quality, so this renders a simple, clean SVG from the title itself and hosts
it on the repo's own GitHub Pages (``docs/`` is the Pages root —
``bot/dashboard.py`` already publishes there). No image model, no new secret,
no external service, no owner action.

Rules:
- Deterministic. Same title -> same cover. No LLM call anywhere.
- Failure is never fatal. ``attach_cover`` returns without setting anything
  when the repo is unknown or the write fails; the article publishes as before.
- It only ever draws words that already passed the title gate. It cannot
  invent a claim the article does not make.
"""
from __future__ import annotations

import hashlib
import logging
import os
import re
from pathlib import Path

log = logging.getLogger(__name__)

_COVER_DIR = Path("docs/covers")
_W, _H = 1000, 420

# Muted dark palettes. Chosen by hashing the title, so covers differ between
# posts but stay inside the account's calm house style — no neon, no gradients
# that read as marketing.
_PALETTES = [
    ("#0b0f14", "#6aa6ff", "#e5edf7"),
    ("#101820", "#7fd1b9", "#e5edf7"),
    ("#14101a", "#c792ea", "#e5edf7"),
    ("#0f1412", "#c3e88d", "#e5edf7"),
    ("#161214", "#f07178", "#e5edf7"),
]


def _slug(title: str) -> str:
    """Filesystem-safe slug, matching dev.to's own style closely enough."""
    s = re.sub(r"[^a-z0-9]+", "-", str(title or "").lower()).strip("-")
    return (s or "cover")[:60]


def _pages_base() -> str:
    """The GitHub Pages URL for this repo, or '' when it cannot be derived."""
    repo = os.getenv("GITHUB_REPO", "").strip()
    if "/" not in repo:
        return ""
    owner, name = repo.split("/", 1)
    return f"https://{owner}.github.io/{name}/"


def _wrap(title: str, max_chars: int = 34, max_lines: int = 4) -> list[str]:
    """Break the title into centered lines that fit the canvas."""
    words, lines, cur = str(title or "").split(), [], ""
    for w in words:
        cand = f"{cur} {w}".strip()
        if len(cand) > max_chars and cur:
            lines.append(cur)
            cur = w
        else:
            cur = cand
        if len(lines) == max_lines:
            break
    if cur and len(lines) < max_lines:
        lines.append(cur)
    return lines or ["Untitled"]


def _svg(title: str) -> str:
    """The cover artwork: palette from the title hash, title as the only text."""
    digest = hashlib.sha256(title.encode("utf-8")).hexdigest()
    bg, accent, fg = _PALETTES[int(digest, 16) % len(_PALETTES)]
    lines = _wrap(title)
    line_h = 52
    top = (_H - len(lines) * line_h) // 2 + line_h - 14
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{_W}" height="{_H}">',
        f'<rect width="{_W}" height="{_H}" fill="{bg}"/>',
        f'<rect x="0" y="{_H - 8}" width="{_W}" height="8" fill="{accent}"/>',
    ]
    for i, line in enumerate(lines):
        y = top + i * line_h
        parts.append(
            f'<text x="{_W // 2}" y="{y}" fill="{fg}" font-family="system-ui, '
            f'sans-serif" font-size="40" font-weight="600" '
            f'text-anchor="middle">{_esc(line)}</text>'
        )
    parts.append("</svg>")
    return "\n".join(parts)


def _esc(text: str) -> str:
    return (
        str(text).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    )


def attach_cover(article: dict) -> dict:
    """Render and host a cover for ``article``, setting ``article["cover_image"]``.

    Called by the article product just before publish. Silently does nothing
    when the Pages base cannot be derived or the write fails — the cover is a
    reach bonus, never a publish blocker.
    """
    base = _pages_base()
    title = str(article.get("title", "")).strip()
    if not base or not title:
        return article
    try:
        name = f"{_slug(title)}.svg"
        _COVER_DIR.mkdir(parents=True, exist_ok=True)
        (_COVER_DIR / name).write_text(_svg(title), encoding="utf-8")
        article["cover_image"] = base + f"covers/{name}"
        log.info("[covers] %s", article["cover_image"])
    except Exception as exc:                    # pragma: no cover - defensive
        log.info("[covers] skipped: %s", exc)
    return article