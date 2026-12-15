"""One-off migration: replace every old wallet footer on dev.to with Solana.

Uses the same payout/devto helpers as the hourly backfill but processes the
whole catalogue in one run (with retry/backoff) instead of three posts per hour.
"""
from __future__ import annotations

import os
import sys
import time

import requests

from bot.earning import devto, devto_stats, payout


def _update_article(article_id: int, body_markdown: str, api_key: str) -> tuple[bool, str]:
	"""PUT one body, honouring dev.to's Retry-After on 429 instead of guessing."""
	url = f"https://dev.to/api/articles/{int(article_id)}"
	headers = {
		"api-key": api_key,
		"Content-Type": "application/json",
		"Accept": "application/vnd.forem.api-v1+json",
	}
	for attempt in range(30):
		try:
			resp = requests.put(
				url, headers=headers,
				json={"article": {"body_markdown": body_markdown}},
				timeout=30,
			)
		except Exception as exc:
			time.sleep(5 * (attempt + 1))
			continue
		if resp.status_code < 400:
			return True, ""
		if resp.status_code == 429:
			try:
				wait = max(1, int(float(resp.headers.get("Retry-After", "30"))))
			except (TypeError, ValueError):
				wait = 30
			print(f"429 {article_id}: waiting {wait}s", flush=True)
			time.sleep(wait + 1)
			continue
		return False, f"{resp.status_code}: {resp.text[:200]}"
	return False, "retry limit reached"


def main() -> int:
	api_key = os.getenv("DEV_TO_API_KEY", "").strip()
	address = os.getenv("SOLANA_WALLET_ADDRESS", "").strip()
	if not api_key or not address:
		print("missing DEV_TO_API_KEY or SOLANA_WALLET_ADDRESS")
		return 2

	cfg = payout.config()
	block = payout.footer(cfg)
	if not block:
		print("payout footer is not live or the Solana address is invalid")
		return 2

	posts = devto_stats.fetch_published(api_key)
	if not posts:
		print("could not fetch published posts")
		return 2

	print(f"published={len(posts)}")
	updated = skipped_current = skipped_empty = skipped_front = 0
	failed: list[tuple[object, str]] = []

	for post in sorted(posts, key=lambda p: int(p.get("page_views") or 0), reverse=True):
		post_id = post.get("id")
		body = str(post.get("body_markdown") or "")
		if not body.strip():
			skipped_empty += 1
			print(f"skip {post_id}: empty body")
			continue
		if devto.has_front_matter(body):
			skipped_front += 1
			print(f"skip {post_id}: front matter")
			continue
		if payout.has_footer(body, cfg):
			skipped_current += 1
			continue

		article = payout.add_footer({"body_markdown": body}, cfg)
		new_body = str(article.get("body_markdown") or "")
		if new_body == body or not payout.has_footer(new_body, cfg):
			failed.append((post_id, "footer was not rendered"))
			continue

		ok, last_error = _update_article(int(post_id), new_body, api_key)
		if ok:
			updated += 1
			print(f"updated {post_id} ({post.get('page_views')} views)", flush=True)
		else:
			print(f"FAILED {post_id}: {last_error}", flush=True)
			failed.append((post_id, last_error))

	print(
		f"summary updated={updated} current={skipped_current} "
		f"empty={skipped_empty} front_matter={skipped_front} failed={len(failed)}"
	)
	for post_id, error in failed:
		print(f"FAILED {post_id}: {error}")
	return 1 if failed else 0


if __name__ == "__main__":
	raise SystemExit(main())
