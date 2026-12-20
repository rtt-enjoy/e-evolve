"""
Deterministic cover images for dev.to articles. Stdlib only, no secrets.

dev.to renders feed entries and social share cards with the post's cover
image. A post without one gets the flat default card, which reads as
low-effort in exactly the place a click is decided -- the same surface the
title gate fights for, one stage later. Every post in the account's history
ships the default card today.

Covers are generated deterministically from the title, written under
docs/covers/, and served by the GitHub Pages site the dashboard already
publishes, so no new host, bucket, or secret is involved. A cover is a
click-through improvement only; it never touches the body, the gates, or
the footer.

Degradation contract: any failure returns None and the article publishes
without a cover, exactly as it does today. Covers are an optimisation,
never a blocker.
"""
from __future__ import annotations

import hashlib
import logging
import re
import struct
import zlib
from pathlib import Path

log = logging.getLogger(__name__)

_W, _H = 1000, 420
_SCALE = 6          # each 5x7 glyph cell becomes 30x42 px
_PAD = 72
_OUT_DIR = Path("docs") / "covers"

# 5x7 bitmap font, one tuple of 7 row bitmasks per glyph (bit 4 = leftmost).
# Titles are uppercased before rendering, so lowercase is not needed.
_FONT = {
	"A": (0x0E, 0x11, 0x11, 0x1F, 0x11, 0x11, 0x11),
	"B": (0x1E, 0x11, 0x11, 0x1E, 0x11, 0x11, 0x1E),
	"C": (0x0E, 0x11, 0x10, 0x10, 0x10, 0x11, 0x0E),
	"D": (0x1C, 0x12, 0x11, 0x11, 0x11, 0x12, 0x1C),
	"E": (0x1F, 0x10, 0x10, 0x1E, 0x10, 0x10, 0x1F),
	"F": (0x1F, 0x10, 0x10, 0x1E, 0x10, 0x10, 0x10),
	"G": (0x0E, 0x11, 0x10, 0x17, 0x11, 0x11, 0x0F),
	"H": (0x11, 0x11, 0x11, 0x1F, 0x11, 0x11, 0x11),
	"I": (0x0E, 0x04, 0x04, 0x04, 0x04, 0x04, 0x0E),
	"J": (0x07, 0x02, 0x02, 0x02, 0x02, 0x12, 0x0C),
	"K": (0x11, 0x12, 0x14, 0x18, 0x14, 0x12, 0x11),
	"L": (0x10, 0x10, 0x10, 0x10, 0x10, 0x10, 0x1F),
	"M": (0x11, 0x1B, 0x15, 0x15, 0x11, 0x11, 0x11),
	"N": (0x11, 0x19, 0x15, 0x13, 0x11, 0x11, 0x11),
	"O": (0x0E, 0x11, 0x11, 0x11, 0x11, 0x11, 0x0E),
	"P": (0x1E, 0x11, 0x11, 0x1E, 0x10, 0x10, 0x10),
	"Q": (0x0E, 0x11, 0x11, 0x11, 0x15, 0x12, 0x0D),
	"R": (0x1E, 0x11, 0x11, 0x1E, 0x14, 0x12, 0x11),
	"S": (0x0F, 0x10, 0x10, 0x0E, 0x01, 0x01, 0x1E),
	"T": (0x1F, 0x04, 0x04, 0x04, 0x04, 0x04, 0x04),
	"U": (0x11, 0x11, 0x11, 0x11, 0x11, 0x11, 0x0E),
	"V": (0x11, 0x11, 0x11, 0x11, 0x11, 0x0A, 0x04),
	"W": (0x11, 0x11, 0x11, 0x15, 0x15, 0x15, 0x0A),
	"X": (0x11, 0x11, 0x0A, 0x04, 0x0A, 0x11, 0x11),
	"Y": (0x11, 0x11, 0x11, 0x0A, 0x04, 0x04, 0x04),
	"Z": (0x1F, 0x01, 0x02, 0x04, 0x08, 0x10, 0x1F),
	"0": (0x0E, 0x11, 0x13, 0x15, 0x19, 0x11, 0x0E),
	"1": (0x04, 0x0C, 0x04, 0x04, 0x04, 0x04, 0x0E),
	"2": (0x0E, 0x11, 0x01, 0x06, 0x08, 0x10, 0x1F),
	"3": (0x1F, 0x02, 0x04, 0x02, 0x01, 0x11, 0x0E),
	"4": (0x02, 0x06, 0x0A, 0x12, 0x1F, 0x02, 0x02),
	"5": (0x1F, 0x10, 0x1E, 0x01, 0x01, 0x11, 0x0E),
	"6": (0x06, 0x08, 0x10, 0x1E, 0x11, 0x11, 0x0E),
	"7": (0x1F, 0x01, 0x02, 0x04, 0x08, 0x08, 0x08),
	"8": (0x0E, 0x11, 0x11, 0x0E, 0x11, 0x11, 0x0E),
	"9": (0x0E, 0x11, 0x11, 0x0F, 0x01, 0x02, 0x0C),
	" ": (0, 0, 0, 0, 0, 0, 0),
	"-": (0, 0, 0, 0x1F, 0, 0, 0),
	":": (0, 0x04, 0x04, 0, 0x04, 0x04, 0),
	".": (0, 0, 0, 0, 0, 0x0C, 0x0C),
	",": (0, 0, 0, 0, 0x0C, 0x04, 0x08),
	"?": (0x0E, 0x11, 0x01, 0x06, 0x04, 0, 0x04),
	"!": (0x04, 0x04, 0x04, 0x04, 0x04, 0, 0x04),
	"'": (0x04, 0x04, 0, 0, 0, 0, 0),
	"/": (0x01, 0x02, 0x02, 0x04, 0x08, 0x08, 0x10),
	"(": (0x02, 0x04, 0x08, 0x08, 0x08, 0x04, 0x02),
	")": (0x08, 0x04, 0x02, 0x02, 0x02, 0x04, 0x08),
	"&": (0x0C, 0x12, 0x14, 0x08, 0x15, 0x12, 0x0D),
	"+": (0, 0x04, 0x04, 0x1F, 0x04, 0x04, 0),
}


def _slugify(title: str) -> str:
	slug = re.sub(r"[^a-z0-9]+", "-", str(title or "").lower()).strip("-")
	return slug[:60] or "cover"


def _palette(seed: str) -> tuple[tuple, tuple, tuple]:
	"""Deterministic dark two-stop gradient plus a light text colour."""
	digest = hashlib.md5(seed.encode("utf-8")).digest()
	top = (18 + digest[0] % 40, 24 + digest[1] % 40, 40 + digest[2] % 48)
	bottom = (top[0] + 60 + digest[3] % 40, top[1] + 40 + digest[4] % 40,
	          top[2] + 30 + digest[5] % 40)
	return top, bottom, (238, 240, 244)


def _wrap(text: str, max_chars: int) -> list[str]:
	lines, line = [], ""
	for word in text.split():
		candidate = f"{line} {word}".strip()
		if len(candidate) > max_chars and line:
			lines.append(line)
			line = word
		else:
			line = candidate
	if line:
		lines.append(line)
	return lines[:5]


def _render(title: str) -> bytes:
	top, bottom, ink = _palette(title)
	# Vertical gradient background.
	rows = []
	for y in range(_H):
		t = y / (_H - 1)
		base = bytes(
			int(top[c] + (bottom[c] - top[c]) * t) for c in range(3)
		)
		rows.append(bytearray(base * _W))

	text = re.sub(r"[^A-Z0-9 ':.,&+()!?/-]", " ", str(title or "").upper())
	text = re.sub(r"\s+", " ", text).strip()
	# ~30 characters fit the usable width at the glyph scale.
	lines = _wrap(text, 28)
	line_h = 7 * _SCALE
	block_h = len(lines) * line_h + (len(lines) - 1) * _SCALE
	y0 = max(_PAD, (_H - block_h) // 2)

	for i, line in enumerate(lines):
		x0 = _PAD
		y = y0 + i * (line_h + _SCALE)
		for ch in line:
			glyph = _FONT.get(ch, _FONT[" "])
			for ry, bits in enumerate(glyph):
				for cx in range(5):
					if bits >> (4 - cx) & 1:
						for py in range(_SCALE):
							py_off = y + ry * _SCALE + py
							if py_off >= _H:
								continue
							row = rows[py_off]
							for px in range(_SCALE):
								px_off = x0 + cx * _SCALE + px
								if px_off < _W:
									row[px_off * 3:px_off * 3 + 3] = bytes(ink)
				x0 += 6 * _SCALE  # 5-wide glyph + 1 column spacing

	raw = b"".join(b"\x00" + bytes(r) for r in rows)

	def chunk(kind: bytes, data: bytes) -> bytes:
		c = kind + data
		return struct.pack(">I", len(data)) + c + struct.pack(">I", zlib.crc32(c))

	ihdr = struct.pack(">IIBBBBB", _W, _H, 8, 2, 0, 0, 0)
	return (b"\x89PNG\r\n\x1a\n"
	        + chunk(b"IHDR", ihdr)
	        + chunk(b"IDAT", zlib.compress(raw, 9))
	        + chunk(b"IEND", b""))


def _pages_base() -> str:
	"""The GitHub Pages URL the dashboard is already published to, or ''."""
	repo = str(__import__("os").getenv("GITHUB_REPO", "")).strip().strip("/")
	if not repo or "/" not in repo:
		return ""
	owner, name = repo.split("/", 1)
	return f"https://{owner}.github.io/{name}"


def make_cover(title: str) -> str | None:
	"""Render and publish a cover for this title; return its public URL, or None.

	Same title in, same bytes out, so a regenerated cover can never differ
	from the one already served. Returns None (and writes nothing) when there
	is no Pages URL to serve it from, or on any error -- a missing cover is
	the status quo, never a publish blocker.
	"""
	try:
		base = _pages_base()
		if not base:
			log.debug("[covers] no GITHUB_REPO; publishing without a cover")
			return None
		slug = _slugify(title)
		_OUT_DIR.mkdir(parents=True, exist_ok=True)
		path = _OUT_DIR / f"{slug}.png"
		data = _render(title)
		if path.exists() and path.read_bytes() == data:
			return f"{base}/covers/{slug}.png"
		path.write_bytes(data)
		log.info("[covers] wrote %s", path)
		return f"{base}/covers/{slug}.png"
	except Exception as exc:                      # pragma: no cover - defensive
		log.warning("[covers] cover not generated: %s", exc)
		return None