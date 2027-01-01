"""Deterministic cover images for everything published to dev.to.

A post's click-through is decided in the feed and on social cards, where the
card is the whole pitch. This account ships every article with dev.to's
default letter tile, which is the weakest card on the page. A generated cover
is the cheapest reach fix that touches nothing the quality gates judge: no
prose changes, no LLM call, no secret, no network request.

The image is deterministic from the title and tags, so the same post always
renders the same card and a re-publish cannot rewrite history. It is written
to ``docs/covers/`` — a tree the repo already commits hourly and publishes —
and referenced by its raw.githubusercontent URL, which Forem accepts in
``main_image`` without any upload endpoint or token.

Pure file generation. Never raises: a missing cover costs one default card,
never the publish.
"""
from __future__ import annotations

import hashlib
import html
import os
import re
from pathlib import Path

COVERS_DIR = Path("docs/covers")

# Palettes tuned for legibility at card size: dark ground, one accent, light
# text. Picked by hashing the first tag so the account's grid is varied but
# each post keeps its own colour for life.
_PALETTES = [
    ("#0b1e3a", "#4f8dff"), ("#12241c", "#4fd08a"),
    ("#2a1436", "#c084fc"), ("#361520", "#fb7185"),
    ("#24211a", "#fbbf24"), ("#0f2a2a", "#2dd4bf"),
]

_MAX_LINES = 3
_LINE_WORDS = 6


def _slug(title: str) -> str:
    """Filesystem-safe, stable key for one title."""
    s = re.sub(r"[^a-z0-9]+", "-", str(title).lower()).strip("-")
    return (s or "cover")[:80]


def _wrap(title: str) -> list[str]:
    """Split the title into short lines that fit a card without shrinking."""
    words = str(title).split()
    lines: list[str] = []
    for word in words:
        if lines and len(lines[-1]) + len(word) + 1 <= 26:
            lines[-1] += " " + word
        else:
            lines.append(word)
        if len(lines) == _MAX_LINES:
            break
    if len(words) > _MAX_LINES * _LINE_WORDS and lines:
        lines[-1] = lines[-1].rstrip(" .,:;") + "…"
    return lines or ["Untitled"]


def render_svg(title: str, tags: list[str]) -> str:
    """The SVG for one title and tag list. Pure; no filesystem access."""
    lead = next((str(t) for t in tags if t), "")
    bg, accent = _PALETTES[int(hashlib.sha256(lead.encode()).hexdigest(), 16) % len(_PALETTES)]
    lines = _wrap(title)
    chips = [re.sub(r"[^a-z0-9]", "", str(t)) for t in tags][:4]
    chips = [c for c in chips if c][:3]

    out = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="420" '
        'viewBox="0 0 1000 420" role="img">',
        f'<rect width="1000" height="420" fill="{bg}"/>',
        f'<rect x="0" y="0" width="12" height="420" fill="{accent}"/>',
    ]
    y = 150 - (len(lines) - 1) * 32
    for line in lines:
        out.append(
            f'<text x="64" y="{y}" font-family="system-ui, sans-serif" '
            f'font-size="44" font-weight="700" fill="#f1f5f9">'
            f'{html.escape(line)}</text>'
        )
        y += 62
    x = 64
    for chip in chips:
        w = 24 + 11 * len(chip)
        out.append(f'<rect x="{x}" y="352" width="{w}" height="34" rx="17" '
                   f'fill="{accent}" opacity="0.22"/>')
        out.append(f'<text x="{x + w / 2:.0f}" y="374" text-anchor="middle" '
                   f'font-family="system-ui, sans-serif" font-size="17" '
                   f'fill="#e2e8f0">#{html.escape(chip)}</text>')
        x += w + 14
    out.append("</svg>")
    return "\n".join(out) + "\n"


def ensure_cover(article: dict) -> str | None:
    """Write the cover for this article and return its public URL, or None.

    Needs ``GITHUB_REPO`` (``owner/repo``), which the dashboard already reads,
    to build the raw.githubusercontent URL — no secret, no upload call. If the
    repo name is unavailable the publish proceeds without a cover rather than
    shipping a URL that cannot resolve.
    """
    try:
        repo = os.getenv("GITHUB_REPO", "").strip().strip("/")
        title = str(article.get("title") or "").strip()
        if not repo or not title or "/" not in repo:
            return None
        slug = _slug(title)
        path = COVERS_DIR / f"{slug}.svg"
        if not path.exists():
            COVERS_DIR.mkdir(parents=True, exist_ok=True)
            path.write_text(render_svg(title, article.get("tags") or []), encoding="utf-8")
        return f"https://raw.githubusercontent.com/{repo}/HEAD/docs/covers/{slug}.svg"
    except Exception as exc:  # pragma: no cover - a cover must never block a post
        import logging
        logging.getLogger(__name__).info("[cover] skipped: %s", exc)
        return None