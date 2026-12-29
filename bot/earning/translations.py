"""
Translation lane — one proven post per day, re-published in Spanish.

The account's reach is search-shaped: one evergreen guide holds 4,478 of the
account's 11,383 lifetime views. Search traffic is not English-only, and none
of the 92 published posts are in any other language, so the strongest subjects
this account has proven are invisible to a large part of the potential
audience. Translating a post that already earns is a smaller reach bet than a
fresh trending take: the subject, the structure and the search demand are all
already measured.

Design rules:
- One per local day, tracked in ``article_history`` so it can never repeat.
- The original is marked ``canonical_url`` on dev.to, so search engines credit
  the English post and the translation is treated as a language variant, not
  duplicate content.
- The same gates apply: fabrication, tone and title rules come from ``devto``
  and the caller's finalize path. A translation that invents a figure is
  dropped, not published.
- No new secret: uses the same DEV_TO_API_KEY and the same LLM role the
  article path already uses.
"""
from __future__ import annotations

import logging
import os
from datetime import datetime, timedelta, timezone
from typing import Any, Optional

from . import devto, devto_stats

log = logging.getLogger(__name__)

LANGUAGE = "Spanish"
_MIN_WORDS = 300

_SYSTEM = f"""\
You are a senior engineer translating your own published dev.to article into
{LANGUAGE} for developers who read that language.

Translate the article FAITHFULLY. Do not add, remove, or update technical
content. Do not add numbers, benchmarks, prices, or versions that are not in
the original. Keep every code block, command and identifier exactly as it is
(only comments inside code may be translated). Keep all markdown structure,
headings, and the `## Source` section.

Translate the `## Key takeaways` bullets and the prose; keep the heading text
`## Key takeaways` in English so the section stays recognisable.

Respond with ONLY a single JSON object:
{{
  "title": "the title, naturally rendered in {LANGUAGE}, 25-70 chars",
  "description": "one-sentence summary in {LANGUAGE} (max 150 chars)",
  "body_markdown": "the full translated article in markdown",
  "tags": [same tags as the original]
}}

Title rules: no clickbait, no exclamation marks, no ALL-CAPS words, no
`Ultimate`/`Complete Guide`. The title must name the same concrete subject as
the original. Do not mention the translation, the account, or any statistics
anywhere in the article."""


def _today() -> str:
	return datetime.now(timezone.utc).date().isoformat()


def due_today(status: dict) -> bool:
	"""True once per local day. Stored so a repeat can never slip through."""
	state = status.setdefault("article_history", {})
	if state.get("translation_last_date") == _today():
		return False
	return True


def _mark_done(status: dict, parent_id: int) -> None:
	state = status.setdefault("article_history", {})
	state["translation_last_date"] = _today()
	ids = state.setdefault("translated_ids", [])
	if parent_id not in ids:
		ids.append(parent_id)


def _pick_target(published: list, status: dict) -> Optional[dict]:
	"""Highest-view post without a translation and with a usable body."""
	done = set(status.setdefault("article_history", {}).get("translated_ids", []))
	candidates = [
		p for p in published
		if p.get("id") is not None
		and int(p.get("id")) not in done
		and len(str(p.get("body_markdown") or "").split()) >= _MIN_WORDS
		and not devto.has_front_matter(str(p.get("body_markdown") or ""))
	]
	if not candidates:
		return None
	candidates.sort(key=lambda p: int(p.get("page_views") or 0), reverse=True)
	return candidates[0]


def generate(llm: Any, status: dict, api_key: str) -> Optional[dict]:
	"""Build today's translated post, or None when there is nothing to do.

	Runs the deterministic devto gates. A raw draft is never returned to the
	caller without passing fabrication and structure checks; the caller owns
	the title gate, since the title checker lives there.
	"""
	if not llm or not due_today(status):
		return None
	key = (api_key or os.getenv("DEV_TO_API_KEY", "")).strip()
	if not key:
		return None
	try:
		published = devto_stats.fetch_published(key)
	except Exception as exc:
		log.warning("[translations] stats fetch failed: %s", exc)
		return None
	target = _pick_target(published or [], status)
	if not target:
		log.info("[translations] no untranslated post with a usable body")
		return None

	title = str(target.get("title", ""))
	log.info("[translations] translating %r (%s views)", title[:60],
			 target.get("page_views"))
	prompt = (
		f"Translate this published dev.to article into {LANGUAGE}.\n\n"
		f"ORIGINAL TITLE: {title}\n"
		f"ORIGINAL TAGS: {', '.join(target.get('tags', []))}\n\n"
		f"FULL ORIGINAL ARTICLE:\n\n{target.get('body_markdown', '')}\n\n"
		"Follow the translation rules in the system prompt exactly. JSON only."
	)
	try:
		if hasattr(llm, "complete_json_for_role"):
			data = llm.complete_json_for_role("post", prompt, system=_SYSTEM, max_tokens=6000)
		else:
			data = llm.complete_json(prompt, system=_SYSTEM, max_tokens=6000)
	except Exception as exc:
		log.warning("[translations] LLM call failed: %s", exc)
		return None

	if not (data.get("title") and data.get("body_markdown")):
		log.warning("[translations] no usable draft")
		return None

	article = devto.normalize(data)
	article["body_markdown"], dropped = devto.strip_fabricated_tables(
		article["body_markdown"])
	if dropped:
		log.info("[translations] removed %d fabricated spec table(s)", dropped)
	if len(article["body_markdown"].split()) < _MIN_WORDS:
		log.warning("[translations] translated body too short -- dropping")
		return None
	fabricated = devto.fabrication_problems(article["body_markdown"])
	if fabricated:
		log.warning("[translations] fabrication in translation: %s", ", ".join(fabricated))
		return None
	if devto.tone_problems(article["body_markdown"]):
		log.warning("[translations] tone problems in translation -- dropping")
		return None

	article["tags"] = [str(t) for t in (target.get("tags") or [])][:4] or article.get("tags", [])
	article["canonical_url"] = str(target.get("url") or "")
	article["_translation_of"] = int(target.get("id"))
	article["_translation_title"] = title
	return article


def record_publish(status: dict, article: dict) -> None:
	"""Called only after a successful publish, so a failed day retries."""
	parent = article.get("_translation_of")
	if parent is not None:
		_mark_done(status, int(parent))