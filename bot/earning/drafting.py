"""
Two-stage article drafting fallback.

``articles`` loses more drafts to failed or empty LLM completions
(``llm_error`` + ``empty_draft`` = 109 of 134 lifetime rejects) than to every
class of quality gate combined. The single-shot call asks one 6000-token
completion for a complete article; when that call raises, times out, or
returns a body the caller cannot use, the whole publish day is lost even
though the engine itself is live.

This module adds a structurally different second attempt, not a blind retry:

1. Try the normal single-shot completion (what the caller always did).
2. If it raises or returns no usable title/body, split the job: one cheap
   completion produces the title, description, tags and a section outline;
   the next writes the full body from that outline under the same system
   prompt. Each call is well under the single-shot size, so the failure
   modes are different from the first attempt's.

Both stages use the caller's existing LLM client and role, so no new secret,
no new provider, and no new key. Nothing here judges quality -- the caller's
gates (fabrication, tone, title, format) run unchanged on whatever comes
back. This module only decides whether a draft exists at all.

No module state beyond a last-error string, so it is safe to call twice in
one cycle (fresh path, then follow-up path).
"""
from __future__ import annotations

import logging
from typing import Any, Optional

log = logging.getLogger(__name__)

# Set on every attempt so the caller can record the real reason a draft was
# lost instead of a generic "LLM call failed".
LAST_ERROR: str = ""


def _call(llm: Any, role: str, prompt: str, system: str, max_tokens: int) -> Optional[dict]:
	"""One completion through whichever entry point the client exposes."""
	if hasattr(llm, "complete_json_for_role"):
		return llm.complete_json_for_role(role, prompt, system=system, max_tokens=max_tokens)
	return llm.complete_json(prompt, system=system, max_tokens=max_tokens)


def _usable(data: Any) -> bool:
	"""True when a completion produced the two fields every caller needs."""
	return isinstance(data, dict) and bool(data.get("title")) and bool(data.get("body_markdown"))


def complete_article(llm: Any, prompt: str, system: str, role: str = "post") -> Optional[dict]:
	"""Return a usable {title, description, body_markdown, tags} draft, or None.

    Single-shot first; on any failure, the two-stage fallback. ``LAST_ERROR``
    always names why the returned None happened, so the caller can pass it to
    its own reject recording unchanged.
    """
	global LAST_ERROR
	LAST_ERROR = ""

	try:
		data = _call(llm, role, prompt, system, 6000)
	except Exception as exc:
		data = None
		LAST_ERROR = f"single-shot failed: {str(exc)[:200]}"
		log.info("[drafting] single-shot completion failed (%s) -- trying two-stage", str(exc)[:120])
	else:
		if _usable(data):
			return data
		LAST_ERROR = "single-shot returned no usable title/body"
		log.info("[drafting] single-shot returned no usable article -- trying two-stage")

	staged = _two_stage(llm, prompt, system, role)
	if staged is not None:
		LAST_ERROR = ""
	return staged


def _two_stage(llm: Any, prompt: str, system: str, role: str) -> Optional[dict]:
	"""Outline pass, then body pass. None when either stage fails."""
	outline_prompt = (
		prompt
		+ "\n\nDRAFT IN TWO STAGES -- STAGE 1 (outline only). Do NOT write the "
		"article body. Return ONLY this JSON:\n"
		'{"title": "the final title, following every TITLE rule", '
		'"description": "one-sentence summary (max 150 chars)", '
		'"tags": ["four tags per the TAGS rules"], '
		'"outline": [{"heading": "section heading", '
		'"points": ["the specific claims, code examples or tradeoffs '
		'this section must cover"]}]}'
	)
	try:
		outline = _call(llm, role, outline_prompt, system, 1200)
	except Exception as exc:
		LAST_ERROR = f"outline stage failed: {str(exc)[:200]}"
		log.warning("[drafting] outline stage failed: %s", str(exc)[:160])
		return None

	if not isinstance(outline, dict) or not outline.get("title") or not outline.get("outline"):
		LAST_ERROR = "outline stage returned no usable outline"
		log.warning("[drafting] outline stage returned no usable outline")
		return None

	body_prompt = (
		prompt
		+ "\n\nDRAFT IN TWO STAGES -- STAGE 2 (body only). An outline has already "
		"been approved; write the full article that realises it. Do not change the "
		"title, description or tags. Keep every heading exactly as written. "
		"Follow every STRUCTURE, CODE, VOICE and SOURCE rule in the system prompt. "
		"Return ONLY this JSON:\n"
		'{"title": "<unchanged>", "description": "<unchanged>", '
		'"tags": <unchanged>, '
		'"body_markdown": "the full article in markdown"}\n\n'
		f"APPROVED TITLE: {outline.get('title', '')}\n"
		f"APPROVED DESCRIPTION: {outline.get('description', '')}\n"
		f"APPROVED TAGS: {outline.get('tags', [])}\n"
		"APPROVED OUTLINE:\n"
	)
	for i, section in enumerate(outline.get("outline") or [], 1):
		if not isinstance(section, dict):
			continue
		heading = str(section.get("heading", "")).strip()
		points = section.get("points") or []
		bullet = "\n".join(f"  - {str(p).strip()}" for p in points if str(p).strip())
		body_prompt += f"{i}. {heading}\n{bullet}\n" if bullet else f"{i}. {heading}\n"

	try:
		body = _call(llm, role, body_prompt, system, 6000)
	except Exception as exc:
		LAST_ERROR = f"body stage failed: {str(exc)[:200]}"
		log.warning("[drafting] body stage failed: %s", str(exc)[:160])
		return None

	if not _usable(body):
		LAST_ERROR = "body stage returned no usable article"
		log.warning("[drafting] body stage returned no usable article")
		return None

	# The outline stage decided title, description and tags once; the body
	# stage must not silently replace them with different values.
	body["title"] = outline.get("title", "")
	body["description"] = outline.get("description", body.get("description", ""))
	tags = outline.get("tags")
	if isinstance(tags, list) and tags:
		body["tags"] = tags
	log.info("[drafting] two-stage draft succeeded: %r", str(body.get("title", ""))[:60])
	return body