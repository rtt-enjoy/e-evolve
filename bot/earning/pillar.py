"""
Earning Module — Pillar Guide (dev.to)

Once a month, compile this account's own proven top posts into one new
"field guide" article and publish it. Each section links one of the account's
best-performing posts with a short, honest summary of what it teaches.

Why this exists: reach on this account is extremely top-heavy. One post holds
roughly 40% of all lifetime views, and the top archetype (problem-workaround)
out-earns the rest several-fold. A pillar gives each month a fresh, tagged,
searchable entry point that funnels new readers into the posts that already
earn — including the footer ask on each of them — instead of spending the
daily article slot on another cold trending guess.

Design rules, matching the rest of the earning layer:
- Deterministic selection. Which posts are compiled is chosen from measured
  page_views, never by the model. The LLM only writes connective prose.
- Never edits the linked posts. It publishes one new article; the winners stay
  exactly as they are.
- Same gates as every product on this byline (devto.normalize, fabrication,
  tone) before the publish call, which attaches the footer after the gates.
- Never raises. A pillar is an optimization on top of the daily article.

Activates with: DEV_TO_API_KEY (the same key that already publishes).
"""
from __future__ import annotations

import logging
import os
from datetime import datetime, timezone
from typing import Any, Optional

from . import devto, devto_stats
from ._shared import load_config

log = logging.getLogger(__name__)

_PLATFORM = "dev.to-pillar"

DEFAULTS: dict[str, Any] = {
	"enabled": True,
	# Monthly by default, aligned with the newsletter's weekly shape but slower:
	# a pillar reuses proven winners, so more often would recycle the same posts.
	"interval_days": 28,
	"max_posts": 8,
	# Below this a post is not proven enough to anchor a section.
	"min_views": 100,
	"min_words": 350,
	"history_limit": 50,
}


def _config() -> dict[str, Any]:
	return load_config("pillar", DEFAULTS)


def _state(status: dict) -> dict:
	return status.setdefault("pillar", {
		"enabled": True,
		"published": 0,
		"last_published_at": None,
		"last_title": None,
		"last_url": None,
		"last_reason": None,
	})


def run(llm: Any, status: dict[str, Any], api_key: str = "") -> list[dict]:
	"""Product entry point. Called from articles.run inside the publish window.

	Returns a list of action dicts, or [] when there is nothing to do, so an
	idle month does not pad the earnings log with noise.
	"""
	try:
		return _run(llm, status, api_key or os.getenv("DEV_TO_API_KEY", ""))
	except Exception as exc:                       # pragma: no cover - defensive
		log.warning("[pillar] skipped: %s", exc)
		_state(status)["last_reason"] = f"error: {str(exc)[:120]}"
		return []


def _run(llm: Any, status: dict, api_key: str) -> list[dict]:
	cfg = _config()
	state = _state(status)
	state["enabled"] = bool(cfg.get("enabled", True))
	if not cfg.get("enabled", True):
		state["last_reason"] = "disabled"
		return []
	if not llm:
		state["last_reason"] = "no_llm"
		return []
	if not api_key.strip():
		state["last_reason"] = "no_key"
		return []

	last = state.get("last_published_at")
	if last:
		from ._shared import parse_dt
		from datetime import timedelta
		prev = parse_dt(last)
		interval = max(1, int(cfg["interval_days"]))
		if prev and datetime.now(timezone.utc) - prev < timedelta(days=interval):
			state["last_reason"] = "not_due"
			return []

	winners = _pick_winners(status, api_key, cfg)
	if len(winners) < 3:
		state["last_reason"] = "not_enough_proven_posts"
		return []

	article = _generate(llm, status, winners, cfg)
	if not article:
		state["last_reason"] = "generation_rejected"
		return []

	result = devto.publish(article, api_key)
	result["platform"] = _PLATFORM
	if result.get("success"):
		now = datetime.now(timezone.utc)
		state["last_published_at"] = now.isoformat()
		state["published"] = int(state.get("published", 0)) + 1
		state["last_title"] = article.get("title", "")
		state["last_url"] = result.get("url", "")
		state["last_reason"] = "published"
		state["linked_posts"] = [w.get("url", "") for w in winners]
		log.info("[pillar] published %r linking %d proven posts",
				 article.get("title", "")[:60], len(winners))
	else:
		state["last_reason"] = "publish_failed"
	return [result]


def _pick_winners(status: dict, api_key: str, cfg: dict) -> list[dict]:
	"""Top published posts by measured views. Deterministic, no model."""
	published = devto_stats.fetch_published(api_key)
	if not published:
		return []
	min_views = int(cfg["min_views"])
	max_posts = int(cfg["max_posts"])
	candidates = [
		p for p in published
		if int(p.get("page_views") or 0) >= min_views
		and str(p.get("url") or "")
	]
	candidates.sort(key=lambda p: int(p.get("page_views") or 0), reverse=True)
	return candidates[:max_posts]


def _generate(llm: Any, status: dict, winners: list[dict], cfg: dict) -> Optional[dict]:
	"""Write the connective prose for the guide, then run the shared gates."""
	blocks = []
	for i, post in enumerate(winners, 1):
		blocks.append(
			f"SECTION {i}\n"
			f"POST TITLE: {post.get('title', '')}\n"
			f"POST URL: {post.get('url', '')}\n"
			f"POST SUMMARY: {str(post.get('description') or '')[:400]}"
		)
	prompt = (
		"Write a monthly field guide that rounds up the developer articles below, "
		"all published on this account. The guide's job is to help a reader pick "
		"the right one for their problem, not to re-explain each post.\n\n"
		"Rules:\n"
		"- One `##` section per post, in the order given. The heading states what "
		"the reader will learn, in your own words.\n"
		"- Under each heading: 2-3 short paragraphs on the concrete problem the "
		"post solves and who should read it, then a source line exactly like "
		"`Read the full guide: [<post title>](<post url>)` using the exact URL.\n"
		"- Open with 2-3 sentences on what connects these posts.\n"
		"- Close with a `## Key takeaways` section of 3-5 bullets.\n"
		"- Never claim you tested or measured anything. Never invent figures, "
		"endpoints, or version numbers. Use only the URLs given.\n"
		"- Do not mention view counts, statistics, this account's performance, or "
		"anything about how these posts were chosen.\n"
		"- Follow every VOICE rule in the system prompt. JSON only.\n\n"
		+ "\n\n".join(blocks)
	)
	system = (
		"You are a senior engineer writing a short round-up guide for other "
		"developers on dev.to. Respond with ONLY a single JSON object.\n\n"
		"Schema:\n"
		"{\n"
		"  \"title\": \"specific guide title naming the theme (max 80 chars)\",\n"
		"  \"description\": \"one-sentence summary (max 150 chars)\",\n"
		"  \"body_markdown\": \"full guide in markdown\",\n"
		"  \"tags\": [\"programming\", \"python\", \"ai\", \"webdev\"]\n"
		"}\n\n" + devto.VOICE + "\n\n"
		"- Title is Title Case with acronyms in real casing. No clickbait, no "
		"exclamation marks, no ALL-CAPS words, no colon-subtitle padding.\n"
		"- Calm and factual. You are curating, not selling."
	)
	try:
		if hasattr(llm, "complete_json_for_role"):
			data = llm.complete_json_for_role("post", prompt, system=system, max_tokens=4000)
		else:
			data = llm.complete_json(prompt, system=system, max_tokens=4000)
	except Exception as exc:
		log.warning("[pillar] generation failed: %s", exc)
		return None

	if not (data.get("title") and data.get("body_markdown")):
		return None

	article = devto.normalize(data)
	article["body_markdown"], _ = devto.strip_fabricated_tables(article["body_markdown"])
	article["body_markdown"] = _ensure_links(article["body_markdown"], winners)

	problems: list[str] = []
	words = len(article["body_markdown"].split())
	if words < int(cfg["min_words"]):
		problems.append(f"too short ({words} words, need {int(cfg['min_words'])}+)")
	if len(winners) > len(re.findall(r"^## ", article["body_markdown"], re.MULTILINE)) - 1:
		problems.append("fewer sections than posts to link")
	missing = [w for w in winners if str(w.get("url", "")) not in article["body_markdown"]]
	if missing:
		problems.append(f"{len(missing)} post link(s) missing")
	problems.extend(devto.fabrication_problems(article["body_markdown"]))
	problems.extend(devto.tone_problems(article["body_markdown"]))
	if problems:
		log.warning("[pillar] rejected: %s", "; ".join(problems))
		return None
	return article


def _ensure_links(body: str, winners: list[dict]) -> str:
	"""Append any post link the model dropped — curation must link every pick."""
	missing = [w for w in winners if str(w.get("url", "")) and str(w["url"]) not in body]
	if not missing:
		return body
	lines = [f"- [{w.get('title', '') or w['url']}]({w['url']})" for w in missing]
	return body.rstrip() + "\n\n## Also in this series\n\n" + "\n".join(lines) + "\n"


import re  # noqa: E402  (used in _generate; kept at bottom so the module docstring stays first)