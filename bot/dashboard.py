"""
Dashboard data publisher.

The interactive dashboard UI lives in frontend/ and is built with Vite into
docs/ for GitHub Pages. Python owns the backend-facing data contract:

  - docs/status.json
  - docs/earnings-log.md

If the React build has not been generated yet, write a tiny fallback shell so
GitHub Pages still has a helpful index.html.
"""
from __future__ import annotations

import json
import logging
import os
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

log = logging.getLogger(__name__)

_LOG_FILE = Path("earnings-log.md")
_HTML_FILE = Path("docs/index.html")
_PUBLIC_STATUS_FILE = Path("docs/status.json")
_PUBLIC_LOG_FILE = Path("docs/earnings-log.md")
# A public 'most-read' catalogue page. Lives beside status.json on the same
# GitHub Pages site: the account's reach is concentrated in a handful of
# evergreen posts that search visitors land on directly inside dev.to, and
# none of those visitors currently see the rest of the catalogue or the ask.
# This page is the deterministic, keyless fix: real view counts from the
# stats the cycle already fetched, links to the real posts, and the same
# 'Support this work' block the articles carry. No LLM, no estimates, no
# invented numbers -- if the stats are missing the page says so plainly.
_TOP_ARTICLES_FILE = Path("docs/top-articles.html")
_TOP_ARTICLES_MAX = 10


def write_log(actions: list[dict]) -> None:
	"""Append this cycle's completed actions to earnings-log.md."""
	if not actions:
		return

	ts = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
	lines = [f"\n### {ts}\n"]

	for action in actions:
		ok = action.get("success", False)
		icon = "[ok]" if ok else "[fail]"
		platform = action.get("platform", "?")

		if "title" in action:
			url = action.get("url", "")
			title = str(action.get("title", ""))[:60]
			link = f"[{title}]({url})" if url else title
			est = float(action.get("estimated_usd", 0) or 0)
			lines.append(f"- {icon} **{platform}**: {link} (est. ${est:.2f})")

		elif "side" in action:
			side = action.get("side", "")
			symbol = action.get("symbol", "")
			if side in ("BUY", "SELL"):
				val = float(action.get("value_usd", 0) or 0)
				lines.append(f"- {icon} **{platform}** {side} {symbol} - ${val:.2f}")
			elif side == "HOLD":
				lines.append(f"- [hold] **{platform}** {symbol} - HOLD")
			else:
				err = str(action.get("error", ""))[:80]
				lines.append(f"- [fail] **{platform}** {symbol} - {err}")

		elif "thread_length" in action:
			url = action.get("url", "#")
			topic = str(action.get("topic", "thread"))[:50]
			n = action.get("thread_length", 0)
			lines.append(f"- {icon} **{platform}** [{topic}]({url}) ({n} tweets)")

		elif "metadata_uri" in action:
			tx = action.get("tx_hash") or "log-only"
			uri = str(action.get("metadata_uri", ""))[:60]
			lines.append(f"- {icon} **{platform}** NFT tx=`{tx}` uri={uri}")

		else:
			# A failed action carries an "error" explaining itself; printing
			# only "action recorded" threw that away, so 17 dev.to failures in
			# this log are indistinguishable from each other and from a crash.
			err = str(action.get("error", "")).strip()
			if not ok and err:
				lines.append(f"- {icon} **{platform}**: {err[:120]}")
			else:
				lines.append(f"- {icon} **{platform}** action recorded")

	with _LOG_FILE.open("a", encoding="utf-8") as handle:
		handle.write("\n".join(lines) + "\n")

	log.info("earnings-log.md updated (%d actions)", len(actions))


def write_html(status: dict[str, Any]) -> None:
	"""Publish safe dashboard data files consumed by the React frontend."""
	_HTML_FILE.parent.mkdir(parents=True, exist_ok=True)
	from bot.status import sanitize_for_git
	public_status = sanitize_for_git(status)
	github_repo = os.getenv("GITHUB_REPO", "").strip()
	if github_repo:
		public_status["github_repo"] = github_repo
	_PUBLIC_STATUS_FILE.write_text(
		json.dumps(public_status, indent=2, default=str),
		encoding="utf-8",
	)

	if _LOG_FILE.exists():
		_PUBLIC_LOG_FILE.write_text(
			_LOG_FILE.read_text(encoding="utf-8"),
			encoding="utf-8",
		)

	if not _HTML_FILE.exists():
		_HTML_FILE.write_text(_fallback_index(), encoding="utf-8")

	_TOP_ARTICLES_FILE.write_text(_top_articles_html(public_status), encoding="utf-8")

	log.info("Dashboard data written -> docs/status.json")


def _top_articles_html(public_status: dict[str, Any]) -> str:
	"""Render docs/top-articles.html: the account's most-read posts, plus the ask.

    Reach-only surface with a receive entry. Everything on the page is read
    from ``article_stats`` and ``payout_public`` -- both produced by code that
    measured the real posts -- so nothing here can fabricate a figure or a
    URL. Never raises: a broken catalogue page must not cost the cycle its
    status.json write.
    """
	try:
		stats = public_status.get("article_stats") or {}
		payout = public_status.get("payout_public") or {}
		address = str(payout.get("address") or "").strip()
		network = str(payout.get("network") or "").strip()
		asset = str(payout.get("asset") or "").strip()
		note = str(payout.get("note") or "").strip()

		rows: list[dict[str, Any]] = []
		best_url = str(stats.get("best_url") or "")
		if best_url:
			rows.append({
				"title": str(stats.get("best_title") or "Most-read article"),
				"url": best_url,
				"views": int(stats.get("best_views") or 0),
			})
		for post in public_status.get("article_top_posts") or []:
			if not isinstance(post, dict):
				continue
			url = str(post.get("url") or "").strip()
			if url and url != best_url:
				rows.append({
					"title": str(post.get("title") or ""),
					"url": url,
					"views": int(post.get("page_views") or 0),
				})
		rows = rows[:_TOP_ARTICLES_MAX]

		items = []
		for row in rows:
			title = row["title"].replace("&", "&amp;").replace("<", "&lt;")
			url = row["url"].replace("&", "&amp;").replace('"', "&quot;")
			items.append(
				f'<li><a href="{url}">{title}</a> '
				f'<span class="views">{row["views"]:,} views</span></li>'
			)
		listing = "\n".join(items) if items else \
			"<li>No published articles recorded yet.</li>"

		if address:
			ask = (
				"<h2>Support this work</h2>\n"
				f"<p>{note}</p>\n"
				f'<p>Address (<span class="net">{network} · {asset}</span>): '
				f'<code>{address}</code></p>'
			)
		else:
			ask = ""

		total_views = int(stats.get("total_views") or 0)
		count = int(stats.get("count") or 0)
		return (
			'<!doctype html>\n<html lang="en">\n<head>\n'
			'  <meta charset="utf-8">\n'
			'  <meta name="viewport" content="width=device-width, initial-scale=1">\n'
			'  <title>Most-read articles</title>\n'
			'  <style>'
			'body{margin:0;font-family:system-ui,sans-serif;background:#0b0f14;color:#e5edf7}'
			'main{max-width:760px;margin:10vh auto;padding:0 24px}'
			'a{color:#6aa6ff}'
			'.views{color:#8aa0b8;font-size:0.85em;margin-left:8px}'
			'code{background:#17202c;padding:2px 6px;border-radius:6px;word-break:break-all}'
			'</style>\n</head>\n<body>\n<main>\n'
			'<h1>Most-read articles</h1>\n'
			f'<p>{count} technical write-ups published; {total_views:,} total reads. '
			'Full catalogue lives on '
			'<a href="https://dev.to/robust_true_try">dev.to</a>.</p>\n'
			f'<ol>\n{listing}\n</ol>\n'
			f'{ask}\n'
			'</main>\n</body>\n</html>\n'
		)
	except Exception as exc:                       # pragma: no cover - defensive
		log.warning("[dashboard] top-articles page not rendered: %s", exc)
		return (
			'<!doctype html><html lang="en"><head><meta charset="utf-8">'
			'<title>Most-read articles</title></head><body><main>'
			'<h1>Most-read articles</h1><p>Not available this cycle.</p>'
			'</main></body></html>\n'
		)


def _fallback_index() -> str:
	"""Minimal page shown only before the frontend bundle is built."""
	return """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>E-Evolve Dashboard</title>
  <style>
    body{margin:0;font-family:system-ui,sans-serif;background:#0b0f14;color:#e5edf7}
    main{max-width:760px;margin:12vh auto;padding:0 24px}
    a{color:#6aa6ff}
    code{background:#17202c;padding:2px 6px;border-radius:6px}
  </style>
</head>
<body>
  <main>
    <h1>E-Evolve Dashboard</h1>
    <p>The React dashboard has not been built yet.</p>
    <p>Run <code>npm install</code> and <code>npm run build</code> in
    <code>frontend/</code>, or inspect <a href="status.json">status.json</a>.</p>
  </main>
</body>
</html>
"""
