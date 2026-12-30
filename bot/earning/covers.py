"""Deterministic cover images for everything published to dev.to.

A dev.to feed card and a social share card both render ``cover_image`` when
it is set, and render the post as a bare text block when it is not. On a feed
where one post earns 39x the account average (4488 views against 122.5), the
visual card is reach that costs nothing: the image is generated locally and
hosted on the GitHub Pages site this project already serves its dashboard from.

Rules, matching the rest of the earning layer:

- **Deterministic. No LLM call.** The same title always yields the same image.
- **No new secret.** The Pages base URL is derived from ``GITHUB_REPO``, the
  same environment variable ``bot/dashboard.py`` already reads.
- **Never raises.** A cover is an enhancement to reach; any failure must cost
  the publish nothing, so ``attach`` swallows everything and returns the
  article unchanged.
- **Writes only under docs/**, which the sandbox allows, into ``docs/covers/``.
- The article never mentions the cover, the wallet, or the account: the image
  carries only the post's own title and a generated pattern.
"""
from __future__ import annotations

import hashlib
import html
import logging
import os
import re
from pathlib import Path

log = logging.getLogger(__name__)

_COVER_DIR = Path("docs/covers")


def _pages_base() -> str:
    """The GitHub Pages URL this repo is served from, or '' when unknown.

    A project page lives at ``https://<owner>.github.io/<repo>/``. Without
    ``GITHUB_REPO`` there is no honest URL to advertise, so no cover is set
    rather than inventing a host the post cannot load.
    """
    repo = os.getenv("GITHUB_REPO", "").strip()
    if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repo):
        return ""
    owner, name = repo.split("/", 1)
    return f"https://{owner}.github.io/{name}/"


def _slug(title: str) -> str:
    """A stable, filesystem-safe filename for one title."""
    text = re.sub(r"[^a-z0-9]+", "-", str(title or "").lower()).strip("-")
    return (text or "cover")[:60]


def _palette(seed_text: str) -> tuple[str, str]:
    """Two hues from a hash of the title, so each post gets its own scheme."""
    digest = hashlib.sha256(seed_text.encode("utf-8")).digest()
    h1 = digest[0] / 255.0 * 360
    h2 = (h1 + 40 + digest[1] / 255.0 * 80) % 360
    return f"hsl({h1:.0f},55%,22%)", f"hsl({h2:.0f},65%,38%)"


def render_svg(title: str) -> str:
    """A 1000x420 SVG — dev.to's native cover aspect ratio."""
    dark, mid = _palette(title)
    short = str(title or "").strip()
    # Wrap the title onto at most 3 lines of ~34 characters so the text
    # always fits the card at a size a feed thumbnail stays legible at.
    words, lines, current = short.split(), [], ""
    for word in words:
        candidate = f"{current} {word}".strip()
        if len(candidate) > 34 and current:
            lines.append(current)
            current = word
        else:
            current = candidate
    if current:
        lines.append(current)
    lines = lines[:3]
    escaped = html.escape(short, quote=True)
    rows = "".join(
        f'<text x="64" y="{150 + i * 64}" fill="#f2f6fc" '
        f'font-family="system-ui,sans-serif" font-size="44" '
        f'font-weight="600">{html.escape(line, quote=True)}</text>'
        for i, line in enumerate(lines)
    )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="420" '
        f'viewBox="0 0 1000 420" role="img" aria-label="{escaped}">'
        f'<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1">'
        f'<stop offset="0" stop-color="{dark}"/>'
        f'<stop offset="1" stop-color="{mid}"/></linearGradient></defs>'
        f'<rect width="1000" height="420" fill="url(#g)"/>'
        f'<rect x="64" y="96" width="56" height="8" rx="4" fill="#ffffff" opacity="0.7"/>'
        f'{rows}</svg>'
    )


def attach(article: dict) -> dict:
    """Write the cover for this article and stamp ``cover_image`` onto it.

    Called from ``devto.publish`` so both products get it without either
    product knowing the mechanism exists. Returns the article unchanged when
    the Pages base is unknown or any write fails — a publish must never be
    blocked by a decorative file.
    """
    try:
        base = _pages_base()
        if not base:
            return article
        title = str(article.get("title") or "").strip()
        if not title:
            return article
        slug = _slug(title)
        path = _COVER_DIR / f"{slug}.svg"
        svg = render_svg(title)
        # Write only when the content differs, so an hourly cycle that
        # re-derives the same cover does not dirty the commit.
        if not (path.exists() and path.read_text(encoding="utf-8") == svg):
            _COVER_DIR.mkdir(parents=True, exist_ok=True)
            path.write_text(svg, encoding="utf-8")
        article["cover_image"] = f"{base}covers/{slug}.svg"
    except Exception as exc:                    # pragma: no cover - defensive
        log.warning("[covers] skipped: %s", exc)
    return article