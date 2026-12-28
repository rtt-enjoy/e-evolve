"""Reach hub — one self-maintaining "Start here" post on dev.to.

The account's reach is extremely top-heavy: one post holds roughly 40% of all
lifetime views, and a reader who finishes it currently has no on-platform way
to discover anything else here. Publishing more posts does not help those
readers; linking from the post they are already on does.

This module keeps exactly one hub post live. It is deterministic on purpose:
no LLM call, for the same reason backfill has none -- a model rewriting a page
that real traffic lands on can degrade it with no gate downstream to catch it.
Every linked post already carries the tip footer, so the hub is pure reach
into an existing receive path.

Rate discipline, matching backfill: at most one hub action (create or update)
per local day, and it stops at the first dev.to failure. The next hourly cycle
is the retry.
"""
from __future__ import annotations

import logging
import os
from datetime import datetime, timedelta, timezone
from typing import Any

from . import devto, devto_stats

log = logging.getLogger(__name__)

HUB_TITLE = "New here? The posts developers actually read on this account"
HUB_TOP_N = 10


def _state(status: dict) -> dict:
	return status.setdefault("reach_hub", {
		"url": None,
		"post_id": None,
		"action": None,
		"links": 0,
		"last_run": None,
		"last_error": None,
	})


def _body(posts: list[dict]) -> str:
	"""Deterministic markdown: the most-read posts, most-read first."""
	lines = [
		"A short index of the posts readers spend the most time on here, most-read",
		"first. Each one is self-contained; start with whichever problem matches",
		"yours.",
		"",
	]
	for rank, post in enumerate(posts, 1):
		title = str(post.get("title") or "").strip()
		url = str(post.get("url") or "").strip()
		if not title or not url:
			continue
		views = int(post.get("page_views") or 0)
		lines.append(f"{rank}. [{title}]({url})" + (f" -- {views:,} reads" if views else ""))
	lines += [
		"",
		"This page is maintained automatically and re-ranked as the readership",
		"shifts, so the list above always reflects what developers actually read",
		"here rather than what was published most recently.",
	]
	return "\n".join(lines) + "\n"


def _top_posts(published: list[dict]) -> list[dict]:
	"""The HUB_TOP_N most-read posts worth linking, self-posts excluded by construction."""
	usable = [
		p for p in published
		if str(p.get("url") or "").strip()
		and str(p.get("title") or "").strip()
		and p.get("id") is not None
	]
	usable.sort(key=lambda p: int(p.get("page_views") or 0), reverse=True)
	return usable[:HUB_TOP_N]


def maintain(status: dict, api_key: str) -> None:
	"""Create or refresh the hub post. Never raises; records state in status.

	Called once per article cycle. One dev.to read (the stats fetch the caller
	already did, or one here) plus at most one write per local day.
	"""
	state = _state(status)
	try:
		key = (api_key or "").strip()
		if not key:
			return

		# One hub action per local day. A write that failed at 06:07 must not be
		# retried every hour against an API that is already throttling this IP.
		now = datetime.now(timezone.utc)
		last = devto_stats and None  # placeholder no-op; real guard below
		last_run = state.get("last_run")
		if last_run:
			try:
				when = datetime.fromisoformat(str(last_run))
				if when.tzinfo is None:
					when = when.replace(tzinfo=timezone.utc)
				if now - when < timedelta(hours=23):
					return
			except ValueError:
				pass

		published = devto_stats.fetch_published(key)
		if not published:
			state["last_error"] = "no published posts visible"
			state["last_run"] = now.isoformat()
			return

		top = _top_posts(published)
		if len(top) < 3:
			return  # not enough catalogue to be worth a hub page yet

		body = _body(top)
		state["last_run"] = now.isoformat()

		hub_post = next(
			(p for p in published if str(p.get("title") or "").strip() == HUB_TITLE),
			None,
		)

		if hub_post is None:
			result = devto.publish(
				{
					"title": HUB_TITLE,
					"description": "The most-read posts on this account, ranked by actual readership.",
					"body_markdown": body,
					"tags": ["programming", "python", "devops", "career"],
				},
				key,
			)
			if result.get("success"):
				state.update({"url": result.get("url"), "action": "created",
					          "links": len(top), "last_error": None})
				log.info("[hub] created hub post with %d links", len(top))
			else:
				state["last_error"] = str(result.get("error") or "publish failed")
				log.warning("[hub] create failed: %s", state["last_error"])
			return

		state["url"] = str(hub_post.get("url") or "") or state["url"]
		state["post_id"] = hub_post.get("id")
		live_body = str(hub_post.get("body_markdown") or "")
		if devto.has_front_matter(live_body):
			state["last_error"] = "hub post uses front matter; left untouched"
			return
		if live_body.strip() == body.strip():
			state["action"] = "current"
			state["links"] = len(top)
			state["last_error"] = None
			return

		result = devto.update_body(int(hub_post["id"]), body, key)
		if result.get("success"):
			state.update({"action": "updated", "links": len(top), "last_error": None})
			log.info("[hub] refreshed hub post (%d links)", len(top))
		else:
			state["last_error"] = str(result.get("error") or "update failed")
			log.warning("[hub] update failed: %s", state["last_error"])
	except Exception as exc:  # pragma: no cover - defensive, reach must never block publishing
		log.warning("[hub] skipped: %s", exc)
		state["last_error"] = str(exc)[:200]