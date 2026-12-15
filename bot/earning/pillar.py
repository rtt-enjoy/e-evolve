"""
Pillar article — a periodic index of this account's own best work.

The account's reach is extremely top-heavy: one evergreen post holds most of
the lifetime views, and the proven archetype (problem-workaround) earns several
times what the average post does. New cold-source articles are a lottery
against that; the drafts the gates refuse every week (``article_rejects``)
never reach a reader at all. This module plays a different game: once per
cadence it publishes one index article that links the highest-traffic posts,
so search and feed traffic to the new page is routed into posts that already
earn and already carry the tip footer.

Why it is cheap and safe:
- It reuses real, measured facts (which posts exist and where they live); it
  never needs invented figures, so it does not fight the fabrication gate.
- It runs on the same cadence machinery and the same publish call as the
  other products, and ``devto.publish`` attaches the footer after the gates,
  exactly as for an article or a digest.
- The article never mentions the account, its statistics, or the tip ask: it
  is written as a practitioner's reading list, not a sitemap.

Structural checks are local (an index legitimately has no code blocks and no
Key-takeaways section), while fabrication, tone, and title gates come from
``devto`` and ``articles`` so nothing drifts from the house rules.
"""
from __future__ import annotations

import logging
import os
from datetime import datetime, timezone
from typing import Any, Optional

from . import _shared, devto, devto_stats

log = logging.getLogger(__name__)

_PLATFORM = "dev.to-pillar"

DEFAULTS: dict[str, Any] = {
	"enabled": True,
	# Every 14 days. This is deliberately rare: it must never crowd out the
	# daily article, and an index ages slowly.
	"interval_hours": 336,
	# Do not build an index on a thin catalogue: a list of three posts is not
	# worth a reader's click, and steering on a small sample is the Principle
	# 3j failure in a new costume.
	"min_posts": 12,
	"min_total_views": 3000,
	"top_n": 8,
	"min_words": 400,
	"history_limit": 200,
}


def config() -> dict[str, Any]:
	"""This module's slice of config/strategy.json, read at call time."""
	return _shared.load_config("pillar", DEFAULTS)


def _state(status: dict) -> dict:
	return status.setdefault("pillar", {
		"published_at": None,
		"published": 0,
		"last_title": None,
		"last_url": None,
		"last_reason": None,
	})


def maybe_publish(llm: Any, status: dict, api_key: str) -> Optional[dict]:
	"""Publish the pillar article when it is due. None means a quiet skip.

    Returns an action dict only when an attempt was actually made, so an idle
    cadence does not pad the cycle's action log.
    """
	cfg = config()
	state = _state(status)
	if not cfg.get("enabled", True):
		state["last_reason"] = "disabled"
		return None
	if not llm:
		state["last_reason"] = "no_llm"
		return None
	key = (api_key or os.getenv("DEV_TO_API_KEY", "")).strip()
	if not key:
		state["last_reason"] = "no_key"
		return None

	waiting = _shared.hours_until_due(
		state, "published_at", int(cfg["interval_hours"]))
	if waiting > 0:
		state["last_reason"] = "not_due"
		return None

	stats = status.get("article_stats") or {}
	count = int(stats.get("count") or 0)
	total_views = int(stats.get("total_views") or 0)
	if count < int(cfg["min_posts"]) or total_views < int(cfg["min_total_views"]):
		state["last_reason"] = "thin_stats"
		return None

	posts = _top_posts(key, cfg)
	if len(posts) < 4:
		state["last_reason"] = "no_usable_posts"
		return None

	article = _generate(llm, status, cfg, posts)
	if not article:
		state["last_reason"] = "generation_failed"
		return [{
			"platform": _PLATFORM,
			"success": False,
			"skipped": True,
			"error": "pillar draft failed a gate",
			"estimated_usd": 0.0,
		}]

	result = devto.publish(article, key)
	result["platform"] = _PLATFORM
	if result.get("success"):
		now = datetime.now(timezone.utc)
		state["published_at"] = now.isoformat()
		state["published"] = int(state.get("published", 0)) + 1
		state["last_title"] = article.get("title", "")
		state["last_url"] = result.get("url", "")
		state["last_reason"] = "published"
	else:
		state["last_reason"] = "publish_failed"
	return result


def _top_posts(api_key: str, cfg: dict) -> list[dict]:
	"""This account's highest-traffic posts, newest ties broken by recency."""
	try:
		published = devto_stats.fetch_published(api_key)
	except Exception as exc:
		log.warning("[pillar] stats fetch failed: %s", exc)
		return []
	usable = [
		p for p in published
		if str(p.get("url") or "").strip() and str(p.get("title") or "").strip()
	]
	usable.sort(
		key=lambda p: (int(p.get("page_views") or 0), str(p.get("published_at") or "")),
		reverse=True,
	)
	return usable[: max(4, int(cfg["top_n"]))]


def _prompt(posts: list[dict]) -> str:
	blocks = []
	for i, p in enumerate(posts, 1):
		blocks.append(
			f"POST {i}\n"
			f"TITLE: {p.get('title', '')}\n"
			f"URL: {p.get('url', '')}\n"
			f"SUMMARY: {str(p.get('description') or '')[:300]}"
		)
	return (
		"Write a practitioner's index article that curates the posts below for "
		"a developer reader. Group them by the problem each one solves, not by "
		"date. For each post write a short section (2-4 sentences): what "
		"situation it helps with and what a reader takes away, then link it "
		"exactly as `[<post title>](<post url>)` on its own line. Do not "
		"describe these as my posts, do not mention view counts, statistics, "
		"or this account, and do not invent any facts beyond what the titles "
		"and summaries state. Structure: an intro of 2-3 sentences naming the "
		"theme that connects them, one `##` section per group of related "
		"posts (at least 4 sections total), and a closing `## Where to start` "
		"section of 2-3 bullets. Follow every VOICE rule in the system prompt. "
		"JSON only.\n\n" + "\n\n".join(blocks)
	)


def _generate(llm: Any, status: dict, cfg: dict, posts: list[dict]) -> Optional[dict]:
	"""Draft, gate, and return the pillar article. None on any gate failure."""
	# Imported lazily: articles imports this module at load time, so a
	# module-level import back into articles would be circular.
	from . import articles

	prompt = _prompt(posts)
	try:
		if hasattr(llm, "complete_json_for_role"):
			data = llm.complete_json_for_role("post", prompt, system=articles._PILLAR_SYSTEM, max_tokens=3000)
		else:
			data = llm.complete_json(prompt, system=articles._PILLAR_SYSTEM, max_tokens=3000)
	except Exception as exc:
		log.warning("[pillar] generation failed: %s", exc)
		return None
	if not (data.get("title") and data.get("body_markdown")):
		return None

	article = devto.normalize(data)
	article["body_markdown"], dropped = devto.strip_fabricated_tables(article["body_markdown"])
	if dropped:
		log.info("[pillar] removed %d fabricated spec table(s)", dropped)

	problems = _problems(article["body_markdown"], posts, cfg)
	if problems:
		log.warning("[pillar] draft rejected: %s", "; ".join(problems))
		return None

	title_issues = articles._title_problems(article.get("title", ""))
	if title_issues:
		better = articles._revise_title(llm, article, title_issues)
		if better:
			article["title"] = better
		else:
			log.warning("[pillar] title unusable: %s", "; ".join(title_issues))
			return None

	article["tags"] = articles._boost_tags(
		article.get("tags", []),
		list(status.get("article_stats", {}).get("winning_tags", [])),
	)
	return article


def _problems(body: str, posts: list[dict], cfg: dict) -> list[str]:
	"""Local structural gates plus the shared fabrication and tone gates.

    An index is not an essay: it needs no code blocks and no Key-takeaways
    section, so ``articles._format_problems`` would reject it on rules that do
    not apply. The rules that DO apply everywhere -- invented figures, hype,
    condescension -- come from ``devto`` and are hard rejects here, exactly as
    they are for the newsletter.
    """
	problems: list[str] = []
	words = len(body.split())
	if words < int(cfg["min_words"]):
		problems.append(f"too short ({words} words, need {cfg['min_words']}+)")
	if len(__import__("re").findall(r"^## ", body, __import__("re").MULTILINE)) < 4:
		problems.append("fewer than 4 '##' sections")
	if __import__("re").search(r"^# ", body, __import__("re").MULTILINE):
		problems.append("uses a top-level '#' heading")
	missing = [
		str(p.get("url")) for p in posts
		if str(p.get("url") or "").strip() and str(p["url"]) not in body
	]
	if missing:
		problems.append(f"{len(missing)} post link(s) missing from body")
	problems.extend(devto.fabrication_problems(body))
	problems.extend(devto.tone_problems(body))
	return problems