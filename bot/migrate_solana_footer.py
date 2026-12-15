"""One-off migration: replace every old wallet footer on dev.to with Solana.

Uses the same payout/devto helpers as the hourly backfill but processes the
whole catalogue in one run (with retry/backoff) instead of three posts per hour.
"""
from __future__ import annotations

import os
import sys
import time

from bot.earning import devto, devto_stats, payout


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

		last_error = ""
		for attempt in range(5):
			result = devto.update_body(int(post_id), new_body, api_key)
			if result.get("success"):
				updated += 1
				print(f"updated {post_id} ({post.get('page_views')} views)")
				last_error = ""
				break
			last_error = str(result.get("error") or "update failed")
			print(f"retry {post_id} attempt {attempt + 1}: {last_error}")
			delay = 60 if "429" in last_error else 3 * (attempt + 1)
			time.sleep(delay)
		if last_error:
			failed.append((post_id, last_error))
		time.sleep(0.3)

	print(
		f"summary updated={updated} current={skipped_current} "
		f"empty={skipped_empty} front_matter={skipped_front} failed={len(failed)}"
	)
	for post_id, error in failed:
		print(f"FAILED {post_id}: {error}")
	return 1 if failed else 0


if __name__ == "__main__":
	raise SystemExit(main())
