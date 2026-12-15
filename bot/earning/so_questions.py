"""
Source lane -- Stack Overflow questions as article source material.

The account's measured best shape is problem-workaround (421.2 avg engagement
against an account average of 134 views), and the single best post it ever
published (4248 views) was exactly that: a real problem people hit, plus the
working escape route. Trending news feeds rarely surface that shape; Stack
Overflow's question stream is nothing but that shape, and its API is keyless,
read-only, and needs no owner action -- so it scores top marks on every
Principle 2 row.

Reach-only by design: it feeds the same publish path, so anything written
from it carries the same validated receive footer. No money mechanism here.

This module never publishes and never makes an LLM call. It returns candidate
dicts shaped like ``trending`` items so ``articles._pick_source`` can treat
them identically: they pass the same used-source checks, the same gates, and
the same proven-archetype re-rank. Failing or returning [] costs nothing --
the trending list stands alone.
"""
from __future__ import annotations

import logging
from datetime import datetime, timedelta, timezone
from typing import Any

import requests

from . import _shared, trending

log = logging.getLogger(__name__)

_API = "https://api.stackexchange.com/2.3/questions"

DEFAULTS: dict[str, Any] = {
	"enabled": True,
	# How many winning tags to query. Each tag is one request; a handful keeps
	# this well inside the keyless per-IP quota for one cycle per day.
	"max_tags": 3,
	"max_questions": 6,
	"max_age_hours": 24,
	# A question nobody upvoted is one person's typo, not a story.
	"min_score": 5,
	# An accepted or existing answer means a workaround exists to verify and
	# build on; we write the deeper practitioner take, not a question dump.
	"min_answers": 1,
}


def config() -> dict[str, Any]:
	return _shared.load_config("stackoverflow", DEFAULTS)


def augment(candidates: list, status: dict, used_urls: set, used_titles: set) -> list:
	"""Append qualifying Stack Overflow questions to the trending pool.

	Trending candidates stay ahead, so a good news source is never displaced;
	this widens the pool on quiet days and adds problem-shaped candidates the
	feeds do not carry. Never raises.
	"""
	try:
		cfg = config()
		if not cfg.get("enabled", True):
			return candidates
		tags = [str(t) for t in (status.get("article_stats") or {}).get("winning_tags", [])]
		tags = [t for t in tags if t][: max(1, int(cfg.get("max_tags", 3)))]
		if not tags:
			return candidates

		found: list[dict] = []
		for tag in tags:
			found.extend(_fetch_tag(tag, cfg))

		added = 0
		for item in found:
			url_key = trending._canonical_url(item.get("url", ""))
			title_key = trending.normalize_title(item.get("title", ""))
			if url_key and url_key in used_urls:
				continue
			if title_key and title_key in used_titles:
				continue
			if url_key:
				used_urls.add(url_key)
			if title_key:
				used_titles.add(title_key)
			candidates.append(item)
			added += 1
			if added >= int(cfg.get("max_questions", 6)):
				break
		if added:
			log.info("[stackoverflow] added %d candidate question(s) from tags %s", added, ", ".join(tags))
		return candidates
	except Exception as exc:                        # pragma: no cover - defensive
		log.warning("[stackoverflow] lane skipped: %s", exc)
		return candidates


def _fetch_tag(tag: str, cfg: dict[str, Any]) -> list[dict]:
	"""Recently-active scored questions under one tag, as trending-shaped items."""
	try:
		resp = requests.get(
			_API,
			params={
				"order": "desc",
				"sort": "activity",
				"tagged": tag,
				"site": "stackoverflow",
				"pagesize": 20,
			},
			headers={"User-Agent": "e-evolve-source-lane read-only"},
			timeout=20,
		)
		if resp.status_code in (400, 403, 429):
			# An unknown tag or a throttle costs this tag and nothing else;
			# the next cycle is the retry.
			log.info("[stackoverflow] tag %r skipped (%s)", tag, resp.status_code)
			return []
		resp.raise_for_status()
		items = resp.json().get("items", [])
	except Exception as exc:
		log.warning("[stackoverflow] tag %r failed: %s", tag, exc)
		return []

	max_age = int(cfg.get("max_age_hours", 24))
	min_score = int(cfg.get("min_score", 5))
	min_answers = int(cfg.get("min_answers", 1))
	now = datetime.now(timezone.utc)
	out: list[dict] = []
	for q in items if isinstance(items, list) else []:
		title = str(q.get("title") or "").strip()
		link = str(q.get("link") or "").strip()
		if not title or not link:
			continue
		if int(q.get("score") or 0) < min_score or int(q.get("answer_count") or 0) < min_answers:
			continue
		activity = q.get("last_activity_date")
		if not isinstance(activity, (int, float)):
			continue
		when = datetime.fromtimestamp(float(activity), timezone.utc)
		if now - when > timedelta(hours=max_age):
			continue
		qtags = [str(t) for t in (q.get("tags") or [])][:4]
		if _shared.prohibited_category(title, " ".join(qtags), link):
			continue
		# A modest score keeps an SO question below an authority publisher in
		# the pool while still outranking nothing; the archetype bonus applied
		# downstream is what lifts it, on the account's own evidence.
		out.append({
			"title": title,
			"url": link,
			"source": "stack-overflow",
			"summary": (
				f"A developer question under [{tag}] with {q.get('answer_count', 0)} "
				f"answer(s) and score {q.get('score', 0)}. "
				"Write the practitioner's article: what actually breaks and the "
				"working way out. Rely on the title; do not invent details."
			),
			"labels": qtags + ["stack-overflow"],
			"posted_at": when.isoformat(),
			"score": float(min(int(q.get("score") or 0), 30)),
		})
	return out