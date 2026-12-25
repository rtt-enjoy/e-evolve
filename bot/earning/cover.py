"""
Deterministic SVG cover images for everything published to dev.to.

The dev.to feed renders each post as an image card plus the title. This
account published without covers, so its cards rendered as the blank default
while the title carried the whole click decision. Views concentrate on posts
that won the feed (best_views 4398 against a 127.1 average), which makes the
card — the surface read before the title — the cheapest untested reach lever.

Design rules, matching the rest of the earning layer:

- **Deterministic, no LLM, no network.** The SVG is a pure function of the
  title and tags, hashed to pick an accent colour. Two runs on the same title
  produce byte-identical files, so a re-publish never changes the card.
- **No new secret.** The file is written under docs/, which the dashboard
  deploy already publishes to GitHub Pages; the public URL is derived from
  GITHUB_REPO, which the dashboard already reads.
- **Never blocks a publish.** Any failure leaves the article untouched and the
  post ships without a cover, exactly as it does today.
- The card never mentions the account, its statistics, or money (doctrine:
  the article never refers to any of these).
"""
from __future__ import annotations

import hashlib
import logging
import os
import re
from pathlib import Path
from typing import Any

log = logging.getLogger(__name__)

_DIR = Path("docs/covers")
_W, _H = 1000, 420
# Accent colours lifted from the dashboard palette so the cards read as one
# publication rather than six random ones.
_ACCENTS = ("#6aa6ff", "#7ee0a3", "#f2b544", "#e8798a", "#9d8cff", "#5cc9c0")
_FONT = "system-ui, -apple-system, Segoe UI, sans-serif"


def public_base() -> str:
	"""The GitHub Pages base URL, or '' when the repo is unknown.

	Without a repo name there is nowhere public to host the file, so the
	caller must skip the cover rather than guess a URL that does not exist.
	"""
	repo = os.getenv("GITHUB_REPO", "").strip().strip("/")
	if not repo or "/" not in repo:
		return ""
	owner, name = repo.split("/", 1)
	return f"https://{owner}.github.io/{name.rstrip('/')}/"


def _escape(text: str) -> str:
	return (
		str(text)
		.replace("&", "&amp;")
		.replace("<", "&lt;")
		.replace(">", "&gt;")
		.replace('"', "&quot;")
	)


def _lines(title: str, per_line: int = 34, max_lines: int = 3) -> list[str]:
	"""Wrap the title into short display lines. Deterministic word wrapping."""
	words = re.sub(r"\s+", " ", str(title or "").strip()).split(" ")
	lines: list[str] = []
	current = ""
	for word in words:
		candidate = f"{current} {word}".strip()
		if len(candidate) > per_line and current:
			lines.append(current)
			current = word
		else:
			current = candidate
		if len(lines) == max_lines:
			break
	if current and len(lines) < max_lines:
		lines.append(current)
	return lines or ["untitled"]


def build(title: str, tags: list[str] | None = None) -> str:
	"""The SVG source for one card. Pure: same inputs, same bytes."""
	seed = hashlib.sha256(f"{title}|{','.join(sorted(tags or []))}".encode("utf-8")).hexdigest()
	accent = _ACCENTS[int(seed[:8], 16) % len(_ACCENTS)]
	lines = _lines(title)
	spans = "".join(
		f'<text x="70" y="{160 + i * 62}" font-family="{_FONT}" font-size="46" '
		f'font-weight="700" fill="#e5edf7">{_escape(line)}</text>'
		for i, line in enumerate(lines)
	)
	tag_line = " / ".join(str(t) for t in (tags or [])[:3])
	tag_text = (
		f'<text x="70" y="{110}" font-family="{_FONT}" font-size="22" '
		f'letter-spacing="3" fill="{accent}">{_escape(tag_line.upper())}</text>'
		if tag_line else ""
	)
	return (
		f'<svg xmlns="http://www.w3.org/2000/svg" width="{_W}" height="{_H}" '
		f'viewBox="0 0 {_W} {_H}">'
		f'<rect width="{_W}" height="{_H}" fill="#0b0f14"/>'
		f'<rect x="0" y="{_H - 8}" width="{_W}" height="8" fill="{accent}"/>'
		f'{tag_text}{spans}</svg>'
	)


def slug(title: str) -> str:
	key = re.sub(r"[^a-z0-9]+", "-", str(title or "").lower()).strip("-")
	return (key or "cover")[:60]


def attach(article: dict) -> dict:
	"""Give the article a cover_image URL if one can be built and hosted.

	Writes the SVG under docs/covers/ and points cover_image at the Pages URL.
	Called from ``devto.publish`` after every quality gate, so gates judge what
	the model wrote and the card is packaging, not content. Any failure is
	logged and swallowed: a missing cover costs some clicks, a crashed publish
	costs the post.
	"""
	try:
		base = public_base()
		if not base:
			return article
		title = str(article.get("title", "") or "").strip()
		if not title:
			return article
		svg = build(title, article.get("tags") or [])
		_DIR.mkdir(parents=True, exist_ok=True)
		name = f"{slug(title)}.svg"
		(_DIR / name).write_text(svg, encoding="utf-8")
		article["cover_image"] = base + f"covers/{name}"
		log.info("[cover] built %s", article["cover_image"])
	except Exception as exc:                        # pragma: no cover - defensive
		log.warning("[cover] skipped: %s", exc)
	return article