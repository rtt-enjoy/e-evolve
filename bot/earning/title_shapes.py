"""Measured evidence on which title shapes earn clicks on this account.

The draft prompt teaches five headline shapes ('The specific failure',
'The corrected belief', 'The concrete number', 'The direct question',
'The mechanism revealed') and instructs the model to pick whichever fits.
Which of them actually earns views HERE has never been measured -- the
interest report classifies articles by editorial archetype, not by headline
shape, and the title is the lever the feed decides on.

This module is the same shape of thing as ``devto_stats.interest_report``:
pure, deterministic, no LLM and no network. It reads the published-post list
``articles._refresh_stats`` already fetched and reports views per shape, so
the writing prompt can be steered by the account's own receipts instead of
by intuition -- with the same sample discipline as the archetype report
(a shape with fewer than 3 posts is noise, Principle 3j).
"""
from __future__ import annotations

import re
from typing import Any

# Minimum posts a shape needs before it may steer the prompt. Same floor the
# archetype report uses: below it a row rides on the account's sample, not
# its own.
MIN_SAMPLE = 3

# One classifier per shape the draft prompt names. Order matters only for
# readability; classify() tries them in this order and returns the first hit.
_SHAPES: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("direct-question", re.compile(r"^(why|how come|what|is|are|do|does|can)\b.*\?\s*$", re.I)),
    ("concrete-number", re.compile(r"\b(one|two|three|four|five|six|seven|\d+)\b", re.I)),
    ("corrected-belief", re.compile(r"\b(i was wrong|stop|myth|actually|the truth about|misconception|no, )\b", re.I)),
    ("specific-failure", re.compile(r"\b(break|broke|broken|fail|fails|failed|failure|slower|silently|wrong|pitfall|gotcha|mistake|bug)\b", re.I)),
    ("mechanism-revealed", re.compile(r"\b(how .* (works|work|actually)|under the hood|what happens when|inside|anatomy|the mechanics of)\b", re.I)),
)


def classify(title: str) -> str:
	"""The shape of one headline, or 'other'. Pure and cheap."""
	text = str(title or "").strip()
	if not text:
		return "other"
	for name, pattern in _SHAPES:
		if pattern.search(text):
			return name
	return "other"


def report(published: list) -> dict[str, Any]:
	"""Views per title shape across this account's published posts.

	``published`` is the list ``devto_stats.fetch_published`` returns: dicts
	with ``title`` and ``page_views``. Never raises; a post missing either
	field is skipped rather than counted as a zero-view row.
	"""
	buckets: dict[str, dict[str, Any]] = {}
	total = 0
	for post in published if isinstance(published, list) else []:
		if not isinstance(post, dict):
			continue
		title = str(post.get("title") or "").strip()
		views = post.get("page_views")
		if not title or not isinstance(views, (int, float)):
			continue
		shape = classify(title)
		slot = buckets.setdefault(shape, {"shape": shape, "count": 0, "total_views": 0, "best_views": 0, "best_title": ""})
		slot["count"] += 1
		slot["total_views"] += int(views)
		if int(views) > slot["best_views"]:
			slot["best_views"] = int(views)
			slot["best_title"] = title[:120]
		total += 1

	shapes = []
	for slot in buckets.values():
		shapes.append({
			"shape": slot["shape"],
			"count": slot["count"],
			"avg_views": round(slot["total_views"] / slot["count"], 1),
			"best_views": slot["best_views"],
			"best_title": slot["best_title"],
		})
	# Best first; ties broken by the bigger sample so a thin row cannot sit
	# above a well-attested one on a rounding fluke.
	shapes.sort(key=lambda s: (-s["avg_views"], -s["count"]))
	confirmed = [s for s in shapes if s["count"] >= MIN_SAMPLE]
	return {
		"shapes": shapes,
		"best_shape": confirmed[0]["shape"] if confirmed else None,
		"sample_size": total,
		"min_sample": MIN_SAMPLE,
	}


def guidance(status: dict) -> str:
	"""Prompt block naming the shapes this account's readers actually click.

	Empty until at least one shape clears ``MIN_SAMPLE`` -- steering a prompt
	on a sample of one or two just entrenches an early coincidence. Never
	mentions the account, the wallet, or any statistic a reader could see.
	"""
	data = (status or {}).get("title_shapes") or {}
	confirmed = [s for s in (data.get("shapes") or []) if s.get("count", 0) >= MIN_SAMPLE]
	if not confirmed:
		return ""
	lines = [
		"",
		"TITLE EVIDENCE -- measured from which of my own published headlines "
		"earned the most reads, not a guess. Weight it above your instinct:",
	]
	labels = {
		"specific-failure": "name the specific failure in the title",
		"corrected-belief": "a corrected belief in the title",
		"concrete-number": "a concrete number in the title",
		"direct-question": "the direct question a reader is already asking",
		"mechanism-revealed": "the mechanism revealed",
	}
	for rank, shape in enumerate(confirmed[:2]):
		label = labels.get(shape["shape"], shape["shape"])
		lead = "earns the most reads here" if rank == 0 else "also earns reads here"
		lines.append(f"- Headlines shaped as {label} {lead}.")
	lines.append("Apply this to the TITLE only; do not mention this evidence anywhere in the article.")
	return "\n".join(lines)