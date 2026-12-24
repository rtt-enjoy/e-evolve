"""
Declared archetypes -- closing the noise in the steering signal.

``devto_stats.interest_report`` classifies each published post from its title
alone. On this account 31 of 86 posts land in the catch-all ``other`` bucket,
so the archetype averages that steer source selection and the writing prompt
are computed over a signal that is about a third unclassified -- and ``other``
is the *largest* bucket, sitting between the proven shape (avg 417) and
everything else (avg under 80).

The draft model knows which shape it set out to write: it is told to pick an
angle before it writes. Asking it to declare that shape in the draft JSON and
recording the declaration per post turns classification from a title guess
into a first-hand label. ``merged_report`` rebuilds the archetype report with
declared labels taking precedence, keeping row counts honest so a thin declared
row is still visibly thin (Principle 3j).

Deterministic, no LLM call, never raises: on any problem the unmerged report
is returned unchanged, so this can only improve the signal, never break it.
"""
from __future__ import annotations

import logging
from typing import Any

from . import devto_stats, trending
from ._shared import bounded_append

log = logging.getLogger(__name__)

ARCHETYPES = (
	"problem-workaround", "build-tutorial", "security-privacy",
	"myth-correction", "surprising-behavior", "engineering-culture",
)

_HISTORY_KEY = "declared_archetypes"
_HISTORY_LIMIT = 200


def record(status: dict, title: str, archetype: str) -> str | None:
	"""Remember the archetype a published article declared for itself."""
	declared = str(archetype or "").strip().lower()
	if declared not in ARCHETYPES:
		return None
	key = trending.normalize_title(str(title or ""))
	if not key:
		return None
	hist = status.setdefault("article_history", {})
	bounded_append(
		hist.setdefault(_HISTORY_KEY, []),
		{"key": key, "archetype": declared},
		_HISTORY_LIMIT,
	)
	return declared


def declared_map(status: dict) -> dict[str, str]:
	"""Normalized title -> declared archetype, oldest entries first-wins."""
	out: dict[str, str] = {}
	for row in (status.get("article_history") or {}).get(_HISTORY_KEY, []):
		if isinstance(row, dict):
			key = str(row.get("key") or "")
			kind = str(row.get("archetype") or "")
			if key and kind in ARCHETYPES:
				out[key] = kind
	return out


def merged_report(status: dict, published: list, fallback: dict) -> dict:
	"""Rebuild the archetype report with declared labels taking precedence.

	Same shape as the classified report (archetypes / best_archetype /
	worst_archetype / sample_size) plus ``declared_coverage``, so every existing
	reader keeps working. Posts with no declaration fall back to the title
	classifier, exactly as before.
	"""
	try:
		labels = declared_map(status)
		if not labels or not published:
			return fallback
		buckets: dict[str, dict[str, Any]] = {}
		declared_hits = 0
		for post in published:
			title = str(post.get("title") or "")
			key = trending.normalize_title(title)
			kind = labels.get(key) if key else None
			if kind:
				declared_hits += 1
			if not kind:
				kind = devto_stats.classify(title)
			views = int(post.get("page_views") or 0)
			slot = buckets.setdefault(kind, {
				"archetype": kind, "count": 0, "total_views": 0,
				"best_views": 0, "best_title": "",
			})
			slot["count"] += 1
			slot["total_views"] += views
			if views > slot["best_views"]:
				slot["best_views"] = views
				slot["best_title"] = title
		rows = []
		for slot in buckets.values():
			avg = round(slot["total_views"] / max(1, slot["count"]), 1)
			rows.append({
				"archetype": slot["archetype"],
				"count": slot["count"],
				"avg_engagement": avg,
				"avg_views": avg,
				"best_title": slot["best_title"],
			})
		rows.sort(key=lambda r: r["avg_engagement"], reverse=True)
		coverage = round(declared_hits / len(published), 3)
		log.info("[declared] archetype report rebuilt (%d/%d declared, %.0f%% coverage)",
				 declared_hits, len(published), coverage * 100)
		return {
			"archetypes": rows,
			"best_archetype": rows[0]["archetype"] if rows else None,
			"worst_archetype": rows[-1]["archetype"] if rows else None,
			"sample_size": len(published),
			"declared_coverage": coverage,
		}
	except Exception as exc:                       # pragma: no cover - defensive
		log.warning("[declared] merge failed, keeping classified report: %s", exc)
		return fallback