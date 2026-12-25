"""
Search-demand sourcing for the article product.

``trending`` ranks by publisher authority and recency. Neither measures the
demand signal that produced this account's only breakout post: a title that
matches what developers type into a search box ('Reading Twitter Without X',
4398 views against a 127-view account average). Search interest is a real,
keyless, hourly-refreshed signal, and this module reads it.

Google Trends serves a daily-trends RSS feed per geo. Each item is the search
term plus, crucially for SOURCE HANDLING, a linked news article (title, URL,
snippet) that explains the interest -- so the article product still drafts
from a real, citable source, not from a bare keyword.

Design rules, matching the rest of the earning layer:

- **No new secret.** The feed is public and keyless.
- **No owner action**, per use or at all.
- **Deterministic screening. No LLM call.** A tech-term regex, a traffic
  floor, and the same spam/off-topic screens ``trending`` already runs.
- **Never raises.** A down or reshaped feed costs this lane its cycle and
  nothing else; the caller falls through to publishing nothing, as before.
"""
from __future__ import annotations

import logging
import re
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from typing import Any, Optional

import requests

from . import _shared, trending

log = logging.getLogger(__name__)

_DEFAULTS: dict[str, Any] = {
	"enabled": True,
	"geos": ["US"],
	# Trends lists absolute volumes ("20,000+"). Below this the term is
	# usually a celebrity or sports query that happens to contain a tech word.
	"min_traffic": 20000,
}

_TREND_URL = "https://trends.google.com/trending/rss?geo={geo}"

# Word-boundary tech terms. Bare substrings would let "go " match "gorgeous"
# and "ai" match "email"; anchoring is the lesson recorded in code_techs.
_TECH_RE = re.compile(
	r"\b(python|javascript|typescript|java|kotlin|swift|rust|golang|php|ruby|"
	r"c\+\+|linux|windows|macos|android|ios|docker|kubernetes|git|github|"
	r"api|sdk|ide|compiler|framework|database|sql|nosql|ai|llm|chatgpt|"
	r"gemini|claude|openai|copilot|cloud|aws|azure|server|ubuntu|debian|"
	r"browser|chrome|firefox|safari|software|code|coding|programmer|"
	r"developer|hacker|security|cyber|encryption|crypto|bitcoin|ethereum|"
	r"solana|blockchain|tech|wifi|bluetooth|cpu|gpu|ssd|laptop|app)\b",
	re.IGNORECASE,
)


def config() -> dict[str, Any]:
	"""This module's slice of config/strategy.json, read at call time."""
	return _shared.load_config("search_trends", _DEFAULTS)


def fetch(cfg: dict[str, Any]) -> list[dict[str, Any]]:
	"""Parse the daily-trends RSS feeds into raw candidate rows. Never raises."""
	out: list[dict[str, Any]] = []
	for geo in [str(g).strip().upper() for g in cfg.get("geos", ["US"]) if str(g).strip()][:4]:
		try:
			resp = requests.get(
				_TREND_URL.format(geo=geo), timeout=20,
				headers={
					"User-Agent": "e-evolve-search-trends/1.0 read-only",
					"Accept": "application/rss+xml, text/xml",
				},
			)
			resp.raise_for_status()
			root = ET.fromstring(resp.text)
		except Exception as exc:
			log.info("[search_trends] %s feed failed: %s", geo, exc)
			continue
		for item in root.iter("item"):
			term = _shared.xml_text(item, "title")
			if not term:
				continue
			# The linked news article lives inside an <ht:news_item> container,
			# one level below the item, so a direct-child lookup will not find it.
			news_title = news_url = snippet = ""
			for news in item.findall("{*}news_item"):
				news_title = _shared.xml_text(news, "news_item_title")
				news_url = _shared.xml_text(news, "news_item_url")
				snippet = _shared.strip_html(_shared.xml_text(news, "news_item_snippet"))
				break
			out.append({
				"title": term,
				"traffic": _shared.xml_text(item, "traffic"),
				"news_title": news_title,
				"url": news_url,
				"snippet": snippet,
				"geo": geo,
			})
	return out


def _traffic_volume(raw: str) -> int:
	"""'2,000+' -> 2000; 0 when unreadable, which the floor then rejects."""
	m = re.search(r"([\d,]+)", str(raw or ""))
	if not m:
		return 0
	try:
		return int(m.group(1).replace(",", ""))
	except ValueError:
		return 0


def _screen(entry: dict[str, Any], cfg: dict[str, Any]) -> bool:
	"""True when a trend row is a usable article source. Deterministic."""
	if _traffic_volume(entry.get("traffic", "")) < int(cfg.get("min_traffic", 20000)):
		return False
	# A trend without a linked article gives the product nothing to credit and
	# nothing factual to build from; skip it rather than weaken SOURCE HANDLING.
	if not str(entry.get("url", "")).strip() or not str(entry.get("news_title", "")).strip():
		return False
	blob = f"{entry.get('title', '')} {entry.get('news_title', '')}"
	if not _TECH_RE.search(blob):
		return False
	item = {"title": blob}
	if trending.is_spam(item) or trending.is_off_topic(item):
		return False
	return True


def pick(status: dict[str, Any]) -> Optional[dict]:
	"""Return the best screened search-demand source, or None.

    Writes a small report into ``status["search_trends"]`` so the reviewer can
    see the lane worked, failed, or was screened empty -- silence would look
    identical to a fetch that returned nothing.

    Reads the article product's own history so a term or news URL already used
    is skipped and the same story can never publish twice.
    """
	cfg = config()
	report = status.setdefault("search_trends", {})
	if not cfg.get("enabled", True):
		return None

	entries = fetch(cfg)
	report["fetched"] = len(entries)
	usable = [e for e in entries if _screen(e, cfg)]
	report["usable"] = len(usable)
	if not usable:
		return None

	# Most-searched first. Search volume is the demand signal itself, so it is
	# the ranking, not a tiebreak.
	usable.sort(key=lambda e: -_traffic_volume(e.get("traffic", "")))

	hist = status.setdefault("article_history", {})
	used_urls = set(hist.get("source_urls", []))
	used_titles = set(hist.get("source_titles", []))
	for entry in usable:
		url_key = trending._canonical_url(str(entry.get("url", "")))
		if url_key and url_key in used_urls:
			continue
		term_key = trending.normalize_title(str(entry.get("title", "")))
		if term_key and term_key in used_titles:
			continue

		term = str(entry.get("title", ""))
		news_title = str(entry.get("news_title", ""))
		snippet = str(entry.get("snippet", ""))
		report["last_term"] = term
		report["last_at"] = datetime.now(timezone.utc).isoformat()
		log.info("[search_trends] picked %r (%s searches)", term, entry.get("traffic", "?"))
		return {
			# The news article is the citable source; the trend term is the
			# demand context the writing prompt needs in the summary.
			"title": news_title,
			"url": str(entry.get("url", "")),
			"source": "google-trends",
			"summary": (
				f"Search interest is rising around '{term}' "
				f"({entry.get('traffic', '?')} searches today). "
				f"Related news: {snippet}"
			),
		}
	return None