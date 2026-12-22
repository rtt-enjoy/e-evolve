"""Mirror every approved article onto the project's own GitHub Pages site.

The dev.to feed is one distribution surface with capped per-post reach; this
account's only large outlier was evergreen search traffic. ``docs/`` is already
published to GitHub Pages for the dashboard, so the same free hosting can carry
a standalone copy of each article -- with the same tip footer ``payout``
attaches to everything published -- giving the receive path a second URL that
does not depend on dev.to staying up or ranking.

Design rules:
- **Deterministic, no LLM.** The body mirrored is the body the quality gates
  already approved. Rewriting it here would put unreviewed prose on a public
  page with nothing downstream to catch it.
- **Canonical points at dev.to.** The original keeps the search credit; the
  mirror exists for readers, not to split ranking.
- **Never raises.** A mirror failure must not fail a publish, exactly as stats
  failures never block the daily article.
- **Bounded.** One file per article plus a small index. Nothing appends to
  status, so nothing grows across hourly cycles.

Markdown support is deliberately limited to the subset the writing prompt
enforces: `##`/`###` headings, paragraphs, bullet lists, fenced code blocks
with a language tag, `**bold**`, `` `code` `` and `[text](url)` links. Tables
are rendered as preformatted text rather than guessed at.
"""
from __future__ import annotations

import html as _html
import logging
import re
from pathlib import Path

from . import payout

log = logging.getLogger(__name__)

MIRROR_DIR = Path("docs/articles")

_FENCE_RE = re.compile(r"```(\w*)\n(.*?)```", re.DOTALL)
_HEADING_RE = re.compile(r"^(#{1,4}) (.*)$")
_LIST_ITEM_RE = re.compile(r"^\s*[-*] ")

_PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="canonical" href="{url}">
<title>{title}</title>
<style>
body{{margin:0;font-family:system-ui,sans-serif;background:#fdfdfa;color:#1c1c1c;line-height:1.6}}
main{{max-width:720px;margin:0 auto;padding:32px 20px 64px}}
h1,h2,h3{{line-height:1.25}}
pre{{background:#f0efe9;padding:12px;border-radius:6px;overflow-x:auto;font-size:.9em}}
code{{background:#f0efe9;padding:1px 4px;border-radius:4px}}
pre code{{background:none;padding:0}}
footer{{margin-top:48px;padding-top:16px;border-top:1px solid #ddd}}
.notice{{font-size:.85em;color:#666;margin-top:24px}}
</style>
</head>
<body>
<main>
<h1>{title}</h1>
{content}
{footer}
<p class="notice">This page mirrors an article first published on
<a href="{url}">dev.to</a>.</p>
</main>
</body>
</html>
"""


def _inline(text: str) -> str:
	"""Escape, then apply the inline markdown the writing prompt allows."""
	text = _html.escape(text, quote=False)
	text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
	text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
	text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', text)
	return text


def _blocks(text: str) -> str:
	"""Render one fence-free stretch of markdown into HTML blocks."""
	out: list[str] = []
	for block in re.split(r"\n\s*\n", text.strip()):
		if not block.strip():
			continue
		lines = block.split("\n")
		heading = _HEADING_RE.match(lines[0])
		if heading:
			level = len(heading.group(1))
			out.append(f"<h{level}>{_inline(heading.group(2))}</h{level}>")
		elif all(_LIST_ITEM_RE.match(l) for l in lines):
			items = "".join(
				f"<li>{_inline(_LIST_ITEM_RE.sub('', l))}</li>" for l in lines
			)
			out.append(f"<ul>{items}</ul>")
		elif lines[0].lstrip().startswith("|"):
			# Comparison tables the gates allowed (qualitative only). Rendered
			# as preformatted text: a hand-rolled table parser is not worth the
			# bug surface for a mirrored copy.
			out.append(f"<pre>{_html.escape(block)}</pre>")
		else:
			out.append(f"<p>{_inline(' '.join(l.strip() for l in lines))}</p>")
	return "\n".join(out)


def _md_to_html(md: str) -> str:
	"""Fence-aware block rendering; code blocks are escaped verbatim."""
	parts = _FENCE_RE.split(md)
	out: list[str] = []
	for i, segment in enumerate(parts):
		if i % 3 == 1:
			continue  # language tag
		if i % 3 == 2:
			out.append(f"<pre><code>{_html.escape(segment.rstrip())}</code></pre>")
		else:
			rendered = _blocks(segment)
			if rendered:
				out.append(rendered)
	return "\n".join(out)


def _write_index() -> None:
	"""Regenerate the mirror index from the files actually present."""
	pages = sorted(
		p for p in MIRROR_DIR.glob("*.html") if p.name != "index.html"
	)
	rows = []
	for page in pages:
		text = page.read_text(encoding="utf-8", errors="replace")
		match = re.search(r"<title>(.*?)</title>", text)
		title = _html.escape(match.group(1), quote=False) if match else page.stem
		rows.append(f'<li><a href="{page.name}">{title}</a></li>')
	index = _PAGE.format(
		title="Article mirror",
		url="",
		content="<h1>All articles</h1>\n<ul>\n" + "\n".join(rows) + "\n</ul>" if rows
		else "<h1>All articles</h1>\n<p>Nothing mirrored yet.</p>",
		footer="",
	)
	(MIRROR_DIR / "index.html").write_text(index, encoding="utf-8")


def mirror(article: dict, url: str) -> str:
	"""Write one approved article to the Pages mirror. Returns the path.

	``url`` is the published dev.to URL: it drives the slug and the canonical
	link. The tip footer is attached here from the same ``payout`` template the
	platform publishes use, so the mirrored page carries the live receive
	address. Returns "" on any failure and logs only -- a mirror problem must
	never turn a successful publish into a reported failure.
	"""
	try:
		slug = str(url or "").rstrip("/").rsplit("/", 1)[-1].lower()
		slug = re.sub(r"[^a-z0-9-]", "", slug) or "post"
		title = str(article.get("title", "")).strip() or "Article"
		body = str(article.get("body_markdown", ""))
		footered = payout.add_footer({"body_markdown": body})
		footer = _md_to_html(str(formered_body := footered.get("body_markdown", "")))
		page = _PAGE.format(title=_html.escape(title, quote=False), url=url, content=footer, footer="")
		MIRROR_DIR.mkdir(parents=True, exist_ok=True)
		(MIRROR_DIR / f"{slug}.html").write_text(page, encoding="utf-8")
		_write_index()
		log.info("[archive] mirrored %r -> docs/articles/%s.html", title[:60], slug)
		return f"articles/{slug}.html"
	except Exception as exc:                     # pragma: no cover - defensive
		log.warning("[archive] mirror skipped: %s", exc)
		return ""