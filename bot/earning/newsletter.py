"""
Earning Module — Newsletter Digest (dev.to)

Publishes a recurring "what shipped in tech" digest built from real trending
stories found by ``trending``. Where ``articles`` writes one deep piece about a
single source, this writes one short paragraph about each of several sources.

Activates with: DEV_TO_API_KEY. Without it the module skips silently.

Quality gates and the dev.to call come from ``devto`` rather than being
reimplemented -- the two modules publish to the same platform under the same
house style, so they must not drift apart. Structural checks stay local
(``_digest_problems``), because a digest legitimately lacks the essay rules
``articles`` asserts.
"""
from __future__ import annotations

import logging
import os
import re
from datetime import datetime, timezone
from typing import Any, Optional

from . import devto, devto_stats, trending
from ._shared import bounded_append, hours_until_due, load_config

log = logging.getLogger(__name__)

# dev.to breakdown key. Distinct from the "dev.to" articles use, so the two
# products stay separately visible in earnings["breakdown"].
_PLATFORM = "dev.to-newsletter"

_DEFAULTS = {
	"enabled": True,
	"min_interval_hours": 168,
	"items_per_issue": 7,
	"min_items": 4,
	"source_max_age_hours": 168,
	"history_limit": 200,
	"min_words": 500,
	# Empty means today's behaviour: a general developer digest. Set it to angle
	# every issue for one audience -- the source article's point that a narrow
	# niche beats a broad one. Choosing the niche is the owner's call.
	"niche_focus": "",
}


def _config() -> dict:
	"""Strategy config for this module, defaults filled in for missing keys."""
	return load_config("newsletter", _DEFAULTS)


_SYSTEM = """\
You are a senior engineer writing a short weekly digest for other developers on dev.to.

You are given several REAL trending technology stories from the past week. Write a
digest that covers each one briefly and usefully.

Respond with ONLY a single JSON object.

Schema:
{
  "title": "specific digest title naming the week's theme (max 80 chars)",
  "description": "one-sentence summary (max 150 chars)",
  "body_markdown": "full digest in markdown",
  "tags": ["news", "programming", "ai"]
}

STRUCTURE -- a digest, not an essay:
- Open with 2-3 sentences on what connects this week's stories. No "In today's world".
- One `##` section per story, in the order given. Never use `#` (the title owns it).
- Each `##` heading states the story's outcome in your own words, in sentence
  case and under 10 words. Do NOT copy the source headline verbatim, and do NOT
  number your headings.
- Leave one blank line between every block: headings, paragraphs, and lists.
- Under each heading write 2-4 short paragraphs covering, in this order:
    1. What actually happened or shipped.
    2. Why it matters to a working developer.
    3. Who should care, and what they might do about it.
- End every story section with a source line exactly like this, on its own line:
  `Source: [<source title>](<source url>)`
  Use the exact URL given to you. Never invent, shorten, or alter a URL.
- Close with a `## What I'd watch next` section of 2-4 bullets.

""" + devto.VOICE + """
- You are reporting, not selling.

CONTENT RULES:
- Be accurate and specific. Real library names, real project names.
- Never invent benchmarks, pricing, citations, version numbers, or dates.
- This is the rule most often broken: do NOT state latency figures, model
  parameter counts, token prices, throughput, or rate limits as fact. If a
  number matters, describe it qualitatively or tell the reader to check the docs.
- Do not build spec tables. A table of latency, sizes, or prices will be deleted.
- Work only from the summary you are given. If a summary is thin, say less about
  that story rather than guessing at details.
- Never claim you tested, benchmarked, or ran any of this yourself.
- No promotional fluff, no income claims, no "revolutionary"/"game-changing"."""


def run(llm: Any, status: dict[str, Any]) -> list[dict]:
	"""Main entry point for the newsletter earning module."""
	cfg = _config()
	state = status.setdefault("newsletter_daily", {})

	if not cfg.get("enabled", True):
		state["enabled"] = False
		log.debug("[newsletter] disabled in strategy config — skipping")
		return []
	state["enabled"] = True

	api_key = os.getenv("DEV_TO_API_KEY", "").strip()
	if not api_key:
		log.debug("[newsletter] DEV_TO_API_KEY not set — skipping")
		return []

	forced = bool(status.get("_overrides", {}).get("force_newsletter"))
	if not forced:
		waiting = hours_until_due(state, "published_at", int(cfg["min_interval_hours"]))
		if waiting > 0:
			log.info("[newsletter] next issue due in %.1fh — skipping", waiting)
			return []
	else:
		log.info("[newsletter] cadence bypassed by 'force newsletter' command")

	if not llm:
		log.warning("[newsletter] no LLM available — publishing nothing")
		return []

	issue = _generate_issue(llm, status, cfg)
	if not issue:
		return [{
			"platform": _PLATFORM,
			"success": False,
			"skipped": True,
			"error": "not enough fresh trending sources or LLM output unusable",
			"estimated_usd": 0.0,
		}]

	items = issue.pop("_items", [])
	result = devto.publish(issue, api_key)
	result["platform"] = _PLATFORM
	result["item_count"] = len(items)

	if result.get("success"):
		now = datetime.now(timezone.utc)
		state["date"] = now.date().isoformat()
		state["published_at"] = now.isoformat()
		state["published"] = int(state.get("published", 0)) + 1
		state["last_item_count"] = len(items)
		state["last_title"] = issue.get("title", "")
		state["last_url"] = result.get("url", "")
		# Record before returning so a story can never be featured twice, even if
		# a later phase of the cycle fails.
		_record_issue(status, items, int(cfg["history_limit"]))

	return [result]


def _generate_issue(llm: Any, status: dict, cfg: dict) -> Optional[dict]:
	"""Build one digest from fresh trending stories.

    Returns None when too few unused sources are available or the LLM output
    fails a gate. Publishing nothing is correct -- a thin or recycled digest is
    worse than no digest.
    """
	items = _pick_sources(status, cfg)
	min_items = int(cfg["min_items"])
	if len(items) < min_items:
		log.warning(
			"[newsletter] only %d fresh source(s), need %d — publishing nothing",
			len(items), min_items,
		)
		return None

	log.info("[newsletter] building digest from %d sources", len(items))

	prompt = (
		"Write this week's developer digest from the stories below. Cover them in "
		"the order given, one `##` section each, following every structure and "
		"voice rule in the system prompt. Use each URL exactly as written. "
		"JSON only.\n\n"
		+ "\n\n".join(_format_item(i, item) for i, item in enumerate(items, 1))
		+ _audience_angle(status)
	)

	# Angle the issue for one audience when the owner has chosen one. Appended to
	# the prompt, not to _SYSTEM: that constant is shared with the tone gates and
	# must stay stable.
	niche = str(cfg.get("niche_focus", "")).strip()
	if niche:
		prompt += (
			f"\n\nAudience focus: write for {niche}. When a story matters more to "
			f"that audience, say why in that section. Do not drop a story to fit "
			f"the niche -- cover all of them, angled for this reader."
		)

	try:
		if hasattr(llm, "complete_json_for_role"):
			data = llm.complete_json_for_role("post", prompt, system=_SYSTEM, max_tokens=6000)
		else:
			data = llm.complete_json(prompt, system=_SYSTEM, max_tokens=6000)
	except Exception as exc:
		log.warning("[newsletter] LLM generation failed: %s — publishing nothing", exc)
		return None

	if not (data.get("title") and data.get("body_markdown")):
		log.warning("[newsletter] LLM returned no usable digest — publishing nothing")
		return None

	# Deterministic cleanup first, so no LLM call is spent on fixable artifacts.
	issue = devto.normalize(data)
	issue["body_markdown"], dropped = devto.strip_fabricated_tables(issue["body_markdown"])
	if dropped:
		log.info("[newsletter] removed %d fabricated spec table(s)", dropped)

	issue["body_markdown"] = _ensure_sources(issue["body_markdown"], items)

	problems = _digest_problems(issue["body_markdown"], items, cfg)
	if problems:
		log.warning("[newsletter] %s — publishing nothing", "; ".join(problems))
		return None

	issue["_items"] = items
	return issue


def _format_item(index: int, item: dict) -> str:
	"""Render one source into the prompt block the model reads."""
	summary = str(item.get("summary", "")).strip()[:1200]
	return (
		f"STORY {index}\n"
		f"TITLE: {item.get('title', '')}\n"
		f"URL: {item.get('url', '')}\n"
		f"PUBLISHER: {item.get('source', '')}\n"
		f"SUMMARY: {summary or '(no summary available; keep this section brief)'}"
	)


def _pick_sources(status: dict, cfg: dict) -> list[dict]:
	"""Return the top unused trending candidates for this issue."""
	try:
		candidates = trending.fetch_candidates(
			max_age_hours=int(cfg["source_max_age_hours"]),
			limit=40,
			exclude_authors=devto.own_post_urls(status),
		)
	except Exception as exc:
		log.warning("[newsletter] trending fetch failed: %s", exc)
		return []

	# The digest serves the same readers as the daily article, so its story
	# order is nudged toward the shapes this account's readers have measurably
	# turned up for. A bonus on top of the trending score, never a filter, and
	# smaller than articles' bonus: the digest still leads with the week's
	# biggest stories, this only breaks ties between comparable ones.
	candidates = _prefer_proven_archetypes(candidates, status)

	hist = _history(status)
	used_urls = set(hist.get("source_urls", []))
	used_titles = set(hist.get("source_titles", []))

	picked: list[dict] = []
	for item in candidates:
		url_key = trending._canonical_url(item.get("url", ""))
		title_key = trending.normalize_title(item.get("title", ""))
		if not url_key or not item.get("title"):
			continue
		if url_key in used_urls or (title_key and title_key in used_titles):
			continue
		# Guard against one fetch returning the same story twice.
		used_urls.add(url_key)
		if title_key:
			used_titles.add(title_key)
		picked.append(item)
		if len(picked) >= int(cfg["items_per_issue"]):
			break
	return picked


# Framing hints for the shapes this audience has actually shown up for,
# written as digest instructions (an outcome in the section heading and the
# "why it matters" sentences), not essay angles. Kept local: the digest has a
# different job from a full article, and reaching into articles' prompt
# builder would couple two products that must stay independently publishable.
_ANGLE_HINTS = {
	"problem-workaround": (
		"open that section on the concrete problem the story creates for a "
		"developer and the working escape route it points to"
	),
	"myth-correction": (
		"open that section on the belief the story corrects and what is "
		"actually true"
	),
	"surprising-behavior": (
		"open that section on the behaviour that would surprise a working "
		"engineer, and the mechanism behind it"
	),
	"security-privacy": (
		"open that section on what an attacker or observer can actually do, "
		"and the specific change that closes it"
	),
}


def _audience_angle(status: dict) -> str:
	"""One measured-audience framing instruction, or '' when there is no signal.

    Mirrors articles._audience_guidance in spirit but sized for a digest: the
    leading archetype only, applied to framing rather than structure. Empty
    until devto_stats.preferred_archetypes says the sample means anything, so
    a quiet account is never steered by noise.
	"""
	report = status.get("article_interest") or {}
	preferred = devto_stats.preferred_archetypes(report)
	if not preferred:
		return ""
	hint = _ANGLE_HINTS.get(preferred[0])
	if not hint:
		return ""
	return (
		"\n\nAudience evidence: on this account, '"
		+ preferred[0]
		+ "' stories earn the most engagement by a wide margin. When a story "
		"below genuinely fits that shape, "
		+ hint
		+ ", in the heading and the why-it-matters sentences. Never distort a "
		"story to fit the shape, and never mention this evidence, the account, "
		"or its statistics."
	)


def _prefer_proven_archetypes(candidates: list, status: dict) -> list:
	"""Re-rank digest candidates with a small proven-interest bonus.

    Same shape and the same guardrails as articles._prefer_proven_archetypes:
    archetype match is a tiebreak on top of the trending score, capped well
    below the gap between a reputable publisher and an open feed, and inert
    until the interest report clears devto_stats' own sample threshold.
	"""
	report = status.get("article_interest") or {}
	preferred = devto_stats.preferred_archetypes(report)
	if not preferred:
		return candidates
	bonus = {name: 6.0 - i * 2.0 for i, name in enumerate(preferred)}
	ordered = sorted(
		candidates,
		key=lambda item: -(
			float(item.get("score", 0))
			+ bonus.get(devto_stats.classify(item.get("title", "")), 0.0)
		),
	)
	log.info("[newsletter] source order steered toward %s", ", ".join(preferred))
	return ordered


def _history(status: dict) -> dict:
	"""Persistent record of stories already featured in a digest.

    Kept separate from ``article_history`` on purpose: a story can legitimately
    be both a digest paragraph and, later, a full article. Sharing one history
    would starve both modules.
    """
	return status.setdefault("newsletter_history", {})


def _record_issue(status: dict, items: list[dict], limit: int) -> None:
	"""Remember every featured story so it is never featured again."""
	hist = _history(status)
	for item in items:
		for key, value in (
			("source_urls", trending._canonical_url(item.get("url", ""))),
			("source_titles", trending.normalize_title(item.get("title", ""))),
		):
			if not value:
				continue
			bounded_append(hist.setdefault(key, []), value, limit)


def _ensure_sources(body: str, items: list[dict]) -> str:
	"""Append any source link the model dropped.

    Attribution is mandatory, and a missing link is the one digest fault worth
    repairing deterministically rather than rejecting the whole issue over.
    """
	missing = [i for i in items if str(i.get("url", "")).strip() and str(i["url"]) not in body]
	if not missing:
		return body
	log.info("[newsletter] appending %d missing source link(s)", len(missing))
	lines = [
		f"- [{str(i.get('title', '')).strip() or i['url']}]({i['url']})"
		for i in missing
	]
	return body.rstrip() + "\n\n## Also Covered\n\n" + "\n".join(lines) + "\n"


def _digest_problems(body: str, items: list[dict], cfg: dict) -> list[str]:
	"""Return digest-shaped rule violations.

    ``articles._format_problems`` asserts essay rules -- code blocks and a Key
    Takeaways section -- that a digest legitimately lacks, so the structural
    checks are local. The fabrication and tone checks are shared, because those
    rules apply to anything published under this byline.
    """
	problems: list[str] = []

	words = len(body.split())
	min_words = int(cfg["min_words"])
	if words < min_words:
		problems.append(f"too short ({words} words, need {min_words}+)")

	sections = len(re.findall(r"^## ", body, re.MULTILINE))
	min_items = int(cfg["min_items"])
	if sections < min_items:
		problems.append(f"only {sections} '##' sections, need {min_items}+")

	if re.search(r"^# ", body, re.MULTILINE):
		problems.append("uses a top-level '#' heading")

	missing = [
		str(i.get("url", "")) for i in items
		if str(i.get("url", "")).strip() and str(i["url"]) not in body
	]
	if missing:
		problems.append(f"{len(missing)} source link(s) missing from body")

	problems.extend(devto.fabrication_problems(body))
	problems.extend(devto.tone_problems(body))
	return problems
