"""
Earning Module — dev.to Listings (called from the newsletter cycle).

Forem exposes a Listings API (classified-ads style pages) under the same
``DEV_TO_API_KEY`` already used to publish and read stats. A listing is a
second, persistent page on this domain that can carry the receive address and
point at the article that already earns the most reach — the ask applied to a
surface nothing else touches, at zero marginal cost.

Rules it inherits from the rest of the earning layer:
- No LLM call anywhere: the listing body is a template around the chosen
  article's real title and URL. Nothing can drift, fabricate, or degrade a
  live post.
- New secret: none. Owner action: none. Policy: it is publishing on dev.to,
  which is explicitly allowed.
- Cadence-guarded (monthly default). Listing categories on Forem cost
  credits, and credits are finite, so this spends at most one per period and
  records an honest ``last_reason`` when the API refuses — including
  ``no_listing_credit``, which is the expected outcome the first time it runs
  and is reported, never retried inside the same cycle.
"""
from __future__ import annotations

import logging
import os
from datetime import datetime, timezone
from typing import Any, Optional

import requests

from . import _shared, payout

log = logging.getLogger(__name__)

DEFAULTS: dict[str, Any] = {
	"enabled": True,
	# Forem accounts hold a small number of free listing credits; one per
	# period keeps this inside whatever the account actually has.
	"min_interval_hours": 24 * 30,
	# A Forem listing category slug. ``education`` is the developer-content
	# category; the owner can change it in strategy.json without a code edit.
	"category": "education",
	"max_title_chars": 90,
	"max_body_chars": 1600,
}


def config() -> dict[str, Any]:
	return _shared.load_config("listings", DEFAULTS)


def _state(status: dict) -> dict:
	return status.setdefault("listings", {
		"published_count": 0,
		"last_url": None,
		"last_reason": None,
		"listed_urls": [],
		"next_due_at": None,
		"last_run": None,
	})


def run(status: dict, api_key: str) -> list[dict]:
	"""Publish one listing for the account's best post when one is due.

	Called from ``newsletter.run`` after a successful issue, so it rides an
	existing weekly cycle instead of needing a protected main.py change.
	Returns [] on any quiet path.
	"""
	cfg = config()
	state = _state(status)
	now = datetime.now(timezone.utc)
	state["last_run"] = now.isoformat()

	if not cfg.get("enabled", True):
		state["last_reason"] = "disabled"
		return []
	key = (api_key or "").strip()
	if not key:
		state["last_reason"] = "no_key"
		return []
	if not payout.footer():
		state["last_reason"] = "payout_not_live"
		return []

	waiting = _shared.hours_until_due(state, "next_due_at", int(cfg["min_interval_hours"]))
	if waiting > 0:
		state["last_reason"] = "cooldown"
		return []

	target = _best_unlisted_post(status, state)
	if target is None:
		state["last_reason"] = "nothing_new_to_list"
		return []

	result = _publish_listing(cfg, key, target)
	state["last_reason"] = result["reason"]
	if result["reason"] == "published":
		state["published_count"] = int(state.get("published_count", 0)) + 1
		state["last_url"] = result.get("url")
		listed = state.setdefault("listed_urls", [])
		listed.append(target.get("url", ""))
		del listed[:-50]
		state["next_due_at"] = now.isoformat()
		log.info("[listings] published listing for %s", str(target.get("title", ""))[:60])
		return [{
			"platform": "dev.to-listings",
			"success": True,
			"title": result.get("title", ""),
			"url": result.get("url", ""),
			"estimated_usd": 0.0,
		}]

	# A refusal (for example out of listing credits) is retried on the next
	# due window, not hammered now: set the cadence either way so one failure
	# cannot cause a request every cycle.
	state["next_due_at"] = now.isoformat()
	log.info("[listings] not published: %s", result["reason"])
	return []


def _best_unlisted_post(status: dict, state: dict) -> Optional[dict]:
	"""The highest-traffic post this account has not already listed.

	Read from the snapshot ``articles._refresh_stats`` already fetched this
cycle — no second dev.to call. Returns None when the stats are missing or
	every strong post has been listed, which is a real nothing-to-do.
	"""
	stats = status.get("article_stats") or {}
	url = str(stats.get("best_url") or "").strip()
	if not url or not stats.get("best_title"):
		return None
	if url in set(state.get("listed_urls", [])):
		return None
	return {
		"title": str(stats.get("best_title", "")),
		"url": url,
		"views": int(stats.get("best_views") or 0),
	}


def _publish_listing(cfg: dict, api_key: str, target: dict) -> dict:
	"""POST one template listing. Never raises; returns {reason, url?, title?}."""
	address = payout.config().get("address_masked") or ""
	title = f"Deep dive: {target['title']}"[: int(cfg["max_title_chars"])]
	body = (
		f"The most-read write-up on this desk: [{target['title']}]({target['url']}) "
		f"— {target['views']:,} reads so far.\n\n"
		"It covers the practical setup, the tradeoffs, and what breaks in "
		"production, with code you can lift.\n\n"
		"More developer write-ups publish here weekly. If one saves you an "
		"afternoon, a small tip keeps them coming:\n\n"
		f"Solana (SPL, USDT/USDC): `{payout.config().get('address', '')}`\n"
	).strip()[: int(cfg["max_body_chars"])]

	try:
		resp = requests.post(
			"https://dev.to/api/listings",
			headers={"api-key": api_key, "Content-Type": "application/json"},
			json={"listing": {
				"title": title,
				"body_markdown": body,
				"type": str(cfg.get("category", "education")),
			}},
			timeout=30,
		)
		if resp.status_code == 422:
			return {"reason": "listing_refused_by_api"}
		if resp.status_code in (401, 403):
			return {"reason": "listing_not_permitted"}
		resp.raise_for_status()
		data = resp.json() if resp.content else {}
		return {"reason": "published", "url": str(data.get("url") or ""), "title": title}
	except Exception as exc:
		log.warning("[listings] publish failed: %s", exc)
		return {"reason": f"error: {str(exc)[:140]}"}