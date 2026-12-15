import unittest
import os
import re
import pathlib
import time
import json
import bot.llm as llm_module
from datetime import datetime, timedelta, timezone

import bot.earnings as earnings_module
import bot.earning.newsletter as newsletter_module
from bot.earning.newsletter import (
	_digest_problems,
	_ensure_sources,
	_generate_issue,
	_pick_sources,
	_record_issue,
)
import bot.earning.devto as devto_module
import bot.earning.payout as payout
import bot.earning.backfill as backfill
import bot.earning.receipt_check as receipt_check
import bot.earning.attribution as attribution
import bot.status as status_mod
from unittest import mock
import bot.earning._shared as shared
from bot.earning._shared import hours_until_due
from bot.earning.articles import (
	_boost_tags,
	_duplicate_reason,
	_ensure_attribution,
	_ensure_backlink,
	_format_problems,
	_followup_target,
	_generate_article,
	_pick_source,
	_record_publish,
	_title_problems,
	_titles_overlap,
	_too_similar_to_source,
)
from bot.earning.devto import (
	fabrication_problems as _fabrication_problems,
	normalize as _normalize,
	publish as _publish_to_devto,
	strip_fabricated_tables as _strip_fabricated_tables,
	tone_problems as _tone_problems,
	style_problems as _style_problems,
	fix_title_casing as _fix_title_casing,
)
import bot.earning.articles as articles_module
import bot.earning.trending as trending_module
import bot.earning.scraping as scraping_module
import bot.earning.devto_stats as devto_stats
import bot.earning.mrr_ideas as mrr_module
import bot.evolution as evolution_module
from bot.evolution import (
	_apply_changes as _evo_apply_changes,
	_is_safe as _evo_is_safe,
)
from pathlib import Path
from bot.earning.mrr_ideas import (
	_record_refresh,
	_triage,
	_viability_brief,
)
from bot.earning import code_techs as code_techs_module
from bot.earning.code_techs import (
	_demands_identity,
	_fetch_github_leads,
	_fetch_reddit_leads,
	_identity_cost,
	_is_free_ai_lead,
	_lead_value,
	_online_ai_brief,
	_parse_reddit_rss,
	_rank,
	_reference_sources,
)
from bot.earning.trending import (
	_dedupe,
	_extract_article_text,
	_parse_dt,
	is_own_post,
	is_paywalled,
	is_technical,
	needs_unlock,
	normalize_title,
	unlock_summary,
)
from bot.earnings import update

class TestArticleDeduplication(unittest.TestCase):
	"""The duplicate-post bug: identical titles published every cycle."""

	def test_exact_duplicate_title_rejected(self):
		status = {}
		article = {"title": "Cutting LLM Costs With Model Routing", "_source": {}}
		_record_publish(status, article)
		self.assertIn("duplicate title", _duplicate_reason(article, status))

	def test_singular_plural_variant_rejected(self):
		# Stemming collapses "Costs"/"Cost" to one key, so this is caught as an
		# exact duplicate. Assert it is rejected, not which branch caught it.
		status = {}
		_record_publish(status, {"title": "Cutting LLM Costs With Model Routing", "_source": {}})
		self.assertTrue(_duplicate_reason({"title": "Cutting LLM Cost With Model Routing"}, status))

	def test_preposition_swap_rejected(self):
		# Swapping "Under" for "During" must not disguise a repeat.
		status = {}
		_record_publish(status, {
			"title": "Debugging Kubernetes Pod Evictions Under Memory Pressure",
			"_source": {},
		})
		self.assertTrue(_duplicate_reason(
			{"title": "Debugging Kubernetes Pod Evictions During Memory Pressure"}, status))

	def test_near_duplicate_with_one_extra_word_rejected(self):
		# Mostly-overlapping topical words: caught by the similarity branch.
		status = {}
		_record_publish(status, {
			"title": "Debugging Kubernetes Pod Evictions Fast",
			"_source": {},
		})
		reason = _duplicate_reason(
			{"title": "Debugging Kubernetes Pod Evictions"}, status)
		self.assertIn("near-duplicate", reason)

	def test_distinct_title_allowed(self):
		status = {}
		_record_publish(status, {"title": "Cutting LLM Costs With Model Routing", "_source": {}})
		self.assertEqual(_duplicate_reason({"title": "Debugging Kubernetes Pod Evictions"}, status), "")

	def test_already_used_source_is_not_reselected(self):
		status = {}
		_record_publish(status, {
			"title": "Some Article",
			"_source": {"url": "https://example.com/post", "title": "Original Post"},
		})
		hist = status["article_history"]
		self.assertIn("example.com/post", hist["source_urls"])
		self.assertIn(normalize_title("Original Post"), hist["source_titles"])

	def test_history_is_bounded(self):
		status = {}
		for i in range(300):
			_record_publish(status, {"title": f"Unique Article Number {i}", "_source": {}})
		self.assertLessEqual(len(status["article_history"]["titles"]), 200)

	def test_no_llm_publishes_nothing(self):
		# Regression guard: this used to return a static fallback article.
		self.assertIsNone(_generate_article(None, {}))


class TestArticleAttribution(unittest.TestCase):
	def test_source_section_added_when_model_omits_it(self):
		article = {"title": "My Take", "body_markdown": "## Body\n\nText."}
		source = {"title": "Original", "url": "https://example.com/x"}
		out = _ensure_attribution(article, source)
		self.assertIn("## Source", out["body_markdown"])
		self.assertIn("https://example.com/x", out["body_markdown"])

	def test_existing_attribution_not_duplicated(self):
		body = "## Body\n\n## Source\n\nSee [Original](https://example.com/x)."
		out = _ensure_attribution({"body_markdown": body}, {"url": "https://example.com/x"})
		self.assertEqual(out["body_markdown"].count("## Source"), 1)

	def test_title_restating_source_is_rejected(self):
		source = {"title": "Beating GPT on Retrieval With Cheaper Open Models"}
		self.assertTrue(_too_similar_to_source(
			{"title": "Beating GPT on Retrieval With Cheaper Open Models"}, source))

	def test_distinct_angle_title_accepted(self):
		source = {"title": "Beating GPT on Retrieval With Cheaper Open Models"}
		self.assertFalse(_too_similar_to_source(
			{"title": "How I Cut Our Retrieval Bill 90% Without Losing Recall"}, source))


class TestTrendingSourcing(unittest.TestCase):
	def test_non_technical_hn_story_filtered_out(self):
		self.assertFalse(is_technical(
			{"source": "hacker-news", "title": "Crime Pays but Botany Doesn't", "summary": ""}))

	def test_technical_hn_story_kept(self):
		self.assertTrue(is_technical(
			{"source": "hacker-news", "title": "Self-hosted distributed Durable Objects", "summary": ""}))

	def test_curated_feeds_bypass_keyword_filter(self):
		# InfoQ, the Go blog and friends are edited, so their scoping is trusted.
		self.assertTrue(is_technical({"source": "infoq", "title": "A Story", "summary": ""}))

	def test_open_submission_feeds_are_screened(self):
		# Medium tags are open-submission: the feed name guarantees nothing, and
		# untechnical personal essays used to reach the candidate pool this way.
		self.assertFalse(is_technical(
			{"source": "medium:python", "title": "I Just Want to Grow Into This One", "summary": ""}))
		self.assertTrue(is_technical(
			{"source": "medium:python", "title": "Async Database Pooling in Python", "summary": ""}))

	def test_dedupe_collapses_tracking_params_and_case(self):
		items = [
			{"title": "A Great Engineering Post", "url": "https://ex.com/a?utm_source=rss"},
			{"title": "A Great Engineering Post!", "url": "https://www.ex.com/a/"},
		]
		self.assertEqual(len(_dedupe(items)), 1)

	def test_parses_rfc822_pubdate(self):
		self.assertIsNotNone(_parse_dt("Wed, 05 Aug 2026 10:00:00 GMT"))

	def test_parses_iso_date(self):
		self.assertIsNotNone(_parse_dt("2026-08-05T10:00:00Z"))

	def test_pick_source_survives_network_failure(self):
		import bot.earning.articles as articles_module
		original = articles_module.trending.fetch_candidates
		try:
			def boom(**kwargs):
				raise RuntimeError("network down")
			articles_module.trending.fetch_candidates = boom
			self.assertIsNone(_pick_source({}))
		finally:
			articles_module.trending.fetch_candidates = original


class TestSelfSourceExclusion(unittest.TestCase):
	"""The bot reads dev.to's programming tag and publishes into it, so its own
    posts came back as "trending news". It wrote a take on its own top article
    and credited itself in a ## Source section as if it were someone else's
    reporting. Following up on our own work is a real feature (_generate_followup);
    this path must not counterfeit it."""

	OWN = "https://dev.to/robust_true_try/reading-twitter-without-x-1gig"

	def test_own_post_detected_from_published_url(self):
		keys = trending_module._author_keys([self.OWN])
		self.assertTrue(is_own_post({"url": self.OWN}, keys))

	def test_other_devto_authors_are_not_excluded(self):
		keys = trending_module._author_keys([self.OWN])
		self.assertFalse(is_own_post(
			{"url": "https://dev.to/someone_else/a-real-story-abc"}, keys))

	def test_bare_handle_and_profile_url_both_accepted(self):
		for spelling in ("robust_true_try", "dev.to/robust_true_try",
						 "https://dev.to/robust_true_try"):
			keys = trending_module._author_keys([spelling])
			self.assertTrue(is_own_post({"url": self.OWN}, keys), spelling)

	def test_no_authors_excludes_nothing(self):
		self.assertFalse(is_own_post({"url": self.OWN}, set()))

	def test_fetch_candidates_drops_own_posts(self):
		original = trending_module._fetch_feed
		hn = trending_module._fetch_hn_front_page
		try:
			def fake_feed(source, url, cutoff):
				if source != "devto-top":
					return []
				return [
					{"title": "Reading Twitter Without X", "url": self.OWN,
					 "source": "devto-top", "summary": "nitter python docker",
					 "published_at": "2026-09-01T00:00:00+00:00", "score": 34},
					{"title": "A Postgres Index Story", "source": "devto-top",
					 "url": "https://dev.to/other_dev/a-postgres-index-story-x1",
					 "summary": "postgres database index", "score": 34,
					 "published_at": "2026-09-01T00:00:00+00:00"},
				]
			trending_module._fetch_feed = fake_feed
			trending_module._fetch_hn_front_page = lambda cutoff: []

			urls = [i["url"] for i in trending_module.fetch_candidates(
				exclude_authors=[self.OWN])]
			self.assertNotIn(self.OWN, urls)
			self.assertEqual(len(urls), 1)

			# Without the exclusion the own post is still a candidate, which is
			# what shipped the self-sourced article.
			self.assertIn(self.OWN,
						  [i["url"] for i in trending_module.fetch_candidates()])
		finally:
			trending_module._fetch_feed = original
			trending_module._fetch_hn_front_page = hn

	def test_own_urls_shared_between_products(self):
		status = {"article_history": {"own_urls": [self.OWN]}}
		self.assertEqual(devto_module.own_post_urls(status), [self.OWN])
		self.assertEqual(devto_module.own_post_urls({}), [])

	def test_account_urls_derived_from_published(self):
		posts = [{"url": self.OWN, "title": "x"}, {"url": "", "title": "y"}]
		self.assertEqual(devto_stats.account_urls(posts), [self.OWN])


class TestNonTechnicalTitleScreening(unittest.TestCase):
	"""Two ways junk reached the candidate pool, both of which shipped.

    is_technical poured title and summary into one bag of words and accepted a
    single hit anywhere, so a dev.to clothing advert whose blurb said "build"
    and "data" was published as a story in a weekly developer digest. And
    vocabulary cannot catch promotional content at all -- "MATLAB Online
    Training | MATLAB Training Courses Online" is full of real technical words
    -- so intent is screened separately by is_spam. fetch_candidates applies
    both, so these assert both.
    """

	@staticmethod
	def accepted(item):
		"""The screen as fetch_candidates actually applies it."""
		return (is_technical(item)
				and not trending_module.is_spam(item)
				and not trending_module.is_off_topic(item))

	def test_clothing_advert_rejected_despite_stray_summary_keywords(self):
		self.assertFalse(self.accepted({
			"source": "devto-top",
			"title": ("Family Matching Outfits: How to Create Stylish Looks "
					  "for Every Family Member"),
			"summary": "Find the best data on family style. Build your look."}))

	def test_technical_title_alone_is_enough(self):
		self.assertTrue(self.accepted({
			"source": "devto-top", "title": "Debugging a Postgres deadlock",
			"summary": ""}))

	def test_untechnical_title_needs_a_technical_summary(self):
		item = {"source": "hacker-news", "title": "What we learned the hard way"}
		self.assertFalse(self.accepted({**item, "summary": "It was a long year."}))
		self.assertTrue(self.accepted(
			{**item, "summary": "Our kubernetes deploy pipeline kept timing out."}))

	def test_real_devto_posts_survive_the_screen(self):
		# The dev.to feed ships no summaries, so the title carries the whole
		# decision. Tightening this must not cost genuine articles -- an empty
		# candidate pool is a worse failure than a mediocre source.
		for title in ("What Boot adds over plain Spring",
					  "Production Multi-Agent Systems: The Silent Failures",
					  "Building a 200M parameter LLM from scratch in PyTorch"):
			self.assertTrue(self.accepted(
				{"source": "devto-top", "title": title, "summary": ""}), title)

	def test_marketing_and_listicles_rejected_on_title_alone(self):
		# Every one of these was live on dev.to's programming tag.
		for title in ("Content Marketing Services in Noida",
					  "Best PPC and SEO Company in Noida",
					  "MATLAB Online Training | MATLAB Training Courses Online",
					  "100+ ChatGPT Prompts for Developers - The Ultimate Collection",
					  "MeetGeek vs MeetingMinutes vs Otter.ai: Collaboration Apps"):
			self.assertFalse(self.accepted(
				{"source": "devto-top", "title": title, "summary": ""}), title)

	def test_real_ai_news_still_passes_hacker_news(self):
		# Demoting "ai"/"model"/"release" to weak signals was tried and reverted:
		# it dropped exactly the stories this bot exists to write about.
		for title in ("Quasar 438B: Europe's Leading AI Model",
					  "WebLLM: high-performance in-browser LLM inference engine"):
			self.assertTrue(self.accepted(
				{"source": "hacker-news", "title": title, "summary": ""}), title)
		# A title can carry no listed term at all ("Gemini 3.8 Flash and 3.8
		# Flash Cyber") and still be the story of the day. That is what the
		# summary fallback is for -- it is the reason the rule is >= 1 word and
		# not stricter, and why off-topic subjects are screened by name instead.
		self.assertTrue(self.accepted({
			"source": "hacker-news", "title": "Gemini 3.8 Flash and 3.8 Flash Cyber",
			"summary": "Google's new model for cybersecurity inference."}))

	def test_gambling_front_rejected_despite_a_technical_word(self):
		# Pure ad copy that mentioned "security" once, which was enough to clear
		# the summary rule. Subject screening is what stops it.
		self.assertFalse(self.accepted({
			"source": "devto-top",
			"title": "Shree Win Game Online - How the Platform Works.",
			"summary": ("Online gaming has become a popular form of digital "
						"entertainment. Account access and security matter.")}))

	def test_game_development_is_not_gambling(self):
		# The gambling patterns must not swallow real game-engine work.
		for title in ("Building a multiplayer game server in Rust",
					  "Writing a chess engine in Go",
					  "Deterministic physics in a game loop with fixed timesteps"):
			self.assertTrue(self.accepted(
				{"source": "devto-top", "title": title, "summary": ""}), title)

	def test_non_software_hacker_news_stories_still_dropped(self):
		for title in ("Biggest dark matter detector spots a single weird particle",
					  "Wendell Berry has died",
					  "A Selection of Los Alamos Rolodex Business Cards"):
			self.assertFalse(self.accepted(
				{"source": "hacker-news", "title": title, "summary": ""}), title)


class TestSourceAuthorityRanking(unittest.TestCase):
	"""Feed items used to score a flat 20, which tied most of the pool together
    and let recency alone pick the source. Authority must break that tie."""

	def test_edited_publisher_outranks_medium_tag_feed(self):
		self.assertGreater(
			trending_module._feed_score("github-blog", True),
			trending_module._feed_score("medium:programming", True),
		)

	def test_authority_beats_recency(self):
		# A dated Medium post must still lose to a dated reputable publisher.
		self.assertGreater(
			trending_module._feed_score("infoq", True),
			trending_module._feed_score("medium:python", True),
		)

	def test_unknown_source_gets_default_not_zero(self):
		self.assertGreater(trending_module._feed_score("brand-new-feed", True), 0)

	def test_spam_titles_rejected(self):
		for title in (
			"13 Reliable Platforms to Buy Gmail Accounts",
			"Buy Verified Stripe Accounts Cheap",
			"Top 10 Sites to Learn Rust",
		):
			self.assertTrue(trending_module.is_spam({"title": title}), title)

	def test_legitimate_titles_not_flagged_as_spam(self):
		for title in (
			"Why Your In-Memory Cache Uses 10x More RAM Than It Should",
			"Buying Guide for Rust Crates",
			"Zig: Pointer Stability for ArrayLists",
		):
			self.assertFalse(trending_module.is_spam({"title": title}), title)


class TestReaderInterestAnalysis(unittest.TestCase):
	def _posts(self, spec):
		return [
			{"id": i, "title": t, "tags": [], "page_views": v,
			 "reactions": r, "comments": 0, "published_at": ""}
			for i, (t, v, r) in enumerate(spec)
		]

	def test_classifies_known_shapes(self):
		self.assertEqual(
			devto_stats.classify("Recover a Bricked Framework 13 with a DIY USB Flash"),
			"problem-workaround")
		self.assertEqual(
			devto_stats.classify("Deploying Meta's Llama 3 in a Production Python Service"),
			"build-tutorial")
		self.assertEqual(
			devto_stats.classify("Why Your In-Memory Cache Uses 10x More RAM"),
			"surprising-behavior")

	def test_report_ranks_archetype_by_average_not_volume(self):
		# One strong workaround post must beat three quiet tutorials.
		posts = self._posts([
			("Recover a Bricked Laptop", 600, 5),
			("Building a Thing", 5, 0),
			("Building Another Thing", 5, 0),
			("Deploying a Third Thing", 5, 0),
		])
		report = devto_stats.interest_report(posts)
		self.assertEqual(report["best_archetype"], "problem-workaround")

	def test_no_steering_until_sample_is_large_enough(self):
		posts = self._posts([("Recover a Bricked Laptop", 600, 5)])
		self.assertEqual(devto_stats.preferred_archetypes(devto_stats.interest_report(posts)), [])

	def test_no_steering_when_nothing_earned_engagement(self):
		posts = self._posts([(f"Building Thing {i}", 0, 0) for i in range(8)])
		self.assertEqual(devto_stats.preferred_archetypes(devto_stats.interest_report(posts)), [])

	def test_steers_once_evidence_exists(self):
		# Three earning posts, not one. A single post is a coincidence by this
		# module's own stated rule, so a fixture proving "steering turns on"
		# must not rest on the thinnest evidence the gates are built to reject.
		posts = self._posts(
			[("Recover a Bricked Laptop", 600, 5),
			 ("Fix a Broken Boot Loader", 500, 4),
			 ("Recover Data Without the Vendor Tool", 550, 3)]
			+ [(f"Building Thing {i}", 0, 0) for i in range(7)]
		)
		self.assertIn(
			"problem-workaround",
			devto_stats.preferred_archetypes(devto_stats.interest_report(posts)),
		)

	def test_a_single_post_is_not_evidence(self):
		# The counterpart, stated explicitly so a later cycle cannot "restore"
		# the old fixture without seeing what it was asserting.
		posts = self._posts(
			[("Recover a Bricked Laptop", 600, 5)]
			+ [(f"Building Thing {i}", 0, 0) for i in range(7)]
		)
		self.assertEqual(
			devto_stats.preferred_archetypes(devto_stats.interest_report(posts)), [])

	def test_empty_input_is_safe(self):
		report = devto_stats.interest_report([])
		self.assertEqual(report["sample_size"], 0)
		self.assertEqual(devto_stats.preferred_archetypes(report), [])

	def test_thin_archetype_is_not_promoted_on_the_accounts_sample(self):
		# The live defect (cycle #1836): the account-level gate passed on 19
		# posts, so a 2-post build-tutorial row rode in on a sample it did not
		# contribute to, and the writing prompt told the model that shape
		# "also performs well here". build-tutorial is the archetype this loop
		# exists to steer away from.
		report = {
			"archetypes": [
				{"archetype": "problem-workaround", "count": 4, "avg_engagement": 615.8},
				{"archetype": "build-tutorial", "count": 2, "avg_engagement": 66.5},
			],
			"best_archetype": "problem-workaround",
			"worst_archetype": "build-tutorial",
			"sample_size": 19,
		}
		self.assertEqual(
			devto_stats.preferred_archetypes(report), ["problem-workaround"])

	def test_runner_up_must_be_near_the_leader_not_merely_second(self):
		# Five archetypes inside a noise band: being second in that band is an
		# ordering, not evidence. Both rows clear the per-archetype count here,
		# so only the margin rule can reject the runner-up.
		report = {
			"archetypes": [
				{"archetype": "problem-workaround", "count": 5, "avg_engagement": 600.0},
				{"archetype": "surprising-behavior", "count": 5, "avg_engagement": 33.7},
			],
			"best_archetype": "problem-workaround",
			"worst_archetype": "surprising-behavior",
			"sample_size": 19,
		}
		self.assertEqual(
			devto_stats.preferred_archetypes(report), ["problem-workaround"])

	def test_a_genuine_runner_up_still_steers(self):
		# The gates must not collapse into "only ever one archetype" -- a row
		# with its own posts and comparable engagement is real evidence.
		report = {
			"archetypes": [
				{"archetype": "problem-workaround", "count": 5, "avg_engagement": 600.0},
				{"archetype": "myth-correction", "count": 4, "avg_engagement": 400.0},
			],
			"best_archetype": "problem-workaround",
			"worst_archetype": "myth-correction",
			"sample_size": 19,
		}
		self.assertEqual(
			devto_stats.preferred_archetypes(report),
			["problem-workaround", "myth-correction"])

	def test_ordering_is_not_taken_from_the_callers_row_order(self):
		# The margin rule is a claim about which row leads. Reading that off a
		# list position would invert the gate on an unsorted report: the weak
		# row sets the floor and every noisy row clears it.
		report = {
			"archetypes": [
				{"archetype": "build-tutorial", "count": 4, "avg_engagement": 66.5},
				{"archetype": "problem-workaround", "count": 4, "avg_engagement": 615.8},
			],
			"sample_size": 19,
		}
		self.assertEqual(
			devto_stats.preferred_archetypes(report), ["problem-workaround"])

	def test_prompt_never_claims_a_thin_shape_performs_well(self):
		# The seam that mattered: the gate is in devto_stats, the damage was
		# done in the articles prompt. Cross it end to end.
		status = {"article_interest": {
			"archetypes": [
				{"archetype": "problem-workaround", "count": 4, "avg_engagement": 615.8},
				{"archetype": "build-tutorial", "count": 2, "avg_engagement": 66.5},
			],
			"best_archetype": "problem-workaround",
			"worst_archetype": "build-tutorial",
			"sample_size": 19,
		}}
		guidance = articles_module._audience_guidance(status)
		self.assertIn("problem-workaround", guidance)
		self.assertNotIn("also performs well", guidance)


class TestAudienceSteering(unittest.TestCase):
	_PROVEN = {
		"archetypes": [{"archetype": "problem-workaround", "count": 7,
						"avg_engagement": 90.0, "avg_views": 90.0, "best_title": "x"}],
		"best_archetype": "problem-workaround",
		"worst_archetype": "build-tutorial",
		"sample_size": 8,
	}

	def test_proven_archetype_wins_a_close_call(self):
		candidates = [
			{"title": "Building a Kubernetes Operator", "score": 63},
			{"title": "When Your Postgres Replica Gets Banned", "score": 55},
		]
		ordered = articles_module._prefer_proven_archetypes(candidates, {"article_interest": self._PROVEN})
		self.assertIn("Banned", ordered[0]["title"])

	def test_archetype_bonus_cannot_rescue_a_weak_source(self):
		# The whole point of authority ranking is that a low-credibility feed
		# does not get promoted just because its title matches a keyword.
		candidates = [
			{"title": "Cloudflare Workers Accept Inbound TCP", "score": 63},
			{"title": "Stop Typing Code. Start Building by Voice.", "score": 26},
		]
		ordered = articles_module._prefer_proven_archetypes(candidates, {"article_interest": self._PROVEN})
		self.assertIn("Cloudflare", ordered[0]["title"])

	def test_steering_preserves_all_candidates(self):
		candidates = [{"title": f"Building Thing {i}", "score": i} for i in range(5)]
		ordered = articles_module._prefer_proven_archetypes(candidates, {"article_interest": self._PROVEN})
		self.assertEqual(len(ordered), 5)

	def test_no_interest_data_leaves_order_untouched(self):
		candidates = [{"title": "B", "score": 2}, {"title": "A", "score": 1}]
		self.assertEqual(
			articles_module._prefer_proven_archetypes(candidates, {}), candidates)

	def test_guidance_empty_without_evidence(self):
		self.assertEqual(articles_module._audience_guidance({}), "")

	def test_guidance_mentions_proven_archetype(self):
		text = articles_module._audience_guidance({"article_interest": self._PROVEN})
		self.assertIn("problem-workaround", text)
		self.assertIn("AUDIENCE EVIDENCE", text)

	def test_guidance_does_not_leak_into_article(self):
		# The model must be told not to write about the account's own stats.
		text = articles_module._audience_guidance({"article_interest": self._PROVEN})
		self.assertIn("Do not mention this evidence", text)


class TestFabricationDetection(unittest.TestCase):
	"""The model invents spec tables; _SYSTEM forbids it, so catch it mechanically."""

	def test_invented_latency_and_param_table_flagged(self):
		body = "| Service | Latency | Size |\n|--|--|--|\n| OpenAI | 200-400 ms | 175 B |"
		self.assertTrue(_fabrication_problems(body))

	def test_invented_pricing_flagged(self):
		self.assertIn("invented pricing", _fabrication_problems("It costs $0.50 per million tokens."))

	def test_invented_throughput_flagged(self):
		self.assertIn("invented throughput", _fabrication_problems("It handles 1200 tokens/s."))

	def test_invented_benchmark_delta_flagged(self):
		self.assertIn("invented benchmark deltas", _fabrication_problems("It is 40% faster than before."))

	def test_qualitative_comparison_allowed(self):
		body = "Cloud APIs are noticeably faster; check the provider docs for current pricing."
		self.assertEqual(_fabrication_problems(body), [])

	def test_numbers_inside_code_blocks_allowed(self):
		body = "Set a timeout:\n\n```python\nrequests.get(url, timeout=30)\n```\n\nRetry 3 times."
		self.assertEqual(_fabrication_problems(body), [])

	def test_numbers_inside_inline_code_allowed(self):
		self.assertEqual(_fabrication_problems("Use `max_tokens=6000` and `timeout=30`."), [])

	def test_versions_and_years_allowed(self):
		self.assertEqual(_fabrication_problems("Python 3.14 shipped in 2025."), [])

	def test_model_size_notation_allowed(self):
		"""Regression: a rule on bare sizes blocked correct prose and stopped a day's article.

        "7B"/"70B" quotes a published model's size -- it is standard notation,
        not an invented spec. Rejecting it killed two of three drafts on an
        LLM-hardware source on 2026-09-01 while their prose was accurate.
        """
		body = (
			"A 7B parameter model in 4-bit quantization sits around 4 GB. "
			"A 13B model in 4-bit is closer to 8 GB, and a 70B model needs more. "
			"We ran Llama 3 70B on the box."
		)
		self.assertEqual(_fabrication_problems(body), [])

	def test_plain_uppercase_units_allowed(self):
		"""The old rule ran case-insensitively and swallowed ordinary measurements."""
		for body in ("it took 3 m to run", "we copied 2 T of data", "the drive holds 4 T"):
			self.assertEqual(_fabrication_problems(body), [], body)

	def test_other_fabrication_rules_still_fire(self):
		"""Removing the size rule must not weaken the four that remain."""
		self.assertIn("invented latency figures (ms)",
					  _fabrication_problems("It replies in 45 ms."))
		self.assertIn("invented pricing",
					  _fabrication_problems("It costs $5 per million requests."))
		self.assertIn("invented throughput",
					  _fabrication_problems("It sustains 120 tokens/s."))
		self.assertIn("invented benchmark deltas",
					  _fabrication_problems("It is 40% faster than the alternative."))


class TestFabricatedTableStripping(unittest.TestCase):
	"""The shipped bug: a fabricated table was detected, then published anyway."""

	_TABLE = (
		"## Pick a Service\n\n"
		"| Service | Latency | Size |\n|--|--|--|\n"
		"| OpenAI | 200-400 ms | 175 B |\n| Anthropic | 250-500 ms | 1.3 T |\n\n"
		"Cloud APIs scale easily but cost more.\n"
	)

	def test_fabricated_table_is_removed(self):
		cleaned, removed = _strip_fabricated_tables(self._TABLE)
		self.assertEqual(removed, 1)
		self.assertNotIn("Anthropic", cleaned)
		self.assertEqual(_fabrication_problems(cleaned), [])

	def test_surrounding_prose_survives(self):
		cleaned, _ = _strip_fabricated_tables(self._TABLE)
		self.assertIn("## Pick a Service", cleaned)
		self.assertIn("Cloud APIs scale easily", cleaned)

	def test_no_heading_collision_after_removal(self):
		cleaned, _ = _strip_fabricated_tables(self._TABLE)
		self.assertNotRegex(cleaned, r"## Pick a Service\nCloud APIs")

	def test_qualitative_table_is_kept(self):
		body = (
			"| Approach | Tradeoff | When to Use |\n|--|--|--|\n"
			"| Cloud API | Costs more | Fast iteration |\n"
			"| Local model | Needs a GPU | Private data |\n"
		)
		cleaned, removed = _strip_fabricated_tables(body)
		self.assertEqual(removed, 0)
		self.assertEqual(cleaned, body)

	def test_prose_containing_pipe_is_not_treated_as_table(self):
		body = "Run `a | b` in bash.\n\nThat pipes output.\n"
		cleaned, removed = _strip_fabricated_tables(body)
		self.assertEqual(removed, 0)
		self.assertIn("Run `a | b`", cleaned)

	def test_fabrication_in_prose_blocks_publishing(self):
		# Not fixable by deleting a table, so _generate_article must bail.
		class FakeLLM:
			def complete_json(self, prompt, system=None, max_tokens=None):
				return {
					"title": "A Totally Different Angle On Model Routing",
					"description": "d",
					"body_markdown": (
						"Intro paragraph here.\n\n## One\n\nThe model responds in "
						"200 ms on average.\n\n## Two\n\n```python\nx = 1\n```\n\n"
						"## Three\n\n```bash\nls\n```\n\n## Key Takeaways\n\n- a\n"
					),
					"tags": ["python"],
				}
		import bot.earning.articles as articles_module
		original = articles_module._pick_source
		try:
			articles_module._pick_source = lambda status: {
				"title": "Some Source Article About Things", "url": "https://ex.com/a",
				"source": "medium:python", "summary": "s",
			}
			self.assertIsNone(_generate_article(FakeLLM(), {}))
		finally:
			articles_module._pick_source = original


class TestMarkdownNormalization(unittest.TestCase):
	def test_numbered_headings_are_unnumbered(self):
		out = _normalize({"body_markdown": "## 1. First\n\ntext\n\n### 2) Second\n\nmore"})
		self.assertIn("## First", out["body_markdown"])
		self.assertIn("### Second", out["body_markdown"])
		self.assertNotIn("1.", out["body_markdown"])

	def test_blank_line_inserted_after_heading(self):
		out = _normalize({"body_markdown": "## Heading\nParagraph right after."})
		self.assertIn("## Heading\n\nParagraph", out["body_markdown"])

	def test_ordered_list_numbering_preserved(self):
		# Only headings get unnumbered; real ordered lists must survive.
		out = _normalize({"body_markdown": "## Steps\n\n1. First step\n2. Second step"})
		self.assertIn("1. First step", out["body_markdown"])

	def test_top_level_heading_demoted(self):
		out = _normalize({"body_markdown": "# Title\n\ntext"})
		self.assertIn("## Title", out["body_markdown"])
		self.assertNotRegex(out["body_markdown"], r"^# ")

	def test_code_comment_is_not_demoted_to_a_heading(self):
		# Heading fixes used to run over code too, turning "# retry once" into
		# "## retry once" inside a Python block.
		body = "## Fix\n\nText.\n\n```python\n# retry once\n# 1. first\nx = 1\n```\n\nMore."
		out = _normalize({"body_markdown": body})["body_markdown"]
		self.assertIn("```python\n# retry once\n# 1. first\nx = 1\n```", out)

	def test_blank_line_around_code_fences(self):
		# Published posts ran prose straight on from a closing fence.
		body = "Intro:\n```python\nx = 1\n```\nThis sets x."
		out = _normalize({"body_markdown": body})["body_markdown"]
		self.assertEqual(out, "Intro:\n\n```python\nx = 1\n```\n\nThis sets x.")

	def test_non_breaking_hyphens_become_plain(self):
		out = _normalize({"title": "Re‑type", "body_markdown": "re‑type it"})
		self.assertEqual(out["body_markdown"], "re-type it")
		self.assertEqual(out["title"], "Re-type")


class TestTitleCasing(unittest.TestCase):
	"""Title Case published "The Pdf Parsing Script That Wastes Your Hours"."""

	def test_acronyms_and_brands_restored(self):
		self.assertEqual(
			_fix_title_casing("The Pdf Parsing Script For Github And Json Apis"),
			"The PDF Parsing Script For GitHub And JSON APIs",
		)

	def test_lowercase_and_ordinary_words_untouched(self):
		# A lowercase word in a Title Case headline was written that way on purpose.
		title = "Why cd Ignores Your Git Symlinks On Redis Hosts"
		self.assertEqual(_fix_title_casing(title), title)

	def test_publish_sends_the_fixed_title(self):
		sent = {}

		class Resp:
			def raise_for_status(self):
				pass

			def json(self):
				return {"url": "https://dev.to/x"}

		def fake_post(url, headers=None, json=None, timeout=None):
			sent.update(json["article"])
			return Resp()

		import bot.earning.devto as devto_module
		original = devto_module.requests.post
		devto_module.requests.post = fake_post
		try:
			_publish_to_devto({"title": "Parsing Pdf Files", "body_markdown": "b"}, "k")
		finally:
			devto_module.requests.post = original
		self.assertEqual(sent["title"], "Parsing PDF Files")


class TestToneChecks(unittest.TestCase):
	"""The owner asked for a clear, clean, friendly tone. Enforce it mechanically."""

	def test_hype_language_flagged(self):
		self.assertTrue(_tone_problems("This revolutionary tool changes everything."))

	def test_condescending_just_flagged(self):
		self.assertIn('condescending "simply/just"', _tone_problems("Simply run the script."))

	def test_corporate_jargon_flagged(self):
		self.assertIn("corporate jargon", _tone_problems("We utilize a cache here."))

	def test_cliche_opener_flagged(self):
		self.assertTrue(_tone_problems("In today's fast-paced world, speed matters."))

	def test_exclamation_flagged(self):
		self.assertIn("exclamation mark", _tone_problems("It works great!"))

	def test_long_sentences_flagged(self):
		long_one = " ".join(["word"] * 40) + ". " + " ".join(["word"] * 40) + "."
		self.assertTrue(any("too long" in p for p in _tone_problems(long_one)))

	def test_clean_friendly_prose_passes(self):
		body = (
			"You probably hit this when your cache grows past memory. "
			"I ran into it last month. The fix is small, and it holds up well.\n\n"
			"Here is what changed. The reader can follow each step."
		)
		self.assertEqual(_tone_problems(body), [])

	def test_code_blocks_exempt_from_tone_rules(self):
		self.assertEqual(_tone_problems("```python\nprint('just do it!')\n```"), [])

	def test_style_tells_flagged(self):
		self.assertIn("meta narration", _style_problems("In this article, you fix it."))
		self.assertIn("stiff transition", _style_problems("It fails. Consequently the job stops."))
		self.assertIn("machine-sounding word", _style_problems("Let us delve into retries."))
		self.assertIn("filler phrase", _style_problems("It's important to note the cache."))

	def test_wall_of_text_flagged_but_lists_are_not(self):
		wall = " ".join(["word"] * 95) + "."
		self.assertTrue(any("paragraph" in p for p in _style_problems(wall)))
		listing = "\n".join("- " + " ".join(["word"] * 10) for _ in range(12))
		self.assertEqual(_style_problems(listing), [])

	def test_style_is_not_a_tone_reject(self):
		# newsletter rejects on tone_problems; style tells must never cancel an issue.
		self.assertEqual(_tone_problems("Additionally, the cache helps. In this post you see it."), [])

	def test_clean_prose_passes_style(self):
		body = (
			"You probably hit this when your cache grows past memory. "
			"The fix is small, and it holds up well.\n\n"
			"Here is what changed. Each step is short."
		)
		self.assertEqual(_style_problems(body), [])

	def test_stacked_headings_flagged(self):
		problems = _format_problems("## One\n\n## Two\n\ntext")
		self.assertIn("stacked headings with no prose between them", problems)


class TestFreediumUnlock(unittest.TestCase):
	def test_medium_host_detected_as_paywalled(self):
		self.assertTrue(is_paywalled("https://medium.com/@a/post-123"))
		self.assertTrue(is_paywalled("https://towardsdatascience.com/x"))

	def test_open_host_not_paywalled(self):
		self.assertFalse(is_paywalled("https://dev.to/a/b"))
		self.assertFalse(is_paywalled("https://github.blog/x"))

	def test_lookalike_host_not_paywalled(self):
		# Guard against suffix spoofing: notmedium.com must not match medium.com.
		self.assertFalse(is_paywalled("https://notmedium.com/x"))

	def test_thin_paywalled_summary_needs_unlock(self):
		self.assertTrue(needs_unlock({"url": "https://medium.com/x", "summary": "Teaser."}))

	def test_rich_summary_needs_no_unlock(self):
		self.assertFalse(needs_unlock({"url": "https://medium.com/x", "summary": "x" * 900}))

	def test_extracts_paragraphs_with_breaks(self):
		html = "<article><p>First para.</p><p>Second para.</p></article>"
		self.assertEqual(_extract_article_text(html), "First para.\n\nSecond para.")

	def test_strips_scripts_and_nav(self):
		html = "<article><script>evil()</script><nav>Menu</nav><p>Real text.</p></article>"
		text = _extract_article_text(html)
		self.assertNotIn("evil", text)
		self.assertNotIn("Menu", text)
		self.assertIn("Real text.", text)

	def test_unlock_failure_returns_original_summary(self):
		import bot.earning.trending as trending_module
		original = trending_module.requests.get
		try:
			def boom(*args, **kwargs):
				raise RuntimeError("mirror down")
			trending_module.requests.get = boom
			item = {"url": "https://medium.com/x", "summary": "Teaser."}
			self.assertEqual(unlock_summary(item), "Teaser.")
		finally:
			trending_module.requests.get = original

	def test_unlock_rejects_body_thinner_than_existing(self):
		import bot.earning.trending as trending_module

		class FakeResp:
			status_code = 200
			text = "<article><p>tiny</p></article>"

		original = trending_module.requests.get
		try:
			trending_module.requests.get = lambda *a, **k: FakeResp()
			item = {"url": "https://medium.com/x", "summary": "Teaser."}
			self.assertEqual(unlock_summary(item), "Teaser.")
		finally:
			trending_module.requests.get = original


def _scrapling_present() -> bool:
	try:
		import scrapling.parser  # noqa: F401
		return True
	except Exception:
		return False


class TestScrapingExtraction(unittest.TestCase):
	"""``scraping.extract_text`` replaced three regexes with a real HTML parser."""

	@unittest.skipUnless(_scrapling_present(), "scrapling not installed")
	def test_repeated_article_elements_are_all_read(self):
		# The old lazy ``<article>(.*?)</article>`` stopped at the first close.
		html = "<main><article><p>One.</p></article><article><p>Two.</p></article></main>"
		text = scraping_module.extract_text(html)
		self.assertIn("One.", text)
		self.assertIn("Two.", text)

	@unittest.skipUnless(_scrapling_present(), "scrapling not installed")
	def test_page_chrome_and_styles_are_not_prose(self):
		html = (
			"<body><nav><p>Home About Pricing</p></nav>"
			"<article><style>.x{color:red}</style><h2>Heading</h2><p>Real prose here.</p>"
			"<aside><p>Subscribe to our newsletter</p></aside>"
			"<footer><p>Copyright</p></footer></article></body>"
		)
		text = scraping_module.extract_text(html)
		self.assertIn("Real prose here.", text)
		self.assertIn("Heading", text)
		for junk in ("color:red", "Home About", "Subscribe", "Copyright"):
			self.assertNotIn(junk, text)

	@unittest.skipUnless(_scrapling_present(), "scrapling not installed")
	def test_link_lists_are_not_prose(self):
		links = "".join(f'<li><a href="/{i}">A related post number {i} about something</a></li>' for i in range(3))
		html = f"<article><p>The point of the post.</p><ul>{links}</ul></article>"
		text = scraping_module.extract_text(html)
		self.assertIn("The point of the post.", text)
		self.assertNotIn("related post", text)

	@unittest.skipUnless(_scrapling_present(), "scrapling not installed")
	def test_nested_blocks_are_not_emitted_twice(self):
		html = "<article><blockquote><p>Quoted once.</p></blockquote><ul><li><p>Item once, and this entry is long enough to keep.</p></li></ul></article>"
		text = scraping_module.extract_text(html)
		self.assertEqual(text.count("Quoted once."), 1)
		self.assertEqual(text.count("Item once"), 1)

	@unittest.skipUnless(_scrapling_present(), "scrapling not installed")
	def test_long_code_block_is_capped(self):
		html = "<article><p>Intro.</p><pre>" + "x = 1\n" * 500 + "</pre></article>"
		self.assertLess(len(scraping_module.extract_text(html)), 800)

	def test_output_is_clipped_at_a_paragraph(self):
		paras = ["Paragraph %02d. " % i + "word " * 20 for i in range(30)]
		html = "<article>" + "".join(f"<p>{p}</p>" for p in paras) + "</article>"
		text = scraping_module.extract_text(html, max_chars=1000)
		self.assertLessEqual(len(text), 1000)
		self.assertTrue(text.rstrip().endswith("word"))

	def test_empty_and_non_string_input_return_empty(self):
		self.assertEqual(scraping_module.extract_text(""), "")
		self.assertEqual(scraping_module.extract_text(None), "")

	def test_missing_scrapling_falls_back_to_the_regex_extractor(self):
		html = "<article><p>First para.</p><p>Second para.</p></article>"
		# A None entry makes ``import scrapling.parser`` raise ImportError.
		with mock.patch.dict("sys.modules", {"scrapling": None, "scrapling.parser": None}):
			self.assertEqual(scraping_module.extract_text(html), "First para.\n\nSecond para.")

	def test_a_parser_failure_falls_back_to_the_regex_extractor(self):
		html = "<article><p>First para.</p></article>"
		with mock.patch.object(scraping_module, "_scrapling_extract", side_effect=RuntimeError("boom")):
			self.assertEqual(scraping_module.extract_text(html), "First para.")


class _FakePage:
	"""A streamed ``requests`` response, as ``fetch_source_text`` reads it."""

	def __init__(self, body: bytes, status: int = 200, content_type: str = "text/html; charset=utf-8"):
		self.status_code = status
		self.headers = {"Content-Type": content_type}
		self.encoding = "utf-8"
		self.apparent_encoding = "utf-8"
		self._body = body

	def iter_content(self, size):
		for i in range(0, len(self._body), size):
			yield self._body[i:i + size]

	def close(self):
		pass


def _page(paragraphs: int = 12) -> bytes:
	body = "".join(f"<p>Sentence number {i} explains the mechanism in some real detail.</p>" for i in range(paragraphs))
	return f"<html><body><article>{body}</article></body></html>".encode()


class TestSourceTextEnrichment(unittest.TestCase):
	"""An open source with no feed text is read, instead of written from its title."""

	ITEM = {"url": "https://example.org/post", "summary": "", "title": "A fresh engineering post"}

	def test_open_thin_source_needs_a_body(self):
		self.assertTrue(trending_module.needs_body(self.ITEM))
		self.assertTrue(trending_module.needs_body({**self.ITEM, "summary": "Comments"}))

	def test_rich_paywalled_and_non_http_sources_do_not(self):
		self.assertFalse(trending_module.needs_body({**self.ITEM, "summary": "x" * 900}))
		self.assertFalse(trending_module.needs_body({**self.ITEM, "url": "https://medium.com/x"}))
		self.assertFalse(trending_module.needs_body({**self.ITEM, "url": "ftp://example.org/x"}))
		self.assertFalse(trending_module.needs_body({**self.ITEM, "url": ""}))

	def _fetch(self, page, item=None):
		with mock.patch.object(trending_module.requests, "get", return_value=page):
			return trending_module.fetch_source_text(item or dict(self.ITEM))

	def test_reads_the_page_text(self):
		text = self._fetch(_FakePage(_page()))
		self.assertIn("Sentence number 0", text)
		self.assertGreater(len(text), 400)

	def test_result_is_capped(self):
		with mock.patch.object(trending_module.requests, "get", return_value=_FakePage(_page(200))):
			text = trending_module.fetch_source_text(dict(self.ITEM), max_chars=1500)
		self.assertLessEqual(len(text), 1500)

	def test_failures_keep_the_feed_summary(self):
		item = {**self.ITEM, "summary": "Feed blurb."}
		for page in (
			_FakePage(_page(), status=403),
			_FakePage(_page(), status=429),
			_FakePage(b"%PDF-1.7", content_type="application/pdf"),
			_FakePage(b"<html><body><div id=app></div></body></html>"),  # JS-rendered shell
			_FakePage(b"x" * (trending_module._MAX_PAGE_BYTES + 1)),
		):
			self.assertEqual(self._fetch(page, dict(item)), "Feed blurb.")

	def test_network_error_keeps_the_feed_summary(self):
		with mock.patch.object(trending_module.requests, "get", side_effect=RuntimeError("down")):
			self.assertEqual(trending_module.fetch_source_text({**self.ITEM, "summary": "Blurb."}), "Blurb.")

	def test_a_page_thinner_than_the_summary_is_not_accepted(self):
		item = {**self.ITEM, "summary": "y" * 380}
		self.assertEqual(self._fetch(_FakePage(b"<article><p>tiny</p></article>"), item), "y" * 380)

	def test_utf8_page_without_a_charset_is_not_mojibake(self):
		body = "<article>" + "".join(
			f"<p>It’s a “quoted” mechanism number {i} with enough words to count here.</p>" for i in range(12)
		) + "</article>"
		page = _FakePage(body.encode("utf-8"), content_type="text/html")
		page.encoding = "ISO-8859-1"  # what requests reports when the header names none
		text = self._fetch(page)
		self.assertIn("It’s", text)
		self.assertNotIn("â", text)

	def test_pick_source_enriches_a_thin_open_source(self):
		item = {"url": "https://example.org/post", "title": "A fresh engineering post", "summary": "", "source": "hacker-news", "score": 100}
		with mock.patch.object(trending_module, "fetch_candidates", return_value=[dict(item)]), \
				mock.patch.object(trending_module, "fetch_source_text", return_value="Full text. " * 60) as read:
			picked = _pick_source({})
		read.assert_called_once()
		self.assertEqual(picked["summary"], "Full text. " * 60)

	def test_pick_source_keeps_a_source_whose_page_will_not_load(self):
		# No new skip condition: an empty pool is worse than a thin source.
		item = {"url": "https://example.org/post", "title": "A fresh engineering post", "summary": "", "source": "hacker-news", "score": 100}
		with mock.patch.object(trending_module, "fetch_candidates", return_value=[dict(item)]), \
				mock.patch.object(trending_module.requests, "get", side_effect=RuntimeError("down")):
			picked = _pick_source({})
		self.assertIsNotNone(picked)
		self.assertEqual(picked["summary"], "")

	def test_pick_source_does_not_fetch_for_a_rich_source(self):
		item = {"url": "https://example.org/post", "title": "A fresh engineering post", "summary": "z" * 900, "source": "infoq", "score": 63}
		with mock.patch.object(trending_module, "fetch_candidates", return_value=[dict(item)]), \
				mock.patch.object(trending_module, "fetch_source_text") as read:
			_pick_source({})
		read.assert_not_called()


class TestArticlePublishing(unittest.TestCase):
	def test_publish_to_devto_no_key(self):
		# Ensure graceful handling when API key is missing
		result = _publish_to_devto({"title": "x", "body_markdown": "y"}, "")
		self.assertFalse(result["success"])
		self.assertIn("error", result)

	def test_internal_source_key_never_sent_to_devto(self):
		import bot.earning.articles as articles_module
		captured = {}

		class FakeResp:
			status_code = 201
			def raise_for_status(self): pass
			def json(self): return {"url": "https://dev.to/x"}

		original = devto_module.requests.post
		try:
			def fake_post(url, headers=None, json=None, timeout=None):
				captured.update(json or {})
				return FakeResp()
			devto_module.requests.post = fake_post
			_publish_to_devto(
				{"title": "t", "body_markdown": "b", "_source": {"url": "https://ex.com"}},
				"key",
			)
		finally:
			devto_module.requests.post = original

		self.assertNotIn("_source", captured.get("article", {}))

	def test_daily_counter_resets_on_a_new_day(self):
		"""The counter is per-day, not a lifetime tally.

        It carried yesterday's total forward, so it read 26 against 8 real
        posts -- meaningless on the dashboard, and it would cap the day the
        moment max_articles_per_cycle rose above 1.
        """
		import bot.earning.articles as articles_module
		from datetime import datetime, timezone

		# 01:00 UTC is 10:00 in the default UTC+9 morning window.
		clock = datetime(2026, 10, 29, 1, 0, tzinfo=timezone.utc)
		today = "2026-10-29"

		class FakeResp:
			status_code = 201
			def raise_for_status(self): pass
			def json(self): return {"url": "https://dev.to/x", "id": 1}

		status = {"article_daily": {"date": "1999-01-01", "published": 26}}
		original_post = devto_module.requests.post
		original_gen = articles_module._generate_article
		original_clock = articles_module._clock
		original_key = os.environ.get("DEV_TO_API_KEY")
		try:
			devto_module.requests.post = lambda *a, **k: FakeResp()
			articles_module._generate_article = lambda llm, st: {
				"title": "t", "body_markdown": "b", "tags": ["python"], "_source": {},
			}
			articles_module._clock = lambda: clock
			os.environ["DEV_TO_API_KEY"] = "key"
			articles_module.run(object(), status)
		finally:
			devto_module.requests.post = original_post
			articles_module._generate_article = original_gen
			articles_module._clock = original_clock
			if original_key is None:
				os.environ.pop("DEV_TO_API_KEY", None)
			else:
				os.environ["DEV_TO_API_KEY"] = original_key

		self.assertEqual(status["article_daily"]["date"], today)
		self.assertEqual(status["article_daily"]["published"], 1)


class TestNewsletterDigest(unittest.TestCase):
	"""The digest must never repeat a story or invent one."""

	def _cfg(self, **over):
		cfg = dict(newsletter_module._DEFAULTS)
		cfg.update(over)
		return cfg

	def _items(self, n, start=0):
		return [
			{"title": f"Some Real Tech Story Number {i}",
			 "url": f"https://example.com/post/{i}",
			 "source": "feed", "summary": "x" * 500}
			for i in range(start, start + n)
		]

	def test_no_llm_publishes_nothing(self):
		# Regression guard: never emit a fallback issue when the LLM is absent.
		self.assertIsNone(_generate_issue(None, {}, self._cfg()))

	def test_too_few_fresh_items_publishes_nothing(self):
		# The anti-duplicate-flood guard: a thin digest is worse than none.
		original = newsletter_module.trending.fetch_candidates
		try:
			newsletter_module.trending.fetch_candidates = lambda **kw: self._items(2)
			self.assertIsNone(_generate_issue(object(), {}, self._cfg(min_items=4)))
		finally:
			newsletter_module.trending.fetch_candidates = original

	def test_featured_item_not_reused(self):
		status = {}
		_record_issue(status, self._items(3), 200)
		original = newsletter_module.trending.fetch_candidates
		try:
			# Same three stories come back next week; none may be picked again.
			newsletter_module.trending.fetch_candidates = lambda **kw: self._items(3)
			self.assertEqual(_pick_sources(status, self._cfg()), [])
		finally:
			newsletter_module.trending.fetch_candidates = original

	def test_fresh_items_still_selected_after_history(self):
		status = {}
		_record_issue(status, self._items(3), 200)
		original = newsletter_module.trending.fetch_candidates
		try:
			newsletter_module.trending.fetch_candidates = lambda **kw: self._items(6)
			picked = _pick_sources(status, self._cfg())
			self.assertEqual(len(picked), 3)  # the 3 unseen ones
		finally:
			newsletter_module.trending.fetch_candidates = original

	def test_duplicate_within_one_fetch_picked_once(self):
		original = newsletter_module.trending.fetch_candidates
		try:
			dupes = self._items(1) * 3
			newsletter_module.trending.fetch_candidates = lambda **kw: dupes
			self.assertEqual(len(_pick_sources({}, self._cfg())), 1)
		finally:
			newsletter_module.trending.fetch_candidates = original

	def test_history_is_bounded(self):
		status = {}
		for i in range(300):
			_record_issue(status, self._items(1, start=i), 200)
		self.assertLessEqual(len(status["newsletter_history"]["source_urls"]), 200)

	def test_fetch_failure_survives(self):
		original = newsletter_module.trending.fetch_candidates
		try:
			def boom(**kwargs):
				raise RuntimeError("network down")
			newsletter_module.trending.fetch_candidates = boom
			self.assertEqual(_pick_sources({}, self._cfg()), [])
		finally:
			newsletter_module.trending.fetch_candidates = original

	def test_missing_source_link_flagged(self):
		items = self._items(4)
		body = "## One\n\ntext\n\n## Two\n\ntext\n\n## Three\n\ntext\n\n## Four\n\ntext"
		problems = _digest_problems(body, items, self._cfg(min_words=1))
		self.assertTrue(any("source link" in p for p in problems))

	def test_missing_source_link_is_repaired(self):
		items = self._items(2)
		repaired = _ensure_sources("## One\n\ntext", items)
		for item in items:
			self.assertIn(item["url"], repaired)

	def test_present_source_links_not_duplicated(self):
		items = self._items(1)
		body = f"## One\n\nSource: [t]({items[0]['url']})"
		self.assertEqual(_ensure_sources(body, items), body)

	def test_too_few_sections_flagged(self):
		problems = _digest_problems("## Only One\n\ntext", [], self._cfg(min_words=1))
		self.assertTrue(any("'##' sections" in p for p in problems))

	def test_fabricated_numbers_flagged(self):
		body = ("## One\n\nIt responds in 45ms.\n\n## Two\n\nt\n\n"
				"## Three\n\nt\n\n## Four\n\nt")
		problems = _digest_problems(body, [], self._cfg(min_words=1))
		self.assertTrue(any("latency" in p for p in problems))

	def test_cadence_blocks_early_republish(self):
		recent = datetime.now(timezone.utc).isoformat()
		self.assertGreater(hours_until_due({"published_at": recent}, "published_at", 168), 0)

	def test_cadence_allows_when_due(self):
		old = (datetime.now(timezone.utc) - timedelta(days=30)).isoformat()
		self.assertEqual(hours_until_due({"published_at": old}, "published_at", 168), 0.0)

	def test_unparseable_stamp_does_not_wedge_module(self):
		self.assertEqual(hours_until_due({"published_at": "not-a-date"}, "published_at", 168), 0.0)

	def test_first_run_is_due_immediately(self):
		self.assertEqual(hours_until_due({}, "published_at", 168), 0.0)

	def test_missing_devto_key_skips_silently(self):
		original = os.environ.pop("DEV_TO_API_KEY", None)
		try:
			self.assertEqual(newsletter_module.run(object(), {}), [])
		finally:
			if original is not None:
				os.environ["DEV_TO_API_KEY"] = original

	def test_newsletter_never_counts_as_revenue(self):
		# Mirrors the articles revenue guard: publishing is reach, not income.
		status = {"earnings": {"total_usd": 0.0, "this_week_usd": 0.0,
								"last_cycle_usd": 0.0, "week_started": None,
								"breakdown": {}}}
		updated = update(status, [{
			"platform": "dev.to-newsletter", "success": True,
			"title": "Weekly Digest", "url": "https://dev.to/x",
			"item_count": 7, "estimated_usd": 0.0,
		}])
		self.assertEqual(updated["earnings"]["total_usd"], 0.0)
		self.assertEqual(updated["earnings"]["confirmed_usd"], 0.0)

	def test_niche_focus_absent_by_default(self):
		# Shipping a niche the owner did not choose would change every issue.
		self.assertEqual(newsletter_module._DEFAULTS["niche_focus"], "")

	def test_niche_focus_reaches_the_prompt(self):
		captured = {}

		class FakeLLM:
			def complete_json(self, prompt, system=None, max_tokens=None):
				captured["prompt"] = prompt
				return {}   # rejected downstream; we only care about the prompt

		original = newsletter_module.trending.fetch_candidates
		try:
			newsletter_module.trending.fetch_candidates = lambda **kw: self._items(5)
			_generate_issue(FakeLLM(), {}, self._cfg(niche_focus="platform engineers"))
			self.assertIn("platform engineers", captured["prompt"])
			# The niche angles the writing; it must not filter the sources.
			self.assertIn("STORY 5", captured["prompt"])
		finally:
			newsletter_module.trending.fetch_candidates = original


class TestMrrIdeaTriage(unittest.TestCase):
	"""Recurring-revenue triage must refuse blocked models and never invent MRR."""

	def _cfg(self, **over):
		cfg = dict(mrr_module._DEFAULTS)
		cfg.update(over)
		return cfg

	def _triaged(self, **over):
		return _triage(mrr_module._CATALOGUE, self._cfg(**over))

	def _refused_names(self, **over):
		return {r["name"]: r["reason"] for r in self._triaged(**over)[1]}

	# ── the policy guarantee: these are the tests that matter most ──────────

	def test_outreach_dependent_idea_is_refused(self):
		# An agency cannot acquire clients without cold outreach, which is blocked.
		reason = self._refused_names()["Local business AI automation agency"]
		self.assertIn("cold email", reason)

	def test_social_delivery_idea_is_refused(self):
		reason = self._refused_names()["Social media management retainer"]
		self.assertIn("social platforms", reason)

	def test_human_delivery_idea_is_refused(self):
		reason = self._refused_names()["Virtual assistant agency"]
		self.assertIn("human", reason)

	def test_inbound_http_idea_is_refused(self):
		# GitHub Actions is outbound-only: nothing can accept a request.
		reason = self._refused_names()["Niche job board / marketplace"]
		self.assertIn("outbound-only", reason)

	def test_every_refusal_carries_a_reason(self):
		# An unexplained refusal is useless to the owner.
		_, refused = self._triaged()
		self.assertTrue(refused)
		for entry in refused:
			self.assertTrue(entry["reason"].strip(), entry["name"])

	def test_no_refused_idea_leaks_into_viable(self):
		viable, refused = self._triaged()
		self.assertFalse({i["name"] for i in viable} & {r["name"] for r in refused})

	def test_every_catalogue_entry_is_accounted_for(self):
		# Nothing may be silently dropped: the owner read about all 20.
		viable, refused = self._triaged()
		self.assertEqual(
			{i["name"] for i in viable} | {r["name"] for r in refused},
			{i["name"] for i in mrr_module._CATALOGUE},
		)

	def test_payments_alone_does_not_refuse(self):
		# Every MRR model needs billing -- that is what MRR means. The owner can
		# open a Gumroad account by hand, so it is a prerequisite, not a blocker.
		viable, _ = self._triaged()
		names = {i["name"] for i in viable}
		self.assertIn("Paid newsletter", names)
		steps = next(i for i in viable if i["name"] == "Paid newsletter")["manual_steps"]
		self.assertTrue(any("payment" in s for s in steps))

	def test_something_survives_triage(self):
		# Guard against a blocker model so coarse that it refuses everything.
		viable, _ = self._triaged()
		self.assertTrue(viable)

	# ── cost discipline: every gate must precede the LLM call ───────────────

	def test_interval_blocks_early_refresh(self):
		recent = datetime.now(timezone.utc).isoformat()
		self.assertGreater(hours_until_due({"last_refresh_at": recent}, "last_refresh_at", 48), 0)

	def test_interval_allows_when_due(self):
		old = (datetime.now(timezone.utc) - timedelta(days=30)).isoformat()
		self.assertEqual(hours_until_due({"last_refresh_at": old}, "last_refresh_at", 48), 0.0)

	def test_unparseable_stamp_does_not_wedge_module(self):
		self.assertEqual(hours_until_due({"last_refresh_at": "not-a-date"}, "last_refresh_at", 48), 0.0)

	def test_first_run_is_due_immediately(self):
		self.assertEqual(hours_until_due({}, "last_refresh_at", 48), 0.0)

	def test_disabled_in_config_skips_without_llm_call(self):
		class ExplodingLLM:
			def complete_json_for_role(self, *a, **kw):
				raise AssertionError("disabled module must not call the LLM")

		original = mrr_module._config
		try:
			mrr_module._config = lambda: self._cfg(enabled=False)
			self.assertEqual(mrr_module.run(ExplodingLLM(), {}), [])
		finally:
			mrr_module._config = original

	def test_fresh_interval_skips_without_llm_call(self):
		class ExplodingLLM:
			def complete_json_for_role(self, *a, **kw):
				raise AssertionError("throttled module must not call the LLM")

		status = {"mrr_ideas": {"last_refresh_at": datetime.now(timezone.utc).isoformat()}}
		self.assertEqual(mrr_module.run(ExplodingLLM(), status), [])

	def test_force_override_bypasses_interval(self):
		status = {
			"mrr_ideas": {"last_refresh_at": datetime.now(timezone.utc).isoformat()},
			"_overrides": {"force_mrr": 1},
		}
		self.assertEqual(len(mrr_module.run(None, status)), 1)

	def test_no_llm_still_writes_deterministic_triage(self):
		# A dead LLM must still produce the refusal record, and raise nothing.
		status = {}
		actions = mrr_module.run(None, status)
		self.assertEqual(len(actions), 1)
		self.assertTrue(actions[0]["success"])
		self.assertFalse(actions[0]["llm"])
		self.assertTrue(status["mrr_ideas"]["refused"])

	def test_llm_failure_degrades_to_deterministic_triage(self):
		class BoomLLM:
			def complete_json_for_role(self, *a, **kw):
				raise RuntimeError("provider down")

		self.assertEqual(_viability_brief(BoomLLM(), [], self._cfg()), {})

	def test_non_dict_llm_output_is_rejected(self):
		class WeirdLLM:
			def complete_json_for_role(self, *a, **kw):
				return ["not", "an", "object"]

		self.assertEqual(_viability_brief(WeirdLLM(), [], self._cfg()), {})

	def test_brief_never_invents_fields(self):
		# Only whitelisted keys survive, so a chatty model cannot inject prose.
		class FakeLLM:
			def complete_json_for_role(self, *a, **kw):
				return {
					"summary": "one angle",
					"ranked_ideas": [{"name": "X", "who_pays": "devs", "junk": "drop me"}],
					"validation_steps": ["ask in a community you already belong to"],
					"owner_actions": ["do the thing"],
				}

		brief = _viability_brief(FakeLLM(), [], self._cfg())
		self.assertNotIn("junk", brief["ranked_ideas"][0])
		self.assertEqual(brief["ranked_ideas"][0]["who_pays"], "devs")

	# ── shared invariants ───────────────────────────────────────────────────

	def test_history_is_bounded(self):
		status = {}
		for i in range(300):
			_record_refresh(status, [{"name": f"Model {i}"}], 100)
		self.assertLessEqual(len(status["mrr_ideas_history"]["names"]), 100)

	def test_history_limit_zero_does_not_wipe_list(self):
		status = {}
		_record_refresh(status, [{"name": "Only One"}], 0)
		self.assertEqual(status["mrr_ideas_history"]["names"], ["Only One"])

	def test_triage_never_counts_as_revenue(self):
		# Mirrors the newsletter guard: research is not income.
		status = {"earnings": {"total_usd": 0.0, "this_week_usd": 0.0,
								"last_cycle_usd": 0.0, "week_started": None,
								"breakdown": {}}}
		updated = update(status, [{
			"platform": "mrr-ideas", "success": True,
			"title": "MRR idea triage refreshed", "url": "status.json#mrr_ideas",
			"idea_count": 2, "refused_count": 18, "estimated_usd": 0.0,
		}])
		self.assertEqual(updated["earnings"]["total_usd"], 0.0)
		self.assertEqual(updated["earnings"]["confirmed_usd"], 0.0)


class TestEarningsUpdate(unittest.TestCase):
	def test_week_reset(self):
		status = {"earnings": {"total_usd": 10.0, "this_week_usd": 2.0, "last_cycle_usd": 0.0, "week_started": "2026-05-11", "breakdown": {}}}
		# Simulate a Monday transition by mocking datetime
		original_dt = datetime
		class Mocked(datetime):
			@classmethod
			def now(cls, tz=None):
				# Return a date that is a Monday
				return original_dt(2026, 5, 20, tzinfo=timezone.utc)
		datetime_backup = earnings_module.datetime
		append_backup = earnings_module._append_weekly_history
		try:
			earnings_module.datetime = Mocked
			earnings_module._append_weekly_history = lambda *args, **kwargs: None
			updated = update(status, [{"platform": "dev.to", "success": True, "estimated_usd": 0.08}])
			earnings = updated["earnings"]
			self.assertEqual(earnings["this_week_usd"], 0.08)  # reset then add current cycle
		finally:
			earnings_module.datetime = datetime_backup
			earnings_module._append_weekly_history = append_backup

class TestCodeTechOpportunities(unittest.TestCase):
	def test_rank_builds_a_lead_specific_codex_prompt(self):
		cfg = {"prompt_top_n": 5}
		leads = [{
			"title": "Sell the extension as a one-time licence download",
			"url": "https://example.com/storefront",
			"source": "channel-table",
			"kind": "channel",
			"body": "Storefront that lists a digital download and pays out USDT.",
			"labels": ["storefront"],
			"cost_usd": 0.0,
			"manual_setup": "Owner opens the account once.",
		}]

		ranked = _rank(leads, cfg, max_items=1, min_score=0)

		self.assertEqual(len(ranked), 1)
		prompt = ranked[0].codex_prompt
		self.assertIn("Sell the extension as a one-time licence download", prompt)
		self.assertIn("Owner opens the account once.", prompt)
		self.assertIn("Do not contact anyone", prompt)

	def test_parse_reddit_rss_builds_community_lead(self):
		feed = """<?xml version="1.0" encoding="UTF-8"?>
        <feed xmlns="http://www.w3.org/2005/Atom">
          <entry>
            <title>Need a script to automate invoices</title>
            <link href="https://www.reddit.com/r/smallbusiness/comments/abc/request/" />
            <updated>2026-09-07T10:00:00+00:00</updated>
            <content type="html">&lt;p&gt;Looking for a simple export tool.&lt;/p&gt;</content>
          </entry>
        </feed>"""

		leads = _parse_reddit_rss(feed, "smallbusiness")

		self.assertEqual(len(leads), 1)
		self.assertEqual(leads[0]["source"], "reddit:r/smallbusiness")
		self.assertIn("reddit", leads[0]["labels"])
		self.assertIn("simple export tool", leads[0]["body"])
		# Without a timestamp the UI cannot show or sort by age, which is the
		# whole reason stale leads went unnoticed.
		self.assertEqual(leads[0]["posted_at"], "2026-09-07T10:00:00+00:00")

	def test_online_ai_brief_has_local_fallback_without_llm(self):
		brief = _online_ai_brief(None, [], {"remote_service_niches": ["AI workflow consulting"]})

		self.assertIn("No LLM client", brief["summary"])
		self.assertTrue(brief["owner_actions"])

	def test_reference_sources_keeps_article_takeaway(self):
		refs = _reference_sources({
			"reference_sources": [{
				"title": "15 High-Paying Remote Jobs With a 4-Hour Work Week",
				"url": "https://example.com/article",
				"takeaway": "Use leverage instead of hourly labor.",
			}]
		})

		self.assertEqual(len(refs), 1)
		self.assertIn("leverage", refs[0]["takeaway"])

def _hours_ago_iso(hours: float) -> str:
	"""ISO stamp `hours` in the past, for lead-freshness fixtures."""
	from datetime import datetime, timedelta, timezone
	return (datetime.now(timezone.utc) - timedelta(hours=hours)).isoformat()


class _StubResp:
	"""Minimal stand-in for a requests Response."""

	def __init__(self, payload=None, status_code=200, text=""):
		self._payload = payload if payload is not None else {}
		self.status_code = status_code
		self.text = text

	def json(self):
		return self._payload

	def raise_for_status(self):
		if self.status_code >= 400:
			raise AssertionError(f"HTTP {self.status_code}")


class TestLeadValueIsNeverFabricated(unittest.TestCase):
	"""A lead may only show a price its source actually published.

    `_extract_value` used to take max() of every "$N" in the lead text, so the
    live queue's top lead read $4,500 -- a figure lifted from an unrelated
    repository roadmap -- and the dashboard summed those into a "$5.6k
    pipeline value" displayed beside a real on-chain balance of $0.00.
    """

	def test_a_dollar_figure_in_body_text_is_not_a_value(self):
		value, basis, note = _lead_value({
			"title": "Map: the foundation for Demido Studio v3",
			"body": "the budget was $4,500 for the redesign",
		})

		self.assertIsNone(value)
		self.assertEqual(basis, "none")
		self.assertEqual(note, "")

	def test_posted_salary_survives_and_records_its_period(self):
		value, basis, note = _lead_value({
			"min_salary": 40, "max_salary": 40,
			"currency": "USD", "salary_period": "hourly",
		})

		self.assertEqual(value, 40.0)
		self.assertEqual(basis, "posted_salary")
		# The period has to travel with the figure. An hourly rate reported as
		# a bare number reads as an annual salary.
		self.assertIn("/hr", note)

	def test_non_usd_salary_is_refused(self):
		# Real: Himalayas serves CAD ranges. Rendering one with a "$" is not
		# an approximation, it is a different number.
		value, basis, _ = _lead_value({
			"min_salary": 100000, "max_salary": 115000,
			"currency": "CAD", "salary_period": "annual",
		})

		self.assertIsNone(value)
		self.assertEqual(basis, "none")

	def test_a_rate_the_poster_typed_is_kept(self):
		value, basis, note = _lead_value({
			"allow_rate_extraction": True,
			"body": "Noricum | Senior Backend Engineer | REMOTE | Contract | $120-160/hr",
		})

		self.assertEqual(value, 120.0)
		self.assertEqual(basis, "stated_rate")
		self.assertIn("$120-160/hr", note)

	def test_funding_and_valuation_figures_are_not_rates(self):
		# Same thread carries "~$37M raised" and "$2.7M" of runway. Requiring
		# an explicit /hr unit is what keeps those out.
		for body in ("we raised $4,500 in funding", "~$37M raised", "Comp: $215K-$260K + equity"):
			value, basis, _ = _lead_value({"allow_rate_extraction": True, "body": body})
			self.assertIsNone(value, body)
			self.assertEqual(basis, "none", body)

	def test_unknown_value_is_none_not_zero(self):
		leads = [{
			"title": "Someone wants a CSV cleanup script",
			"source": "community", "kind": "demand", "body": "no price mentioned",
			"labels": [], "posted_at": _hours_ago_iso(2),
		}]

		ranked = _rank(leads, {"prompt_top_n": 1}, max_items=5, min_score=0)

		self.assertEqual(ranked[0].value_usd, None)
		# 0.0 would sum into a total and sort as the cheapest lead. None
		# forces the UI to admit it does not know.
		self.assertFalse(any(op.value_usd == 0.0 for op in ranked))


class TestLeadScoreDiscriminates(unittest.TestCase):
	"""Scores have to separate leads, not pile up on the clamp.

    The live queue scored 100, 100, 100, 100, 100, 98, 96, 96 because an even
    older function started at 30 and added ~140 of overlapping bonuses before
    clamping -- so `min_score: 55` filtered nothing at all. The property still
    matters after the components changed from demand-intent to passive-income
    ones, so the fixtures now vary along the new axes instead.
    """

	def _varied_leads(self):
		leads = []
		for index in range(10):
			channel = index % 2 == 0
			leads.append({
				"title": f"Zero-budget route to selling a digital product {index}",
				"url": f"https://example.com/{index}",
				"source": "channel-table" if channel else "github",
				"kind": "channel" if channel else "asset",
				"body": (
					"storefront pays USDT on Tron to your own wallet address"
					if index % 3 == 0 else
					"free tier tooling to build the product with"
				),
				"labels": ["own-wallet"] if index % 4 == 0 else [],
				"posted_at": _hours_ago_iso(index * 90),
				"cost_usd": 0.0 if index % 3 == 0 else float(index * 12),
				"manual_setup": "" if index % 5 == 0 else "owner opens an account and passes KYC review",
			})
		return leads

	def test_scores_spread_out_instead_of_saturating(self):
		ranked = _rank(self._varied_leads(), {}, max_items=20, min_score=0)
		scores = [op.score for op in ranked]

		self.assertGreaterEqual(len(set(scores)), 6, scores)
		self.assertGreaterEqual(max(scores) - min(scores), 30, scores)
		# The specific live symptom: several leads tied at the ceiling.
		self.assertLessEqual(scores.count(100), 1, scores)

	def test_score_parts_explain_the_rank(self):
		ranked = _rank(self._varied_leads(), {}, max_items=3, min_score=0)

		parts = ranked[0].score_parts
		# The components follow Principle 2's ordering, so the dashboard can
		# show *why* a lead ranks in terms the owner cares about.
		self.assertIn("owner_action", parts)
		self.assertIn("receive_path", parts)
		self.assertIn("zero_budget", parts)
		self.assertIn("setup_burden", parts)

	def test_owner_action_outweighs_every_other_component(self):
		"""Principle 2 row 2 is the row that separates income from a job.

        Something that earns with nobody in the loop has to beat something
        that merely looks attractive on the other components, or the page
        drifts back toward recommending work.
        """
		passive = {
			"title": "Storefront that sells while nobody is working",
			"body": "listed once, sells on its own",
			"labels": ["no-owner-action"],
			"source": "channel-table",
			"kind": "channel",
			"cost_usd": 25.0,
		}
		hands_on = {
			"title": "Paid per project, quoted per client",
			"body": "hourly work billed per client and per project, free to start",
			"labels": [],
			"source": "channel-table",
			"kind": "channel",
			"cost_usd": 0.0,
		}

		ranked = _rank([hands_on, passive], {}, max_items=5, min_score=0)

		self.assertIn("nobody is working", ranked[0].title)


class TestLeadRecencyIsEnforced(unittest.TestCase):
	"""Stale leads must not reach the page, and age must be visible."""

	def _lead(self, hours, source="himalayas"):
		return {
			"title": "Contract data cleanup", "url": f"https://example.com/{hours}",
			"source": source, "kind": "demand", "body": "freelance contract work",
			"labels": [], "posted_at": _hours_ago_iso(hours),
		}

	def test_age_hours_is_recorded(self):
		ranked = _rank([self._lead(2)], {}, max_items=5, min_score=0)

		self.assertAlmostEqual(ranked[0].age_hours, 2.0, delta=0.5)
		self.assertIsNotNone(ranked[0].posted_at)

	def test_fresher_leads_outrank_older_twins(self):
		ranked = _rank([self._lead(1), self._lead(60)], {}, max_items=5, min_score=0)

		self.assertGreater(ranked[0].score, ranked[-1].score)
		self.assertLess(ranked[0].age_hours, ranked[-1].age_hours)

	def test_unknown_age_scores_below_a_confirmed_fresh_lead(self):
		undated = dict(self._lead(1))
		undated["posted_at"] = None
		undated["url"] = "https://example.com/undated"

		ranked = _rank([self._lead(1), undated], {}, max_items=5, min_score=0)
		by_url = {op.url: op for op in ranked}

		self.assertIsNone(by_url["https://example.com/undated"].age_hours)
		self.assertGreater(
			by_url["https://example.com/1"].score,
			by_url["https://example.com/undated"].score,
		)

	def test_a_curated_channel_is_not_judged_on_feed_age(self):
		# A storefront is not less useful for having been verified last week,
		# and it carries no `posted_at` at all. Scoring it on a feed clock
		# would penalise the hand-checked rows -- the trustworthy half of this
		# page -- for not being a feed. (This replaced a test for the monthly
		# HN hiring thread, which was deleted with the job sources.)
		curated = {
			"title": "Storefront that settles USDT to your own wallet",
			"url": "", "source": "channel-table", "kind": "channel",
			"body": "no monthly fee", "labels": ["own-wallet"], "cost_usd": 0.0,
		}
		stale_feed = {
			"title": "Some tooling repository", "url": "",
			"source": "github", "kind": "asset", "body": "free tooling",
			"labels": [], "posted_at": _hours_ago_iso(2600), "cost_usd": 0.0,
		}

		ranked = _rank([stale_feed, curated], {}, max_items=5, min_score=0)
		parts = {op.source: op.score_parts for op in ranked}

		self.assertEqual(parts["channel-table"]["recency"], 1.0)
		self.assertLess(parts["github"]["recency"], 1.0)


class TestGithubSearchHitsTheRepositoryEndpoint(unittest.TestCase):
	"""The GitHub queries are repository queries and must be sent as such.

    They were sent to search/issues, which silently ignores `in:readme` and
    `stars:`. The identical query string returns 12 junk issues there and 511
    real repositories on search/repositories -- which is why the live page
    listed a studio roadmap and a bot's own trend digest as earning leads.
    """

	def test_it_queries_repositories_not_issues(self):
		seen = []

		def fake_get(url, **kwargs):
			seen.append(url)
			return _StubResp({"items": []})

		original = code_techs_module.requests.get
		try:
			code_techs_module.requests.get = fake_get
			_fetch_github_leads({"github_searches": ["free AI API stars:>200"]})
		finally:
			code_techs_module.requests.get = original

		self.assertTrue(seen)
		self.assertTrue(all("search/repositories" in url for url in seen), seen)
		self.assertFalse(any("search/issues" in url for url in seen), seen)

	def test_repositories_are_labelled_supply_not_demand(self):
		payload = {"items": [{
			"full_name": "public-apis/public-apis",
			"html_url": "https://github.com/public-apis/public-apis",
			"description": "A collective list of free APIs",
			"pushed_at": _hours_ago_iso(24),
			"stargazers_count": 477220,
			"topics": ["api", "free"],
		}]}

		original = code_techs_module.requests.get
		try:
			code_techs_module.requests.get = lambda *a, **k: _StubResp(payload)
			leads = _fetch_github_leads({"github_searches": ["free api"]})
		finally:
			code_techs_module.requests.get = original

		self.assertEqual(len(leads), 1)
		# GitHub answers "what can I build with", never "where does it get
		# paid" -- so a repository is an asset, never a channel. Labelling it
		# a channel would tell the owner to list the product on a repo.
		self.assertEqual(leads[0]["kind"], "asset")

	def test_long_abandoned_repositories_are_dropped(self):
		payload = {"items": [{
			"full_name": "someone/abandoned",
			"html_url": "https://github.com/someone/abandoned",
			"description": "free ai api wrapper",
			"pushed_at": "2019-01-01T00:00:00Z",
			"stargazers_count": 900,
			"topics": [],
		}]}

		original = code_techs_module.requests.get
		try:
			code_techs_module.requests.get = lambda *a, **k: _StubResp(payload)
			leads = _fetch_github_leads({"github_searches": ["free api"], "supply_max_age_days": 120})
		finally:
			code_techs_module.requests.get = original

		self.assertEqual(leads, [])


class TestRedditRateLimitIsNotAFailure(unittest.TestCase):
	"""Reddit answers 429 to almost everything, and that must stay harmless.

    Measured: 10 sequential search.rss calls returned 1x200 and 9x429, and 2s
    spacing returned 0/5. Reddit throttles the IP, not the query, so the old
    `continue` spent the whole budget on certain failures -- which is why only
    r/SideProject ever appeared on the page.
    """

	def test_it_stops_asking_after_a_429(self):
		calls = []

		def fake_get(url, **kwargs):
			calls.append(url)
			if len(calls) == 1:
				return _StubResp(text=_REDDIT_FEED)
			return _StubResp(status_code=429)

		original = code_techs_module.requests.get
		try:
			code_techs_module.requests.get = fake_get
			leads = _fetch_reddit_leads({
				"reddit_subreddits": ["SideProject", "Entrepreneur", "smallbusiness"],
				"reddit_searches": ["free AI API"],
				"max_reddit_requests": 3,
				"reddit_backoff_seconds": 0,
			})
		finally:
			code_techs_module.requests.get = original

		self.assertEqual(len(calls), 2, calls)
		# The successful page still counts; a throttle is not a lost cycle.
		self.assertEqual(len(leads), 1)

	def test_one_query_per_subreddit_so_a_small_budget_spans_several(self):
		seen = []

		def fake_get(url, **kwargs):
			seen.append(url)
			return _StubResp(text=_REDDIT_FEED)

		original = code_techs_module.requests.get
		try:
			code_techs_module.requests.get = fake_get
			_fetch_reddit_leads({
				"reddit_subreddits": ["SideProject", "Entrepreneur", "freelance"],
				"reddit_searches": ["a", "b", "c", "d"],
				"max_reddit_requests": 3,
				"reddit_backoff_seconds": 0,
			})
		finally:
			code_techs_module.requests.get = original

		subreddits = {url.split("/r/")[1].split("/")[0] for url in seen}
		self.assertEqual(len(subreddits), 3, seen)


class TestFreelanceSourcesAreGone(unittest.TestCase):
	"""The job feeds are removed, and must not come back.

    This module used to fetch Himalayas postings and the monthly HN "Who is
    hiring" thread, and rank them at the top of the Leads page. Selling the
    owner's hours is not passive income -- it fails Principle 2 row 2, because
    every unit of income needs the owner to do the work -- and the live queue
    had become 17 job postings to 1 tooling lead, including a college
    admissions counsellor and a German retail role.

    They were deleted rather than demoted behind a filter, so this test guards
    the deletion: a later cycle reading "demand leads are valuable" in old
    comments must not reintroduce them.
    """

	def test_the_job_fetchers_no_longer_exist(self):
		for gone in ("_fetch_remote_job_leads", "_fetch_hn_hiring_leads"):
			self.assertFalse(
				hasattr(code_techs_module, gone),
				f"{gone} is back; freelance postings are not passive income",
			)

	def test_no_source_fetches_a_job_board(self):
		source = pathlib.Path("bot/earning/code_techs.py").read_text(encoding="utf-8")
		for host in ("himalayas.app", "jobicy", "remoteok", "remoteOK"):
			self.assertNotIn(host, source, f"{host} is a job board")

	def test_selling_hours_can_never_outrank_a_passive_channel(self):
		"""An hourly lead is scored, but it cannot reach the top of the page."""
		hourly = {
			"title": "Contract backend engineer needed, $150/hr",
			"body": "Hiring a contractor for a 3 month engagement. Full-time preferred.",
			"labels": ["contract"],
			"source": "hacker-news",
			"kind": "asset",
			"posted_at": _hours_ago_iso(1),
		}
		passive = {
			"title": "Sell the product and settle USDT to your own wallet",
			"body": "Storefront with no monthly fee; payout goes to your own wallet address.",
			"labels": ["storefront", "own-wallet"],
			"source": "channel-table",
			"kind": "channel",
			"cost_usd": 0.0,
		}

		ranked = _rank([hourly, passive], {}, max_items=5, min_score=0)
		scores = {
			"passive" if "USDT" in op.title else "hourly": op.score
			for op in ranked
		}

		self.assertIn("hourly", scores, "the hourly lead was dropped, not scored")
		self.assertGreater(
			scores["passive"],
			scores["hourly"],
			"an hourly contract lead outranked a passive channel",
		)


class TestSubscriptionCheckReadsNegations(unittest.TestCase):
	"""A cost scan that cannot see "no" reads a disclaimer as a charge.

    Found live: Getly's row says "no monthly fee", and the naive substring
    check docked it for having a monthly fee -- penalising the one channel
    that settles USDT to the owner's own wallet for disclosing that it is
    free. An earlier version had the same bug with "per month", which caught
    the note that it settles twice a month.
    """

	def test_a_disclaimer_is_not_a_charge(self):
		for text in (
			"no monthly fee, keep 100%",
			"without monthly subscription",
			"zero monthly fee",
			"settles twice a month, $15 minimum payout",
		):
			self.assertFalse(
				code_techs_module._charges_a_subscription(text),
				f"read a disclaimer as a charge: {text!r}",
			)

	def test_a_real_recurring_charge_is_caught(self):
		for text in (
			"a $29 monthly fee applies",
			"billed monthly at $10",
			"paid plan required to sell",
		):
			self.assertTrue(
				code_techs_module._charges_a_subscription(text),
				f"missed a real recurring charge: {text!r}",
			)


class TestLeadsNeedNoNewSecret(unittest.TestCase):
	"""Every lead source is keyless. GITHUB_TOKEN only raises a rate limit."""

	def test_github_search_works_and_sends_no_auth_without_a_token(self):
		headers_seen = []

		def fake_get(url, **kwargs):
			headers_seen.append(kwargs.get("headers") or {})
			return _StubResp({"items": []})

		saved = os.environ.pop("GITHUB_TOKEN", None)
		original = code_techs_module.requests.get
		try:
			code_techs_module.requests.get = fake_get
			_fetch_github_leads({"github_searches": ["free api"]})
		finally:
			code_techs_module.requests.get = original
			if saved is not None:
				os.environ["GITHUB_TOKEN"] = saved

		self.assertTrue(headers_seen)
		self.assertFalse(any("Authorization" in h for h in headers_seen))

	def test_the_hn_search_needs_no_key(self):
		headers_seen = []

		def fake_get(url, **kwargs):
			headers_seen.append(kwargs.get("headers") or {})
			return _StubResp({"hits": []})

		original = code_techs_module.requests.get
		try:
			code_techs_module.requests.get = fake_get
			code_techs_module._fetch_hn_leads({"hn_searches": ["revenue"]})
		finally:
			code_techs_module.requests.get = original

		self.assertTrue(headers_seen)
		self.assertFalse(any("Authorization" in h for h in headers_seen))

	def test_the_channel_table_needs_no_request_at_all(self):
		"""The trustworthy half of this page costs zero requests and zero keys.

        The verified storefront rows are curated rather than fetched, which is
        also why a seized platform cannot appear on the page: a scraped "best
        crypto storefront" list would have ranked Sellix, seized in 2024.
        """
		def explode(*a, **k):
			raise AssertionError("the channel table must not make a request")

		original = code_techs_module.requests.get
		try:
			code_techs_module.requests.get = explode
			rows = list(code_techs_module._PRODUCT_CHANNELS)
		finally:
			code_techs_module.requests.get = original

		self.assertTrue(rows)
		for row in rows:
			self.assertEqual(row["kind"], "channel")
			# Every row states its cost and its one-time manual step, so the
			# owner is never surprised by a fee on the signup page.
			self.assertIn("cost_usd", row)
			self.assertTrue(str(row.get("manual_setup", "")).strip())
			self.assertTrue(str(row.get("verified_note", "")).strip())


class TestCodexPromptIsMarketSpecific(unittest.TestCase):
	"""The prompt is the field the owner acts on, so it must not invent a figure.

    The COST slot is the one that used to fabricate. `_extract_value` took
    max() of every "$N" in the lead text, so a figure scraped from an unrelated
    roadmap reached this prompt as a price, and the dashboard summed those into
    a "$5.6k pipeline value" beside a real balance of $0.00 (Principle 4).
    """

	def _rank_one(self, lead):
		return _rank([lead], {"prompt_top_n": 5, "free_ai_focus": ["free OCR APIs"]},
		             max_items=1, min_score=0)[0]

	def test_it_names_the_channel_the_cost_and_the_manual_step(self):
		op = self._rank_one({
			"title": "Getly - settle USDT on Tron to your own wallet",
			"url": "https://www.getly.store/sell/crypto",
			"source": "channel-table",
			"kind": "channel",
			"body": "storefront with no monthly fee; payout to your own wallet address",
			"labels": ["storefront", "own-wallet"],
			"cost_usd": 0.0,
			"manual_setup": "Owner signs up and adds the Tron receive address.",
		})

		self.assertIn("Getly", op.codex_prompt)
		self.assertIn("$0.00 (free to list)", op.codex_prompt)
		# The manual step is the honest cost of a channel and must reach the
		# prompt, so the reading model cannot present it as fully automatic.
		self.assertIn("Tron receive address", op.codex_prompt)
		# Policy travels with the prompt.
		self.assertIn("Do not open an account", op.codex_prompt)

	def test_a_published_one_time_fee_is_stated_not_hidden(self):
		op = self._rank_one({
			"title": "Chrome Web Store registration",
			"url": "https://developer.chrome.com/docs/webstore/register",
			"source": "channel-table",
			"kind": "channel",
			"body": "one-time developer registration fee, covers up to 20 extensions",
			"labels": ["distribution"],
			"cost_usd": 5.0,
			"manual_setup": "Owner pays the one-time fee and submits for review.",
		})

		self.assertIn("$5.00 one-time", op.codex_prompt)

	def test_with_no_published_cost_it_quotes_no_figure(self):
		op = self._rank_one({
			"title": "Open-source the tool and put the address in the README",
			"url": "", "source": "local-playbook", "kind": "asset",
			"body": "a public repository is discovery that keeps working",
			"labels": ["open-source"],
		})

		self.assertEqual(op.value_basis, "none")
		self.assertIsNone(op.cost_usd)
		self.assertIn("not published", op.codex_prompt)
		# A prompt that merely omits the figure invites the reading model to
		# invent one, rebuilding the fabrication this module removed.
		self.assertNotIn("$", op.codex_prompt)

	def test_it_never_asks_for_an_earnings_estimate(self):
		op = self._rank_one({
			"title": "itch.io listing", "url": "", "source": "channel-table",
			"kind": "channel", "body": "free to publish", "labels": [],
			"cost_usd": 0.0,
		})

		self.assertIn("never estimate it", op.codex_prompt)


class TestIdentityCostIsScored(unittest.TestCase):
	"""The owner tried to open Gumroad and Substack and could not: both demand
    ID verification and neither pays crypto. The page ranked them anyway,
    because nothing in the score asked whether a channel can actually be
    opened. A channel the owner cannot open earns a structural zero one stage
    earlier than the ask -- the money cannot enter because the door does not.
    """

	def test_a_no_kyc_crypto_channel_outranks_an_id_gated_fiat_one(self):
		no_kyc = {
			"title": "Storefront settling USDT to your own wallet",
			"url": "https://example.com/a", "source": "channel-table", "kind": "channel",
			"body": "no KYC process, there are no ID documents to upload; USDT on Tron to your own address",
			"labels": ["no-kyc", "own-wallet"], "cost_usd": 0.0,
			"manual_setup": "Owner signs up and adds a wallet address.",
		}
		id_gated = {
			"title": "Storefront requiring a tax interview",
			"url": "https://example.com/b", "source": "channel-table", "kind": "channel",
			"body": "payouts require identity verification and a government id; fiat only",
			"labels": ["kyc-required"], "cost_usd": 0.0,
			"manual_setup": "Owner completes a tax interview with an SSN.",
		}

		ranked = _rank([id_gated, no_kyc], {}, max_items=5, min_score=0)

		self.assertIn("own wallet", ranked[0].title)
		self.assertEqual(ranked[0].score_parts["identity_cost"], 1.0)
		self.assertEqual(ranked[1].score_parts["identity_cost"], 0.0)

	def test_no_kyc_wording_is_not_read_as_requiring_kyc(self):
		"""The negation bug, third occurrence. "per month" caught a settlement
        schedule and "monthly fee" caught the words "no monthly fee"; here the
        highest-ranked real channel says "no KYC process". A scan that cannot
        read "no" would dock the one row that takes money without asking who
        the owner is -- inverting the exact ranking this component produces.
        """
		self.assertFalse(_demands_identity(
			"getly has no kyc process -- there are no id documents to upload", set()))
		self.assertFalse(_demands_identity(
			"payouts without identity verification of any kind", set()))
		self.assertTrue(_demands_identity(
			"payouts require identity verification before the first withdrawal", set()))
		self.assertTrue(_demands_identity(
			"you must complete the tax interview and provide a ssn", set()))

	def test_unknown_identity_status_scores_below_a_stated_no(self):
		"""Silence is not a free pass. An unverified platform that turns out to
        demand a passport is precisely the case that wasted the owner's time,
        so "says nothing" must rank under "says no KYC out loud" -- the same
        reasoning that makes `_cost` treat None as worse than a published 0.0.
        """
		stated = _identity_cost("settles usdt to your own wallet", {"no-kyc"}, "owner signs up")
		silent = _identity_cost("a storefront for digital goods", set(), "owner opens an account")
		gated = _identity_cost("requires kyc verification", set(), "owner verifies identity")

		self.assertEqual(stated, 1.0)
		self.assertLess(silent, stated)
		self.assertGreater(silent, gated)

	def test_the_live_table_ranks_account_free_routes_first(self):
		"""End-to-end over the real curated rows, because the owner reads this
        page and not this test. The top rows must be ones that need no identity.
        """
		ranked = _rank(
			list(code_techs_module._PRODUCT_CHANNELS) + list(code_techs_module._LOCAL_LEADS),
			{}, max_items=6, min_score=0,
		)

		for op in ranked[:3]:
			self.assertEqual(
				op.score_parts["identity_cost"], 1.0,
				f"{op.title} ranks in the top 3 but needs identity verification",
			)


class TestDeadAndImpostorChannelsStayRefused(unittest.TestCase):
	"""Sellix was seized in 2024 and is still recommended across the web. The
    2026-09-15 verification found three more of the same shape, so they are
    written down rather than left to be rediscovered by a later cycle.
    """

	def test_defunct_and_impostor_platforms_are_recorded(self):
		refused = {r["name"].lower(): r["why"].lower()
		           for r in code_techs_module._REFUSED_CHANNELS}
		blob = " ".join(f"{k} {v}" for k, v in refused.items())

		for name in ("coinbase commerce", "coinpayments", "kofi.network"):
			self.assertIn(name, blob, f"{name} must stay recorded as refused")
		# Each refusal states *why*, so a later cycle cannot re-derive it as a
		# fresh idea. The kofi.network row is the dangerous one: it advertises
		# wallet-to-wallet USDT, which is the property that would rank it top.
		self.assertIn("not affiliated", refused["kofi.network"])

	def test_no_refused_platform_appears_as_a_live_channel(self):
		live = " ".join(
			f"{c['title']} {c.get('url', '')}".lower()
			for c in code_techs_module._PRODUCT_CHANNELS
		)
		for dead in ("sellix", "coinbase commerce", "coinpayments", "kofi.network"):
			self.assertNotIn(dead, live)


class TestItchIoRecordsItsIdentityGate(unittest.TestCase):
	"""The row said "free to publish, no approval queue" with cost_usd 0.0.
    That was true of publishing and false of getting paid: a payout needs a
    tax interview, a TIN/SSN, and a one-time $3 identity fee. Publishing for
    free into a payout you cannot collect is a structural zero with a
    storefront in front of it.
    """

	def _row(self):
		for c in code_techs_module._PRODUCT_CHANNELS:
			if "itch.io" in c["title"].lower():
				return c
		self.fail("itch.io row missing")

	def test_the_identity_gate_and_its_fee_are_stated(self):
		row = self._row()
		blob = f"{row['body']} {row['manual_setup']}".lower()

		self.assertIn("tax interview", blob)
		self.assertEqual(row["cost_usd"], 3.0)
		self.assertIn("kyc-required", row["labels"])

	def test_it_cannot_outrank_a_no_kyc_crypto_channel(self):
		ranked = _rank(list(code_techs_module._PRODUCT_CHANNELS), {}, max_items=10, min_score=0)
		titles = [op.title.lower() for op in ranked]
		itch = next(i for i, t in enumerate(titles) if "itch.io" in t)
		getly = next(i for i, t in enumerate(titles) if "getly" in t)

		self.assertLess(getly, itch)


class TestChannelsKeepTheirShare(unittest.TestCase):
	"""Free tooling must not crowd out the rows where the product gets paid.

    Assets are plentiful -- GitHub, HN and Reddit return tooling all day -- so
    without a floor a good crop of repositories fills the page with things that
    are adjacent to income rather than income.
    """

	def test_channels_survive_a_flood_of_higher_scoring_assets(self):
		assets = [{
			"title": f"awesome/free-tooling-{i}", "url": f"https://github.com/x/{i}",
			"source": "github", "kind": "asset",
			"body": "free tier tooling to build a product with, no cost",
			"labels": [], "posted_at": _hours_ago_iso(1),
			"cost_usd": 0.0,
		} for i in range(30)]
		channels = [{
			"title": f"Storefront {i} that settles USDT to your own wallet",
			"url": f"https://example.com/{i}",
			"source": "channel-table", "kind": "channel",
			"body": "listing platform, owner opens the account and passes KYC review",
			"labels": [], "manual_setup": "owner opens the account and passes KYC review",
			"cost_usd": 30.0,
		} for i in range(5)]

		ranked = _rank(assets + channels, {"min_channel_share": 0.5}, max_items=10, min_score=0)
		kept = [op for op in ranked if op.kind == "channel"]

		self.assertEqual(len(kept), 5)

	def test_the_old_config_key_still_works(self):
		"""An owner's existing `min_demand_share` must not silently stop working."""
		assets = [{
			"title": f"tool-{i}", "url": "", "source": "github", "kind": "asset",
			"body": "free tooling", "labels": [], "cost_usd": 0.0,
		} for i in range(20)]
		channels = [{
			"title": f"Storefront {i}", "url": "", "source": "channel-table",
			"kind": "channel", "body": "listing platform with KYC review",
			"labels": [], "manual_setup": "owner opens the account, KYC review",
			"cost_usd": 40.0,
		} for i in range(4)]

		ranked = _rank(assets + channels, {"min_demand_share": 0.5}, max_items=8, min_score=0)

		self.assertEqual(len([op for op in ranked if op.kind == "channel"]), 4)


class TestMrrReportFileIsGone(unittest.TestCase):
	"""mrr_ideas must not render a markdown report.

    docs/mrr-ideas.md restated state that status.json already persists, and
    rewrote its own "Refreshed:" timestamp on every refresh -- so the file
    showed as modified on every cycle whether the triage had changed or not,
    and the owner had to keep asking why. The state is the artifact.
    """

	def test_module_has_no_report_writer(self):
		self.assertFalse(hasattr(mrr_module, "_write_report"))
		self.assertFalse(hasattr(mrr_module, "_REPORT_FILE"))

	def test_run_writes_no_markdown_file(self):
		target = Path("docs/mrr-ideas.md")
		existed = target.exists()
		status = {}
		mrr_module.run(None, status)
		self.assertEqual(target.exists(), existed,
						 "mrr_ideas.run() must not create docs/mrr-ideas.md")
		# The data still has to land somewhere the owner can read.
		self.assertTrue(status["mrr_ideas"]["refused"])

	def test_cycle_commit_does_not_track_the_report(self):
		src = Path("bot/main.py").read_text(encoding="utf-8")
		self.assertNotIn("docs/mrr-ideas.md", src)


class TestOutreachDraftIsGone(unittest.TestCase):
	"""Cold outreach is refused in code, so the generator for it must not exist.

    Every live draft quoted a fabricated price ("the fixed price is $4500.00")
    and ended "Payment address (SOLANA_WALLET_ADDRESS): [redacted]", because
    status.py redacts any env name containing WALLET. Repairing it would mean
    widening that exemption to publish the receive address inside research
    notes for a channel the bot may not use.
    """

	def test_no_lead_carries_an_outreach_draft(self):
		ranked = _rank([{
			"title": "Need a CSV cleanup script", "url": "https://example.com/r",
			"source": "community", "kind": "demand", "body": "looking for help",
			"labels": [], "posted_at": _hours_ago_iso(2),
		}], {"prompt_top_n": 1}, max_items=1, min_score=0)

		self.assertNotIn("outreach_draft", ranked[0].__dict__)

	def test_the_module_exposes_no_draft_builder(self):
		self.assertFalse(hasattr(code_techs_module, "_outreach_draft"))
		self.assertFalse(hasattr(code_techs_module, "_payment_note"))
		# The config block that fed it is gone too, so a later cycle cannot
		# read it back and rebuild the generator around it.
		self.assertNotIn("outreach", code_techs_module._DEFAULT_CONFIG)


class TestLeadStatusPayloadStaysBounded(unittest.TestCase):
	"""status.json is committed hourly, so the lead slice has a size budget.

    Leads were already 36 KB of a 63 KB file (57%) for only 8 leads, because
    each carried a 1.7 KB prompt and a 470 B outreach draft.
    """

	def test_the_snapshot_stays_under_eighty_five_kilobytes(self):
		# The cap went from 16 rows / 30 KB to 32 rows / 45 KB on 2026-11-03,
		# when the owner asked the Leads page to show more, and to 64 rows /
		# 85 KB on 2026-11-05, when they asked for more fresh material each day.
		# The fixtures are the heavy case (every row carries a setup and a
		# verification note, 80 KB for 64 rows); the live slice measured 64 KB.
		# The extra rows carry no prompt.
		# Fixtures mirror what the live queue actually holds now: channel rows
		# carrying a manual_setup and verified_note, plus community assets.
		# The old fixtures were job postings, so after the redirect they no
		# longer exercised the fields that take up the room.
		leads = [{
			"title": f"Storefront number {i} that lists a digital download",
			"url": f"https://example.com/some/reasonably/long/platform/url/{i}",
			"source": "channel-table" if i % 2 else "reddit:r/SideProject",
			"kind": "channel" if i % 2 else "asset",
			"body": "listing platform that settles stablecoin to your own wallet " * 20,
			"labels": ["storefront", "usdt"],
			"posted_at": _hours_ago_iso(i),
			"cost_usd": 0.0,
			"manual_setup": "Owner signs up, adds the receive address, and uploads the product once.",
			"verified_note": "Fees, networks and payout terms confirmed on the platform's own pricing page.",
		} for i in range(80)]

		ranked = _rank(leads, {"prompt_top_n": 6}, max_items=64, min_score=0)
		payload = len(json.dumps([op.__dict__ for op in ranked]))

		self.assertEqual(len(ranked), 64)
		self.assertLess(payload, 85_000, f"{payload} bytes")
		# Only the leads worth acting on pay for a prompt.
		self.assertEqual(sum(1 for op in ranked if op.codex_prompt), 6)


class TestHnLeadsCanMatchAnything(unittest.TestCase):
	"""The HN fetcher sent ``tags=story,comment`` -- AND in Algolia -- and so
    returned 0 leads every cycle for its whole life. Pin the query shape and
    the title screen that replaced it.
    """

	def _run(self, hits):
		params_seen = []

		def fake_get(url, **kwargs):
			params_seen.append(kwargs.get("params") or {})
			return _StubResp({"hits": hits})

		original = code_techs_module.requests.get
		try:
			code_techs_module.requests.get = fake_get
			leads = code_techs_module._fetch_hn_leads({"hn_searches": ["revenue"]})
		finally:
			code_techs_module.requests.get = original
		return leads, params_seen

	def test_no_tag_list_is_an_impossible_and(self):
		_, params = self._run([])
		self.assertTrue(params)
		for p in params:
			tags = str(p.get("tags", ""))
			# A bare comma list is AND; an item is never two types at once.
			self.assertFalse("," in tags and not tags.startswith("("), tags)

	def test_only_ask_hn_titles_about_earning_survive(self):
		leads, _ = self._run([
			{"objectID": "1", "title": "Ask HN: Do you have side-projects that generate >$500 revenue/month?",
			 "story_text": "", "created_at": _hours_ago_iso(5)},
			{"objectID": "2", "title": "At this point I feel like AI companies selling Fear",
			 "story_text": "", "created_at": _hours_ago_iso(5)},
			{"objectID": "3", "title": "Ask HN: Which books did you read at least twice?",
			 "story_text": "revenue", "created_at": _hours_ago_iso(5)},
		])
		self.assertEqual([lead["url"] for lead in leads], ["https://news.ycombinator.com/item?id=1"])
		self.assertEqual(leads[0]["kind"], "asset")


class TestGithubLeadsUseBestMatch(unittest.TestCase):
	def test_search_is_not_sorted_by_push_time(self):
		"""`sort=updated` ranked loose README hits by push time, so "awesome
        browser extensions" returned awesome-game-security and a Black Friday
        deals list ahead of awesome-browser-extensions-for-github."""
		params_seen = []

		def fake_get(url, **kwargs):
			params_seen.append(kwargs.get("params") or {})
			return _StubResp({"items": []})

		original = code_techs_module.requests.get
		try:
			code_techs_module.requests.get = fake_get
			code_techs_module._fetch_github_leads({"github_searches": ["awesome browser extensions"]})
		finally:
			code_techs_module.requests.get = original

		self.assertTrue(params_seen)
		self.assertNotIn("sort", params_seen[0])


class TestLeadsShowOnlyLegalContent(unittest.TestCase):
	"""Owner rule, top priority: never adult, piracy or other prohibited content.

    A live refresh ranked "webLiang/Pornhub-Video-Downloader-Plugin-v3" for
    the query "chrome extension boilerplate". The screen sits in `_rank`, the
    only path into the page, and applies to curated rows too.
    """

	PROHIBITED = [
		("someone/Pornhub-Video-Downloader-Plugin-v3", "chrome extension", "adult"),
		("nsfw-gallery", "image viewer", "adult"),
		("someone/VMware-License-Keygen", "", "piracy"),
		("Photoshop cracked build", "free download", "piracy"),
		("movie-torrent-search", "find torrents fast", "piracy"),
		("youtube-video-downloader-pro", "save videos", "piracy"),
		("windows-activator", "KMSpico alternative", "piracy"),
		("bypass-paywalls-chrome", "read articles", "piracy"),
		("online casino starter kit", "", "gambling"),
		("fake-id-generator", "", "fraud"),
		("discord spam bot", "", "fraud"),
		("token stealer", "", "malware"),
		("valorant aimbot", "", "malware"),
	]

	ALLOWED = [
		("Ask HN: Do you have side-projects that generate >$500 revenue/month?", ""),
		("johackim/awesome-indiehackers", "resources for indie hackers"),
		("awesomemotive/easy-digital-downloads", "Sell digital downloads through WordPress"),
		("Python cheat sheet for beginners", ""),
		("Getly — sell a digital product, settle USDT on Tron to your own wallet", ""),
		("chrome-extension-boilerplate-react-vite", "manifest v3 starter"),
		("gmh5225/awesome-game-security", "game security research"),
	]

	def _row(self, title, body, source="github"):
		return {"title": title, "url": f"https://example.com/{abs(hash(title))}", "source": source,
		        "kind": "asset", "body": body, "labels": []}

	def test_every_prohibited_category_is_dropped(self):
		for title, body, category in self.PROHIBITED:
			with self.subTest(title=title):
				self.assertEqual(code_techs_module._prohibited(self._row(title, body)), category)
		ranked = code_techs_module._rank([self._row(t, b) for t, b, _ in self.PROHIBITED], {}, max_items=50, min_score=0)
		self.assertEqual(ranked, [])

	def test_curated_rows_get_no_exception(self):
		row = self._row("Sell your warez here", "", source="local-playbook")
		self.assertEqual(code_techs_module._rank([row], {}, max_items=5, min_score=0), [])

	def test_legitimate_rows_still_rank(self):
		# The false-negative check: a screen that empties the page fails too.
		for title, body in self.ALLOWED:
			with self.subTest(title=title):
				self.assertEqual(code_techs_module._prohibited(self._row(title, body)), "")

	def test_every_curated_row_passes(self):
		for row in list(code_techs_module._PRODUCT_CHANNELS) + list(code_techs_module._LOCAL_LEADS):
			with self.subTest(title=row.get("title")):
				self.assertEqual(code_techs_module._prohibited(row), "")


class TestLeadsRememberWhenTheyWereFirstSeen(unittest.TestCase):
	def _op(self, url):
		return code_techs_module._rank(
			[{"title": f"Lead {url}", "url": url, "source": "github", "kind": "asset",
			  "body": "", "labels": [], "posted_at": _hours_ago_iso(2)}],
			{}, max_items=1, min_score=0,
		)[0]

	def test_known_lead_keeps_its_first_seen_time_and_is_not_new(self):
		op = self._op("https://a")
		count = code_techs_module._mark_new([op], [{"url": "https://a", "discovered_at": "2026-09-01T00:00:00+00:00"}])
		self.assertEqual(count, 0)
		self.assertFalse(op.is_new)
		self.assertEqual(op.discovered_at, "2026-09-01T00:00:00+00:00")

	def test_unknown_lead_is_new_only_when_there_was_a_previous_snapshot(self):
		op = self._op("https://b")
		self.assertEqual(code_techs_module._mark_new([op], [{"url": "https://a"}]), 1)
		self.assertTrue(op.is_new)
		first = self._op("https://c")
		self.assertEqual(code_techs_module._mark_new([first], []), 0)
		self.assertFalse(first.is_new)


class TestSourceStatsShowSilentSources(unittest.TestCase):
	def test_a_source_that_fetched_nothing_is_still_listed(self):
		raw = [{"source": "reddit:r/SideProject"}, {"source": "reddit:r/SaaS"}, {"source": "channel-table"}]
		ops = code_techs_module._rank(
			[dict(r, title=f"t{i}", url=f"https://x/{i}", body="", labels=[]) for i, r in enumerate(raw)],
			{}, max_items=10, min_score=0,
		)
		stats = {row["source"]: row for row in code_techs_module._source_stats(raw, ops, ops[:1])}
		self.assertEqual(stats["reddit"]["fetched"], 2)
		self.assertEqual(stats["hacker-news"], {"source": "hacker-news", "fetched": 0, "ranked": 0, "shown": 0})
		self.assertEqual(sum(row["shown"] for row in stats.values()), 1)


class TestLeadCountsDescribeWhatIsShown(unittest.TestCase):
	"""A count must not claim more than the snapshot can show.

    The counts were taken over the full ranked list while the snapshot holds
    only the top `status_max_items`, so the dashboard read "40 demand leads"
    above a page listing 18 -- a field reporting on more than it covers, which
    is the failure `receipt_check` exists to catch elsewhere in this project.
    """

	def test_counts_match_the_snapshot_and_total_is_separate(self):
		leads = [{
			"title": f"Freelance contract role {i}", "url": f"https://example.com/{i}",
			"source": "himalayas", "kind": "demand", "body": "contract work",
			"labels": [], "posted_at": _hours_ago_iso(i),
		} for i in range(30)]
		status: dict = {}

		original = code_techs_module._fetch_online_leads
		# run() writes the markdown report and calls the LLM. Stub both: a test
		# must not overwrite a real docs/ artifact or reach the network.
		original_report = code_techs_module._write_report
		original_brief = code_techs_module._online_ai_brief
		try:
			code_techs_module._fetch_online_leads = lambda cfg: leads
			code_techs_module._write_report = lambda state, leads=None: None
			code_techs_module._online_ai_brief = lambda llm, leads, cfg: {}
			code_techs_module.run(None, status)
		finally:
			code_techs_module._fetch_online_leads = original
			code_techs_module._write_report = original_report
			code_techs_module._online_ai_brief = original_brief

		state = status["code_tech_earning"]
		shown = state["opportunities"]
		self.assertEqual(state["demand_count"] + state["supply_count"], len(shown))
		self.assertLessEqual(state["priced_count"], len(shown))
		# The leads that did not fit are still reported, just not as page counts.
		self.assertGreaterEqual(state["ranked_total"], len(shown))


class TestFreeAiClassifierNeedsProximity(unittest.TestCase):
	"""An AI word and a "free" word in the same document prove nothing.

    Both halves were substring checks over the whole blob, so bare "ai"
    matched *contain*, *available* and *email*. That is how "I spent a year
    making a Markdown editor for Windows" became a free-AI earning lead.
    """

	def test_an_unrelated_free_product_is_not_a_free_ai_lead(self):
		self.assertFalse(_is_free_ai_lead(
			"i spent a year making a markdown editor for windows and it is free"
		))

	def test_incidental_substrings_do_not_count_as_ai(self):
		self.assertFalse(_is_free_ai_lead(
			"free chair repair available by email in the domain of retail"
		))

	def test_a_real_free_ai_service_still_matches(self):
		self.assertTrue(_is_free_ai_lead("a free llm api with a generous free tier"))
		self.assertTrue(_is_free_ai_lead("free ocr api, no credit card required"))


_REDDIT_FEED = """<?xml version="1.0" encoding="UTF-8"?>
<feed xmlns="http://www.w3.org/2005/Atom">
  <entry>
    <title>Looking for a free AI API to convert invoices</title>
    <link href="https://www.reddit.com/r/SideProject/comments/abc/x/" />
    <updated>2026-09-08T06:00:00+00:00</updated>
    <content type="html">&lt;p&gt;Need to extract data from scans.&lt;/p&gt;</content>
  </entry>
</feed>"""


class TestWalletEarnings(unittest.TestCase):
	"""Only confirmed on-chain stablecoin holdings count as earned money.

    These cover the *accounting* -- count a deposit once, survive a manual
    withdrawal, hold the last figure through an outage -- so the stub sits at
    the chain read and everything above it is the real code path.
    """

	def _run(self, balances):
		import os
		import bot.status as status_module
		from bot.earning import wallet_assets
		original_fetch = wallet_assets.read_balances
		original_env = os.environ.get("SOLANA_WALLET_ADDRESS")
		os.environ["SOLANA_WALLET_ADDRESS"] = "JBMxGRCR3BbZWVg9isvuLthQLEosf9q8uZTdZpg9aEYD"
		queue = list(balances)

		def stub(addr, timeout=20):
			usd = queue.pop(0)
			# None stays None: an unreadable chain, not a balance of zero.
			if usd is None:
				return None
			return {"usd": usd, "stablecoins": {"USDT": usd}, "other_assets": {}}

		wallet_assets.read_balances = stub
		try:
			status = status_module._defaults()
			for _ in balances:
				status_module._snapshot_wallet(status)
				update(status, [])
			return status
		finally:
			wallet_assets.read_balances = original_fetch
			if original_env is None:
				os.environ.pop("SOLANA_WALLET_ADDRESS", None)
			else:
				os.environ["SOLANA_WALLET_ADDRESS"] = original_env

	def test_articles_never_count_as_revenue(self):
		"""dev.to pays nothing, so publishing must not move the earned figure."""
		status = {"earnings": {}, "wallet": {"confirmed_usd": 0.0}}
		updated = update(status, [
			{"platform": "dev.to", "success": True, "estimated_usd": 0.0},
			{"platform": "dev.to", "success": True, "estimated_usd": 0.0},
		])
		self.assertEqual(updated["earnings"]["confirmed_usd"], 0.0)
		self.assertEqual(updated["earnings"]["received_total_usd"], 0.0)
		self.assertEqual(updated["earnings"]["history"], [])

	def test_deposit_is_counted_once(self):
		status = self._run([0.0, 5.0, 5.0, 5.0])
		self.assertEqual(status["wallet"]["received_total_usd"], 5.0)
		self.assertEqual(status["earnings"]["history"], [5.0])

	def test_manual_withdrawal_does_not_double_count(self):
		"""Balance 5 -> 2 (owner withdrew) -> 9 is $4 of new income, not $7."""
		status = self._run([0.0, 5.0, 2.0, 9.0])
		self.assertEqual(status["wallet"]["received_total_usd"], 9.0)
		self.assertEqual(status["wallet"]["last_received_usd"], 4.0)

	def test_failed_lookup_keeps_balance_and_adds_no_income(self):
		"""A chain outage must not invent a repeat receipt."""
		status = self._run([0.0, 5.0, None, None])
		wallet = status["wallet"]
		self.assertTrue(wallet["stale"])
		self.assertEqual(wallet["confirmed_usd"], 5.0)
		self.assertEqual(wallet["received_total_usd"], 5.0)
		self.assertEqual(wallet["last_received_usd"], 0.0)
		self.assertEqual(status["earnings"]["history"], [5.0])

	def test_raw_address_never_persisted(self):
		import json
		import bot.status as status_module
		status = self._run([0.0, 1.0])
		blob = json.dumps(status_module.sanitize_for_git(status))
		self.assertNotIn("JBMxGRCR3BbZWVg9isvuLthQLEosf9q8uZTdZpg9aEYD", blob)
		self.assertIn("JBMxGR", blob)  # masked form survives


class TestModelChainWalking(unittest.TestCase):
	"""`complete()` must walk a provider's whole model chain on failure.

	Anthropic is the vehicle: it has a multi-model chain and no provider-specific
	retry logic of its own (GLM and Atria handle their own failures).
	"""

	_KEYS = ("GLM_API_KEY", "ATRIA_API_KEY", "ANTHROPIC_API_KEY", "GEMINI_API_KEY")

	def _with_anthropic(self, fake, action):
		"""Run `action(llm_module)` with only ANTHROPIC_API_KEY set and the call faked."""
		import bot.llm as llm_module
		real_call, real_sleep = llm_module.LLMClient._call_anthropic, llm_module.time.sleep
		saved = {k: os.environ.pop(k, None) for k in self._KEYS}
		os.environ["ANTHROPIC_API_KEY"] = "test-key"
		llm_module.LLMClient._call_anthropic = fake
		llm_module.time.sleep = lambda *a, **kw: None
		try:
			return action(llm_module)
		finally:
			llm_module.LLMClient._call_anthropic = real_call
			llm_module.time.sleep = real_sleep
			for k in self._KEYS:
				os.environ.pop(k, None)
			for k, v in saved.items():
				if v is not None:
					os.environ[k] = v

	def _walk(self, error):
		"""Run the chain with every call failing; return models attempted, in order."""
		tried: list[str] = []

		def fake(self, prompt, system, max_tokens, temperature, model):
			tried.append(model)
			raise RuntimeError(error)

		def action(llm_module):
			client = llm_module.LLMClient()
			with self.assertRaises(RuntimeError):
				client.complete_for_role("post", "hi")

		self._with_anthropic(fake, action)
		ordered: list[str] = []
		for model in tried:
			if not ordered or ordered[-1] != model:
				ordered.append(model)
		return ordered

	def test_withdrawn_model_falls_through_to_next(self):
		"""A model can be withdrawn without notice; a 404 must not strand the chain."""
		import bot.llm as llm_module
		walked = self._walk("model_not_found on anthropic: some-withdrawn-model")
		self.assertEqual(walked, llm_module._ANTHROPIC_MODELS)

	def test_empty_response_steps_through_entire_chain(self):
		"""Regression (cycle #1751): a model answering HTTP 200 with an empty
		body used to be returned as a *valid* completion. `complete()` then
		returned on the first model, so the chain never stepped down, and
		`complete_json*` re-sent the same prompt to the same dead model three
		times before failing with `First 200 chars: ''`."""
		import bot.llm as llm_module
		walked = self._walk(f"{llm_module._EMPTY_RESPONSE_MARKER}: anthropic model x returned no content")
		self.assertEqual(walked, llm_module._ANTHROPIC_MODELS)

	def test_rate_limit_skips_the_provider_without_retrying(self):
		"""A rate limit will not clear within the cycle: one call, then the next provider."""
		import bot.llm as llm_module
		walked = self._walk("429 rate_limit_exceeded from anthropic")
		self.assertEqual(walked, llm_module._ANTHROPIC_MODELS[:1])

	def test_empty_completion_is_not_a_valid_response(self):
		"""No caller has a use for "" -- every provider must raise instead of
		coercing a missing completion into a successful empty answer."""
		import bot.llm as llm_module
		for blank in ("", "   ", chr(10) + chr(9), None):
			with self.assertRaises(RuntimeError):
				llm_module._require_text(blank, "anthropic", "some-model")
		self.assertEqual(
			llm_module._require_text("hello", "anthropic", "some-model"), "hello"
		)

	def test_empty_response_recovers_on_the_next_model(self):
		"""The point of the fix: a degraded lead model must cost one request and
		then succeed, not fail the cycle."""
		tried: list[str] = []

		def fake(self, prompt, system, max_tokens, temperature, model):
			import bot.llm as llm_module
			tried.append(model)
			if model == llm_module._ANTHROPIC_MODELS[0]:
				return llm_module._require_text("", "anthropic", model)
			return llm_module.LLMResponse(
				text='{"ok": true}', provider="anthropic", model=model, latency_s=0.0
			)

		result = self._with_anthropic(
			fake, lambda m: m.LLMClient().complete_json_for_role("upgrade", "hi")
		)
		import bot.llm as llm_module
		self.assertEqual(result, {"ok": True})
		self.assertEqual(tried, llm_module._ANTHROPIC_MODELS[:2])

	def test_exhausted_chain_is_not_reprompted(self):
		"""Reprompting only helps unparseable output. Once every provider is
		exhausted there is nothing left to ask, and two more full chain walks
		would cost 2x the chain to reach the same error."""
		import bot.llm as llm_module
		tried: list[str] = []

		def fake(self, prompt, system, max_tokens, temperature, model):
			tried.append(model)
			return llm_module._require_text("", "anthropic", model)

		def action(m):
			with self.assertRaises(ValueError):
				m.LLMClient().complete_json_for_role("upgrade", "hi")

		self._with_anthropic(fake, action)
		self.assertEqual(len(tried), len(llm_module._ANTHROPIC_MODELS), tried)

	def test_dashboard_role_model_matches_live_routing(self):
		"""Regression: the dashboard named stealth/ox-alpha for weeks after the
		chains moved off it, because status.py hardcoded the model separately."""
		import bot.llm as llm_module
		from bot import status as status_module
		for role, cfg in status_module._role_workflow_spec().items():
			self.assertEqual(cfg["provider"], llm_module.ROLE_PROVIDER[role], role)
			# GLM leads every role, so the dashboard names its model; Atria is
			# the fallback behind it.
			expected = {"glm": llm_module._GLM_MODELS[0], "atria": llm_module._ATRIA_MODELS[0]}[cfg["provider"]]
			self.assertEqual(cfg["model"], expected, role)
			self.assertTrue(cfg["purpose"], role)


class TestFallbackContinuesWhileACandidateRemains(unittest.TestCase):
	"""A failure is final only when no candidate is left.

	Live snapshot that motivated these: GLM latched `quota_spent`, Atria timed
	out, and Gemini answered `404 ... gemini-2.5-pro is no longer available to
	new users`. That wording matched no classifier, so the call was retried on
	the same model and the run ended with gemini-2.5-flash and -flash-lite
	never asked.
	"""

	_KEYS = ("GLM_API_KEY", "ATRIA_API_KEY", "ANTHROPIC_API_KEY", "GEMINI_API_KEY")
	GEMINI_404 = (
		"404 This model models/gemini-2.5-pro is no longer available to new users. "
		"Please update your code to use models/gemini-3.1-pro-preview for the latest features."
	)

	def setUp(self):
		self._saved = {k: os.environ.pop(k, None) for k in self._KEYS}
		patcher = mock.patch("time.sleep")
		patcher.start()
		self.addCleanup(patcher.stop)

	def tearDown(self):
		for k in self._KEYS:
			os.environ.pop(k, None)
		for k, v in self._saved.items():
			if v is not None:
				os.environ[k] = v

	@staticmethod
	def _ok(provider, model, text='{"ok": true}'):
		return llm_module.LLMResponse(text=text, provider=provider, model=model, latency_s=0.0)

	def _only(self, *providers):
		for p in providers:
			os.environ[f"{p.upper()}_API_KEY"] = f"{p}-test"
		return llm_module.LLMClient()

	def test_gemini_withdrawn_model_walks_to_flash_without_retrying(self):
		tried: list[str] = []

		def fake(client, prompt, system, max_tokens, temperature, model):
			tried.append(model)
			if model == llm_module._GEMINI_MODELS[0]:
				raise RuntimeError(self.GEMINI_404)
			return self._ok("gemini", model)

		with mock.patch.object(llm_module.LLMClient, "_call_gemini", fake):
			resp = self._only("gemini").complete("hi")
		self.assertEqual(resp.model, llm_module._GEMINI_MODELS[1])
		# One request on the dead model, not three.
		self.assertEqual(tried, llm_module._GEMINI_MODELS[:2])

	def test_anthropic_not_found_error_walks_the_chain(self):
		tried: list[str] = []

		def fake(client, prompt, system, max_tokens, temperature, model):
			tried.append(model)
			if model != llm_module._ANTHROPIC_MODELS[-1]:
				raise RuntimeError(
					"Error code: 404 - {'type': 'error', 'error': {'type': 'not_found_error', "
					f"'message': 'model: {model}'}}}}"
				)
			return self._ok("anthropic", model)

		with mock.patch.object(llm_module.LLMClient, "_call_anthropic", fake):
			resp = self._only("anthropic").complete("hi")
		self.assertEqual(tried, llm_module._ANTHROPIC_MODELS)
		self.assertEqual(resp.model, llm_module._ANTHROPIC_MODELS[-1])

	def test_unclassified_error_still_tries_every_model_in_the_chain(self):
		"""Wording the classifier has never seen must not strand the chain: after
		the retry budget the provider's next model gets one attempt each."""
		tried: list[str] = []

		def fake(client, prompt, system, max_tokens, temperature, model):
			tried.append(model)
			if model != llm_module._GEMINI_MODELS[-1]:
				raise RuntimeError("upstream exploded in a way nobody anticipated")
			return self._ok("gemini", model)

		with mock.patch.object(llm_module.LLMClient, "_call_gemini", fake):
			resp = self._only("gemini").complete("hi")
		self.assertEqual(resp.model, llm_module._GEMINI_MODELS[-1])
		# 3 attempts on the lead model, then exactly one on each later model.
		self.assertEqual(tried, [llm_module._GEMINI_MODELS[0]] * 3 + llm_module._GEMINI_MODELS[1:])

	def test_it_fails_only_when_every_provider_and_model_failed(self):
		tried: list[tuple[str, str]] = []

		def anth(client, prompt, system, max_tokens, temperature, model):
			tried.append(("anthropic", model))
			raise RuntimeError(f"model_not_found on anthropic: {model}")

		def gem(client, prompt, system, max_tokens, temperature, model):
			tried.append(("gemini", model))
			raise RuntimeError(self.GEMINI_404)

		with mock.patch.object(llm_module.LLMClient, "_call_anthropic", anth), \
				mock.patch.object(llm_module.LLMClient, "_call_gemini", gem):
			client = self._only("anthropic", "gemini")
			with self.assertRaises(RuntimeError) as ctx:
				client.complete("hi")
		self.assertIn(llm_module._ALL_PROVIDERS_FAILED, str(ctx.exception))
		self.assertEqual(
			tried,
			[("anthropic", m) for m in llm_module._ANTHROPIC_MODELS]
			+ [("gemini", m) for m in llm_module._GEMINI_MODELS],
		)

	def test_unparseable_json_is_handed_to_the_next_provider(self):
		"""A provider that "succeeds" with truncated JSON used to be re-asked
		three times and the next provider never reached."""
		calls: list[str] = []

		def anth(client, prompt, system, max_tokens, temperature, model):
			calls.append("anthropic")
			return self._ok("anthropic", model, text='{"changes": [{"file": "a.py", "content"')

		def gem(client, prompt, system, max_tokens, temperature, model):
			calls.append("gemini")
			return self._ok("gemini", model)

		with mock.patch.object(llm_module.LLMClient, "_call_anthropic", anth), \
				mock.patch.object(llm_module.LLMClient, "_call_gemini", gem):
			plan = self._only("anthropic", "gemini").complete_json_for_role("upgrade", "hi")
		self.assertEqual(plan, {"ok": True})
		self.assertEqual(calls, ["anthropic"] * llm_module._JSON_ATTEMPTS_PER_PROVIDER + ["gemini"])

	def test_unparseable_everywhere_raises_and_names_the_parse_error(self):
		calls: list[str] = []

		def make(provider):
			def fake(client, prompt, system, max_tokens, temperature, model):
				calls.append(provider)
				return self._ok(provider, model, text="no json here, only prose")
			return fake

		with mock.patch.object(llm_module.LLMClient, "_call_anthropic", make("anthropic")), \
				mock.patch.object(llm_module.LLMClient, "_call_gemini", make("gemini")):
			client = self._only("anthropic", "gemini")
			with self.assertRaises(ValueError) as ctx:
				client.complete_json("hi")
		self.assertIn("No valid JSON object", str(ctx.exception))
		self.assertEqual(
			calls,
			["anthropic"] * llm_module._JSON_ATTEMPTS_PER_PROVIDER
			+ ["gemini"] * llm_module._JSON_ATTEMPTS_PER_PROVIDER,
		)

	def test_a_later_provider_error_keeps_the_earlier_parse_error(self):
		def anth(client, prompt, system, max_tokens, temperature, model):
			return self._ok("anthropic", model, text="prose only")

		def gem(client, prompt, system, max_tokens, temperature, model):
			raise RuntimeError("model_not_found on gemini")

		with mock.patch.object(llm_module.LLMClient, "_call_anthropic", anth), \
				mock.patch.object(llm_module.LLMClient, "_call_gemini", gem):
			client = self._only("anthropic", "gemini")
			with self.assertRaises(ValueError) as ctx:
				client.complete_json("hi")
		message = str(ctx.exception)
		self.assertIn("No valid JSON object", message)
		self.assertIn(llm_module._ALL_PROVIDERS_FAILED, message)


class TestRemovedProvidersStayRemoved(unittest.TestCase):
	"""Cerebras, Groq and OpenRouter were removed by owner decision (2026-11-04)."""

	def test_client_has_no_trace_of_them(self):
		import bot.llm as llm_module
		for attr in dir(llm_module):
			self.assertFalse(any(name in attr.lower() for name in ("groq", "cerebras", "openrouter")), attr)
		for attr in dir(llm_module.LLMClient):
			self.assertFalse(any(name in attr.lower() for name in ("groq", "cerebras", "openrouter")), attr)

	def test_their_keys_activate_nothing(self):
		from bot import status as status_module
		secrets = {k for keys in status_module.FEATURE_MAP.values() for k in keys}
		for key in ("GROQ_API_KEY", "CEREBRAS_API_KEY", "OPENROUTER_API_KEY"):
			self.assertNotIn(key, secrets)

	def test_their_keys_do_not_start_a_client(self):
		import bot.llm as llm_module
		keys = ("GLM_API_KEY", "ATRIA_API_KEY", "ANTHROPIC_API_KEY", "GEMINI_API_KEY",
				"GROQ_API_KEY", "CEREBRAS_API_KEY", "OPENROUTER_API_KEY")
		saved = {k: os.environ.pop(k, None) for k in keys}
		for k in ("GROQ_API_KEY", "CEREBRAS_API_KEY", "OPENROUTER_API_KEY"):
			os.environ[k] = "test-key"
		try:
			with self.assertRaises(RuntimeError):
				llm_module.LLMClient()
		finally:
			for k in keys:
				os.environ.pop(k, None)
			for k, v in saved.items():
				if v is not None:
					os.environ[k] = v


class TestTitleQualityGate(unittest.TestCase):
	"""Low view counts: flat or clickbait titles never earn a feed click."""

	def test_concrete_specific_title_passes(self):
		for title in (
			"The Postgres Index That Made Queries Slower",
			"I Was Wrong About Async Context Managers",
			"How Rate Limiters Actually Drop Your Requests",
			"Why Is Your Docker Build So Slow?",
		):
			self.assertEqual(_title_problems(title), [], title)

	def test_clickbait_words_rejected(self):
		self.assertTrue(any("ultimate" in p for p in _title_problems(
			"Ultimate Guide to Docker Networking Basics")))
		self.assertTrue(any("you need to know" in p for p in _title_problems(
			"Ten Python Features You Need to Know About")))

	def test_exclamation_and_shouting_rejected(self):
		self.assertTrue(any("exclamation" in p for p in _title_problems(
			"This Postgres Trick Changed My Whole Workflow!")))
		self.assertTrue(any("ALL-CAPS" in p for p in _title_problems(
			"This Postgres Trick Is INSANELY Useful For You")))

	def test_real_acronyms_are_not_treated_as_shouting(self):
		"""Regression: blocking all-caps rejected legitimate technical titles."""
		for title in (
			"Why Your JSON Parser Is Slower Than It Looks",
			"The HTTPS Redirect That Broke Our Login Flow",
			"How SQLite Handles Concurrent Writes Under Load",
		):
			self.assertEqual(_title_problems(title), [], title)

	def test_listicle_framing_rejected(self):
		self.assertTrue(_title_problems("Top 10 Python Libraries For Data Work"))
		self.assertTrue(_title_problems("7 Ways You Can Speed Up Your Builds"))

	def test_vague_title_rejected(self):
		self.assertTrue(any("vague" in p for p in _title_problems(
			"An Introduction To Writing Better Code In Python")))

	def test_length_bounds_enforced(self):
		self.assertTrue(any("too short" in p for p in _title_problems("Docker Tips")))
		self.assertTrue(any("too long" in p for p in _title_problems(
			"How To Configure A Production Ready Postgres Replica With Streaming "
			"Replication And Automatic Failover")))

	def test_colon_padding_rejected(self):
		self.assertTrue(any("colon" in p for p in _title_problems(
			"Retry Logic In Python: A Practical Guide To Exponential Backoff")))

	def test_short_prefix_colon_allowed(self):
		"""A short scoping prefix is fine; two full clauses are not."""
		self.assertEqual(_title_problems("Postgres: The Index That Slowed Us Down"), [])

	def test_empty_title_rejected(self):
		self.assertEqual(_title_problems(""), ["title is empty"])


class TestTagReach(unittest.TestCase):
	"""dev.to distributes by tag; niche-only tags reach nobody."""

	def test_high_traffic_tag_added_when_all_tags_are_niche(self):
		tags = _boost_tags(["pgbouncer", "wal"], [])
		self.assertIn("programming", tags)

	def test_account_proven_tag_preferred_over_default(self):
		tags = _boost_tags(["pgbouncer"], ["python", "webdev"])
		self.assertIn("python", tags)
		self.assertNotIn("programming", tags)

	def test_existing_high_traffic_tag_left_alone(self):
		tags = _boost_tags(["python", "pgbouncer"], [])
		self.assertEqual(tags, ["python", "pgbouncer"])

	def test_devto_four_tag_limit_respected(self):
		tags = _boost_tags(["pgbouncer", "wal", "vacuum", "toast", "mvcc"], [])
		self.assertLessEqual(len(tags), 4)

	def test_tags_are_slugified(self):
		self.assertEqual(_boost_tags(["Machine Learning!", "Python"], []),
						 ["machinelearning", "python"])

	def test_empty_tags_get_a_usable_default(self):
		self.assertTrue(_boost_tags([], []))


class TestFollowUpSelection(unittest.TestCase):
	"""Improve the post readers actually showed up for."""

	def _article(self, **kw):
		base = {
			"id": 1, "title": "A Postgres Index That Slowed Us Down", "url": "u",
			"page_views": 500, "reactions": 10, "comments": 2,
			"published_at": datetime.now(timezone.utc).isoformat(), "tags": ["python"],
		}
		base.update(kw)
		return base

	def test_highest_engagement_wins(self):
		low = self._article(id=1, page_views=300, reactions=0, comments=0)
		high = self._article(id=2, page_views=200, reactions=20, comments=3)
		best = devto_stats.top_performer([low, high], min_views=1)
		self.assertEqual(best["id"], 2, "reactions and comments must outweigh raw views")

	def test_stale_posts_excluded(self):
		old = self._article(
			published_at=(datetime.now(timezone.utc) - timedelta(hours=200)).isoformat())
		self.assertIsNone(devto_stats.top_performer([old], within_hours=48, min_views=1))

	def test_already_followed_up_post_skipped(self):
		art = self._article(id=7)
		self.assertIsNone(devto_stats.top_performer([art], min_views=1, exclude_ids={7}))

	def test_below_min_views_skipped(self):
		self.assertIsNone(devto_stats.top_performer(
			[self._article(page_views=3)], min_views=40))

	def test_missing_timestamp_is_not_followed_up(self):
		"""A post with no date must not be treated as recent."""
		self.assertIsNone(devto_stats.top_performer(
			[self._article(published_at="")], min_views=1))

	def test_empty_list_returns_none(self):
		self.assertIsNone(devto_stats.top_performer([], min_views=1))

	def test_winning_tags_average_rather_than_sum(self):
		arts = [
			{"tags": ["hit"], "page_views": 1000, "reactions": 0, "comments": 0},
			{"tags": ["meh"], "page_views": 10, "reactions": 0, "comments": 0},
			{"tags": ["meh"], "page_views": 10, "reactions": 0, "comments": 0},
			{"tags": ["meh"], "page_views": 10, "reactions": 0, "comments": 0},
		]
		self.assertEqual(devto_stats.winning_tags(arts)[0], "hit")

	def test_followup_records_parent_so_it_is_not_mined_twice(self):
		status = {}
		_record_publish(status, {
			"title": "Deeper Into Postgres Index Bloat",
			"_source": {}, "_followup_of": 42, "_followup_title": "old",
		})
		self.assertIn(42, status["article_history"]["followed_up_ids"])

	def test_stats_failure_does_not_break_the_cycle(self):
		"""A dev.to outage must fall through to the normal trending path."""
		original = devto_stats.fetch_published
		devto_stats.fetch_published = lambda *a, **k: []
		try:
			self.assertIsNone(_followup_target({}, "key"))
		finally:
			devto_stats.fetch_published = original

	def test_followup_disabled_by_config(self):
		original = articles_module._FOLLOWUP_OVERRIDE
		articles_module._FOLLOWUP_OVERRIDE = False
		try:
			self.assertIsNone(_followup_target({}, "key"))
		finally:
			articles_module._FOLLOWUP_OVERRIDE = original


class TestFollowUpContent(unittest.TestCase):
	"""A sequel must be distinguishable from its parent and link back to it."""

	def test_repeated_parent_title_detected(self):
		self.assertTrue(_titles_overlap(
			"The Postgres Index That Made Queries Slower",
			"The Postgres Index That Made Queries Slower"))

	def test_deeper_angle_on_same_subject_allowed(self):
		self.assertFalse(_titles_overlap(
			"What Index Bloat Does To Your Autovacuum Budget",
			"The Postgres Index That Made Queries Slower"))

	def test_backlink_added_when_model_omits_it(self):
		article = {"body_markdown": "Opening paragraph.\n\n## First Section\n\nBody."}
		out = _ensure_backlink(article, {"title": "Earlier Post", "url": "https://x.dev/1"})
		self.assertIn("https://x.dev/1", out["body_markdown"])
		# It must read as context near the top, not as a trailing footnote.
		self.assertLess(out["body_markdown"].index("https://x.dev/1"),
						out["body_markdown"].index("## First Section"))

	def test_existing_backlink_not_duplicated(self):
		body = "Intro linking [earlier](https://x.dev/1) already.\n\n## S\n\nBody."
		out = _ensure_backlink({"body_markdown": body},
							   {"title": "Earlier", "url": "https://x.dev/1"})
		self.assertEqual(out["body_markdown"].count("https://x.dev/1"), 1)

	def test_backlink_skipped_without_url(self):
		body = "Intro.\n\n## S\n\nBody."
		out = _ensure_backlink({"body_markdown": body}, {"title": "t", "url": ""})
		self.assertEqual(out["body_markdown"], body)


class TestFollowUpOverrides(unittest.TestCase):
	"""Owner commands must be able to force or skip a follow-up."""

	def setUp(self):
		self._orig = devto_stats.fetch_published
		self._recent = datetime.now(timezone.utc).isoformat()

	def tearDown(self):
		devto_stats.fetch_published = self._orig

	def _stub(self, views):
		devto_stats.fetch_published = lambda *a, **k: [{
			"id": 9, "title": "A Quiet Post About Postgres Vacuum", "url": "u",
			"tags": ["python"], "page_views": views, "reactions": 0, "comments": 0,
			"published_at": self._recent, "description": "d",
		}]

	def test_skip_followup_command_forces_fresh_source(self):
		self._stub(9999)
		status = {"_overrides": {"skip_followup": 1}}
		self.assertIsNone(_followup_target(status, "key"))

	def test_force_followup_bypasses_view_threshold(self):
		"""A post below followup_min_views is eligible when forced."""
		self._stub(3)
		self.assertIsNone(_followup_target({}, "key"), "unforced: below threshold")
		target = _followup_target({"_overrides": {"force_followup": 1}}, "key")
		self.assertIsNotNone(target, "forced: threshold must be bypassed")
		self.assertEqual(target["id"], 9)

	def test_force_followup_still_respects_already_followed_up(self):
		"""Forcing must not produce the same sequel twice."""
		self._stub(3)
		status = {
			"_overrides": {"force_followup": 1},
			"article_history": {"followed_up_ids": [9]},
		}
		self.assertIsNone(_followup_target(status, "key"))

	def test_stats_recorded_even_when_no_followup_is_written(self):
		"""Reach numbers are the point of the loop; record them regardless."""
		self._stub(3)
		status = {}
		_followup_target(status, "key")
		self.assertEqual(status["article_stats"]["best_views"], 3)


class TestEvolutionSandbox(unittest.TestCase):
	"""The sandbox is the only thing between an LLM and this repo's source."""

	def test_workflow_directory_is_never_writable(self):
		self.assertFalse(_evo_is_safe(".github/workflows/evolve.yml"))

	def test_git_directory_is_never_writable(self):
		self.assertFalse(_evo_is_safe(".git/config"))

	def test_path_traversal_rejected(self):
		self.assertFalse(_evo_is_safe("bot/../../../etc/passwd"))

	def test_unlisted_toplevel_path_rejected(self):
		self.assertFalse(_evo_is_safe("setup.py"))

	def test_allowed_module_path_accepted(self):
		self.assertTrue(_evo_is_safe("bot/earning/articles.py"))

	def test_protected_orchestrator_files_are_not_written(self):
		"""A model that proposes rewriting llm.py or main.py must be ignored."""
		for target in ("bot/main.py", "bot/llm.py", "bot/status.py",
					   "bot/commands.py", "bot/evolution.py", "bot/git_utils.py"):
			applied = _evo_apply_changes(
				[{"file": target, "content": "x = 1", "reason": "test"}]
			)
			self.assertEqual(applied, [], f"{target} must be protected")

	def test_syntactically_invalid_python_is_not_written(self):
		applied = _evo_apply_changes(
			[{"file": "bot/earning/_sandbox_probe.py",
			  "content": "def broken( syntax error", "reason": "test"}]
		)
		self.assertEqual(applied, [])
		self.assertFalse(Path("bot/earning/_sandbox_probe.py").exists())

	def test_change_count_is_capped_by_config(self):
		changes = [
			{"file": f"docs/_probe_{i}.md", "content": "x", "reason": "r"}
			for i in range(5)
		]
		try:
			applied = _evo_apply_changes(changes, max_changes=2)
			self.assertEqual(len(applied), 2)
		finally:
			for i in range(5):
				Path(f"docs/_probe_{i}.md").unlink(missing_ok=True)

	def test_config_cannot_raise_the_hard_ceiling(self):
		"""max_changes may lower MAX_CHANGES but never exceed it."""
		changes = [
			{"file": f"docs/_probe_{i}.md", "content": "x", "reason": "r"}
			for i in range(10)
		]
		try:
			applied = _evo_apply_changes(changes, max_changes=99)
			self.assertLessEqual(len(applied), evolution_module.MAX_CHANGES)
		finally:
			for i in range(10):
				Path(f"docs/_probe_{i}.md").unlink(missing_ok=True)


class TestEvolutionRestore(unittest.TestCase):
	"""
	Regression: a failed repair used to leave a truncated module on disk.

	Every fix attempt took its own backup, so the newest .bak was a broken
	fix, and _restore_backup restored that instead of the pre-cycle original.
	One real cycle shrank articles.py from 42KB to 1.6KB and code_techs.py to
	427 bytes; all four earning modules then crashed on import.
	"""

	def setUp(self):
		self.target = Path("bot/earning/_restore_probe.py")
		self.target.write_text("ORIGINAL = 1\n", encoding="utf-8")
		self.addCleanup(self.target.unlink)

	def test_restore_prefers_the_recorded_pre_cycle_backup(self):
		original = evolution_module._backup(str(self.target))
		self.assertIsNotNone(original)
		self.addCleanup(Path(original).unlink, True)

		# A later, broken "fix" snapshot -- newer on disk than the original.
		broken = evolution_module._backup(str(self.target))
		Path(broken).write_text("TRUNCATED = 1\n", encoding="utf-8")
		self.addCleanup(Path(broken).unlink, True)
		os.utime(broken, (time.time() + 10, time.time() + 10))

		self.target.write_text("TRUNCATED = 1\n", encoding="utf-8")
		evolution_module._restore_backup(str(self.target), original)
		self.assertEqual(self.target.read_text(encoding="utf-8"), "ORIGINAL = 1\n")

	def test_apply_changes_records_the_backup_it_took(self):
		applied = _evo_apply_changes(
			[{"file": "bot/earning/_restore_probe.py",
			  "content": "REPLACED = 1", "reason": "probe"}]
		)
		self.assertEqual(len(applied), 1)
		backup = applied[0].get("_backup")
		self.assertTrue(backup and Path(backup).exists())
		self.addCleanup(Path(backup).unlink, True)
		self.assertEqual(Path(backup).read_text(encoding="utf-8"), "ORIGINAL = 1\n")


class TestEvolutionGate(unittest.TestCase):
	"""Evolution is opt-in: absence of config must mean off, never on."""

	def test_disabled_by_default_when_config_missing(self):
		self.assertFalse(evolution_module.enabled({}))

	def test_explicit_false_disables(self):
		self.assertFalse(evolution_module.enabled({"enabled": False}))

	def test_explicit_true_enables(self):
		self.assertTrue(evolution_module.enabled({"enabled": True}))

	def test_branch_name_is_unique_and_git_legal(self):
		name = evolution_module._branch_name("1.2.3", "evolve")
		self.assertTrue(name.startswith("evolve/1.2.3-"))
		self.assertNotIn(" ", name)
		self.assertNotIn("~", name)

	def test_branch_name_sanitizes_hostile_version(self):
		name = evolution_module._branch_name("1.0 ../evil~", "evolve")
		for bad in (" ", "..", "~"):
			self.assertNotIn(bad, name.split("/", 1)[1])


class TestJsonParsing(unittest.TestCase):
	"""Truncated-plan recovery: the model hitting max_tokens must not cost a cycle."""

	def _plan(self):
		return {
			"version": "1.35.1",
			"summary": "fix the parse failure",
			"suggestions": [{"title": "a"}, {"title": "b"}],
			"changes": [
				{"file": "bot/earning/x.py", "content": "print('hi')", "reason": "r1"},
				{"file": "bot/earning/y.py", "content": "z" * 400, "reason": "r2"},
			],
		}

	def test_parses_plain_and_fenced(self):
		plan = self._plan()
		raw  = json.dumps(plan)
		self.assertEqual(llm_module.parse_json(raw), plan)
		self.assertEqual(llm_module.parse_json("```json" + chr(10) + raw + chr(10) + "```"), plan)

	def test_parses_object_wrapped_in_prose(self):
		raw = "Here is the plan:" + chr(10) + json.dumps(self._plan())
		self.assertEqual(llm_module.parse_json(raw)["version"], "1.35.1")

	def test_recovers_complete_changes_from_truncated_response(self):
		plan = self._plan()
		raw  = json.dumps(plan)
		# Cut mid-string inside the SECOND change's content.
		cut  = raw.index("z" * 20) + 100
		got  = llm_module.parse_json(raw[:cut])
		# The complete first change survives; the half-written one is dropped.
		self.assertEqual(got["changes"], [plan["changes"][0]])
		self.assertEqual(got["suggestions"], plan["suggestions"])
		self.assertEqual(got["version"], "1.35.1")

	def test_recovers_scalars_when_first_change_is_cut(self):
		plan = self._plan()
		raw  = json.dumps(plan)
		got  = llm_module.parse_json(raw[:raw.index("print(") + 3])
		self.assertEqual(got.get("changes", []), [])
		self.assertEqual(got["summary"], "fix the parse failure")

	def test_recovers_complete_suggestions_only(self):
		plan = self._plan()
		raw  = json.dumps(plan)
		got  = llm_module.parse_json(raw[:raw.index('"title": "b"') + 8])
		self.assertEqual(got["suggestions"], [plan["suggestions"][0]])

	def test_rejects_non_dict_and_garbage(self):
		for bad in ("[1,2,3]", "not json at all", "", "{", '{"a":'):
			with self.assertRaises(ValueError):
				llm_module.parse_json(bad)

	def test_recovers_leading_scalar_before_cut(self):
		# Cut inside the second value: the first complete pair still survives.
		got = llm_module.parse_json('{"version": "1.0.0", "summary": "cut off here')
		self.assertEqual(got["version"], "1.0.0")

	def test_truncation_error_names_max_tokens(self):
		# Cut before any pair completes -- nothing to salvage, so it must raise,
		# and the message must point at max_tokens rather than a bad prompt.
		with self.assertRaises(ValueError) as ctx:
			llm_module.parse_json('{"version": "1.0.0')
		self.assertIn("max_tokens", str(ctx.exception))

	def test_evolution_plan_budget_exceeds_legacy_6k(self):
		# The schema asks for COMPLETE contents of up to MAX_CHANGES files;
		# 6k tokens could not hold that, which is what caused the cut-off.
		self.assertGreaterEqual(evolution_module._MAX_PLAN_TOKENS, 32_000)
		self.assertGreaterEqual(evolution_module._MAX_FIX_TOKENS, 16_000)


class TestCtfBountyResearch(unittest.TestCase):
	"""CTF research ranks what a newcomer can enter and never claims a payout."""

	NOW = None

	def setUp(self):
		from datetime import datetime, timezone
		import bot.earning.ctf_bounty as C
		self.C = C
		self.now = datetime(2026, 10, 29, 0, 0, tzinfo=timezone.utc)
		self.cfg = dict(C._DEFAULTS)

	def _raw(self, **over):
		raw = {
			"id": 1, "title": "Sample CTF", "url": "https://ctf.example/",
			"ctftime_url": "https://ctftime.org/event/1/", "format": "Jeopardy",
			"onsite": False, "restrictions": "Open", "prizes": "TBD",
			"start": "2026-11-02T00:00:00+00:00", "finish": "2026-11-03T00:00:00+00:00",
			"weight": 0.0, "participants": 0, "description": "",
		}
		raw.update(over)
		return raw

	def _row(self, **over):
		return self.C.build_event(self._raw(**over), self.cfg, self.now)

	def test_unannounced_prize_is_not_a_prize(self):
		for text in ("TBD", "", "None", "Certificates and swag", "To be announced!"):
			self.assertFalse(self._row(prizes=text)["pays"], text)

	def test_stated_cash_prize_is_a_prize(self):
		for text in ("USD 2,500 Guaranteed Cash Prize Pool", "1st: 300 USD + a licence", "1st Place: 25$"):
			self.assertTrue(self._row(prizes=text)["pays"], text)

	def test_crypto_needs_the_prize_text_to_say_so(self):
		self.assertTrue(self._row(prizes="1st: 500 USDT")["crypto"])
		# A blockchain-themed CTF with a cash prize is not a crypto payout.
		row = self._row(prizes="$500", title="Blockchain CTF")
		self.assertTrue(row["pays"])
		self.assertFalse(row["crypto"])

	def test_onsite_restricted_and_finished_events_are_dropped(self):
		self.assertIsNone(self._row(onsite=True))
		self.assertIsNone(self._row(restrictions="Prequalified"))
		self.assertIsNone(self._row(finish="2026-10-28T00:00:00+00:00"))

	def test_running_event_is_kept_and_marked_live(self):
		row = self._row(start="2026-10-28T00:00:00+00:00", finish="2026-10-30T00:00:00+00:00")
		self.assertTrue(row["live"])

	def test_payout_terms_are_never_claimed(self):
		self.assertEqual(self._row(prizes="$500")["kyc"], "not published")

	def test_a_stated_prize_outranks_a_beginner_event_with_none(self):
		paying = self._raw(id=1, prizes="$500")
		beginner = self._raw(id=2, description="A beginner friendly CTF")
		rows = self.C.build_events([beginner, paying], self.cfg, self.now)
		self.assertEqual([r["id"] for r in rows], [1, 2])

	def test_unreadable_feed_keeps_the_last_good_list(self):
		status = {"ctf_bounty": {"events": [{"id": 9}], "last_refresh_at": "2000-01-01T00:00:00+00:00"}}
		original = self.C.fetch_events
		self.C.fetch_events = lambda cfg, now: None
		try:
			actions = self.C.run(None, status)
		finally:
			self.C.fetch_events = original
		self.assertFalse(actions[0]["success"])
		self.assertEqual(status["ctf_bounty"]["events"], [{"id": 9}])
		self.assertEqual(status["ctf_bounty"]["last_reason"], "fetch_failed")

	def test_never_reports_money(self):
		original = self.C.fetch_events
		self.C.fetch_events = lambda cfg, now: [self._raw(prizes="$500")]
		try:
			actions = self.C.run(None, {})
		finally:
			self.C.fetch_events = original
		self.assertEqual(actions[0]["estimated_usd"], 0.0)

	def test_fresh_list_is_not_refetched_within_the_interval(self):
		from datetime import datetime, timezone
		status = {"ctf_bounty": {"last_refresh_at": datetime.now(timezone.utc).isoformat()}}
		original = self.C.fetch_events
		self.C.fetch_events = lambda cfg, now: self.fail("fetched inside the refresh interval")
		try:
			self.assertEqual(self.C.run(None, status), [])
		finally:
			self.C.fetch_events = original


class TestStampFirstSeen(unittest.TestCase):
	"""Research and Leads say when an item was first listed, not when it was last refreshed."""

	def _stamp(self, items, previous, key="id"):
		from datetime import datetime, timezone
		from bot.earning._shared import stamp_first_seen
		now = datetime(2026, 11, 4, 12, 0, tzinfo=timezone.utc)
		return stamp_first_seen(items, previous, key, now), now.isoformat()

	def test_new_item_is_stamped_now(self):
		out, now = self._stamp([{"id": 1}], [])
		self.assertEqual(out[0]["discovered_at"], now)

	def test_known_item_keeps_its_first_seen_time(self):
		out, now = self._stamp(
			[{"id": 1}, {"id": 2}],
			[{"id": 1, "discovered_at": "2026-11-01T00:00:00+00:00"}],
		)
		self.assertEqual(out[0]["discovered_at"], "2026-11-01T00:00:00+00:00")
		self.assertEqual(out[1]["discovered_at"], now)

	def test_does_not_mutate_the_input(self):
		items = [{"id": 1}]
		self._stamp(items, [])
		self.assertNotIn("discovered_at", items[0])

	def test_item_without_a_key_is_stamped_now_each_time(self):
		out, now = self._stamp([{"name": ""}], [{"name": "", "discovered_at": "2026-11-01T00:00:00+00:00"}], key="name")
		self.assertEqual(out[0]["discovered_at"], now)

	def test_bad_input_never_raises(self):
		for items, previous in ((None, None), ("x", 3), ([None, 5], [None, "y"])):
			self._stamp(items, previous)

	def test_ctf_refresh_carries_the_stamp_over(self):
		from datetime import datetime, timedelta, timezone
		from bot.earning import ctf_bounty
		# Relative to now, so the event never ages into "over" and drops out of
		# the list, which would let this test pass while checking nothing.
		start = datetime.now(timezone.utc) + timedelta(days=3)
		raw = [{"id": 7, "title": "T", "url": "https://x", "ctftime_url": "https://y",
				"start": start.isoformat(), "finish": (start + timedelta(days=1)).isoformat(),
				"format": "Jeopardy", "onsite": False, "restrictions": "Open", "prizes": "$100"}]
		status = {"ctf_bounty": {"events": [{"id": 7, "discovered_at": "2026-11-01T00:00:00+00:00"}]}}
		with mock.patch.object(ctf_bounty, "fetch_events", return_value=raw):
			ctf_bounty.run(None, status)
		events = status["ctf_bounty"]["events"]
		self.assertEqual(len(events), 1)
		self.assertEqual(events[0]["discovered_at"], "2026-11-01T00:00:00+00:00")


if __name__ == "__main__":
	unittest.main()


class TestSharedPrimitives(unittest.TestCase):
	"""The consolidated helpers every earning module now shares.

    Each module used to carry its own copy and the copies had drifted. These
    lock in the stronger behaviour so a future edit cannot quietly regress the
    module that previously had the weaker version.
    """

	def test_parses_rfc822_rss_dates(self):
		# code_techs' old _parse_dt returned None here, so Reddit/HN RSS
		# pubDates were silently unparseable in that module.
		parsed = shared.parse_dt("Wed, 27 Aug 2026 10:30:00 GMT")
		self.assertIsNotNone(parsed)
		self.assertEqual(parsed.year, 2026)
		self.assertIsNotNone(parsed.tzinfo)

	def test_parses_iso_and_assumes_utc_when_naive(self):
		self.assertEqual(shared.parse_dt("2026-08-27T10:30:00Z").hour, 10)
		self.assertEqual(shared.parse_dt("2026-08-27T10:30:00").tzinfo, timezone.utc)

	def test_parse_dt_returns_none_on_junk(self):
		for junk in ("", None, "not-a-date", 0):
			self.assertIsNone(shared.parse_dt(junk), junk)

	def test_strip_html_decodes_entities_not_just_tags(self):
		# HN serves "$120-160/hr" as "$120-160&#x2F;hr". strip_html used to
		# replace entities with a space, so a rate a human typed came out as
		# "$120-160 hr" and was unrecognisable as a price. Numeric entities
		# were never matched at all. This assertion moved here when the HN
		# hiring fetcher was deleted -- the fix is shared, so it outlives the
		# one caller that exposed it.
		self.assertIn("$120-160/hr", shared.strip_html("<p>$120-160&#x2F;hr</p>"))
		self.assertIn("a&b", shared.strip_html("a&amp;b"))

	def test_strip_html_drops_script_bodies(self):
		# code_techs' old _strip_html removed the tags but kept the JS source,
		# so script text reached the LLM as if it were post prose.
		out = shared.strip_html("<p>real</p><script>var x = 1;</script><p>text</p>")
		self.assertIn("real", out)
		self.assertIn("text", out)
		self.assertNotIn("var x", out)

	def test_load_config_fills_defaults_and_survives_missing_file(self):
		original = shared.CONFIG_FILE
		shared.CONFIG_FILE = Path("does/not/exist.json")
		try:
			cfg = shared.load_config("articles", {"min_words": 700})
			self.assertEqual(cfg["min_words"], 700)
		finally:
			shared.CONFIG_FILE = original

	def test_load_config_reads_live_file_not_import_time_snapshot(self):
		cfg = shared.load_config("articles", {"min_words": 1})
		self.assertEqual(cfg["min_words"], 700)

	def test_hours_until_due_respects_the_named_key(self):
		recent = datetime.now(timezone.utc).isoformat()
		self.assertGreater(shared.hours_until_due({"a": recent}, "a", 168), 0)
		# A stamp under a different key must not block this cadence.
		self.assertEqual(shared.hours_until_due({"b": recent}, "a", 168), 0.0)

	def test_bounded_append_dedupes_and_trims_to_newest(self):
		entries = []
		for value in ("a", "b", "a", "c"):
			shared.bounded_append(entries, value, limit=2)
		self.assertEqual(entries, ["b", "c"])

	def test_bounded_append_ignores_empty_values(self):
		entries = ["a"]
		shared.bounded_append(entries, "", limit=5)
		self.assertEqual(entries, ["a"])


class TestArticleConfigIsReadAtCallTime(unittest.TestCase):
	"""Config edits must take effect without reimporting the module."""

	def test_title_gate_honours_injected_config(self):
		title = "Postgres: The Index That Slowed Us Down"
		self.assertEqual(_title_problems(title), [])
		tight = dict(articles_module._DEFAULTS, title_max_chars=10)
		self.assertTrue(any("too long" in p for p in _title_problems(title, tight)))

	def test_format_gate_honours_injected_config(self):
		body = "## One\n\n" + ("word " * 50)
		self.assertTrue(any("too short" in p for p in _format_problems(body)))
		loose = dict(articles_module._DEFAULTS, min_words=10)
		self.assertFalse(any("too short" in p for p in _format_problems(body, loose)))


class TestDevtoModuleIsThePublicSeam(unittest.TestCase):
	"""articles and newsletter must share one dev.to gate, via a public API."""

	def test_both_modules_use_the_same_gate_objects(self):
		self.assertIs(articles_module.devto, devto_module)
		self.assertIs(newsletter_module.devto, devto_module)

	def test_shared_gates_are_public_names(self):
		for name in ("publish", "normalize", "tone_problems",
					 "fabrication_problems", "strip_fabricated_tables"):
			self.assertTrue(hasattr(devto_module, name), name)

	def test_articles_no_longer_owns_the_moved_gates(self):
		# They live in devto now; a stale copy left behind is exactly the drift
		# this split exists to prevent.
		for name in ("_publish_to_devto", "_normalize", "_tone_problems"):
			self.assertFalse(hasattr(articles_module, name), name)


def _morning_clock():
	"""01:00 UTC, i.e. 10:00 in the default UTC+9 window."""
	from datetime import datetime, timezone
	return datetime(2026, 10, 29, 1, 0, tzinfo=timezone.utc)



class TestRejectReasonIsRecorded(unittest.TestCase):
	"""A cycle that publishes nothing must say which gate stopped it.

	Every rejection path used to return a bare None, and run() reported them all
	as "no fresh trending source or LLM available" -- which named sourcing even
	when the source pool was full and the real cause was a gate or the LLM.
	"""

	def setUp(self):
		import bot.earning.articles as A
		self.A = A
		self._picked = A._pick_source
		self._target = A._followup_target
		self._clock = A._clock
		A._followup_target = lambda status, key: None
		A._clock = _morning_clock
		os.environ["DEV_TO_API_KEY"] = "test-key"

	def tearDown(self):
		self.A._pick_source = self._picked
		self.A._followup_target = self._target
		self.A._clock = self._clock
		os.environ.pop("DEV_TO_API_KEY", None)

	def test_missing_llm_is_not_reported_as_a_sourcing_failure(self):
		status = {}
		result = self.A.run(None, status)[0]
		self.assertEqual(result["reject_code"], "no_llm")
		self.assertNotIn("trending", result["error"])

	def test_empty_source_pool_reports_no_source(self):
		self.A._pick_source = lambda status: None

		class LLM:
			def complete_json_for_role(self, *a, **k):
				return {"title": "t", "body_markdown": "b"}

		result = self.A.run(LLM(), {})[0]
		self.assertEqual(result["reject_code"], "no_source")

	def test_llm_failure_is_distinguished_from_an_empty_draft(self):
		self.A._pick_source = lambda status: {
			"url": "https://ex.com/a", "title": "T", "summary": "s", "source": "hn"}

		class Boom:
			def complete_json_for_role(self, *a, **k):
				raise RuntimeError("429 rate limited")

		class Empty:
			def complete_json_for_role(self, *a, **k):
				return {}

		self.assertEqual(self.A.run(Boom(), {})[0]["reject_code"], "llm_error")
		self.assertEqual(self.A.run(Empty(), {})[0]["reject_code"], "empty_draft")

	def test_rejects_accumulate_so_a_costly_gate_becomes_visible(self):
		self.A._pick_source = lambda status: None

		class LLM:
			def complete_json_for_role(self, *a, **k):
				return {"title": "t", "body_markdown": "b"}

		status = {}
		for _ in range(3):
			self.A.run(LLM(), status)
		rec = status["article_rejects"]
		self.assertEqual(rec["total"], 3)
		self.assertEqual(rec["counts"]["no_source"], 3)
		self.assertEqual(rec["last_reason"], "no_source")

	def test_every_reject_code_has_human_readable_text(self):
		for code in self.A._REJECTS:
			self.assertTrue(self.A._REJECTS[code].strip())


class TestForceArticlesHonoursItsCount(unittest.TestCase):
	"""`force articles N` must publish N, not silently publish one.

	commands.py parses and clamps N to 1-5 and logs the number, but run() read
	the override only as a truthy cap-bypass flag and always published a single
	article. The owner's count was accepted, logged, and then discarded.
	"""

	def setUp(self):
		import bot.earning.articles as A
		self.A = A
		self._saved = (A._generate_article, A._record_publish, A._refresh_stats,
					   A.devto.publish, A._clock)
		A._clock = _morning_clock
		os.environ["DEV_TO_API_KEY"] = "test-key"
		self.published = []

		def fake_generate(llm, status):
			return {"title": f"T{len(self.published)}",
					"body_markdown": "b", "tags": [], "_source": {}}

		def fake_publish(article, key):
			self.published.append(article["title"])
			return {"platform": "dev.to", "success": True, "estimated_usd": 0.0}

		A._generate_article = fake_generate
		A._record_publish = lambda status, article: None
		A._refresh_stats = lambda status, key: None
		A.devto.publish = fake_publish

	def tearDown(self):
		(self.A._generate_article, self.A._record_publish,
		 self.A._refresh_stats, self.A.devto.publish, self.A._clock) = self._saved
		os.environ.pop("DEV_TO_API_KEY", None)

	def test_force_three_publishes_three(self):
		status = {"_overrides": {"force_articles": 3}}
		results = self.A.run(None, status)
		self.assertEqual(len(self.published), 3)
		self.assertEqual(sum(1 for r in results if r.get("success")), 3)

	def test_unforced_cycle_still_publishes_one(self):
		status = {}
		self.A.run(None, status)
		self.assertEqual(len(self.published), 1)

	def test_evening_cycle_waits_for_the_morning_window(self):
		"""The article goes out in the owner's morning, not whenever a cycle lands."""
		from datetime import datetime, timezone
		# 15:00 UTC is 00:00 the next day at UTC+9: outside 06:00-12:00.
		self.A._clock = lambda: datetime(2026, 10, 29, 15, 0, tzinfo=timezone.utc)
		status = {}
		self.assertEqual(self.A.run(None, status), [])
		self.assertEqual(self.published, [])
		self.assertEqual(status["article_daily"]["window"], "06:00-12:00 UTC+9")

	def test_window_edges_are_start_inclusive_end_exclusive(self):
		cfg = dict(self.A._DEFAULTS)
		self.assertFalse(self.A._in_window(cfg, 5))
		self.assertTrue(self.A._in_window(cfg, 6))
		self.assertTrue(self.A._in_window(cfg, 11))
		self.assertFalse(self.A._in_window(cfg, 12))

	def test_window_can_be_lifted(self):
		cfg = dict(self.A._DEFAULTS, publish_from_hour=0, publish_until_hour=0)
		self.assertTrue(all(self.A._in_window(cfg, h) for h in range(24)))
		self.assertEqual(self.A._window_label(cfg), "any hour")

	def test_force_ignores_the_window(self):
		from datetime import datetime, timezone
		self.A._clock = lambda: datetime(2026, 10, 29, 15, 0, tzinfo=timezone.utc)
		self.A.run(None, {"_overrides": {"force_articles": 1}})
		self.assertEqual(len(self.published), 1)

	def test_one_article_per_local_day_across_utc_midnight(self):
		"""22:00 UTC and 00:00 UTC are both morning at UTC+9 and the same local day."""
		from datetime import datetime, timezone
		status = {}
		self.A._clock = lambda: datetime(2026, 10, 28, 22, 0, tzinfo=timezone.utc)
		self.A.run(None, status)
		self.A._clock = lambda: datetime(2026, 10, 29, 0, 0, tzinfo=timezone.utc)
		self.A.run(None, status)
		self.assertEqual(len(self.published), 1)
		self.assertEqual(status["article_daily"]["date"], "2026-10-29")

	def test_a_failure_partway_stops_the_forced_batch(self):
		"""A dead source mid-batch must not spin the remaining attempts."""
		calls = {"n": 0}

		def flaky(llm, status):
			calls["n"] += 1
			if calls["n"] >= 2:
				return self.A._reject("no_source")
			return {"title": "T", "body_markdown": "b", "tags": [], "_source": {}}

		self.A._generate_article = flaky
		status = {"_overrides": {"force_articles": 4}}
		results = self.A.run(None, status)
		self.assertEqual(len(self.published), 1)
		self.assertTrue(any(r.get("reject_code") == "no_source" for r in results))
		self.assertEqual(calls["n"], 2)


class TestFailedActionsLogTheirReason(unittest.TestCase):
	"""earnings-log.md must not flatten a failure into 'action recorded'."""

	def test_error_text_reaches_the_log(self):
		import tempfile, pathlib
		from bot import dashboard
		original = dashboard._LOG_FILE
		tmp = pathlib.Path(tempfile.mkdtemp()) / "log.md"
		try:
			dashboard._LOG_FILE = tmp
			dashboard.write_log([{
				"platform": "dev.to", "success": False,
				"error": "unverifiable figures in prose",
			}])
			written = tmp.read_text(encoding="utf-8")
		finally:
			dashboard._LOG_FILE = original
		self.assertIn("unverifiable figures in prose", written)
		self.assertNotIn("action recorded", written)

	def test_successful_action_without_detail_still_logs(self):
		import tempfile, pathlib
		from bot import dashboard
		original = dashboard._LOG_FILE
		tmp = pathlib.Path(tempfile.mkdtemp()) / "log.md"
		try:
			dashboard._LOG_FILE = tmp
			dashboard.write_log([{"platform": "x", "success": True}])
			written = tmp.read_text(encoding="utf-8")
		finally:
			dashboard._LOG_FILE = original
		self.assertIn("action recorded", written)


class TestPayoutAddressValidation(unittest.TestCase):
	"""The address is the one irreversible thing this project publishes.

    Money sent to a mistyped address is burned -- there is no support desk and
    no reversal. Solana addresses must base58-decode to exactly a 32-byte public
    key; the legacy Tron checksum check remains pinned for old formats.
    """

	# A deterministic synthetic 32-byte Solana public key for tests.
	REAL = "JBMxGRCR3BbZWVg9isvuLthQLEosf9q8uZTdZpg9aEYD"
	TRON = "TFTNsfyomKrnUutRjBTGVULp19ByW29KbY"

	def test_real_configured_address_is_accepted(self):
		self.assertTrue(payout.valid_solana_address(self.REAL))

	def test_solana_address_must_decode_to_32_bytes(self):
		self.assertFalse(payout.valid_solana_address(self.REAL[:-3]))
		self.assertFalse(payout.valid_solana_address(self.REAL + "1"))
		self.assertFalse(payout.valid_solana_address(self.TRON))

	def test_non_base58_characters_are_rejected(self):
		# 0, O, I and l are excluded from base58 precisely to stop this.
		self.assertFalse(payout.valid_solana_address("0OIl" + self.REAL[4:]))

	def test_empty_and_garbage_rejected(self):
		for bad in ["", "   ", "not-an-address", "0x1234", "T" * 34, "1" * 31]:
			self.assertFalse(payout.valid_solana_address(bad), bad)

	def test_legacy_tron_checksum_still_works(self):
		self.assertTrue(payout.valid_tron_address(self.TRON))
		swapped = self.TRON[:10] + self.TRON[11] + self.TRON[10] + self.TRON[12:]
		self.assertFalse(payout.valid_tron_address(swapped))


class TestKeccakAndEip55(unittest.TestCase):
	"""EIP-55 needs original Keccak-256, not hashlib's SHA3-256.

    NIST changed the padding byte between Keccak's submission and the SHA-3
    standard, so ``hashlib.sha3_256`` produces a different digest and an
    EIP-55 check built on it rejects *every* valid checksummed address. That
    bug was written here first and caught by these vectors before it shipped.
    """

	def test_keccak_matches_known_vectors(self):
		self.assertEqual(
			payout.keccak256(b"").hex(),
			"c5d2460186f7233c927e7db2dcc703c0e500b653ca82273b7bfad8045d85a470")
		self.assertEqual(
			payout.keccak256(b"abc").hex(),
			"4e03657aea45a94fc7d47ba826c8d667c0d1e6e33a64a036ec44f58fa12d6c45")

	def test_keccak_differs_from_stdlib_sha3(self):
		# The whole reason this function exists. If these ever match, the
		# implementation has been "simplified" back into the original bug.
		import hashlib as _h
		self.assertNotEqual(payout.keccak256(b"abc"), _h.sha3_256(b"abc").digest())

	def test_keccak_spans_multiple_blocks(self):
		# One absorb block is 136 bytes; a rate-boundary bug only shows above it.
		self.assertEqual(len(payout.keccak256(b"a" * 200)), 32)
		self.assertEqual(
			payout.keccak256(b"a" * 200),
			payout.keccak256(b"a" * 200))

	def test_official_eip55_vectors_accepted(self):
		for address in [
			"0x5aAeb6053F3E94C9b9A09f33669435E7Ef1BeAed",
			"0xfB6916095ca1df60bB79Ce92cE3Ea74c37c5d359",
			"0xdbF03B407c01E7cD3CBea99509d93f8DDDC8C6FB",
			"0xD1220A0cf47c7B9Be7A2E6BA89F429762e7b9aDb",
		]:
			self.assertTrue(payout.valid_eth_address(address), address)

	def test_broken_eip55_case_rejected(self):
		self.assertFalse(
			payout.valid_eth_address("0x5aAeb6053F3E94C9b9A09f33669435E7Ef1Beaed"))

	def test_uniform_case_address_accepted_without_checksum(self):
		# All-lower carries no checksum, so shape is all there is to check.
		self.assertTrue(
			payout.valid_eth_address("0xdac17f958d2ee523a2206206994597c13d831ec7"))
		self.assertFalse(payout.valid_eth_address("0xdac17f958d2ee523a220"))


class TestPayoutFooter(unittest.TestCase):
	"""The footer is the only automated path from a reader to the wallet."""

	REAL = "JBMxGRCR3BbZWVg9isvuLthQLEosf9q8uZTdZpg9aEYD"

	def _cfg(self, **over):
		cfg = dict(payout.DEFAULTS)
		cfg.update(over)
		return cfg

	def setUp(self):
		self._saved = os.environ.get("SOLANA_WALLET_ADDRESS")
		os.environ["SOLANA_WALLET_ADDRESS"] = self.REAL

	def tearDown(self):
		if self._saved is None:
			os.environ.pop("SOLANA_WALLET_ADDRESS", None)
		else:
			os.environ["SOLANA_WALLET_ADDRESS"] = self._saved

	def test_disabled_by_default_publishes_nothing(self):
		# Ships off: the footer goes out under the owner's byline, so they opt in.
		self.assertFalse(payout.DEFAULTS["enabled"])
		self.assertEqual(payout.footer(self._cfg()), "")

	def test_enabled_footer_carries_the_exact_address(self):
		block = payout.footer(self._cfg(enabled=True))
		self.assertIn(self.REAL, block)
		self.assertIn("## Support this work", block)
		# Fenced, not inline: a renderer that line-wraps inline text turns an
		# address into a mistyped address.
		self.assertIn("\n" + self.REAL + "\n", block)
		self.assertIn("Solana", block)
		self.assertIn("USDC", block)

	def test_invalid_address_omits_footer_entirely(self):
		# Publishing a broken address costs a reader real money, so a bad env
		# value must produce no footer -- never a partial or "best effort" one.
		os.environ["SOLANA_WALLET_ADDRESS"] = "TFTNsfyomKrnUutRjBTGVULp19ByW29KbY"
		self.assertEqual(payout.footer(self._cfg(enabled=True)), "")

	def test_unset_address_omits_footer(self):
		os.environ.pop("SOLANA_WALLET_ADDRESS", None)
		self.assertEqual(payout.footer(self._cfg(enabled=True)), "")

	def test_add_footer_appends_once_not_twice(self):
		article = {"body_markdown": "## Intro\n\nBody text.\n"}
		cfg = self._cfg(enabled=True)
		once = payout.add_footer(dict(article), cfg)
		twice = payout.add_footer(dict(once), cfg)
		self.assertEqual(once["body_markdown"], twice["body_markdown"])
		self.assertEqual(twice["body_markdown"].count("Support this work"), 1)

	def test_add_footer_never_raises(self):
		# A footer is an enhancement. Losing the day's article over it would
		# trade real reach for nothing.
		self.assertIsInstance(payout.add_footer({}, self._cfg(enabled=True)), dict)
		self.assertIsInstance(
			payout.add_footer({"body_markdown": None}, self._cfg(enabled=True)), dict)

	def test_status_snapshot_distinguishes_off_from_unconfigured(self):
		off = payout.status_snapshot(self._cfg(enabled=False))
		self.assertFalse(off["live"])
		self.assertIn("disabled", off["blocked_reason"])

		os.environ.pop("SOLANA_WALLET_ADDRESS", None)
		unset = payout.status_snapshot(self._cfg(enabled=True))
		self.assertFalse(unset["live"])
		self.assertIn("not set", unset["blocked_reason"])

		os.environ["SOLANA_WALLET_ADDRESS"] = "T" + "x" * 33
		bad = payout.status_snapshot(self._cfg(enabled=True))
		self.assertFalse(bad["live"])
		self.assertIn("valid Solana", bad["blocked_reason"])

		os.environ["SOLANA_WALLET_ADDRESS"] = self.REAL
		live = payout.status_snapshot(self._cfg(enabled=True))
		self.assertTrue(live["live"])
		self.assertIsNone(live["blocked_reason"])
		# Masked only. status.json is committed and the dashboard is public.
		self.assertNotIn(self.REAL, str(live))

	def test_snapshot_never_leaks_the_full_address(self):
		live = payout.status_snapshot(self._cfg(enabled=True))
		self.assertEqual(live["address_masked"], "JBMxGR…aEYD")


class TestPayoutRunsAfterQualityGates(unittest.TestCase):
	"""The footer must not be able to help an article pass its own gates.

    It adds a heading and an untagged fence. Attached before the gates, it
    would pad the word count and satisfy structural checks the model's own
    draft failed -- so a too-thin article would publish on boilerplate. This is
    why it is appended inside ``devto.publish`` and not in ``_finalize``.
    """

	REAL = "JBMxGRCR3BbZWVg9isvuLthQLEosf9q8uZTdZpg9aEYD"

	def setUp(self):
		self._saved = os.environ.get("SOLANA_WALLET_ADDRESS")
		os.environ["SOLANA_WALLET_ADDRESS"] = self.REAL
		self._cfg_on = dict(payout.DEFAULTS)
		self._cfg_on["enabled"] = True

	def tearDown(self):
		if self._saved is None:
			os.environ.pop("SOLANA_WALLET_ADDRESS", None)
		else:
			os.environ["SOLANA_WALLET_ADDRESS"] = self._saved

	def test_gates_judge_the_draft_not_the_footer(self):
		thin = {"body_markdown": "## One\n\n" + "word " * 20}
		before = len(thin["body_markdown"].split())
		withfooter = payout.add_footer(dict(thin), self._cfg_on)
		# The footer does add words...
		self.assertGreater(len(withfooter["body_markdown"].split()), before)
		# ...which is exactly why the gate has to run on the draft. If a future
		# refactor moves the footer into _finalize, this article gets padded
		# toward min_words by boilerplate instead of being rejected.
		problems = articles_module._format_problems(thin["body_markdown"])
		self.assertTrue(any("too short" in p for p in problems))

	def test_publish_attaches_footer_without_mutating_caller(self):
		# devto.publish copies the article before appending, so a failed publish
		# cannot leave a footer on the dict a retry re-sends.
		sent = {}

		class _Resp:
			@staticmethod
			def raise_for_status():
				return None

			@staticmethod
			def json():
				return {"url": "https://dev.to/x/y"}

		def fake_post(url, headers=None, json=None, timeout=None):
			sent["body"] = json["article"]["body_markdown"]
			return _Resp()

		original_post = devto_module.requests.post
		original_config = payout.config
		try:
			devto_module.requests.post = fake_post
			payout.config = lambda: self._cfg_on
			article = {"title": "T", "body_markdown": "## A\n\nprose\n", "tags": ["python"]}
			result = devto_module.publish(article, "key")
			self.assertTrue(result["success"])
			self.assertIn(self.REAL, sent["body"])
			# The caller's dict is untouched.
			self.assertNotIn(self.REAL, article["body_markdown"])
			# Publishing a post still reports no revenue: money is on-chain only.
			self.assertEqual(result["estimated_usd"], 0.0)
		finally:
			devto_module.requests.post = original_post
			payout.config = original_config


class TestPayoutPublicSnapshot(unittest.TestCase):
	"""The dashboard tip box needs the whole address, not the masked one.

    ``status_snapshot`` is a diagnostic and stays masked -- the owner only needs
    to recognise which wallet is configured. The tip box is not a diagnostic:
    a reader cannot pay ``JBMxGR…aEYD``, so publishing the masked form there
    would rebuild the exact structural zero this module closed -- a receive
    path that looks present and cannot receive, failing silently because the
    page still looks finished.
    """

	REAL = "JBMxGRCR3BbZWVg9isvuLthQLEosf9q8uZTdZpg9aEYD"

	def _cfg(self, **over):
		cfg = {"enabled": True, "address_env": "TEST_PAYOUT_ADDR",
			   "heading": "Support this work", "note": "note", "show_network": True}
		cfg.update(over)
		return cfg

	def test_exposes_full_address_when_footer_is_shipping(self):
		with mock.patch.dict(os.environ, {"TEST_PAYOUT_ADDR": self.REAL}):
			snap = payout.public_snapshot(self._cfg())
		self.assertEqual(snap["address"], self.REAL)
		self.assertNotIn("…", snap["address"])
		# The asset label is derived from the balance reader's table, so the tip
		# box cannot name a token the wallet would report as $0.00. Asserted
		# against that table rather than a frozen string.
		self.assertEqual(snap["asset"], payout.accepted_assets(snap["network"]))
		self.assertIn("USDT", snap["asset"])
		self.assertIn("USDC", snap["asset"])
		self.assertIn("Solana", snap["network"])

	def test_empty_when_disabled(self):
		"""Never advertise a path the articles are not publishing."""
		with mock.patch.dict(os.environ, {"TEST_PAYOUT_ADDR": self.REAL}):
			self.assertEqual(payout.public_snapshot(self._cfg(enabled=False)), {})

	def test_empty_when_address_invalid(self):
		"""A broken address omits the tip box for the same reason it omits the
        footer: a post with no ask earns nothing, but a bad address costs a
        reader real money.
        """
		with mock.patch.dict(os.environ, {"TEST_PAYOUT_ADDR": "TFTNsfyomKrnUutRjBTGVULp19ByW29KbY"}):
			self.assertEqual(payout.public_snapshot(self._cfg()), {})

	def test_empty_when_address_unset(self):
		with mock.patch.dict(os.environ, {"TEST_PAYOUT_ADDR": ""}):
			self.assertEqual(payout.public_snapshot(self._cfg()), {})

	def test_agrees_with_footer_on_whether_path_is_live(self):
		"""The two surfaces must never disagree. If one publishes the address,
        so does the other; if one omits it, so does the other.
        """
		for env, enabled in ((self.REAL, True), (self.REAL, False),
							 ("", True), ("garbage", True)):
			with mock.patch.dict(os.environ, {"TEST_PAYOUT_ADDR": env}):
				cfg = self._cfg(enabled=enabled)
				self.assertEqual(
					bool(payout.footer(cfg)), bool(payout.public_snapshot(cfg)),
					f"footer and tip box disagree for env={env!r} enabled={enabled}")


class TestPublicAddressSurvivesRedaction(unittest.TestCase):
	"""``_secret_names`` matches any env var containing "WALLET".

    That is right everywhere else -- a receive address has no business in a log
    line or a research note -- but it also catches ``SOLANA_WALLET_ADDRESS``, so
    the tip box would publish ``[redacted]``. This was a real bug found before
    shipping: the dashboard renders a finished-looking tip box that cannot take
    a tip. These tests pin the narrow exemption and, more importantly, that it
    stays narrow.
    """

	REAL = "JBMxGRCR3BbZWVg9isvuLthQLEosf9q8uZTdZpg9aEYD"
	FAKE_KEY = "sk-ant-secretkeyvalue0123456789"

	def _sanitize(self, status):
		env = {"SOLANA_WALLET_ADDRESS": self.REAL, "ANTHROPIC_API_KEY": self.FAKE_KEY}
		with mock.patch.dict(os.environ, env):
			return status_mod.sanitize_for_git(status)

	def test_tip_address_is_published_whole(self):
		out = self._sanitize({"payout_public": {"address": self.REAL,
												"network": "Solana (SPL)"}})
		self.assertEqual(out["payout_public"]["address"], self.REAL)

	def test_address_elsewhere_is_still_redacted(self):
		"""The exemption is one field, not the address globally."""
		out = self._sanitize({
			"payout_public": {"address": self.REAL},
			"errors": [f"failed for {self.REAL}"],
			"suggestions": [{"text": f"send to {self.REAL}"}],
		})
		self.assertEqual(out["payout_public"]["address"], self.REAL)
		self.assertNotIn(self.REAL, out["errors"][0])
		self.assertNotIn(self.REAL, out["suggestions"][0]["text"])

	def test_api_keys_are_still_redacted(self):
		out = self._sanitize({
			"payout_public": {"address": self.REAL},
			"note": f"key={self.FAKE_KEY}",
		})
		self.assertNotIn(self.FAKE_KEY, out["note"])

	def test_no_tip_field_means_nothing_restored(self):
		"""With no tip box, the address gets no special treatment anywhere."""
		out = self._sanitize({"note": f"addr {self.REAL}"})
		self.assertNotIn("payout_public", out)
		self.assertNotIn(self.REAL, out["note"])

	def test_masked_diagnostic_is_left_alone(self):
		out = self._sanitize({"payout": {"address_masked": "JBMxGR…aEYD",
										 "live": True}})
		self.assertEqual(out["payout"]["address_masked"], "JBMxGR…aEYD")


class TestAttribution(unittest.TestCase):
	"""Attribution must never invent revenue.

    The wallet decides whether money arrived; this module only writes down what
    was published when it did. A TRC-20 transfer carries no memo, so the record
    is correlation and is labelled as such -- claiming per-post attribution
    would be the fabrication this project has already deleted twice.
    """

	def _status(self, received=0.0):
		return {
			"wallet": {"last_received_usd": received,
					   "last_received_at": "2026-09-04T10:00:00+00:00",
					   "network": "TRC-20"},
			"article_stats": {"count": 10, "total_views": 1838,
							  "best_title": "Nitter alternatives",
							  "best_url": "https://dev.to/x", "best_views": 1562,
							  "winning_tags": ["twitter", "privacy"]},
			"article_interest": {"best_archetype": "problem-workaround"},
			"payout": {"network": "TRC-20 (Tron)"},
		}

	def test_no_record_without_money(self):
		"""The common case: nothing arrived, so nothing is claimed."""
		status = self._status(received=0.0)
		self.assertIsNone(attribution.record_receipt(status))
		self.assertNotIn("attribution", status)

	def test_negative_or_missing_amount_records_nothing(self):
		for amount in (0.0, -5.0, None):
			status = self._status()
			status["wallet"]["last_received_usd"] = amount
			self.assertIsNone(attribution.record_receipt(status))

	def test_records_context_on_real_receipt(self):
		status = self._status(received=2.5)
		rec = attribution.record_receipt(status)
		self.assertEqual(rec["amount_usd"], 2.5)
		self.assertEqual(rec["context"]["best_archetype"], "problem-workaround")
		self.assertEqual(rec["context"]["posts_live"], 10)

	def test_confidence_is_never_better_than_correlated(self):
		"""No memo exists on-chain, so nothing here may claim proof."""
		status = self._status(received=1.0)
		rec = attribution.record_receipt(status)
		self.assertEqual(rec["confidence"], "correlated")
		self.assertIn("not proof", status["attribution"]["note"])

	def test_amount_comes_from_the_wallet_not_a_guess(self):
		status = self._status(received=7.125)
		attribution.record_receipt(status)
		self.assertEqual(status["attribution"]["total_attributed_usd"], 7.125)

	def test_totals_accumulate_across_receipts(self):
		status = self._status(received=1.0)
		attribution.record_receipt(status)
		status["wallet"]["last_received_usd"] = 3.0
		attribution.record_receipt(status)
		book = status["attribution"]
		self.assertEqual(book["receipt_count"], 2)
		self.assertEqual(book["total_attributed_usd"], 4.0)
		self.assertEqual(book["by_archetype"][0]["count"], 2)
		self.assertEqual(book["by_archetype"][0]["usd"], 4.0)

	def test_sample_size_travels_with_every_total(self):
		"""One receipt is not a trend; count is the only thing that says so."""
		status = self._status(received=5.0)
		attribution.record_receipt(status)
		for row in status["attribution"]["by_archetype"]:
			self.assertIn("count", row)
		for row in status["attribution"]["by_tag"]:
			self.assertIn("count", row)

	def test_history_is_bounded(self):
		status = self._status(received=1.0)
		with mock.patch.object(attribution, "config",
							   lambda: {"enabled": True, "history_limit": 3}):
			for _ in range(6):
				attribution.record_receipt(status)
		self.assertEqual(len(status["attribution"]["receipts"]), 3)

	def test_survives_missing_reach_data(self):
		"""A receipt during a dev.to outage is still recorded, with less around it."""
		status = {"wallet": {"last_received_usd": 1.0}}
		rec = attribution.record_receipt(status)
		self.assertIsNotNone(rec)
		self.assertEqual(rec["context"]["posts_live"], 0)
		self.assertIsNone(rec["context"]["best_archetype"])

	def test_never_raises_on_malformed_status(self):
		"""Bookkeeping must not be able to take down a cycle."""
		self.assertIsNone(attribution.record_receipt({"wallet": "not-a-dict"}))

	def test_disabled_records_nothing(self):
		status = self._status(received=1.0)
		with mock.patch.object(attribution, "config", lambda: {"enabled": False}):
			self.assertIsNone(attribution.record_receipt(status))

	def test_summary_reports_the_empty_case(self):
		summary = attribution.summary({})
		self.assertEqual(summary["receipt_count"], 0)
		self.assertEqual(summary["total_attributed_usd"], 0.0)
		self.assertIsNone(summary["top_archetype"])


class TestPublishedStatsCarryTheBody(unittest.TestCase):
	"""The backfill can only see an ask it is given the body to look for.

    ``fetch_published`` builds each post dict from an explicit field list, and
    ``body_markdown`` was not on it. Nothing raised: ``needs_footer`` read the
    missing body as "", hit its own empty-body guard, and answered False for
    every post on the account. So the backfill filtered its entire candidate
    list to nothing and reported ``remaining: 0`` and ``nothing_to_do`` -- the
    exact reading the doctrine tells the owner means "every reader can pay" --
    while not one published post carried a footer.

    Every other backfill test builds its post dicts by hand with a body, so
    they all passed throughout. This one pins the seam between the two modules.
    """

	BODY = "# T\n\nreal prose, no ask anywhere.\n"

	def _fetch(self, payload):
		class _Resp:
			status_code = 200
			content = b"[]"

			@staticmethod
			def raise_for_status():
				return None

			@staticmethod
			def json():
				return payload

		original = devto_stats.requests.get
		try:
			devto_stats.requests.get = lambda *a, **k: _Resp()
			return devto_stats.fetch_published("key")
		finally:
			devto_stats.requests.get = original

	def test_body_markdown_survives_the_fetch(self):
		posts = self._fetch([{
			"id": 1, "title": "T", "url": "https://dev.to/a/b",
			"page_views_count": 10, "body_markdown": self.BODY,
		}])
		self.assertEqual(posts[0]["body_markdown"], self.BODY)

	def test_a_footerless_post_reaches_the_backfill_as_one(self):
		"""End to end across the seam: fetched post -> needs_footer -> True."""
		saved = os.environ.get("SOLANA_WALLET_ADDRESS")
		os.environ["SOLANA_WALLET_ADDRESS"] = "JBMxGRCR3BbZWVg9isvuLthQLEosf9q8uZTdZpg9aEYD"
		cfg = dict(payout.DEFAULTS)
		cfg["enabled"] = True
		try:
			posts = self._fetch([{
				"id": 1, "title": "T", "url": "https://dev.to/a/b",
				"page_views_count": 1722, "body_markdown": self.BODY,
			}])
			self.assertTrue(backfill.needs_footer(posts[0], cfg))
		finally:
			if saved is None:
				os.environ.pop("SOLANA_WALLET_ADDRESS", None)
			else:
				os.environ["SOLANA_WALLET_ADDRESS"] = saved

	def test_missing_body_still_degrades_safely(self):
		"""A response genuinely lacking the field must not crash the loop."""
		posts = self._fetch([{"id": 1, "title": "T", "page_views_count": 3}])
		self.assertEqual(posts[0]["body_markdown"], "")


class TestBackfillPutsTheAskWhereTheReadersAre(unittest.TestCase):
	"""The footer only ever ran on POST, so it missed every existing post.

    At the time this was written that was 85% of the audience: 1,949 lifetime
    views across 11 posts, 1,652 of them on one evergreen article, none of them
    carrying any way to pay. This suite pins the behaviour that makes editing
    live posts safe enough to do unattended.
    """

	REAL = "JBMxGRCR3BbZWVg9isvuLthQLEosf9q8uZTdZpg9aEYD"

	def setUp(self):
		self._saved = os.environ.get("SOLANA_WALLET_ADDRESS")
		os.environ["SOLANA_WALLET_ADDRESS"] = self.REAL
		self._cfg_on = dict(payout.DEFAULTS)
		self._cfg_on["enabled"] = True

	def tearDown(self):
		if self._saved is None:
			os.environ.pop("SOLANA_WALLET_ADDRESS", None)
		else:
			os.environ["SOLANA_WALLET_ADDRESS"] = self._saved

	def _post(self, **over):
		post = {"id": 1, "title": "T", "page_views": 100,
				"body_markdown": "# T\n\nreal prose here.\n"}
		post.update(over)
		return post

	# ── what to touch ───────────────────────────────────────────────────────

	def test_post_without_footer_needs_one(self):
		self.assertTrue(backfill.needs_footer(self._post(), self._cfg_on))

	def test_post_that_already_has_the_footer_is_left_alone(self):
		body = payout.add_footer(
			{"body_markdown": "# T\n\nprose\n"}, self._cfg_on)["body_markdown"]
		self.assertFalse(
			backfill.needs_footer(self._post(body_markdown=body), self._cfg_on))

	def test_old_address_footer_is_stale_and_needs_replacement(self):
		old = ("# T\n\nreal prose here.\n\n## Support this work\n\n"
			   "old note\n\nUSDT, USDC or USDD · TRC-20 (Tron)\n\n```\n"
			   "TFTNsfyomKrnUutRjBTGVULp19ByW29KbY\n```\n")
		self.assertTrue(backfill.needs_footer(self._post(body_markdown=old), self._cfg_on))
		self.assertFalse(payout.has_footer(old, self._cfg_on))

	def test_front_matter_post_is_never_touched(self):
		"""Forem re-reads title and tags from front matter on save, and clears
        the tag list first. Editing such a post can rewrite the title and wipe
        the tags of the account's best article, so it is skipped instead.
        """
		body = "---\ntitle: Real Title\ntags: python, linux\n---\n\n# T\n\nprose\n"
		self.assertFalse(
			backfill.needs_footer(self._post(body_markdown=body), self._cfg_on))

	def test_empty_body_is_skipped(self):
		"""``me/published`` returning no body must never blank a live post."""
		self.assertFalse(
			backfill.needs_footer(self._post(body_markdown=""), self._cfg_on))
		self.assertFalse(
			backfill.needs_footer(self._post(body_markdown=None), self._cfg_on))

	# ── what it sends ───────────────────────────────────────────────────────

	def _run_with(self, posts, put=None, cfg=None, status=None):
		sent = []

		class _Resp:
			status_code = 200
			content = b"{}"

			@staticmethod
			def raise_for_status():
				return None

			@staticmethod
			def json():
				return {"url": "https://dev.to/x/y"}

		def fake_put(url, headers=None, json=None, timeout=None):
			sent.append({"url": url, "headers": headers, "json": json})
			return (put or _Resp)()

		status = {} if status is None else status
		original = devto_module.requests.put
		try:
			devto_module.requests.put = fake_put
			with mock.patch.object(payout, "config", lambda: self._cfg_on), \
					mock.patch.object(backfill, "config",
									  lambda: cfg or dict(backfill.DEFAULTS)):
				action = backfill._run(status, "key", published=posts)
		finally:
			devto_module.requests.put = original
		return action, sent, status

	def test_appends_the_same_footer_and_keeps_the_original_prose(self):
		action, sent, _ = self._run_with([self._post()])
		self.assertTrue(action["success"])
		self.assertEqual(action["updated"], 1)
		body = sent[0]["json"]["article"]["body_markdown"]
		self.assertIn(self.REAL, body)
		# The post's own words survive untouched -- this never rewrites prose.
		self.assertIn("real prose here.", body)

	def test_old_footer_is_replaced_without_touching_prose(self):
		old = ("# T\n\nreal prose here.\n\n## Support this work\n\n"
			   "old note\n\nUSDT, USDC or USDD · TRC-20 (Tron)\n\n```\n"
			   "TFTNsfyomKrnUutRjBTGVULp19ByW29KbY\n```\n")
		action, sent, _ = self._run_with([self._post(body_markdown=old)])
		self.assertTrue(action["success"])
		body = sent[0]["json"]["article"]["body_markdown"]
		self.assertIn("real prose here.", body)
		self.assertIn(self.REAL, body)
		self.assertNotIn("TFTNsfyomKrnUutRjBTGVULp19ByW29KbY", body)
		self.assertNotIn("TRC-20", body)
		self.assertEqual(body.count("Support this work"), 1)

	def test_done_ids_do_not_block_replacing_an_old_footer(self):
		"""Old backfill runs recorded ids when the Tron footer was current."""
		old = ("# T\n\nreal prose here.\n\n## Support this work\n\n"
			   "old note\n\nUSDT, USDC or USDD · TRC-20 (Tron)\n\n```\n"
			   "TFTNsfyomKrnUutRjBTGVULp19ByW29KbY\n```\n")
		action, sent, _ = self._run_with(
			[self._post(id=7, body_markdown=old)],
			status={"backfill": {"done_ids": [7]}})
		self.assertTrue(action["success"])
		self.assertEqual(len(sent), 1)
		self.assertIn(self.REAL, sent[0]["json"]["article"]["body_markdown"])

	def test_sends_only_the_body_so_title_and_tags_are_not_re_asserted(self):
		_, sent, _ = self._run_with([self._post()])
		self.assertEqual(list(sent[0]["json"]["article"].keys()), ["body_markdown"])

	def test_targets_the_right_article_with_the_existing_key(self):
		_, sent, _ = self._run_with([self._post(id=4242)])
		self.assertEqual(sent[0]["url"], "https://dev.to/api/articles/4242")
		self.assertEqual(sent[0]["headers"]["api-key"], "key")

	def test_highest_traffic_post_is_fixed_first(self):
		"""The distribution is top-heavy, so the order is the whole value."""
		posts = [self._post(id=1, page_views=10),
				 self._post(id=2, page_views=1652),
				 self._post(id=3, page_views=100)]
		_, sent, _ = self._run_with(posts)
		self.assertEqual([s["url"].rsplit("/", 1)[-1] for s in sent],
						 ["2", "3", "1"])

	def test_respects_max_per_cycle(self):
		cfg = dict(backfill.DEFAULTS)
		cfg["max_per_cycle"] = 1
		_, sent, _ = self._run_with(
			[self._post(id=1), self._post(id=2)], cfg=cfg)
		self.assertEqual(len(sent), 1)

	# ── idempotency: it must be safe to run every hour, forever ─────────────

	def test_never_footers_the_same_post_twice(self):
		"""The cycle is hourly and this runs on every one of them. A second
        footer on a live post would be visible to every reader.
        """
		post = self._post()
		_, sent, status = self._run_with([post])
		self.assertEqual(len(sent), 1)
		# The post now carries a footer, as dev.to would report it back.
		updated = self._post(body_markdown=sent[0]["json"]["article"]["body_markdown"])
		_, sent2, _ = self._run_with([updated])
		self.assertEqual(sent2, [])
		self.assertFalse(backfill.needs_footer(updated, self._cfg_on))

	def test_completed_backlog_reports_success_and_writes_no_action(self):
		body = payout.add_footer(
			{"body_markdown": "# T\n\nprose\n"}, self._cfg_on)["body_markdown"]
		with mock.patch.object(payout, "config", lambda: self._cfg_on), \
				mock.patch.dict(os.environ, {"DEV_TO_API_KEY": "key"}), \
				mock.patch.object(backfill.devto_stats, "fetch_published",
								  lambda k: [self._post(body_markdown=body)]):
			self.assertEqual(backfill.run(None, {}), [])

	# ── failure must cost nothing ───────────────────────────────────────────

	def test_a_failed_update_stops_rather_than_hammering_the_api(self):
		class _Boom:
			status_code = 429
			content = b""

			@staticmethod
			def raise_for_status():
				raise RuntimeError("429 rate limited")

			@staticmethod
			def json():
				return {}

		action, sent, status = self._run_with(
			[self._post(id=1), self._post(id=2), self._post(id=3)], put=_Boom)
		self.assertEqual(len(sent), 1)
		self.assertFalse(action["success"])
		self.assertEqual(action["updated"], 0)
		self.assertIn("1", status["backfill"]["skipped"])

	def test_unparseable_response_after_a_landed_write_is_not_a_failure(self):
		"""``raise_for_status`` passed, so the edit is already live. Calling
        that a failure would abort the rest of the run over a post that was in
        fact fixed, and mark it for a pointless retry.
        """
		class _Weird:
			status_code = 200
			content = b"<html>not json</html>"

			@staticmethod
			def raise_for_status():
				return None

			@staticmethod
			def json():
				raise ValueError("no json")

		action, sent, _ = self._run_with(
			[self._post(id=1), self._post(id=2)], put=_Weird)
		self.assertEqual(len(sent), 2)
		self.assertTrue(action["success"])
		self.assertEqual(action["updated"], 2)

	def test_publishes_nothing_when_the_footer_is_not_live(self):
		"""Gated on the same switch as the footer. If no ask is shipping to new
        readers, this must not invent one for old ones.
        """
		off = dict(payout.DEFAULTS)
		off["enabled"] = False
		with mock.patch.object(payout, "config", lambda: off):
			action = backfill._run({}, "key", published=[self._post()])
		self.assertFalse(action["success"])
		self.assertEqual(action["updated"], 0)

	def test_never_raises(self):
		self.assertIsInstance(backfill._run({}, "key", published="not-a-list"), dict)
		self.assertIsInstance(backfill.run(None, None), list)

	def test_reports_no_revenue_because_money_is_on_chain_only(self):
		"""An ask is not a receipt, here exactly as on a fresh publish."""
		action, _, _ = self._run_with([self._post()])
		self.assertEqual(action["estimated_usd"], 0.0)

	def test_makes_no_llm_call(self):
		"""A model rewriting a post that already earns traffic can degrade it,
        and no gate downstream runs on live posts.
        """
		source = Path("bot/earning/backfill.py").read_text(encoding="utf-8")
		for banned in ("complete_json", "llm.complete", ".complete("):
			self.assertNotIn(banned, source)

	def test_matches_the_product_contract_the_orchestrator_calls(self):
		"""``bot.main._module`` imports by name and calls ``run(llm, status)``,
        returning a list. A signature mismatch would surface only in a live
        cycle, and ``bot/main.py`` is protected from evolution -- so the
        product has to fit the orchestrator, not the other way round.
        """
		import importlib
		import inspect

		mod = importlib.import_module("bot.earning.backfill")
		params = list(inspect.signature(mod.run).parameters)
		self.assertEqual(params[:2], ["llm", "status"])
		# Callable positionally, exactly as _module does it, and list-returning.
		with mock.patch.dict(os.environ, {"DEV_TO_API_KEY": ""}):
			self.assertIsInstance(mod.run(None, {}), list)

	def test_is_registered_in_phase_4(self):
		"""A product the orchestrator never calls is dead code, and this one
        looks identical to a working feature from the outside: the footer is
        live, the module exists, and the back catalogue silently stays unasked.
        """
		main_src = Path("bot/main.py").read_text(encoding="utf-8")
		self.assertIn('_module("backfill"', main_src)


class TestReceiptCheckObservesFromOutside(unittest.TestCase):
	"""The verifier must not share the writer's view of the world.

    Every other signal about the receive path is produced by the same code
    whose work it reports. ``backfill`` derives ``remaining`` from the same
    ``fetch_published`` call it acts on, so when that call dropped
    ``body_markdown`` the work and the claim about the work were wrong together
    and agreed with each other -- ``remaining: 0`` while no post on the account
    carried a footer, for fourteen cycles.

    These pin the property that makes this module worth having: it re-reads the
    published article through the unauthenticated endpoint, so it cannot
    inherit the writer's blind spot.
    """

	FOOTERED = "# T\n\nprose\n\n## Support this work\n\n```\nTADDR\n```\n"
	BARE = "# T\n\nprose, no ask anywhere.\n"

	def _patched(self, bodies):
		"""Patch the public GET so each id returns the body mapped to it."""
		class _Resp:
			def __init__(self, payload, code=200):
				self._payload = payload
				self.status_code = code

			def raise_for_status(self):
				if self.status_code >= 400:
					raise RuntimeError("http %d" % self.status_code)

			def json(self):
				return self._payload

		def _get(url, **kwargs):
			art_id = int(str(url).rstrip("/").split("/")[-1])
			if art_id not in bodies:
				return _Resp({}, 404)
			return _Resp({"body_markdown": bodies[art_id]})

		return mock.patch.object(receipt_check.requests, "get", _get)

	def test_it_never_reads_the_body_it_was_handed(self):
		"""The caller's body is ignored; only the published one counts.

        This is the whole design. If the module trusted the post dict it was
        given, it would be reading the same possibly-wrong data the backfill
        already read, and would confirm the backfill's mistakes rather than
        catch them.
        """
		# The handed-in post claims a footer. The live article has none.
		posts = [{"id": 7, "title": "T", "page_views": 999,
				  "body_markdown": self.FOOTERED}]
		with self._patched({7: self.BARE}):
			found = receipt_check.verify(posts, payout.config(), 5)
		self.assertEqual(found["without_footer"], 1)
		self.assertEqual(found["with_footer"], 0)

	def test_it_sends_no_api_key(self):
		"""Authenticating would read through the serializer that caused the bug.

        ``GET /api/articles/{id}`` is public and returns ``body_markdown``.
        Sending the key would route the read through the account's own
        authenticated view -- the one the backfill already trusts.
        """
		seen = {}

		class _Resp:
			status_code = 200

			@staticmethod
			def raise_for_status():
				return None

			@staticmethod
			def json():
				return {"body_markdown": "x"}

		def _get(url, **kwargs):
			seen.update(kwargs.get("headers") or {})
			return _Resp()

		with mock.patch.object(receipt_check.requests, "get", _get):
			receipt_check.fetch_live_body(1)
		joined = " ".join(k.lower() for k in seen)
		self.assertNotIn("api-key", joined)
		self.assertNotIn("authorization", joined)

	def test_unreachable_is_not_reported_as_missing(self):
		"""An unobservable post is not a post without a footer.

        Collapsing "could not read" into "has no ask" is the mirror image of
        the original bug, which collapsed "could not read" into "is fine". Both
        directions produce a confident wrong answer; the honest third state is
        ``unreachable``.
        """
		posts = [{"id": 404, "title": "gone", "page_views": 5}]
		with self._patched({}):
			found = receipt_check.verify(posts, payout.config(), 5)
		self.assertEqual(found["unreachable"], 1)
		self.assertEqual(found["without_footer"], 0)
		self.assertEqual(found["missing"], [])

	def test_absent_body_field_is_unreachable_not_footerless(self):
		"""A serializer that stops returning the field must not raise a false
        alarm on every post -- exactly the failure mode that hid the real bug,
        pointed the other way.
        """
		class _Resp:
			status_code = 200

			@staticmethod
			def raise_for_status():
				return None

			@staticmethod
			def json():
				return {"title": "no body field here"}

		with mock.patch.object(receipt_check.requests, "get",
							   lambda *a, **k: _Resp()):
			self.assertIsNone(receipt_check.fetch_live_body(1))

	def test_highest_traffic_first(self):
		"""The view distribution is top-heavy, so the busiest post is most of
        the answer and must be inside the per-cycle cap.
        """
		posts = [
			{"id": 1, "title": "quiet", "page_views": 3},
			{"id": 2, "title": "evergreen", "page_views": 1722},
		]
		with self._patched({1: self.BARE, 2: self.BARE}):
			found = receipt_check.verify(posts, payout.config(), 1)
		self.assertEqual(found["checked"], 1)
		self.assertEqual(found["missing"][0]["title"], "evergreen")


class TestReceiptCheckContradictsABadClaim(unittest.TestCase):
	"""The comparison that would have caught the fourteen-cycle outage."""

	BARE = "# T\n\nprose, no ask.\n"

	def _run(self, status, bodies):
		class _Resp:
			def __init__(self, payload):
				self._payload = payload

			@staticmethod
			def raise_for_status():
				return None

			def json(self):
				return self._payload

		def _get(url, **kwargs):
			art_id = int(str(url).rstrip("/").split("/")[-1])
			return _Resp({"body_markdown": bodies[art_id]})

		posts = [{"id": i, "title": "t%d" % i, "page_views": 100}
				 for i in bodies]
		with mock.patch.object(receipt_check.requests, "get", _get):
			return receipt_check._run(status, "key", published=posts)

	def test_it_disagrees_when_the_backfill_claims_completion(self):
		"""``remaining: 0`` beside a footerless published post is the exact
        state that read as "every reader can pay" for cycles #1760-#1773.
        """
		status = {"backfill": {"remaining": 0, "updated_total": 0}}
		self._run(status, {1: self.BARE})
		state = status["receipt_check"]
		self.assertEqual(state["without_footer"], 1)
		self.assertIs(state["agrees_with_backfill"], False)
		self.assertEqual(state["last_reason"], "footer_missing")

	def test_a_missing_ask_is_surfaced_as_an_action(self):
		"""Silence on this path is what made the outage invisible; the owner
        has to see it in the cycle log.
        """
		status = {"backfill": {"remaining": 0}}
		action = self._run(status, {1: self.BARE})
		self.assertFalse(action.get("_quiet"))
		self.assertIn("no way to pay", action.get("error", ""))

	def test_a_verified_path_stays_quiet(self):
		"""The ordinary good state must not pad last_earning with noise every
        hour, or the warning above stops standing out.
        """
		footered = "# T\n\nprose\n\n## Support this work\n\n```\nTADDR\n```\n"
		status = {"backfill": {"remaining": 0}}
		action = self._run(status, {1: footered})
		self.assertTrue(action.get("_quiet"))
		self.assertEqual(status["receipt_check"]["last_reason"], "all_verified")

	def test_it_never_reports_revenue(self):
		"""Observing an ask is not receiving money. On-chain or nothing."""
		status = {}
		action = self._run(status, {1: self.BARE})
		self.assertEqual(action["estimated_usd"], 0.0)

	def test_it_never_raises(self):
		"""Measurement must not be able to take down a cycle."""
		def _boom(*a, **k):
			raise RuntimeError("dev.to is down")

		with mock.patch.object(receipt_check.requests, "get", _boom):
			action = receipt_check._run(
				{}, "key",
				published=[{"id": 1, "title": "t", "page_views": 1}])
		self.assertIsInstance(action, dict)
		self.assertEqual(action["estimated_usd"], 0.0)


class TestReceiptCheckIsWiredIn(unittest.TestCase):
	"""A verifier the orchestrator never calls verifies nothing -- and looks
    identical from the outside to one that passes every cycle.
    """

	def test_run_matches_the_product_signature(self):
		import importlib
		import inspect

		mod = importlib.import_module("bot.earning.receipt_check")
		params = list(inspect.signature(mod.run).parameters)
		self.assertEqual(params[:2], ["llm", "status"])
		with mock.patch.dict(os.environ, {"DEV_TO_API_KEY": ""}):
			self.assertIsInstance(mod.run(None, {}), list)

	def test_is_registered_in_phase_4(self):
		main_src = Path("bot/main.py").read_text(encoding="utf-8")
		self.assertIn('_module("receipt_check"', main_src)

	def test_it_runs_after_the_backfill(self):
		"""It must observe the repairs this cycle made, not the state before
        them, or it reports a stale gap the backfill just closed.
        """
		main_src = Path("bot/main.py").read_text(encoding="utf-8")
		self.assertLess(main_src.index('_module("backfill"'),
						main_src.index('_module("receipt_check"'))

	def test_it_makes_no_llm_call(self):
		"""Asking a model whether a footer is present would make the check
        itself unreliable, and the comparison is exact.
        """
		src = Path("bot/earning/receipt_check.py").read_text(encoding="utf-8")
		for banned in ("complete_json", "llm.complete", ".complete("):
			self.assertNotIn(banned, src)

	def test_it_never_writes_to_devto(self):
		"""Repair belongs to the backfill. A verifier that also fixes things is
        once again reporting on its own work.
        """
		src = Path("bot/earning/receipt_check.py").read_text(encoding="utf-8")
		self.assertNotIn("requests.put", src)
		self.assertNotIn("requests.post", src)
		self.assertNotIn("update_body", src)


class TestReceiptCheckOutageDoesNotAssertCoverage(unittest.TestCase):
	"""A cycle that observed nothing must not republish last cycle's verdict.

	Live at cycle #1837: dev.to returned no published list (the same 429s
	recorded in ``backfill.skipped``), so ``_run`` took the ``no_posts`` exit --
	which set ``last_reason`` and returned *before* ``_coverage``. Every field
	the doctrine's checklist tells the owner to trust over the self-reported
	ones survived untouched from cycle #1836: ``covered: 20/20``,
	``coverage_complete: True``, ``agrees_with_backfill: True``,
	``oldest_check_age_hours: 17.7``.

	That is this module's founding bug one layer up -- a verifier reporting
	"verified" from a cycle in which it read nothing. Worse, the expiry that
	exists to stop exactly this latching lives inside ``_coverage``, so the
	freshness clock *stopped* instead of running down: a sustained outage would
	hold ``coverage_complete: True`` at 17.7 hours old indefinitely.
	"""

	def _ledger(self, hours, ok=True, n=2):
		at = (datetime.now(timezone.utc) - timedelta(hours=hours)).isoformat()
		return {"receipt_check": {
			"verified_ids": [{"id": i, "at": at, "ok": ok} for i in range(n)],
			"covered": n, "published_total": n, "unverified": 0,
			"coverage_complete": True, "known_without_footer": 0,
			"oldest_check_age_hours": float(hours), "missing": [],
			"agrees_with_backfill": True,
		}, "backfill": {"remaining": 0}}

	def test_completeness_reverts_to_unknown(self):
		"""Nothing was observed, so completeness is unknown -- not True."""
		status = self._ledger(17.7)
		receipt_check._run(status, "key", published=[])
		state = status["receipt_check"]
		self.assertIsNone(state["coverage_complete"])
		self.assertEqual(state["last_reason"], "no_posts")

	def test_the_freshness_clock_keeps_running(self):
		"""The bug was a stopped clock, not merely a stale number.

		The stored figure is what cycle #1836 wrote; the reported figure must
		be recomputed from the ledger timestamp, so it advances every cycle the
		outage continues instead of freezing at the last good reading.
		"""
		status = self._ledger(40)
		# What the previous cycle wrote, deliberately inconsistent with the
		# ledger: if the field is republished rather than recomputed, this is
		# the value that survives.
		status["receipt_check"]["oldest_check_age_hours"] = 17.7
		receipt_check._run(status, "key", published=[])
		self.assertAlmostEqual(
			status["receipt_check"]["oldest_check_age_hours"], 40, delta=0.2)

	def test_a_long_outage_drains_coverage(self):
		"""Past ``stale_after_hours`` the retained reads stop being evidence."""
		status = self._ledger(200)
		receipt_check._run(status, "key", published=[])
		self.assertEqual(status["receipt_check"]["covered"], 0)

	def test_a_known_gap_survives_the_outage(self):
		"""The opposite error, and the worse one.

		``_coverage`` cannot simply be called with ``[]``: an *unavailable*
		catalogue is not an empty one, and the empty denominator would report
		``known_without_footer: 0`` -- erasing a post observed to show readers
		no way to pay, which is the one field the checklist reads first. Same
		third-state rule ``fetch_live_body`` applies to a body, applied to the
		catalogue.
		"""
		status = self._ledger(2, ok=False, n=1)
		receipt_check._run(status, "key", published=[])
		self.assertEqual(status["receipt_check"]["known_without_footer"], 1)

	def test_it_stops_vouching_for_the_backfill(self):
		"""Agreement needs complete coverage, and coverage is now unknown."""
		status = self._ledger(17.7)
		receipt_check._run(status, "key", published=[])
		self.assertIsNone(status["receipt_check"]["agrees_with_backfill"])

	def test_last_run_does_not_advance(self):
		"""``last_run`` means "last observation", and there was none."""
		status = self._ledger(17.7)
		status["receipt_check"]["last_run"] = "2026-09-15T07:50:43+00:00"
		receipt_check._run(status, "key", published=[])
		self.assertEqual(status["receipt_check"]["last_run"],
						 "2026-09-15T07:50:43+00:00")


class TestReceiptCheckCoversTheWholeCatalogue(unittest.TestCase):
	"""A sample is not coverage, and ``checked`` is a sample size.

	``verify`` reads ``max_per_cycle`` posts sorted by views. With 13 published
	posts and a cap of 5, that is not a rolling check -- it is the same five
	posts every cycle and eight that can never be observed in any cycle, while
	``last_reason`` reads ``all_verified``. Measured on the live account at
	cycle #1791: ``checked: 5`` beside ``article_stats.count: 12``.

	That is Principle 3d one layer up. The cap is correct; reporting the capped
	result as if it described the catalogue is not -- and this is the module the
	doctrine's checklist tells the owner to believe over every other field.
	"""

	FOOT = ("# T\n\np\n\n## Support this work\n\n```\n"
			"JBMxGRCR3BbZWVg9isvuLthQLEosf9q8uZTdZpg9aEYD\n```\n")
	BARE = "# T\n\nno ask anywhere.\n"

	def _posts(self, n=13):
		# Top-heavy, like the real account: one evergreen post and a long tail.
		return [{"id": 1000 + i, "title": "t%d" % i,
				 "page_views": 1932 if i == 0 else 100 - i, "url": ""}
				for i in range(n)]

	def _patched(self, bare_ids=()):
		class _Resp:
			status_code = 200

			def __init__(self, payload):
				self._payload = payload

			def raise_for_status(self):
				return None

			def json(self):
				return self._payload

		def _get(url, **kwargs):
			art_id = int(str(url).rstrip("/").split("/")[-1])
			body = self.BARE if art_id in bare_ids else self.FOOT
			return _Resp({"body_markdown": body})

		return mock.patch.object(receipt_check.requests, "get", _get)

	def test_a_partial_scan_is_not_reported_as_all_verified(self):
		"""The exact live state: 5 of 13 read, and the field said "all"."""
		status = {"backfill": {"remaining": 0}}
		with self._patched():
			receipt_check._run(status, "key", published=self._posts())
		state = status["receipt_check"]
		self.assertEqual(state["covered"], 5)
		self.assertEqual(state["published_total"], 13)
		self.assertEqual(state["unverified"], 8)
		self.assertFalse(state["coverage_complete"])
		self.assertEqual(state["last_reason"], "partially_verified")

	def test_every_post_is_reached_within_a_bounded_number_of_cycles(self):
		"""Sorting by views alone left the tail unobservable forever."""
		posts = self._posts()
		status = {"backfill": {"remaining": 0}}
		with self._patched():
			for _ in range(3):          # ceil(13 / 5)
				receipt_check._run(status, "key", published=posts)
		state = status["receipt_check"]
		self.assertEqual(state["covered"], 13)
		self.assertTrue(state["coverage_complete"])
		self.assertEqual(state["last_reason"], "all_verified")

	def test_the_busiest_post_is_re_checked_every_cycle(self):
		"""Rotation must not cost the evergreen post its per-cycle check.

		The view distribution is top-heavy enough that a footer silently lost
		from the busiest post outweighs the rest of the catalogue combined.
		"""
		posts = self._posts()
		seen = {}
		for _ in range(4):
			chosen = [p["id"] for p in receipt_check.select(posts, 5, seen)]
			self.assertIn(1000, chosen)     # id 1000 holds 1,932 views
			for i in chosen:
				seen[i] = "2026-09-08T00:00:00+00:00"

	def test_a_quiet_footerless_post_is_eventually_found(self):
		"""The finding the old ordering could not produce.

		The quietest post ranks last, so a views-only sample with a cap of 5
		never reads it. That is exactly where an unnoticed gap survives.
		"""
		posts = self._posts()
		quiet = posts[-1]["id"]
		status = {"backfill": {"remaining": 0}}
		with self._patched(bare_ids={quiet}):
			for _ in range(3):
				receipt_check._run(status, "key", published=posts)
		state = status["receipt_check"]
		self.assertEqual(state["known_without_footer"], 1)
		self.assertEqual(state["last_reason"], "footer_missing")

	def test_a_known_gap_survives_the_rotation_that_found_it(self):
		"""Rotating past a broken post must not clear the alarm.

		``without_footer`` describes this cycle's sample. A module that judged
		on it alone would find the gap, rotate on, and report ``all_verified``
		the very next cycle -- erasing the finding with the mechanism that
		produced it, which is the memoryless version of the original bug.
		"""
		posts = self._posts()
		quiet = posts[-1]["id"]
		status = {"backfill": {"remaining": 0}}
		with self._patched(bare_ids={quiet}):
			for _ in range(4):          # cycle 3 finds it, cycle 4 rotates past
				receipt_check._run(status, "key", published=posts)
		state = status["receipt_check"]
		self.assertEqual(state["without_footer"], 0)        # not in the sample
		self.assertEqual(state["known_without_footer"], 1)  # still broken
		self.assertEqual(state["last_reason"], "footer_missing")

	def test_the_alarm_clears_only_on_a_fresh_observation(self):
		"""It must clear when repaired -- but on evidence, not assumption."""
		posts = self._posts()
		quiet = posts[-1]["id"]
		status = {"backfill": {"remaining": 0}}
		with self._patched(bare_ids={quiet}):
			for _ in range(3):
				receipt_check._run(status, "key", published=posts)
		self.assertEqual(status["receipt_check"]["known_without_footer"], 1)
		with self._patched():               # backfill repaired it
			for _ in range(3):
				receipt_check._run(status, "key", published=posts)
		state = status["receipt_check"]
		self.assertEqual(state["known_without_footer"], 0)
		self.assertEqual(state["last_reason"], "all_verified")

	def test_agreement_is_unknown_until_coverage_is_complete(self):
		"""``backfill.remaining`` is a claim about every post.

		Checking it against a 5-post sample let ``agrees_with_backfill: true``
		stand while eight posts had never been read -- agreement computed from
		evidence that could not have produced disagreement.
		"""
		status = {"backfill": {"remaining": 0}}
		with self._patched():
			receipt_check._run(status, "key", published=self._posts())
		self.assertIsNone(status["receipt_check"]["agrees_with_backfill"])
		with self._patched():
			for _ in range(2):
				receipt_check._run(status, "key", published=self._posts())
		self.assertIs(status["receipt_check"]["agrees_with_backfill"], True)

	def test_an_unreachable_post_is_never_aged_as_verified(self):
		"""Third state, held across cycles.

		A post that cannot be read was not verified. Stamping it anyway would
		let a permanently-404ing post drift out of the rotation and quietly
		stop being asked about -- "could not read" collapsing into "fine"
		again, just slowly.
		"""
		posts = self._posts(2)

		class _Resp:
			status_code = 200

			@staticmethod
			def raise_for_status():
				return None

			@staticmethod
			def json():
				return {"title": "no body field"}

		status = {"backfill": {"remaining": 0}}
		with mock.patch.object(receipt_check.requests, "get",
							   lambda *a, **k: _Resp()):
			receipt_check._run(status, "key", published=posts)
		state = status["receipt_check"]
		self.assertEqual(state["covered"], 0)
		self.assertEqual(state["unverified"], 2)
		self.assertEqual(state["verified_ids"], [])

	def test_a_stale_verification_stops_counting_as_coverage(self):
		"""A post read once and never again is evidence about that day.

		A footer can be lost to a hand-edit at any time, so an observation has
		a shelf life. Without expiry, ``coverage_complete`` would latch true
		forever on the strength of one old read.
		"""
		posts = self._posts(2)
		status = {"backfill": {"remaining": 0}}
		with self._patched():
			receipt_check._run(status, "key", published=posts)
		self.assertTrue(status["receipt_check"]["coverage_complete"])

		old = "2026-01-01T00:00:00+00:00"
		for row in status["receipt_check"]["verified_ids"]:
			row["at"] = old
		with self._patched():
			with mock.patch.object(
					receipt_check, "config",
					lambda: dict(receipt_check.DEFAULTS,
								 max_per_cycle=1, stale_after_hours=168)):
				receipt_check._run(status, "key", published=posts)
		state = status["receipt_check"]
		# One re-read this cycle; the other is stale, so coverage is incomplete.
		self.assertEqual(state["covered"], 1)
		self.assertFalse(state["coverage_complete"])

	def test_a_deleted_post_leaves_the_ledger(self):
		"""Otherwise a removed post inflates ``covered`` permanently."""
		posts = self._posts(3)
		status = {"backfill": {"remaining": 0}}
		with self._patched():
			receipt_check._run(status, "key", published=posts)
		self.assertEqual(status["receipt_check"]["covered"], 3)
		with self._patched():
			receipt_check._run(status, "key", published=posts[:2])
		state = status["receipt_check"]
		self.assertEqual(state["published_total"], 2)
		self.assertEqual(state["covered"], 2)
		self.assertEqual({r["id"] for r in state["verified_ids"]},
						 {p["id"] for p in posts[:2]})

	def test_coverage_fields_stay_bounded(self):
		"""status.json is committed hourly; the ledger must not grow forever."""
		posts = self._posts(60)
		status = {"backfill": {"remaining": 0}}
		with self._patched():
			with mock.patch.object(
					receipt_check, "config",
					lambda: dict(receipt_check.DEFAULTS,
								 max_per_cycle=30, history_limit=50)):
				for _ in range(3):
					receipt_check._run(status, "key", published=posts)
		self.assertLessEqual(len(status["receipt_check"]["verified_ids"]), 50)


class TestWalletReadsEveryStablecoin(unittest.TestCase):
	"""The footer publishes a Tron *address*, which accepts any TRC-20.

    Reading only the USDT contract reported a USDC or USDD tip as $0.00 --
    Principle 1's structural zero rebuilt at the measurement stage, and failing
    in the dangerous direction: with `received_total_usd` stuck at zero,
    `attribution.record_receipt` never fires and the doctrine's checklist says
    "the problem is reach" while money is actually sitting in the wallet.
    """

	def _account(self, trc20, trx_sun=0):
		return {"balance": trx_sun, "trc20": trc20}

	def _read(self, account):
		from bot.earning import wallet_assets
		original = wallet_assets._fetch_account
		wallet_assets._fetch_account = lambda addr, timeout=20: account
		try:
			return wallet_assets.read_balances("TFTNsfyomKrnUutRjBTGVULp19ByW29KbY")
		finally:
			wallet_assets._fetch_account = original

	def test_usdc_tip_is_counted(self):
		"""The exact loss this module was written for: a non-USDT stablecoin."""
		result = self._read(self._account([
			{"TEkxiTehnzSmSe2XqrBj4w32RUN966rdz8": "5000000"},   # 5 USDC
		]))
		self.assertEqual(result["usd"], 5.0)
		self.assertEqual(result["stablecoins"], {"USDC": 5.0})

	def test_stablecoins_are_summed_together(self):
		result = self._read(self._account([
			{"TR7NHqjeKQxGTCi8q8ZY4pL8otSzgjLj6t": "2000000"},   # 2 USDT
			{"TEkxiTehnzSmSe2XqrBj4w32RUN966rdz8": "3000000"},   # 3 USDC
		]))
		self.assertEqual(result["usd"], 5.0)

	def test_usdd_uses_its_own_18_decimals(self):
		"""USDD has 18 decimals, USDT and USDC have 6. The single-asset reader
        divided everything by 1e6, which would report a 1 USDD tip as one
        trillion dollars.
        """
		result = self._read(self._account([
			{"TPYmHEhy5n8TCEfYGqW2rPxsghSfzghPDn": "1" + "0" * 18},  # 1 USDD
		]))
		self.assertEqual(result["usd"], 1.0)
		self.assertEqual(result["stablecoins"], {"USDD": 1.0})

	def test_trx_is_reported_but_never_valued(self):
		"""Pricing TRX needs a feed, and a feed is an estimate -- Principle 4.
        A priced TRX balance would also drift every cycle while no money moved.
        """
		result = self._read(self._account([], trx_sun=100_000_000))  # 100 TRX
		self.assertEqual(result["usd"], 0.0)
		self.assertEqual(result["other_assets"], {"TRX": 100.0})

	def test_unknown_token_is_never_valued(self):
		"""An unpriced TRC-20 must not be counted as a dollar."""
		result = self._read(self._account([
			{"TXYZunknowncontractaddressthatisnotastable": "9000000"},
		]))
		self.assertEqual(result["usd"], 0.0)

	def test_unreadable_chain_is_none_not_zero(self):
		"""A chain outage reported as $0.00 would look like a withdrawal."""
		self.assertIsNone(self._read(None))

	def test_never_activated_address_is_zero_not_unreadable(self):
		"""An address nobody has ever paid is a real zero, not an outage."""
		from bot.earning import wallet_assets
		original = wallet_assets._fetch_account
		wallet_assets._fetch_account = lambda addr, timeout=20: {}
		try:
			result = wallet_assets.read_balances("TFTNsfyomKrnUutRjBTGVULp19ByW29KbY")
		finally:
			wallet_assets._fetch_account = original
		self.assertEqual(result["usd"], 0.0)

	def test_it_uses_no_price_feed_and_no_llm(self):
		"""Both would turn a measured balance into an estimate.

        Asserted on the code's reachable hosts and calls rather than on prose,
        because the docstring legitimately discusses prices at length in order
        to explain why none is fetched.
        """
		src = Path("bot/earning/wallet_assets.py").read_text(encoding="utf-8")
		urls = re.findall(r"https?://([^/\"\s]+)", src)
		self.assertEqual(set(urls), {"api.trongrid.io", "api.mainnet-beta.solana.com"})
		for banned in ("coingecko", "binance", "complete_json", "llm.", "cmc"):
			self.assertNotIn(banned, src.lower())

	def test_it_needs_no_new_secret(self):
		"""Principle 2 row 1: TronGrid's account endpoint is keyless."""
		src = Path("bot/earning/wallet_assets.py").read_text(encoding="utf-8")
		self.assertNotIn("API_KEY", src)
		self.assertNotIn("getenv", src)

	def test_stablecoin_decimals_are_per_token(self):
		"""Pins that no future edit collapses these back to a shared constant."""
		from bot.earning import wallet_assets
		decimals = {t["symbol"]: t["decimals"]
					for t in wallet_assets.STABLECOINS.values()}
		self.assertEqual(decimals["USDT"], 6)
		self.assertEqual(decimals["USDC"], 6)
		self.assertEqual(decimals["USDD"], 18)


class TestStablecoinTipReachesEarnings(unittest.TestCase):
	"""The seam, not the modules (Principle 3d).

    Every unit above can pass while the wallet snapshot still calls the old
    single-asset reader -- which is precisely the class of bug that hid for
    fourteen cycles. This drives the real `_snapshot_wallet` and asserts a USDC
    tip arrives as revenue *and* triggers attribution.
    """

	USDC_MINT = "EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v"
	USDT_MINT = "Es9vMFrzaCERmJfrF4H2FYD4KCoNkY11McCe8BenwNYB"

	def _cycle(self, accounts):
		import bot.status as status_module
		from bot.earning import wallet_assets
		original = wallet_assets._fetch_solana_account
		original_env = os.environ.get("SOLANA_WALLET_ADDRESS")
		os.environ["SOLANA_WALLET_ADDRESS"] = "JBMxGRCR3BbZWVg9isvuLthQLEosf9q8uZTdZpg9aEYD"
		queue = list(accounts)
		wallet_assets._fetch_solana_account = lambda addr, timeout=20: queue.pop(0)
		try:
			status = status_module._defaults()
			for _ in accounts:
				status_module._snapshot_wallet(status)
			return status
		finally:
			wallet_assets._fetch_solana_account = original
			if original_env is None:
				os.environ.pop("SOLANA_WALLET_ADDRESS", None)
			else:
				os.environ["SOLANA_WALLET_ADDRESS"] = original_env

	def test_usdc_tip_becomes_recorded_revenue(self):
		"""Before this change the same tip left received_total_usd at 0.0."""
		empty = {"lamports": 0, "tokens": []}
		paid = {"lamports": 0,
				"tokens": [{"mint": self.USDC_MINT, "ui_amount": 7.0}]}
		status = self._cycle([empty, paid])
		wallet = status["wallet"]
		self.assertEqual(wallet["network"], "Solana")
		self.assertEqual(wallet["confirmed_usd"], 7.0)
		self.assertEqual(wallet["received_total_usd"], 7.0)
		self.assertEqual(wallet["last_received_usd"], 7.0)

	def test_a_recorded_receipt_triggers_attribution(self):
		"""attribution fires on wallet.last_received_usd, so a tip invisible to
        the balance reader was also invisible to the funnel measurement.
        """
		from bot.earning import attribution
		empty = {"lamports": 0, "tokens": []}
		paid = {"lamports": 0,
				"tokens": [{"mint": self.USDC_MINT, "ui_amount": 4.0}]}
		status = self._cycle([empty, paid])
		record = attribution.record_receipt(status)
		self.assertIsNotNone(record)
		self.assertEqual(record["amount_usd"], 4.0)
		self.assertEqual(record["confidence"], "correlated")

	def test_sol_only_tip_does_not_invent_revenue(self):
		"""A SOL tip is visible, but never as a dollar figure."""
		empty = {"lamports": 0, "tokens": []}
		sol = {"lamports": 100_000_000_000, "tokens": []}  # 100 SOL
		status = self._cycle([empty, sol])
		wallet = status["wallet"]
		self.assertEqual(wallet["received_total_usd"], 0.0)
		self.assertEqual(wallet["other_assets"], {"SOL": 100.0})

	def test_asset_breakdown_reaches_status(self):
		paid = {"lamports": 0,
				"tokens": [{"mint": self.USDT_MINT, "ui_amount": 3.0}]}
		status = self._cycle([paid])
		self.assertEqual(status["wallet"]["stablecoins"], {"USDT": 3.0})

	def test_address_still_never_persisted(self):
		"""The receive address must stay masked in the committed status.json."""
		import bot.status as status_module
		paid = {"lamports": 0,
				"tokens": [{"mint": self.USDT_MINT, "ui_amount": 1.0}]}
		status = self._cycle([paid])
		blob = json.dumps(status_module.sanitize_for_git(status))
		self.assertNotIn("JBMxGRCR3BbZWVg9isvuLthQLEosf9q8uZTdZpg9aEYD", blob)

	def test_one_chain_read_per_cycle(self):
		"""Balance and breakdown come from a single fetch.

        Two fetches would send identical hourly requests to the RPC, and could
        report a balance and a breakdown taken from different reads.
        """
		import bot.status as status_module
		from bot.earning import wallet_assets
		calls = []
		original = wallet_assets._fetch_solana_account
		original_env = os.environ.get("SOLANA_WALLET_ADDRESS")
		os.environ["SOLANA_WALLET_ADDRESS"] = "JBMxGRCR3BbZWVg9isvuLthQLEosf9q8uZTdZpg9aEYD"

		def counted(addr, timeout=20):
			calls.append(addr)
			return {"lamports": 0, "tokens": []}

		wallet_assets._fetch_solana_account = counted
		try:
			status_module._snapshot_wallet(status_module._defaults())
		finally:
			wallet_assets._fetch_solana_account = original
			if original_env is None:
				os.environ.pop("SOLANA_WALLET_ADDRESS", None)
			else:
				os.environ["SOLANA_WALLET_ADDRESS"] = original_env
		self.assertEqual(len(calls), 1)

	def test_solana_reader_parses_rpc_tokens(self):
		"""One batch yields SOL plus each SPL stablecoin balance."""
		from bot.earning import wallet_assets
		original = wallet_assets._fetch_solana_account
		wallet_assets._fetch_solana_account = lambda addr, timeout=20: {
			"lamports": 2_000_000_000,
			"tokens": [
				{"mint": self.USDC_MINT, "ui_amount": 5.0},
				{"mint": self.USDT_MINT, "ui_amount": 2.5},
				{"mint": "UnknownMint0000000000000000000000000000000", "ui_amount": 9.0},
			],
		}
		try:
			result = wallet_assets.read_solana_balances(
				"JBMxGRCR3BbZWVg9isvuLthQLEosf9q8uZTdZpg9aEYD")
		finally:
			wallet_assets._fetch_solana_account = original
		self.assertEqual(result["usd"], 7.5)
		self.assertEqual(result["stablecoins"], {"USDC": 5.0, "USDT": 2.5})
		self.assertEqual(result["other_assets"], {"SOL": 2.0})


class TestAskMatchesWhatTheWalletCounts(unittest.TestCase):
	"""The footer must name exactly the assets the balance reader counts.

    Naming too few turns away money the address would have accepted -- the
    footer said "USDT" while sitting on a Tron address that takes any TRC-20,
    so a reader holding USDC read it as "wrong token" and left.

    Naming too many is worse: the tip arrives and is reported as $0.00, which
    is the silent loss this whole change exists to close. So the two are
    derived from one table rather than maintained in two places.
    """

	def _footer(self):
		import os
		from bot.earning import payout
		original = os.environ.get("SOLANA_WALLET_ADDRESS")
		os.environ["SOLANA_WALLET_ADDRESS"] = "JBMxGRCR3BbZWVg9isvuLthQLEosf9q8uZTdZpg9aEYD"
		try:
			return payout.footer({"enabled": True,
								  "address_env": "SOLANA_WALLET_ADDRESS",
								  "heading": "Support this work",
								  "note": "n", "show_network": True})
		finally:
			if original is None:
				os.environ.pop("SOLANA_WALLET_ADDRESS", None)
			else:
				os.environ["SOLANA_WALLET_ADDRESS"] = original

	def test_every_counted_asset_is_named_in_the_ask(self):
		from bot.earning import wallet_assets
		footer = self._footer()
		for token in wallet_assets.SOLANA_STABLECOINS.values():
			self.assertIn(token["symbol"], footer)

	def test_the_ask_names_no_asset_the_wallet_ignores(self):
		"""A named-but-uncounted token would arrive and read as $0.00."""
		from bot.earning import payout, wallet_assets
		counted = {t["symbol"] for t in wallet_assets.SOLANA_STABLECOINS.values()}
		label = payout.accepted_assets("Solana (SPL)")
		named = {p.strip() for p in label.replace(" or ", ",").split(",")}
		self.assertEqual(named, counted)

	def test_erc20_ask_stays_usdt_only(self):
		"""_fetch_erc20_usdt reads only the USDT contract on that chain, so the
        ask must not promise more than the meter reads.
        """
		from bot.earning import payout
		self.assertEqual(payout.accepted_assets("ERC-20 (Ethereum)"), "USDT")

	def test_note_names_no_single_asset(self):
		"""The label states the tokens; a second mention only goes stale."""
		from bot.earning import payout
		self.assertNotIn("USDT", payout.DEFAULTS["note"])

	def test_address_is_still_the_only_thing_in_the_fence(self):
		"""A wrapped or annotated address is a mistyped address."""
		footer = self._footer()
		fenced = footer.split("```")[1].strip()
		self.assertEqual(fenced, "JBMxGRCR3BbZWVg9isvuLthQLEosf9q8uZTdZpg9aEYD")

	def test_dashboard_tip_box_names_the_same_assets(self):
		"""The tip card and the published footer must not disagree."""
		import os
		from bot.earning import payout
		original = os.environ.get("SOLANA_WALLET_ADDRESS")
		os.environ["SOLANA_WALLET_ADDRESS"] = "JBMxGRCR3BbZWVg9isvuLthQLEosf9q8uZTdZpg9aEYD"
		try:
			public = payout.public_snapshot({
				"enabled": True, "address_env": "SOLANA_WALLET_ADDRESS",
				"heading": "Support this work", "note": "n"})
		finally:
			if original is None:
				os.environ.pop("SOLANA_WALLET_ADDRESS", None)
			else:
				os.environ["SOLANA_WALLET_ADDRESS"] = original
		self.assertEqual(public["asset"], payout.accepted_assets("Solana (SPL)"))


class TestAtriaPrimaryWithAnthropicFallback(unittest.TestCase):
	"""Without GLM_API_KEY, Atria leads every role. Quota, auth or rate failures
	fall through to Anthropic (stubbed here: the SDK is never called)."""

	_KEYS = ("GLM_API_KEY", "ATRIA_API_KEY", "ANTHROPIC_API_KEY", "GEMINI_API_KEY")

	def setUp(self):
		self._saved = {k: os.environ.pop(k, None) for k in self._KEYS}
		# Anthropic is the fallback behind Atria; record what reaches it.
		self.anthropic_calls: list[str] = []

		def fake_anthropic(client, prompt, system, max_tokens, temperature, model):
			self.anthropic_calls.append(model)
			return llm_module.LLMResponse(text="ok", provider="anthropic", model=model, latency_s=0.0)

		patcher = mock.patch.object(llm_module.LLMClient, "_call_anthropic", fake_anthropic)
		patcher.start()
		self.addCleanup(patcher.stop)

	def tearDown(self):
		for k in self._KEYS:
			os.environ.pop(k, None)
		for k, v in self._saved.items():
			if v is not None:
				os.environ[k] = v

	def _client(self, atria=True, anthropic=True):
		if atria:
			os.environ["ATRIA_API_KEY"] = "atria-test"
		if anthropic:
			os.environ["ANTHROPIC_API_KEY"] = "anthropic-test"
		return llm_module.LLMClient()

	@staticmethod
	def _resp(status=200, headers=None, text="ok"):
		r = mock.Mock()
		r.status_code = status
		r.headers = headers or {}
		r.text = text
		body = {"choices": [{"message": {"content": text}}]}
		r.json.return_value = body
		r.raise_for_status = mock.Mock()
		return r

	def _post(self, atria_script):
		"""Answer Atria's URL. atria_script is a list of responses consumed in order."""
		calls = {"atria": [], "anthropic": self.anthropic_calls}

		def fake_post(url, **kwargs):
			self.assertTrue(url.startswith(llm_module._ATRIA_BASE_URL), url)
			calls["atria"].append(kwargs["json"]["model"])
			return atria_script.pop(0)

		return fake_post, calls

	def test_atria_is_primary_when_key_set(self):
		client = self._client(atria=True)
		self.assertEqual(client.provider, "atria")
		fake, calls = self._post([self._resp()])
		with mock.patch("requests.post", side_effect=fake):
			resp = client.complete_for_role("upgrade", "hi")
		self.assertEqual(resp.provider, "atria")
		self.assertEqual(resp.model, "Atria-Dawn")
		self.assertEqual(calls["anthropic"], [])

	def test_anthropic_is_primary_without_atria_key(self):
		client = self._client(atria=False)
		self.assertEqual(client.provider, "anthropic")

	def test_quota_429_latches_and_falls_through_to_anthropic(self):
		client = self._client(atria=True)
		quota = self._resp(429, headers={}, text='{"error":"quota exhausted"}')
		fake, calls = self._post([quota])
		with mock.patch("requests.post", side_effect=fake):
			first = client.complete_for_role("research", "hi")
			second = client.complete_for_role("research", "hi")
		self.assertEqual(first.provider, "anthropic")
		self.assertEqual(second.provider, "anthropic")
		# Latched after the first 429: the second call never touches Atria again.
		self.assertEqual(len(calls["atria"]), 1)
		self.assertTrue(client._atria_disabled)

	def test_rate_limit_with_retry_after_does_not_latch(self):
		client = self._client(atria=True)
		rpm = self._resp(429, headers={"Retry-After": "12"}, text="slow down")
		ok = self._resp()
		fake, calls = self._post([rpm, ok])
		with mock.patch("requests.post", side_effect=fake):
			first = client.complete_for_role("post", "hi")
			second = client.complete_for_role("post", "hi")
		self.assertEqual(first.provider, "anthropic")
		self.assertEqual(second.provider, "atria")
		self.assertEqual(len(calls["atria"]), 2)
		self.assertFalse(client._atria_disabled)

	def test_auth_error_disables_atria_and_falls_through(self):
		client = self._client(atria=True)
		fake, calls = self._post([self._resp(401, text="invalid key")])
		with mock.patch("requests.post", side_effect=fake):
			resp = client.complete_for_role("fast", "hi")
		self.assertEqual(resp.provider, "anthropic")
		self.assertTrue(client._atria_disabled)
		self.assertEqual(len(calls["atria"]), 1)

	def test_atria_secret_is_a_feature(self):
		from bot.status import FEATURE_MAP
		self.assertEqual(FEATURE_MAP["llm_atria"], ["ATRIA_API_KEY"])

	def test_glm_is_the_main_engine_for_every_cycle_role(self):
		"""Evolution (upgrade), research and articles (post) all prefer GLM;
		Atria is what serves them when no GLM key is set."""
		for role in ("upgrade", "research", "post"):
			self.assertEqual(llm_module.ROLE_PROVIDER[role], "glm", role)

	def test_provider_for_role_reports_who_actually_serves(self):
		self.assertEqual(self._client(atria=True).provider_for_role("post"), "atria")
		os.environ.pop("ATRIA_API_KEY", None)
		self.assertEqual(self._client(atria=False).provider_for_role("post"), "anthropic")
		os.environ.pop("ANTHROPIC_API_KEY", None)
		os.environ["GEMINI_API_KEY"] = "gemini-test"
		self.assertEqual(llm_module.LLMClient().provider_for_role("post"), "gemini")

	def test_spent_atria_reports_anthropic_for_the_role(self):
		client = self._client(atria=True)
		client._atria_disabled = True
		self.assertEqual(client.provider_for_role("upgrade"), "anthropic")

	def test_model_404_latches_atria_off(self):
		client = self._client(atria=True)
		fake, calls = self._post([self._resp(404, text="no such model")])
		with mock.patch("requests.post", side_effect=fake):
			first = client.complete_for_role("research", "hi")
			second = client.complete_for_role("research", "hi")
		self.assertEqual((first.provider, second.provider), ("anthropic", "anthropic"))
		self.assertEqual(len(calls["atria"]), 1)
		self.assertTrue(client._atria_disabled)

	def test_atria_gets_far_more_patience_than_a_90s_call(self):
		client = self._client(atria=True)
		seen = {}

		def fake_post(url, **kwargs):
			seen[url] = kwargs["timeout"]
			return self._resp()

		with mock.patch("requests.post", side_effect=fake_post):
			client.complete_for_role("post", "hi")
		(timeout,) = seen.values()
		self.assertGreaterEqual(timeout[1], 300)

	def test_timeout_falls_through_without_retrying_atria(self):
		import requests
		client = self._client(atria=True)
		fake, calls = self._post([requests.Timeout("read timed out")])

		def raising(url, **kwargs):
			out = fake(url, **kwargs)
			if isinstance(out, Exception):
				raise out
			return out

		with mock.patch("requests.post", side_effect=raising), mock.patch("time.sleep"):
			resp = client.complete_for_role("research", "hi")
		self.assertEqual(resp.provider, "anthropic")
		self.assertEqual(len(calls["atria"]), 1)
		# One slow answer is not a dead engine: the next call tries Atria again.
		self.assertFalse(client._atria_disabled)

	def test_second_timeout_latches_atria_off_for_the_run(self):
		import requests
		client = self._client(atria=True)
		fake, calls = self._post([requests.Timeout("t1"), requests.Timeout("t2")])

		def raising(url, **kwargs):
			out = fake(url, **kwargs)
			if isinstance(out, Exception):
				raise out
			return out

		with mock.patch("requests.post", side_effect=raising), mock.patch("time.sleep"):
			for _ in range(3):
				client.complete_for_role("upgrade", "hi")
		self.assertEqual(len(calls["atria"]), 2)
		self.assertTrue(client._atria_disabled)
		self.assertEqual(client.engine_report()["fallback"]["disabled_reason"], "timeout")

	def test_engine_report_counts_calls_atria_actually_answered(self):
		client = self._client(atria=True)
		fake, _ = self._post([self._resp(), self._resp()])
		with mock.patch("requests.post", side_effect=fake):
			client.complete_for_role("post", "hi")
			client.complete_for_role("research", "hi")
		report = client.engine_report()
		self.assertEqual(report["fallback"]["model"], "Atria-Dawn")
		self.assertTrue(report["fallback"]["key_set"])
		self.assertTrue(report["fallback"]["live"])
		self.assertEqual(report["serving"], "atria")
		self.assertIsNone(report["fallback"]["disabled_reason"])
		self.assertEqual(report["disabled_reason"], "key_missing")  # no GLM key
		self.assertEqual(report["calls"], {"atria": 2})

	def test_engine_report_names_the_reason_a_set_key_fell_back(self):
		client = self._client(atria=True)
		quota = self._resp(429, headers={}, text='{"error":"quota exhausted"}')
		fake, _ = self._post([quota])
		with mock.patch("requests.post", side_effect=fake):
			client.complete_for_role("research", "hi")
		report = client.engine_report()
		self.assertTrue(report["fallback"]["key_set"])
		self.assertFalse(report["fallback"]["live"])
		self.assertEqual(report["serving"], "anthropic")
		self.assertEqual(report["fallback"]["disabled_reason"], "quota_spent")
		self.assertEqual(report["calls"], {"anthropic": 1})

	def test_engine_report_says_key_missing_without_atria_key(self):
		report = self._client(atria=False).engine_report()
		self.assertFalse(report["key_set"])
		self.assertFalse(report["live"])
		self.assertEqual(report["serving"], "anthropic")
		self.assertEqual(report["disabled_reason"], "key_missing")
		self.assertEqual(report["fallback"]["disabled_reason"], "key_missing")
		self.assertEqual(report["calls"], {})


class TestGlmPrimaryThenAtriaThenAnthropic(unittest.TestCase):
	"""
	GLM leads every role; Atria serves when GLM cannot, then Anthropic.

	The key's host is unknown up front (Z.ai general, Z.ai Coding Plan and
	bigmodel.cn issue separate keys), so the first call probes. These tests pin
	the probe's decisions and the three-step fallback order.
	"""

	_KEYS = ("GLM_API_KEY", "ATRIA_API_KEY", "ANTHROPIC_API_KEY", "GEMINI_API_KEY")
	CODING, GENERAL = llm_module._GLM_ENDPOINTS[0], llm_module._GLM_ENDPOINTS[1]

	def setUp(self):
		self._saved = {k: os.environ.pop(k, None) for k in self._KEYS}
		self._sleep = mock.patch("time.sleep")
		self._sleep.start()
		# Anthropic is the last fallback; record what reaches it (the SDK is never called).
		self.anthropic_calls: list[str] = []

		def fake_anthropic(client, prompt, system, max_tokens, temperature, model):
			self.anthropic_calls.append(model)
			return llm_module.LLMResponse(text="ok", provider="anthropic", model=model, latency_s=0.0)

		patcher = mock.patch.object(llm_module.LLMClient, "_call_anthropic", fake_anthropic)
		patcher.start()
		self.addCleanup(patcher.stop)

	def tearDown(self):
		self._sleep.stop()
		for k in self._KEYS:
			os.environ.pop(k, None)
		for k, v in self._saved.items():
			if v is not None:
				os.environ[k] = v

	def _client(self, glm=True, atria=True, anthropic=True):
		if glm:
			os.environ["GLM_API_KEY"] = "id.secret"
		if atria:
			os.environ["ATRIA_API_KEY"] = "atria-test"
		if anthropic:
			os.environ["ANTHROPIC_API_KEY"] = "anthropic-test"
		return llm_module.LLMClient()

	@staticmethod
	def _resp(status=200, code=None, text="ok"):
		r = mock.Mock()
		r.status_code = status
		r.headers = {}
		if status == 200:
			body = {"choices": [{"message": {"content": text}, "finish_reason": "stop"}]}
		else:
			body = {"error": {"code": code or "", "message": "test"}}
		r.text = json.dumps(body)
		r.json.return_value = body
		r.raise_for_status = mock.Mock()
		return r

	def _post(self, glm_rule, atria=None):
		"""
		glm_rule(endpoint, model, is_probe) -> response. atria is a list of
		responses consumed in order (default: always 200).
		"""
		calls = {"glm": [], "glm_bodies": [], "atria": [], "anthropic": self.anthropic_calls}

		def fake_post(url, **kwargs):
			body = kwargs["json"]
			for endpoint in llm_module._GLM_ENDPOINTS:
				if url == f"{endpoint}/chat/completions":
					probe = body["max_tokens"] == 8
					calls["glm"].append((endpoint, body["model"], probe, body.get("thinking")))
					calls["glm_bodies"].append(body)
					out = glm_rule(endpoint, body["model"], probe)
					if isinstance(out, Exception):
						raise out
					return out
			if url.startswith(llm_module._ATRIA_BASE_URL):
				calls["atria"].append(body["model"])
				return atria.pop(0) if atria else self._resp()
			self.fail(f"unexpected request to {url}")

		return fake_post, calls

	def test_glm_is_primary_when_key_set(self):
		client = self._client()
		self.assertEqual(client.provider, "glm")
		self.assertEqual(client.provider_for_role("upgrade"), "glm")
		fake, calls = self._post(lambda e, m, p: self._resp())
		with mock.patch("requests.post", side_effect=fake):
			resp = client.complete_for_role("upgrade", "hi")
		self.assertEqual((resp.provider, resp.model), ("glm", "glm-5.3-flash"))
		self.assertEqual(calls["atria"], [])
		self.assertEqual(calls["anthropic"], [])

	def test_probe_runs_once_and_finds_the_general_api_key(self):
		"""A general-API key is refused by the Coding Plan host; the probe moves on."""
		client = self._client()

		def rule(endpoint, model, probe):
			return self._resp() if endpoint == self.GENERAL else self._resp(401, "1000")

		fake, calls = self._post(rule)
		with mock.patch("requests.post", side_effect=fake):
			client.complete_for_role("post", "a")
			client.complete_for_role("research", "b")
		probes = [c for c in calls["glm"] if c[2]]
		# One probe on the coding host (401 ends that host), one that succeeds.
		self.assertEqual([(e, m) for e, m, _, _ in probes], [(self.CODING, "glm-5.3-flash"), (self.GENERAL, "glm-5.3-flash")])
		real = [c for c in calls["glm"] if not c[2]]
		self.assertEqual([e for e, *_ in real], [self.GENERAL, self.GENERAL])
		self.assertEqual(client.engine_report()["endpoint"], self.GENERAL)

	def test_no_balance_steps_down_to_the_free_flash_model(self):
		"""Code 1113 means the paid models are out of reach: land on glm-4.7-flash."""
		client = self._client()

		def rule(endpoint, model, probe):
			if endpoint != self.GENERAL:
				return self._resp(401, "1000")
			# Only the 4.x Flash models are free; glm-5.3-flash is metered.
			return self._resp() if model in ("glm-4.7-flash", "glm-4.5-flash") else self._resp(429, "1113")

		fake, _ = self._post(rule)
		with mock.patch("requests.post", side_effect=fake):
			resp = client.complete_for_role("post", "hi")
		self.assertEqual((resp.provider, resp.model), ("glm", "glm-4.7-flash"))
		self.assertEqual(client.engine_report()["main_model"], "glm-4.7-flash")

	def test_report_says_why_the_preferred_model_was_skipped(self):
		"""A key that lands below glm-5.3-flash must name the refusal, not hide it."""
		client = self._client()

		def rule(endpoint, model, probe):
			return self._resp(400, "1211") if model == "glm-5.3-flash" else self._resp()

		fake, _ = self._post(rule)
		with mock.patch("requests.post", side_effect=fake):
			client.complete_for_role("post", "hi")
		report = client.engine_report()
		self.assertEqual(report["preferred_model"], "glm-5.3-flash")
		self.assertEqual(report["main_model"], "glm-5.2")
		self.assertEqual(
			[(r["model"], r["endpoint"], r["code"]) for r in report["refused"]],
			[("glm-5.3-flash", self.CODING, "1211")],
		)

	def test_report_lists_no_refusal_when_the_lead_model_answers(self):
		client = self._client()
		fake, _ = self._post(lambda e, m, p: self._resp())
		with mock.patch("requests.post", side_effect=fake):
			client.complete_for_role("post", "hi")
		report = client.engine_report()
		self.assertEqual((report["main_model"], report["refused"]), ("glm-5.3-flash", []))

	def test_glm_53_runs_low_effort_thinking_with_headroom(self):
		"""5.3 refuses thinking "disabled"; low effort is its documented "off"."""
		client = self._client()
		fake, calls = self._post(lambda e, m, p: self._resp())
		with mock.patch("requests.post", side_effect=fake):
			client.complete_for_role("upgrade", "hi", max_tokens=1000)
		bodies = calls["glm_bodies"]
		self.assertTrue(bodies)
		for body in bodies:
			self.assertEqual(body["model"], "glm-5.3-flash")
			self.assertEqual(body["thinking"], {"type": "enabled"})
			self.assertEqual(body["reasoning_effort"], "low")
		real = [b for b in bodies if b["max_tokens"] != 8]
		self.assertEqual(real[0]["max_tokens"], 1000 + llm_module._GLM_REASONING_HEADROOM)

	def test_thinking_is_disabled_on_older_glm_models(self):
		client = self._client()
		fake, calls = self._post(lambda e, m, p: self._resp(429, "1113") if m == "glm-5.3-flash" else self._resp())
		with mock.patch("requests.post", side_effect=fake):
			resp = client.complete_for_role("upgrade", "hi", max_tokens=1000)
		self.assertEqual(resp.model, "glm-5.2")
		older = [b for b in calls["glm_bodies"] if b["model"] != "glm-5.3-flash"]
		self.assertTrue(older)
		for body in older:
			self.assertEqual(body["thinking"], {"type": "disabled"})
			self.assertNotIn("reasoning_effort", body)
			self.assertIn(body["max_tokens"], (8, 1000))

	def test_key_rejected_everywhere_falls_to_atria(self):
		client = self._client()
		fake, calls = self._post(lambda e, m, p: self._resp(401, "1000"))
		with mock.patch("requests.post", side_effect=fake):
			first = client.complete_for_role("upgrade", "hi")
			second = client.complete_for_role("upgrade", "hi")
		self.assertEqual((first.provider, second.provider), ("atria", "atria"))
		# One probe per host, and none after the latch.
		self.assertEqual(len(calls["glm"]), len(llm_module._GLM_ENDPOINTS))
		report = client.engine_report()
		self.assertEqual((report["live"], report["disabled_reason"]), (False, "auth_failed"))
		self.assertEqual(report["serving"], "atria")
		self.assertEqual(client.provider_for_role("upgrade"), "atria")

	def test_probe_quota_429_keeps_walking_to_a_model_that_answers(self):
		"""Regression: the first probe answered 429 (usage spent) and GLM was
		latched `quota_spent` with one of 28 candidates asked -- the live
		snapshot had `endpoint: null, refused: []`. The limit is on that model,
		so a later one must still get its chance."""
		client = self._client()
		fake, calls = self._post(
			lambda e, m, p: self._resp() if m == "glm-4.7-flash" else self._resp(429, "1310")
		)
		with mock.patch("requests.post", side_effect=fake):
			resp = client.complete_for_role("post", "hi")
		self.assertEqual((resp.provider, resp.model), ("glm", "glm-4.7-flash"))
		self.assertEqual(calls["atria"], [])
		report = client.engine_report()
		self.assertTrue(report["live"])
		self.assertEqual(report["main_model"], "glm-4.7-flash")
		self.assertIn("1310", {r["code"] for r in report["refused"]})

	def test_spent_limit_on_a_real_call_steps_down_before_latching(self):
		"""A usage-limit 429 on a real call used to latch GLM off at once; the
		free models at the end of the chain were never asked."""
		client = self._client()

		def rule(endpoint, model, probe):
			if probe or model == "glm-4.5-flash":
				return self._resp()
			return self._resp(429, "1310")

		fake, calls = self._post(rule)
		with mock.patch("requests.post", side_effect=fake):
			resp = client.complete_for_role("post", "hi")
		self.assertEqual((resp.provider, resp.model), ("glm", "glm-4.5-flash"))
		self.assertEqual(calls["atria"], [])
		self.assertTrue(client.engine_report()["live"])

	def test_glm_then_atria_then_anthropic(self):
		"""The full order: GLM quota spent -> Atria rejects the key -> Anthropic."""
		client = self._client()

		def rule(endpoint, model, probe):
			return self._resp() if probe else self._resp(429, "1310")

		fake, calls = self._post(rule, atria=[self._resp(401)])
		with mock.patch("requests.post", side_effect=fake):
			resp = client.complete_for_role("research", "hi")
		self.assertEqual(resp.provider, "anthropic")
		self.assertEqual(len(calls["atria"]), 1)
		self.assertEqual(calls["anthropic"], [llm_module._ANTHROPIC_MODELS[0]])
		report = client.engine_report()
		self.assertEqual(report["disabled_reason"], "quota_spent")
		self.assertEqual(report["fallback"]["disabled_reason"], "auth_failed")
		self.assertEqual(report["serving"], "anthropic")

	def test_rate_limit_skips_one_call_without_latching(self):
		client = self._client()
		answers = iter([self._resp(429, "1302"), self._resp()])

		def rule(endpoint, model, probe):
			return self._resp() if probe else next(answers)

		fake, calls = self._post(rule)
		with mock.patch("requests.post", side_effect=fake):
			first = client.complete_for_role("post", "hi")
			second = client.complete_for_role("post", "hi")
		self.assertEqual((first.provider, second.provider), ("atria", "glm"))
		self.assertTrue(client.engine_report()["live"])

	def test_refused_request_goes_to_atria_without_retrying(self):
		"""Prompt too long (1261) fails identically on retry; Atria takes it."""
		client = self._client()
		fake, calls = self._post(lambda e, m, p: self._resp() if p else self._resp(400, "1261"))
		with mock.patch("requests.post", side_effect=fake):
			resp = client.complete_for_role("upgrade", "hi")
		self.assertEqual(resp.provider, "atria")
		self.assertEqual(len([c for c in calls["glm"] if not c[2]]), 1)
		self.assertTrue(client.engine_report()["live"])

	def test_second_timeout_latches_glm_off(self):
		import requests
		client = self._client()

		def rule(endpoint, model, probe):
			return self._resp() if probe else requests.Timeout("slow")

		fake, calls = self._post(rule)
		with mock.patch("requests.post", side_effect=fake):
			for _ in range(3):
				self.assertEqual(client.complete_for_role("research", "hi").provider, "atria")
		self.assertEqual(len([c for c in calls["glm"] if not c[2]]), 2)
		self.assertEqual(client.engine_report()["disabled_reason"], "timeout")

	def test_empty_answer_steps_down_the_glm_chain(self):
		client = self._client()

		def rule(endpoint, model, probe):
			if probe or model == "glm-5.1":
				return self._resp()
			return self._resp(text="")

		fake, _ = self._post(rule)
		with mock.patch("requests.post", side_effect=fake):
			resp = client.complete_for_role("post", "hi")
		self.assertEqual((resp.provider, resp.model), ("glm", "glm-5.1"))

	def test_without_glm_key_atria_still_leads(self):
		client = self._client(glm=False)
		self.assertEqual(client.provider, "atria")
		self.assertEqual(client.provider_for_role("upgrade"), "atria")
		report = client.engine_report()
		self.assertEqual((report["key_set"], report["disabled_reason"]), (False, "key_missing"))
		self.assertEqual(report["serving"], "atria")

	def test_engine_report_counts_glm_calls(self):
		client = self._client()
		fake, _ = self._post(lambda e, m, p: self._resp())
		with mock.patch("requests.post", side_effect=fake):
			client.complete_for_role("post", "a")
			client.complete_for_role("upgrade", "b")
		report = client.engine_report()
		self.assertEqual(report["main_provider"], "glm")
		self.assertEqual(report["calls"], {"glm": 2})
		self.assertEqual(report["endpoint"], self.CODING)
		self.assertEqual(report["fallback"]["provider"], "atria")

	def test_glm_secret_is_a_feature(self):
		from bot.status import FEATURE_MAP
		self.assertEqual(FEATURE_MAP["llm_glm"], ["GLM_API_KEY"])

	def test_evolution_gives_glm_the_full_snapshot_budget(self):
		"""Without its own row GLM would fall to the default budget and evolve blind."""
		from bot import evolution
		self.assertEqual(evolution._MAX_READ_BYTES["glm"], evolution._MAX_READ_BYTES["atria"])


class TestDashboardNamesTheEngineThatServes(unittest.TestCase):
	"""Built is not live: a role routed to GLM with no key must not read as GLM."""

	def setUp(self):
		self._saved = {k: os.environ.pop(k, None) for k in ("GLM_API_KEY", "ATRIA_API_KEY", "ANTHROPIC_API_KEY")}

	def tearDown(self):
		for k, v in self._saved.items():
			os.environ.pop(k, None)
			if v is not None:
				os.environ[k] = v

	def test_without_glm_or_atria_key_roles_name_no_live_engine(self):
		from bot.status import _llm_workflows
		flows = _llm_workflows([], set())
		for role, flow in flows.items():
			self.assertEqual(flow["model"], llm_module._GLM_MODELS[0], role)
			self.assertFalse(flow["primary_active"], role)
			# Nothing is configured, so the role is not served by anyone.
			self.assertFalse(flow["active"], role)
			self.assertEqual(flow["fallback_provider"], "atria", role)
			self.assertEqual(flow["fallback_model"], "Atria-Dawn", role)
			self.assertNotIn("last_resort_provider", flow, role)
			self.assertNotIn("last_resort_model", flow, role)

	def test_without_glm_key_atria_serves(self):
		from bot.status import _llm_workflows
		flows = _llm_workflows([], {"ATRIA_API_KEY"})
		for role, flow in flows.items():
			self.assertFalse(flow["primary_active"], role)
			self.assertEqual(flow["serving"], "atria", role)

	def test_with_glm_key_roles_are_served_by_glm(self):
		from bot.status import _llm_workflows
		flows = _llm_workflows([], {"GLM_API_KEY", "ATRIA_API_KEY"})
		for role, flow in flows.items():
			self.assertTrue(flow["primary_active"], role)
			self.assertEqual(flow["serving"], "glm", role)
			self.assertEqual(flow["secret"], "GLM_API_KEY", role)



class TestEvolutionEdits(unittest.TestCase):
	"""
	Existing files change by search/replace, never by a lossy full rewrite.

	Full-file rewrites of large modules were the commonest way a proposal
	destroyed code: payout.py lost 416 lines, code_techs.py 2,069, and the
	doctrine was replaced by a 56-line stub.
	"""

	def setUp(self):
		self.target = Path("bot/earning/_edit_probe.py")
		self.original = "A = 1\nB = 2\nB = 2\n" + "# pad\n" * 1000
		self.target.write_text(self.original, encoding="utf-8")
		self.addCleanup(self.target.unlink, True)

	def _apply(self, change):
		applied = _evo_apply_changes([{"file": "bot/earning/_edit_probe.py", "reason": "r", **change}])
		for ch in applied:
			if ch.get("_backup"):
				self.addCleanup(Path(ch["_backup"]).unlink, True)
		return applied

	def test_unique_edit_applies(self):
		applied = self._apply({"edits": [{"old": "A = 1", "new": "A = 3"}]})
		self.assertEqual(len(applied), 1)
		text = self.target.read_text(encoding="utf-8")
		self.assertTrue(text.startswith("A = 3\n"))
		self.assertEqual(len(text), len(self.original))

	def test_ambiguous_edit_changes_nothing(self):
		self.assertEqual(self._apply({"edits": [{"old": "B = 2", "new": "B = 9"}]}), [])
		self.assertEqual(self.target.read_text(encoding="utf-8"), self.original)

	def test_one_missing_pair_rejects_the_whole_change(self):
		edits = [{"old": "A = 1", "new": "A = 3"}, {"old": "not there", "new": "x"}]
		self.assertEqual(self._apply({"edits": edits}), [])
		self.assertEqual(self.target.read_text(encoding="utf-8"), self.original)

	def test_edits_to_a_protected_file_are_blocked(self):
		before = Path("bot/evolution.py").read_text(encoding="utf-8")
		applied = _evo_apply_changes([{"file": "bot/evolution.py", "reason": "r",
			"edits": [{"old": "MAX_CHANGES       = 3", "new": "MAX_CHANGES = 99"}]}])
		self.assertEqual(applied, [])
		self.assertEqual(Path("bot/evolution.py").read_text(encoding="utf-8"), before)

	def test_rewrite_that_drops_most_of_a_large_file_is_refused(self):
		self.assertEqual(self._apply({"content": "A = 1\n"}), [])
		self.assertEqual(self.target.read_text(encoding="utf-8"), self.original)

	def test_new_file_may_still_be_written_whole(self):
		path = Path("bot/earning/_new_probe.py")
		self.addCleanup(path.unlink, True)
		applied = _evo_apply_changes([{"file": path.as_posix(), "content": "X = 1", "reason": "r"}])
		self.assertEqual(len(applied), 1)


class TestEvolutionBrief(unittest.TestCase):
	"""The engine is told which doctrine step binds, not left to guess from a dump."""

	def _clean(self, **over):
		status = {
			"payout": {"live": True},
			"receipt_check": {"covered": 38, "published_total": 38, "coverage_complete": True,
							  "known_without_footer": 0, "agrees_with_backfill": True},
			"wallet": {"received_total_usd": 0.0, "other_assets": {}},
			"article_rejects": {"counts": {"weak_title": 9, "llm_error": 12}, "total": 21},
		}
		status.update(over)
		return status

	def test_receive_path_off_binds_step_one(self):
		step, ev = evolution_module.checklist_step(self._clean(payout={"live": False, "blocked_reason": "disabled"}))
		self.assertTrue(step.startswith("1"))
		self.assertIn("payout.blocked_reason = 'disabled'", ev)

	def test_posts_without_an_ask_bind_step_one(self):
		rc = {"known_without_footer": 2, "missing": [{"views": 900, "title": "Big post"}]}
		step, ev = evolution_module.checklist_step(self._clean(receipt_check=rc))
		self.assertIn("2 published post(s)", step)
		self.assertTrue(any("Big post" in line for line in ev))

	def test_unobserved_cycle_does_not_bind_step_one(self):
		"""coverage_complete None is unknown (Principle 3k), not a broken path to 'fix'."""
		rc = dict(self._clean()["receipt_check"], coverage_complete=None)
		step, _ = evolution_module.checklist_step(self._clean(receipt_check=rc))
		self.assertTrue(step.startswith("4"))

	def test_money_arriving_binds_step_two(self):
		for wallet in ({"received_total_usd": 1.5}, {"received_total_usd": 0, "other_assets": {"TRX": 10}}):
			step, _ = evolution_module.checklist_step(self._clean(wallet=wallet))
			self.assertTrue(step.startswith("2"), wallet)

	def test_clean_path_at_zero_is_reach_with_rejects_ranked(self):
		step, ev = evolution_module.checklist_step(self._clean())
		self.assertTrue(step.startswith("4"))
		line = next(l for l in ev if l.startswith("article_rejects.counts"))
		self.assertLess(line.index("llm_error=12"), line.index("weak_title=9"))

	def test_doctrine_extract_quotes_the_checklist_and_principles(self):
		text = evolution_module._doctrine_extract()
		self.assertIn("Principle 1", text)
		self.assertIn("### The standing checklist for the next evolution", text)
		self.assertIn("### Candidate channels, scored", text)
		self.assertIn("receipt_check", text)

	def test_missing_doctrine_is_reported_not_raised(self):
		self.assertIn("could not be read", evolution_module._doctrine_extract("docs/_nope.md"))

	def test_prior_proposals_are_deduplicated_with_counts(self):
		log_text = (
			"@@2026-10-18 \U0001F9EC evolve v1.42.0: Add health diagnostic\n\nbot/earning/health.py\nversion.txt\n"
			"@@2026-10-17 \U0001F9EC evolve v1.41.1: Add health diagnostic\n\nbot/earning/health.py\nversion.txt\n"
			"@@2026-10-16 \U0001F9EC evolve v1.41.1: Tune titles\n\nconfig/strategy.json\n"
		)
		text = evolution_module.format_prior_proposals(log_text)
		self.assertIn("2 distinct", text)
		self.assertIn("Add health diagnostic (proposed 2x) [bot/earning/health.py]", text)
		self.assertNotIn("version.txt", text)


class TestPromptLedger(unittest.TestCase):
	"""Every evolution sees the reader-facing prompts and which one to upgrade next."""

	NOW = datetime(2026, 10, 19, tzinfo=timezone.utc)

	def _status(self, *rows):
		recent = [{"code": c, "at": (self.NOW - timedelta(days=d)).isoformat(), "detail": det}
				  for c, d, det in rows]
		return {"article_rejects": {"recent": recent, "counts": {"weak_title": 99}}}

	def test_focus_is_graded_on_the_dated_window(self):
		"""A merged fix must move the focus on; lifetime counts never would."""
		text = evolution_module.prompt_ledger(self._status(
			*[("weak_title", 30, "too long")] * 5, ("fabricated", 1, "latency")), now=self.NOW)
		self.assertIn("PROMPT FOCUS: fabricated lost 1", text)
		self.assertNotIn("weak_title=", text)

	def test_engine_failures_never_become_the_focus(self):
		text = evolution_module.prompt_ledger(self._status(
			*[("llm_error", 1, "timeout")] * 10, ("weak_title", 1, "too long (78 chars)")), now=self.NOW)
		self.assertIn("PROMPT FOCUS: weak_title", text)
		self.assertIn("title rewrite (_revise_title())", text)
		self.assertIn("not fixable by a prompt edit (last 14 days): llm_error=10", text)
		self.assertIn("'too long (78 chars)' x1", text)

	def test_lifetime_counts_are_a_labelled_fallback(self):
		text = evolution_module.prompt_ledger(
			{"article_rejects": {"counts": {"weak_title": 9, "llm_error": 13}}}, now=self.NOW)
		self.assertIn("PROMPT FOCUS: weak_title lost 9", text)
		self.assertIn("lifetime tally", text)

	def test_no_prompt_loss_steers_on_outcome(self):
		text = evolution_module.prompt_ledger(self._status(("llm_error", 1, "")), now=self.NOW)
		self.assertIn("no prompt lost a draft", text)
		self.assertIn("article_interest", text)

	def test_every_ledger_prompt_still_exists(self):
		"""A renamed prompt would leave the engine pointed at text it cannot find."""
		for name, path, where, _ in evolution_module._PROMPT_LEDGER:
			src = pathlib.Path(path).read_text(encoding="utf-8")
			for symbol in re.findall(r"\w+(?=\(\))|\b_?[A-Z][A-Z_]{2,}\b", where):
				self.assertIn(symbol, src, f"{name}: {symbol} not in {path}")

	def test_prompt_files_lead_the_snapshot(self):
		"""newsletter.py once fell past the budget, so its prompt could not be evolved."""
		snapshot = evolution_module._read_codebase(200_000)
		for path in evolution_module._PROMPT_FILES:
			header = f"=== {pathlib.Path(path)} ==="
			self.assertIn(header, snapshot)
			self.assertNotIn("... [truncated]", snapshot.split(header, 1)[1].split("\n=== ", 1)[0])

	def test_reach_step_asks_for_creative_broader_change_not_prompt_default(self):
		clean = {"payout": {"live": True}, "receipt_check": {"agrees_with_backfill": True},
				 "article_rejects": {"counts": {"weak_title": 9}}}
		prompt = evolution_module.build_prompt(clean, "", {})
		self.assertIn("PROMPT LEDGER", prompt)
		self.assertIn("one clue, not the default", prompt)
		self.assertNotIn("PROMPT FOCUS is the default", prompt)
		self.assertIn("highest-leverage creative change", prompt)
		self.assertIn("cosmetic one-line tweak", prompt)
		blocked = evolution_module.build_prompt({"payout": {"live": False}}, "", {})
		self.assertIn("Prompt work waits", blocked)
		compact = evolution_module.build_prompt(clean, "", {}, compact=True)
		self.assertNotIn("PROMPT LEDGER", compact)

	def test_system_prompt_asks_for_expansive_creative_proposals(self):
		system = evolution_module._SYSTEM
		self.assertIn("expand the scope and be more creative", system)
		self.assertIn("coordinated file changes", system)
		self.assertIn("RECENT MERGED PROPOSALS", system)
		self.assertIn("never the gate", system)
		self.assertIn("Never soften the rules", system)

	def test_recent_merged_proposals_are_listed_and_deduplicated(self):
		log_text = (
			"2026-12-07 \U0001F9EC evolve v1.41.1: Add another ALL-CAPS example\n"
			"2026-12-06 \U0001F9EC evolve v1.41.1: Add another ALL-CAPS example\n"
			"2026-12-05 \U0001F9EC evolve v1.42.0: Build a new reach loop\n"
		)
		text = evolution_module.format_recent_proposals(log_text)
		self.assertIn("RECENT MERGED PROPOSALS", text)
		self.assertIn("- 2026-12-07 Add another ALL-CAPS example", text)
		self.assertIn("- 2026-12-05 Build a new reach loop", text)
		self.assertEqual(text.count("Add another ALL-CAPS example"), 1)
		self.assertNotIn("evolve v", text)

	def test_reject_keeps_the_gate_finding_dated_and_bounded(self):
		articles_module._reject("weak_title", "too long (78 chars)")
		self.assertEqual(articles_module._LAST_DETAIL, "too long (78 chars)")
		status = {}
		for _ in range(articles_module._RECENT_REJECTS + 10):
			articles_module._record_reject(status, "weak_title", "too long (78 chars)")
		rec = status["article_rejects"]
		self.assertEqual(len(rec["recent"]), articles_module._RECENT_REJECTS)
		self.assertEqual(rec["counts"]["weak_title"], articles_module._RECENT_REJECTS + 10)
		self.assertEqual(rec["recent"][-1]["detail"], "too long (78 chars)")
		datetime.fromisoformat(rec["recent"][-1]["at"])


class TestEvolutionPrompt(unittest.TestCase):
	"""What the engine is asked, end to end through run(), with no change applied."""

	class _FakeLLM:
		provider = "glm"

		def __init__(self):
			self.calls = []

		def complete_json_for_role(self, role, prompt, system="", max_tokens=0):
			self.calls.append((prompt, system))
			return {"version": "1.0.1", "summary": "nothing clears the bar", "changes": [],
					"direction": "4", "money_path": "reach-only", "verify": "n/a",
					"evidence": ["article_rejects.counts.llm_error = 12"]}

	def _run(self, status):
		llm = self._FakeLLM()
		result = evolution_module.run(llm, status)
		self.assertEqual(len(llm.calls), 1)
		return result, llm.calls[0][0], llm.calls[0][1]

	def test_prompt_carries_brief_doctrine_inventory_not_raw_queues(self):
		status = {
			"version": "1.0.0", "payout": {"live": True},
			"code_tech_earning": {"opportunities": ["x" * 50] * 200},
			"inactive_features": ["llm_anthropic"],
		}
		result, prompt, _ = self._run(status)
		self.assertIn("SITUATION BRIEF", prompt)
		self.assertIn("### The standing checklist for the next evolution", prompt)
		self.assertIn("- docs/passive-income-doctrine.md:", prompt)
		self.assertIn("code_tech_earning: <", prompt)
		self.assertNotIn("x" * 50, prompt)
		self.assertNotIn("inactive_features", prompt)
		self.assertTrue(prompt.rstrip().endswith("JSON only."))
		self.assertIsNone(result.get("branch"))

	def test_schema_asks_for_rationale_and_no_estimate(self):
		_, _, system = self._run({"version": "1.0.0"})
		for key in ('"direction"', '"evidence"', '"money_path"', '"verify"', '"edits"'):
			self.assertIn(key, system)
		self.assertNotIn("estimated_weekly_usd", system)

	def test_rationale_is_persisted_with_the_result(self):
		result, _, _ = self._run({"version": "1.0.0"})
		self.assertEqual(result["money_path"], "reach-only")
		self.assertEqual(result["evidence"], ["article_rejects.counts.llm_error = 12"])

	def test_owner_direction_outranks_the_brief(self):
		prompt = evolution_module.build_prompt(
			{"_overrides": {"improve_suggestion": "profile bio"}}, "",
			{"direction": "cut llm_error rejects"},
		)
		self.assertLess(prompt.index("OWNER DIRECTION"), prompt.index("SITUATION BRIEF"))
		self.assertIn("cut llm_error rejects", prompt)
		self.assertIn("profile bio", prompt)

	def test_commit_message_carries_the_rationale(self):
		msg = evolution_module._commit_message("1.2.3", "fix titles", {
			"direction": "step 4", "evidence": ["a = 1"], "verify": "test_x"})
		subject, _, body = msg.partition("\n\n")
		self.assertTrue(subject.endswith("evolve v1.2.3: fix titles"))
		self.assertIn("direction: step 4", body)
		self.assertIn("  - a = 1", body)


class TestLeadsChangeFromDayToDay(unittest.TestCase):
	"""The Leads page showed almost the same rows every day.

    A fetched asset scores nearly the same at two hours and at two weeks, so by
    score alone the stable rows won every refresh and fresh rows were found
    (`new_ranked_count: 8`) and then cut (`new_count: 0`). These pin the pieces
    that fixed it: a freshness quota, a per-source cap, and fetchers that read
    what was posted lately.
    """

	def _op(self, source, hours, score, name):
		return code_techs_module.Opportunity(
			title=name, url=f"https://x/{source}/{name}",
			source=source, buyer="", kind="asset", score=score, score_parts={}, value_usd=None,
			value_basis="none", value_note="", posted_at=None, discovered_at="", age_hours=hours,
			reason="", next_step="", codex_prompt="",
		)

	def test_fresh_rows_are_kept_even_when_stable_rows_score_higher(self):
		stable = [self._op("github", 900.0, 60, f"s{i}") for i in range(10)]
		fresh = [self._op("devto", 5.0, 40, f"f{i}") for i in range(4)]
		kept = code_techs_module._apply_channel_share(
			stable + fresh, {"min_channel_share": 0, "min_fresh_share": 0.5, "fresh_hours": 72}, 8
		)
		self.assertEqual(len(kept), 8)
		self.assertEqual(sum(1 for op in kept if op.source == "devto"), 4)

	def test_no_quota_means_the_old_behaviour(self):
		stable = [self._op("github", 900.0, 60, f"s{i}") for i in range(6)]
		fresh = [self._op("devto", 5.0, 40, f"f{i}") for i in range(4)]
		kept = code_techs_module._apply_channel_share(stable + fresh, {"min_channel_share": 0}, 6)
		self.assertTrue(all(op.source == "github" for op in kept))

	def test_one_source_cannot_fill_the_page(self):
		rows = [self._op("medium", float(i), 50, f"m{i}") for i in range(10)]
		rows += [self._op("hacker-news", float(i), 45, f"h{i}") for i in range(3)]
		kept = code_techs_module._apply_channel_share(
			rows, {"min_channel_share": 0, "min_fresh_share": 1.0, "per_source_cap": 4}, 20
		)
		self.assertEqual(sum(1 for op in kept if op.source == "medium"), 4)
		self.assertEqual(sum(1 for op in kept if op.source == "hacker-news"), 3)

	def test_curated_rows_ignore_the_source_cap(self):
		rows = [self._op("local-playbook", None, 90, f"p{i}") for i in range(5)]
		kept = code_techs_module._apply_channel_share(
			rows, {"min_channel_share": 0, "per_source_cap": 2}, 10
		)
		self.assertEqual(len(kept), 5)

	def test_a_new_repo_is_stamped_with_its_birth_not_its_last_push(self):
		queries = []

		def fake_get(url, **kwargs):
			queries.append(kwargs.get("params") or {})
			return _StubResp({"items": [{
				"full_name": "a/new-tool", "html_url": "https://github.com/a/new-tool",
				"description": "A chrome extension", "stargazers_count": 12, "forks_count": 2,
				"topics": ["chrome-extension"], "created_at": "2026-11-01T00:00:00Z",
				"pushed_at": "2026-11-04T00:00:00Z",
			}]})

		original = code_techs_module.requests.get
		try:
			code_techs_module.requests.get = fake_get
			leads = _fetch_github_leads({"github_new_searches": ["topic:chrome-extension"], "github_new_days": 14})
		finally:
			code_techs_module.requests.get = original

		self.assertEqual(leads[0]["posted_at"], "2026-11-01T00:00:00Z")
		self.assertIn("new-repo", leads[0]["labels"])
		self.assertIn("created:>", queries[0]["q"])
		self.assertEqual(queries[0]["sort"], "stars")

	def test_star_farmed_new_repos_are_dropped(self):
		def fake_get(url, **kwargs):
			return _StubResp({"items": [{
				"full_name": "x/farm", "html_url": "https://github.com/x/farm", "description": "Full tool",
				"stargazers_count": 300, "forks_count": 0, "topics": [],
				"created_at": "2026-11-01T00:00:00Z", "pushed_at": "2026-11-04T00:00:00Z",
			}]})

		original = code_techs_module.requests.get
		try:
			code_techs_module.requests.get = fake_get
			leads = _fetch_github_leads({"github_new_searches": ["topic:developer-tools"]})
		finally:
			code_techs_module.requests.get = original
		self.assertEqual(leads, [])

	def test_the_cracked_software_seen_on_a_star_farm_listing_is_prohibited(self):
		for title in (
			"Instagram Liker Bot 2023", "Metatrader 5 Bot Full working installer",
			"Discord Server Raider 2026", "Autodesk Inventor 2026 full working installer",
		):
			self.assertTrue(code_techs_module._prohibited({"title": title}), title)
		self.assertFalse(code_techs_module._prohibited({"title": "Show HN: a CLI that checks your docs"}))

	def test_devto_keeps_recent_posts_about_earning_only(self):
		posts = [
			{"title": "I shipped a Chrome extension and made my first sale", "description": "",
			 "url": "https://dev.to/a/first-sale", "published_at": _hours_ago_iso(20)},
			{"title": "Auth0 FGA questions", "description": "tutorial", "url": "https://dev.to/a/auth",
			 "published_at": _hours_ago_iso(20)},
			{"title": "My side project revenue, a year on", "description": "", "url": "https://dev.to/a/old",
			 "published_at": _hours_ago_iso(24 * 40)},
		]
		original = code_techs_module.requests.get
		try:
			code_techs_module.requests.get = lambda url, **kw: _StubResp(posts)
			leads = code_techs_module._fetch_devto_leads({"devto_tags": ["sideproject"], "devto_max_age_days": 14})
		finally:
			code_techs_module.requests.get = original
		self.assertEqual([lead["url"] for lead in leads], ["https://dev.to/a/first-sale"])
		self.assertEqual(leads[0]["kind"], "asset")

	def test_a_throttled_source_costs_only_that_source(self):
		original = code_techs_module.requests.get
		try:
			code_techs_module.requests.get = lambda url, **kw: _StubResp(status_code=429)
			self.assertEqual(code_techs_module._fetch_devto_leads({"devto_tags": ["x"]}), [])
			self.assertEqual(code_techs_module._fetch_medium_leads({"medium_tags": ["x"]}), [])
			self.assertEqual(code_techs_module._fetch_hn_show_leads({"hn_show_searches": ["x"]}), [])
		finally:
			code_techs_module.requests.get = original

	def test_show_hn_launches_use_the_by_date_endpoint(self):
		urls = []

		def fake_get(url, **kwargs):
			urls.append(url)
			return _StubResp({"hits": [
				{"title": "Show HN: A Chrome extension for tabs", "objectID": "1", "created_at": _hours_ago_iso(3)},
				{"title": "Show HN: My dating app", "objectID": "2", "created_at": _hours_ago_iso(3)},
			]})

		original = code_techs_module.requests.get
		try:
			code_techs_module.requests.get = fake_get
			leads = code_techs_module._fetch_hn_show_leads({"hn_show_searches": ["chrome extension"]})
		finally:
			code_techs_module.requests.get = original
		self.assertTrue(urls[0].endswith("/search_by_date"))
		self.assertEqual([lead["title"] for lead in leads], ["Show HN: A Chrome extension for tabs"])

	def test_the_bots_own_posts_are_not_leads(self):
		own = "https://dev.to/me/my-post"
		leads = [
			{"title": "My post about revenue", "url": own + "?utm=x", "source": "devto", "kind": "asset",
			 "body": "", "labels": [], "posted_at": _hours_ago_iso(2)},
			{"title": "Someone else's launch", "url": "https://dev.to/o/theirs", "source": "devto", "kind": "asset",
			 "body": "", "labels": [], "posted_at": _hours_ago_iso(2)},
		]
		status = {"article_history": {"own_urls": [own]}}
		original = code_techs_module._fetch_online_leads
		# run() writes the markdown report and calls the LLM. Stub both.
		original_report = code_techs_module._write_report
		original_brief = code_techs_module._online_ai_brief
		try:
			code_techs_module._fetch_online_leads = lambda cfg: leads
			code_techs_module._write_report = lambda state, leads=None: None
			code_techs_module._online_ai_brief = lambda llm, leads, cfg: {}
			code_techs_module.run(None, status)
		finally:
			code_techs_module._fetch_online_leads = original
			code_techs_module._write_report = original_report
			code_techs_module._online_ai_brief = original_brief
		urls = [op["url"] for op in status["code_tech_earning"]["opportunities"]]
		self.assertIn("https://dev.to/o/theirs", urls)
		self.assertNotIn(own + "?utm=x", urls)

	def test_the_snapshot_keeps_the_fresh_quota_when_it_is_smaller_than_the_report(self):
		"""run() ranks at `max_items` and then keeps `status_max_items`. A plain
		slice of that list undid the quota, because fresh rows score lowest."""
		stale = [{
			"title": f"Stale tool {i}", "url": f"https://x/stale/{i}", "source": "github", "kind": "asset",
			"body": "free tooling " * 5, "labels": ["reuse", "one-time-setup"], "posted_at": _hours_ago_iso(900 + i),
		} for i in range(30)]
		fresh = [{
			"title": f"Fresh post {i}", "url": f"https://x/fresh/{i}", "source": "medium", "kind": "asset",
			"body": "", "labels": [], "posted_at": _hours_ago_iso(2 + i),
		} for i in range(8)]
		status: dict = {}
		original = code_techs_module._fetch_online_leads
		original_report = code_techs_module._write_report
		original_brief = code_techs_module._online_ai_brief
		original_config = code_techs_module._config
		try:
			code_techs_module._fetch_online_leads = lambda cfg: stale + fresh
			code_techs_module._write_report = lambda state, leads=None: None
			code_techs_module._online_ai_brief = lambda llm, leads, cfg: {}
			code_techs_module._config = lambda: {
				"enabled": True, "max_items": 40, "status_max_items": 12, "min_score": 0,
				"min_channel_share": 0, "min_fresh_share": 0.5, "fresh_hours": 72,
			}
			code_techs_module.run(None, status)
		finally:
			code_techs_module._fetch_online_leads = original
			code_techs_module._write_report = original_report
			code_techs_module._online_ai_brief = original_brief
			code_techs_module._config = original_config
		shown = status["code_tech_earning"]["opportunities"]
		self.assertEqual(len(shown), 12)
		self.assertGreaterEqual(sum(1 for op in shown if op["source"] == "medium"), 6)



class TestSharedLedgerAndSelection(unittest.TestCase):
	"""`stamp_from_ledger` and `select_fresh_first`: what makes "added when" true."""

	def setUp(self):
		from datetime import datetime, timezone
		self.now = datetime(2026, 11, 5, 12, 0, tzinfo=timezone.utc)

	def _stamp(self, items, ledger=None, **kw):
		from bot.earning._shared import stamp_from_ledger
		return stamp_from_ledger(items, ledger, lambda r: str(r.get("id") or ""), self.now, **kw)

	def test_a_row_the_cap_dropped_keeps_its_stamp_when_it_returns(self):
		# Refresh 1 saw A and B. Refresh 2 showed only A (B was cut). Refresh 3
		# brings B back: stamp_first_seen, reading only the displayed list,
		# would call it "just now". The ledger remembers the whole pool.
		old = "2026-11-01T00:00:00+00:00"
		rows, ledger = self._stamp([{"id": "A"}, {"id": "B"}], {"A": old, "B": old})
		self.assertEqual({r["discovered_at"] for r in rows}, {old})
		rows, ledger = self._stamp([{"id": "B"}], ledger)
		self.assertEqual(rows[0]["discovered_at"], old)

	def test_unknown_row_is_stamped_now_and_remembered(self):
		rows, ledger = self._stamp([{"id": "N"}], {})
		self.assertEqual(rows[0]["discovered_at"], self.now.isoformat(timespec="seconds"))
		self.assertIn("N", ledger)

	def test_displayed_rows_seed_a_missing_ledger(self):
		# First deploy: no ledger yet, but the previous snapshot has stamps.
		seed = [{"id": "A", "discovered_at": "2026-10-30T00:00:00+00:00"}]
		rows, _ = self._stamp([{"id": "A"}], None, seed=seed)
		self.assertEqual(rows[0]["discovered_at"], "2026-10-30T00:00:00+00:00")

	def test_ledger_forgets_old_departed_rows_and_stays_bounded(self):
		ledger = {"gone": "2026-01-01T00:00:00+00:00", "recent": "2026-11-01T00:00:00+00:00"}
		_, out = self._stamp([{"id": "X"}], ledger, keep_days=45)
		self.assertNotIn("gone", out)
		self.assertIn("recent", out)
		many = {f"k{i}": f"2026-11-0{1 + i % 4}T00:00:00+00:00" for i in range(50)}
		_, out = self._stamp([], many, max_entries=10)
		self.assertLessEqual(len(out), 10)

	def test_bad_input_never_raises(self):
		for items, ledger in ((None, None), ("x", 3), ([None, 5, {"title": "no id"}], [1])):
			self._stamp(items, ledger)

	def _row(self, ident, score, hours_old):
		from datetime import timedelta
		return {"id": ident, "title": ident, "score": score,
				"discovered_at": (self.now - timedelta(hours=hours_old)).isoformat()}

	def test_newest_rows_get_slots_ahead_of_the_score_cut(self):
		from bot.earning._shared import select_fresh_first
		rows = [self._row(f"old{i}", 90 - i, 500) for i in range(6)] + [self._row("new", 5, 1)]
		plain = select_fresh_first(rows, 4, self.now, fresh_share=0)
		self.assertNotIn("new", [r["id"] for r in plain])
		mixed = select_fresh_first(rows, 4, self.now, fresh_share=0.5, fresh_hours=72)
		self.assertIn("new", [r["id"] for r in mixed])
		self.assertEqual(len(mixed), 4)

	def test_selection_never_returns_more_than_cap_or_duplicates(self):
		from bot.earning._shared import select_fresh_first
		rows = [self._row(f"r{i}", i, 1) for i in range(10)]
		out = select_fresh_first(rows, 5, self.now, fresh_share=1.0)
		self.assertEqual(len(out), 5)
		self.assertEqual(len({r["id"] for r in out}), 5)
		self.assertEqual(select_fresh_first(rows, 0, self.now), [])
		self.assertEqual(select_fresh_first([], 5, self.now), [])


class TestResearchFeed(unittest.TestCase):
	"""Prize and bounty feeds beyond CTF: research only, and every row dated."""

	def setUp(self):
		from datetime import datetime, timezone
		import bot.earning.research_feed as R
		self.R = R
		self.now = datetime(2026, 11, 5, 12, 0, tzinfo=timezone.utc)
		self.cfg = dict(R._DEFAULTS)

	# --- Devpost
	def _devpost(self, **over):
		raw = {
			"id": 1, "title": "Sample Hack", "url": "https://sample.devpost.com/", "open_state": "open",
			"displayed_location": {"location": "Online"}, "invite_only": False, "winners_announced": False,
			"submission_period_dates": "Nov 01 - Dec 01, 2026",
			"prize_amount": "$<span data-currency-value>1,000</span>", "prizes_counts": {"cash": 1, "other": 0},
			"themes": [{"name": "Beginner Friendly"}, {"name": "Gaming"}], "organization_name": "Org",
		}
		raw.update(over)
		return raw

	def test_devpost_date_ranges(self):
		r = self.R._devpost_range
		start, end = r("Oct 15 - Nov 05, 2026")
		self.assertEqual((start.month, start.day, end.month, end.day), (10, 15, 11, 5))
		start, end = r("Nov 04 - 11, 2026")
		self.assertEqual((start.month, end.month, end.day), (11, 11, 11))
		start, end = r("Dec 20 - Jan 10, 2027")
		self.assertEqual((start.year, end.year), (2026, 2027))
		self.assertEqual(r("whenever"), (None, None))
		self.assertEqual(r(None), (None, None))

	def test_devpost_prize_reads_cleanly_and_is_the_organisers_claim(self):
		row = self.R.build_devpost(self._devpost(), self.cfg, self.now)
		self.assertEqual(row["prize"], "$1,000 in prizes")
		self.assertTrue(row["pays"])
		self.assertTrue(row["beginner"])
		self.assertEqual(row["kyc"], "not published")

	def test_devpost_drops_what_the_owner_cannot_enter(self):
		for over in (
			{"displayed_location": {"location": "SVAI Hub"}},
			{"invite_only": True},
			{"winners_announced": True},
			{"submission_period_dates": "Sep 01 - Oct 01, 2026"},
			{"open_state": "ended"},
		):
			self.assertIsNone(self.R.build_devpost(self._devpost(**over), self.cfg, self.now), over)

	def test_devpost_without_a_cash_prize_does_not_claim_one(self):
		row = self.R.build_devpost(self._devpost(prizes_counts={"cash": 0, "other": 2}, prize_amount="$0"), self.cfg, self.now)
		self.assertFalse(row["pays"])
		self.assertEqual(row["prize"], "")

	# --- Superteam
	def _superteam(self, **over):
		raw = {"slug": "a-bounty", "title": "A bounty", "rewardAmount": 500, "token": "USDC",
			   "deadline": "2026-11-20T00:00:00.000Z", "type": "bounty", "compensationType": "fixed",
			   "isWinnersAnnounced": False, "sponsor": {"name": "Sponsor"}, "_count": {"Submission": 12}}
		raw.update(over)
		return raw

	def test_superteam_row(self):
		row = self.R.build_superteam(self._superteam(), self.cfg, self.now)
		self.assertEqual(row["prize"], "500 USDC")
		self.assertTrue(row["crypto"])
		self.assertEqual(row["url"], "https://superteam.fun/earn/listing/a-bounty")
		self.assertEqual(row["deadline"][:10], "2026-11-20")

	def test_superteam_drops_gigs_and_finished_listings(self):
		for over in (
			{"compensationType": "variable"}, {"deadline": "2026-11-01T00:00:00.000Z"},
			{"isWinnersAnnounced": True}, {"rewardAmount": 0}, {"slug": ""},
		):
			self.assertIsNone(self.R.build_superteam(self._superteam(**over), self.cfg, self.now), over)

	# --- Immunefi
	def _immunefi(self, **over):
		raw = {"slug": "proj", "project": "Proj", "maxBounty": 50000, "kyc": False, "isPaused": False,
			   "inviteOnly": False, "rewardsToken": "USDC", "launchDate": "2026-10-01T00:00:00.000Z",
			   "productType": ["smart_contract"], "updatedDate": "2026-11-05T01:00:00.000Z"}
		raw.update(over)
		return raw

	def test_immunefi_uses_launch_date_never_the_daily_changing_update(self):
		row = self.R.build_immunefi(self._immunefi(), self.cfg, self.now)
		self.assertEqual(row["posted_at"][:10], "2026-10-01")
		self.assertEqual(row["kyc"], "not required")
		self.assertTrue(row["crypto"])

	def test_immunefi_does_not_list_programs_that_ask_for_kyc(self):
		self.assertIsNone(self.R.build_immunefi(self._immunefi(kyc=True), self.cfg, self.now))
		self.assertIsNone(self.R.build_immunefi(self._immunefi(isPaused=True), self.cfg, self.now))
		self.assertIsNone(self.R.build_immunefi(self._immunefi(inviteOnly=True), self.cfg, self.now))
		self.assertIsNone(self.R.build_immunefi(self._immunefi(maxBounty=0), self.cfg, self.now))

	# --- DEV challenges
	def _post(self, title, path="/devteam/x-1", days=1):
		from datetime import timedelta
		return {"id": 5, "title": title, "path": path, "url": "https://dev.to" + path, "description": "d",
				"published_timestamp": (self.now - timedelta(days=days)).isoformat()}

	def test_only_devs_own_invitations_are_challenges(self):
		ok = self.R.build_challenge(self._post("Join the Presage SDK Challenge: $3,000 in Prizes Across 10 Winners!"), self.cfg, self.now)
		self.assertEqual(ok["prize"], "$3,000 in prizes")
		for title, path in (
			("Congrats to the Sanity Challenge Winners!", "/devteam/x"),
			("Top 7 Featured DEV Posts of the Week", "/devteam/x"),
			("Join the Foo Challenge", "/someone/x"),
		):
			self.assertIsNone(self.R.build_challenge(self._post(title, path), self.cfg, self.now), title)
		self.assertIsNone(self.R.build_challenge(self._post("Join the Old Challenge", days=30), self.cfg, self.now))

	# --- Content screen: owner rule, top priority
	def test_prohibited_and_wagering_rows_never_reach_the_page(self):
		for title in (
			"Porn site downloader hackathon", "Casino game jam", "Premier League Predictions content",
			"Write a thread on $CHIMP Fair Launch", "Crack and keygen contest",
		):
			row = self.R._row("s", title, "crypto-bounty", title, "https://x", self.cfg, now=self.now)
			self.assertNotEqual(self.R.screen(row), "", title)
		clean = self.R._row("s", 1, "hackathon", "Build an accessible game with a screen reader", "https://x", self.cfg, now=self.now)
		self.assertEqual(self.R.screen(clean), "")

	def test_collect_screens_before_the_pool(self):
		raw = {"superteam": [self._superteam(slug="bad", title="Premier League Predictions"), self._superteam(slug="good")]}
		pool, stats = self.R.collect(raw, self.cfg, self.now)
		self.assertEqual([r["id"] for r in pool], ["superteam:good"])
		entry = next(s for s in stats if s["source"] == "superteam")
		self.assertEqual((entry["fetched"], entry["kept"], entry["screened"]), (2, 1, 1))

	# --- run(): what the orchestrator persists
	def _build(self, name):
		def build(raw, cfg, now):
			return self.R._row(name, raw["id"], "hackathon" if name == "a" else "challenge", raw["title"],
							   "https://x/" + str(raw["id"]), cfg, prize="$100", pays=True, now=now)
		return build

	def _fake_sources(self, store):
		return [(n, n, (lambda cfg, now, n=n: store[n]), self._build(n)) for n in ("a", "b")]

	def _run(self, store, status, cfg=None):
		cfg = {**self.cfg, "refresh_hours": 1, **(cfg or {})}
		with mock.patch.object(self.R, "SOURCES", self._fake_sources(store)), mock.patch.object(self.R, "config", return_value=cfg):
			return self.R.run(None, status)

	def _expire(self, status):
		status["research_feed"]["last_refresh_at"] = "2000-01-01T00:00:00+00:00"

	def test_every_row_is_dated_and_an_arrival_is_stamped_later_than_what_was_there(self):
		status, store = {}, {"a": [{"id": 1, "title": "One"}], "b": []}
		self._run(store, status)
		self.assertTrue(all(r.get("discovered_at") for r in status["research_feed"]["items"]))
		# Pretend the first row was listed last week, then a second one arrives.
		week = "2026-10-29T00:00:00+00:00"
		status["research_feed"]["first_seen"] = {"a:1": week}
		self._expire(status)
		store["a"].append({"id": 2, "title": "Two"})
		self._run(store, status)
		stamps = {r["title"]: r["discovered_at"] for r in status["research_feed"]["items"]}
		self.assertEqual(stamps["One"], week)
		self.assertGreater(stamps["Two"], week)

	def test_a_row_cut_by_the_cap_and_back_keeps_its_added_time(self):
		status = {}
		store = {"a": [{"id": i, "title": f"T{i}"} for i in range(4)], "b": []}
		self._run(store, status, {"per_category_cap": 2})
		ledger = dict(status["research_feed"]["first_seen"])
		self.assertEqual(len(ledger), 4)  # the whole pool is remembered, not what was shown
		# Pretend the first sighting was last week, shrink the pool, then restore it.
		week = "2026-10-29T00:00:00+00:00"
		status["research_feed"]["first_seen"] = {k: week for k in ledger}
		self._expire(status)
		self._run({"a": [{"id": 0, "title": "T0"}], "b": []}, status, {"per_category_cap": 2})
		self._expire(status)
		self._run(store, status, {"per_category_cap": 2})
		items = status["research_feed"]["items"]
		self.assertTrue(items)
		for row in items:
			self.assertEqual(row["discovered_at"], week, row["id"])

	def test_an_unreadable_source_keeps_its_last_good_rows(self):
		status, store = {}, {"a": [{"id": 1, "title": "One"}], "b": [{"id": 9, "title": "Nine"}]}
		self._run(store, status)
		self._expire(status)
		store["b"] = None
		actions = self._run(store, status)
		state = status["research_feed"]
		self.assertTrue(actions[0]["success"])
		self.assertEqual(state["last_reason"], "partial")
		self.assertEqual(state["failed_sources"], ["b"])
		self.assertEqual(sorted(r["title"] for r in state["items"]), ["Nine", "One"])

	def test_every_source_failing_is_not_an_empty_month(self):
		status, store = {}, {"a": [{"id": 1, "title": "One"}], "b": []}
		self._run(store, status)
		self._expire(status)
		actions = self._run({"a": None, "b": None}, status)
		self.assertFalse(actions[0]["success"])
		self.assertEqual(status["research_feed"]["last_reason"], "fetch_failed")
		self.assertEqual(len(status["research_feed"]["items"]), 1)

	def test_never_reports_money_and_respects_the_interval(self):
		status, store = {}, {"a": [{"id": 1, "title": "One"}], "b": []}
		self.assertEqual(self._run(store, status)[0]["estimated_usd"], 0.0)
		self.assertEqual(self._run({"a": None, "b": None}, status, {"refresh_hours": 24}), [])
		self.assertEqual(self._run({"a": [], "b": []}, {}, {"enabled": False}), [])

	def test_status_payload_stays_bounded(self):
		import json
		status = {}
		store = {
			"a": [{"id": i, "title": "A fairly long hackathon title that goes on and on " + str(i)} for i in range(60)],
			"b": [{"id": i, "title": "A challenge announcement title number " + str(i)} for i in range(60)],
		}
		self._run(store, status, {"per_category_cap": 16})
		size = len(json.dumps(status["research_feed"]))
		# status.json is committed hourly; two full categories plus the ledger.
		self.assertLess(size, 45_000, size)

	def test_prohibited_table_is_shared_with_leads(self):
		from bot.earning import _shared, code_techs
		self.assertIs(code_techs._PROHIBITED_PATTERNS, _shared.PROHIBITED_PATTERNS)
		self.assertEqual(code_techs._prohibited({"title": "free keygen"}), "piracy")


class TestAiAccessFeeds(unittest.TestCase):
	"""Free AI APIs and startup credit programmes: access rows, never prizes or money."""

	def setUp(self):
		import bot.earning.research_feed as R
		self.R = R
		self.now = datetime(2026, 11, 16, 12, 0, tzinfo=timezone.utc)
		self.cfg = dict(R._DEFAULTS)

	DIRECTORY = (
		"# Free-LLM\n\n```python\n# Not a heading: a comment in a code fence\n```\n\n"
		"### Permanent Free Tiers\n\n"
		"| Provider | Credit Card? | Rate Limit | Key Models |\n|:---|:---:|:---|:---|\n"
		"| [Groq](https://console.groq.com/) | No | 30 RPM | GPT-OSS 120B |\n"
		"| [NVIDIA NIM](https://build.nvidia.com/) | Phone verification | 40 RPM | Nemotron |\n"
		"| [Paid Thing](https://paid.example/) | Card required | 5 RPM | Foo |\n\n"
		"### One-Time Trial Credits\n\n"
		"| Provider | Credit Card? | Credit Amount | Expiry | Key Models |\n|---|---|---|---|---|\n"
		"| [Trial Co](https://trial.example/) | Registration | $5 | 30 days | Bar |\n\n"
		"### Local / Self-Hosted\n\n| Tool | Type | Highlights |\n|---|---|---|\n| Ollama | local | runs offline |\n\n"
		"## Quick Reference\n\n| Provider | Base URL | Get API Key |\n|---|---|---|\n| Groq | `https://x` | [k](https://k) |\n"
	)

	def _directory_rows(self):
		with mock.patch.object(self.R, "_get_text", return_value=self.DIRECTORY):
			raw = self.R.fetch_freellm_directory(self.cfg, self.now)
		return {r["title"]: r for r in (self.R.build_freellm_directory(x, self.cfg, self.now) for x in raw)}

	# --- parsing
	def test_directory_reads_the_tier_from_the_section_and_skips_what_is_not_an_api(self):
		rows = self._directory_rows()
		self.assertEqual(set(rows), {"Groq", "NVIDIA NIM", "Paid Thing", "Trial Co"})  # no Ollama, no base-URL table
		self.assertEqual((rows["Groq"]["tier"], rows["Groq"]["card"]), ("permanent", "none"))
		self.assertEqual(rows["NVIDIA NIM"]["card"], "phone")
		self.assertEqual(rows["Paid Thing"]["card"], "card")
		self.assertEqual((rows["Trial Co"]["tier"], rows["Trial Co"]["card"], rows["Trial Co"]["prize"]), ("trial", "signup", "$5 trial credits"))
		self.assertEqual(rows["Groq"]["category"], "ai-free")
		self.assertEqual(rows["Groq"]["url"], "https://console.groq.com/")

	def test_a_row_is_access_never_money(self):
		for row in self._directory_rows().values():
			self.assertFalse(row["pays"])
			self.assertFalse(row["crypto"])

	def test_a_layout_change_is_an_unreadable_source_not_an_empty_one(self):
		with mock.patch.object(self.R, "_get_text", return_value="# Free-LLM\n\nNo tables any more.\n"):
			self.assertIsNone(self.R.fetch_freellm_directory(self.cfg, self.now))
			self.assertIsNone(self.R.fetch_freellm_net(self.cfg, self.now))
			self.assertIsNone(self.R.fetch_mnfst(self.cfg, self.now))
		with mock.patch.object(self.R, "_get_text", return_value=None):
			self.assertIsNone(self.R.fetch_bootstrapped(self.cfg, self.now))
			self.assertIsNone(self.R.fetch_builders(self.cfg, self.now))
		with mock.patch.object(self.R, "_get", return_value=None):
			self.assertIsNone(self.R.fetch_sourcey(self.cfg, self.now))

	def test_freellm_net_takes_the_key_link_from_an_anchor_and_marks_renewable(self):
		text = (
			"| Provider | Free Models | Credit Card? | Max Context | Modalities | Get API Key |\n|---|---|---|---|---|---|\n"
			"| Cloudflare Workers AI | 41 | No | 262K | Multimodal | <a href=\"https://dash.cloudflare.com/k\" target=\"_blank\">→</a> |\n\n"
			"| Provider | Free Models | Credit Model | Max Context | Modalities | Get API Key |\n|---|---|---|---|---|---|\n"
			"| OpenRouter | 21 | Free tier + $10 topup → 1K RPD | 1M | Multimodal | <a href=\"https://openrouter.ai/k\">→</a> |\n"
		)
		with mock.patch.object(self.R, "_get_text", return_value=text):
			raw = self.R.fetch_freellm_net(self.cfg, self.now)
		rows = {r["title"]: r for r in (self.R.build_freellm_net(x, self.cfg, self.now) for x in raw)}
		self.assertEqual(rows["Cloudflare Workers AI"]["url"], "https://dash.cloudflare.com/k")
		self.assertEqual(rows["Cloudflare Workers AI"]["prize"], "41 free models")
		self.assertEqual(rows["OpenRouter"]["tier"], "renewable")

	def test_mnfst_headings_become_rows_with_the_first_sentence(self):
		text = (
			"### [Aion Labs](https://www.aionlabs.ai/keys) 🇮🇱\n\nPermanent free tier, no credit card required. 15 RPM.\n\n"
			"Base URL: `https://api.aionlabs.ai/v1`\n\n| Model Name | Context |\n|---|---|\n| a | 1 |\n\n"
			"### [Promo Co](https://promo.example/) 🇺🇸\n\nSign-up credits that expire in 30 days. Card needed.\n"
		)
		with mock.patch.object(self.R, "_get_text", return_value=text):
			raw = self.R.fetch_mnfst(self.cfg, self.now)
		rows = {r["title"]: r for r in (self.R.build_mnfst(x, self.cfg, self.now) for x in raw)}
		self.assertEqual((rows["Aion Labs"]["card"], rows["Aion Labs"]["tier"]), ("none", "permanent"))
		self.assertEqual((rows["Promo Co"]["card"], rows["Promo Co"]["tier"]), ("card", "trial"))
		self.assertIn("15 RPM", rows["Aion Labs"]["detail"])

	# --- startups
	def test_eligibility_ranks_open_above_conditions_above_gated(self):
		e = self.R._eligibility
		self.assertEqual(e("$1K open to all; higher tiers require VC affiliation"), "open")
		self.assertEqual(e("Backed by Anthropic's VC partners"), "gated")
		self.assertEqual(e("The startup is venture-backed and at Series B or earlier"), "gated")
		self.assertEqual(e("Funded startups"), "gated")
		# A ceiling a small company passes is a condition, not a gate.
		self.assertEqual(e("Company has raised less than $10,000,000; pre-Series B"), "conditions")
		self.assertEqual(e(""), "unstated")

	def test_bootstrapped_rows_carry_the_model_columns_and_are_open_to_a_solo_company(self):
		text = (
			"## Credits for AI models\n\n"
			"| Program | Bootstrapped gets | Expires | Claude | GPT | Open models | We got | Checked |\n|---|---|---|---|---|---|---|---|\n"
			"| [OpenRouter Startup Program](https://openrouter.ai/startups) | up to $3,000 | 6 months | yes | yes | yes | - | 2026-11-14 |\n\n"
			"## Free tiers, no application\n\n"
			"| Program | What you get | Expires | Catch | Checked |\n|---|---|---|---|---|\n"
			"| [NVIDIA Inception](https://www.nvidia.com/startups) | free | none | Under 10 years old | 2026-11-09 |\n"
		)
		with mock.patch.object(self.R, "_get_text", return_value=text):
			raw = self.R.fetch_bootstrapped(self.cfg, self.now)
		rows = {r["title"]: r for r in (self.R.build_bootstrapped(x, self.cfg, self.now) for x in raw)}
		router = rows["OpenRouter Startup Program"]
		self.assertEqual(router["category"], "ai-startup")
		self.assertIn("Claude: yes", router["detail"])
		self.assertEqual(router["eligibility"], "conditions")
		self.assertEqual(rows["NVIDIA Inception"]["eligibility"], "open")
		self.assertFalse(router["pays"])

	def _sourcey_offer(self, **over):
		offer = {
			"offer_id": "off_1", "slug": "s", "title": "Up to $10,000 in credits", "summary": "Credits for AI startups.",
			"lifecycle": "active", "access": {"availability": "public", "url": "https://v.example/startups"},
			"economics": {"benefits": [{"kind": "credit"}]}, "effective_from": "2026-11-10T00:00:00Z",
			"eligibility": {"rule": {"kind": "all", "rules": [
				{"kind": "predicate", "statement": "Company is under 3 years old."},
				{"kind": "manual", "statement": "Open to all early-stage teams."},
			]}},
		}
		offer.update(over)
		return offer

	def _sourcey(self, offer, *, category="ai-ml", name="Vendor"):
		entity = {"name": name, "website": "https://v.example", "offers": [offer], "programs": []}
		with mock.patch.object(self.R, "_get", side_effect=lambda url, params=None, timeout=None: {"data": [entity]} if params["category"] == category else {"data": []}):
			raw = self.R.fetch_sourcey(self.cfg, self.now)
		return [self.R.build_sourcey(x, self.cfg, self.now) for x in raw]

	def test_sourcey_reads_nested_eligibility_and_keeps_only_live_public_offers(self):
		row = self._sourcey(self._sourcey_offer())[0]
		self.assertEqual(row["title"], "Vendor")
		self.assertEqual(row["prize"], "Up to $10,000 in credits")
		self.assertEqual(row["eligibility"], "open")
		self.assertIn("under 3 years", row["detail"])
		self.assertTrue(row["posted_at"].startswith("2026-11-10"))
		self.assertEqual(self._sourcey(self._sourcey_offer(lifecycle="paused")), [None])
		self.assertEqual(self._sourcey(self._sourcey_offer(access={"availability": "invite", "url": "https://x"})), [None])

	def test_sourcey_hosting_is_kept_only_when_it_is_about_ai(self):
		generic = self._sourcey(self._sourcey_offer(title="$5,000 hosting credits", summary="Servers and storage."), category="hosting-infra", name="Hostly")
		self.assertEqual(generic, [None])
		gpu = self._sourcey(self._sourcey_offer(title="$5,000 GPU credits", summary="Inference for AI teams."), category="hosting-infra", name="GpuCo")
		self.assertEqual(gpu[0]["title"], "GpuCo")

	# --- ranking
	def test_scores_follow_card_then_permanence_then_how_open_a_programme_is(self):
		s = self.R._ai_score
		free = lambda card, tier: s(category="ai-free", card=card, tier=tier, eligibility="unstated", size_usd=0)
		self.assertGreater(free("none", "permanent"), free("signup", "permanent"))
		self.assertGreater(free("signup", "permanent"), free("phone", "permanent"))
		self.assertGreater(free("phone", "permanent"), free("card", "permanent"))
		self.assertGreater(free("none", "permanent"), free("none", "renewable"))
		self.assertGreater(free("none", "renewable"), free("none", "trial"))
		startup = lambda elig, size: s(category="ai-startup", card="unstated", tier="", eligibility=elig, size_usd=size, kind="credit")
		self.assertGreater(startup("open", 1000), startup("gated", 1000))
		# An open $1k programme outranks a gated $100k one: the owner can actually apply.
		self.assertGreater(startup("open", 1000), startup("gated", 100_000))

	# --- the owner's content rule
	def test_reverse_engineered_and_leaked_key_endpoints_never_reach_the_page(self):
		for title, detail in (
			("Free GPT proxy", "reverse-engineered ChatGPT web API"),
			("免费接口", "LLM 逆向工程接口"),
			("gpt4free mirror", "free access"),
			("Key share", "leaked API keys pool"),
			("Free Claude", "jailbreak prompts included"),
			("Open endpoint", "uncensored models, no filter"),
		):
			row = self.R._ai_row("s", 1, "ai-free", title, "https://x.example", self.cfg, prize="free", detail=detail, now=self.now)
			self.assertEqual(self.R.screen(row), "ai_access_abuse", (title, detail))
		clean = self.R._ai_row("s", 2, "ai-free", "Groq", "https://console.groq.com", self.cfg, prize="free tier", detail="Fast open models", now=self.now)
		self.assertEqual(self.R.screen(clean), "")
		porn = self.R._ai_row("s", 3, "ai-free", "NSFW porn chat API", "https://x.example", self.cfg, prize="free", detail="", now=self.now)
		self.assertNotEqual(self.R.screen(porn), "")

	# --- merging one offer listed by several sources
	def test_one_free_api_listed_twice_keeps_the_first_source_and_counts_the_duplicate(self):
		def build(name):
			return lambda raw, cfg, now: self.R._ai_row(name, raw["id"], "ai-free", raw["title"], raw["url"], cfg, prize="free", detail="", now=now)
		sources = [("one", "One", None, build("one")), ("two", "Two", None, build("two"))]
		raw = {
			"one": [{"id": 1, "title": "Google AI Studio", "url": "https://aistudio.google.com/app/apikey"}],
			"two": [
				{"id": 1, "title": "Google Gemini API", "url": "https://ai.google.dev/gemini-api"},
				{"id": 2, "title": "Groq", "url": "https://console.groq.com/keys"},
			],
		}
		with mock.patch.object(self.R, "SOURCES", sources):
			pool, stats = self.R.collect(raw, self.cfg, self.now)
		self.assertEqual(sorted(r["id"] for r in pool), ["one:1", "two:2"])
		self.assertEqual([s["duplicates"] for s in stats], [0, 1])

	def test_two_startup_programmes_on_one_host_are_different_offers(self):
		def build(name, url):
			return lambda raw, cfg, now: self.R._ai_row(name, raw["id"], "ai-startup", raw["title"], url, cfg, prize="credits", detail="", now=now)
		sources = [("a", "A", None, build("a", "https://cloud.google.com/startup")), ("b", "B", None, build("b", "https://one.google.com/ai-student"))]
		raw = {"a": [{"id": 1, "title": "Google for Startups Cloud Program"}], "b": [{"id": 1, "title": "Google AI Pro for Students"}]}
		with mock.patch.object(self.R, "SOURCES", sources):
			pool, _ = self.R.collect(raw, self.cfg, self.now)
		self.assertEqual(len(pool), 2)

	# --- what status.json carries
	def test_each_ai_category_is_capped_wider_than_a_prize_category_and_stays_bounded(self):
		def build(category):
			return lambda raw, cfg, now: self.R._ai_row(
				category, raw["id"], category, f"Provider number {raw['id']} with a long descriptive name", f"https://p{raw['id']}.example/start", cfg,
				prize="Up to $10,000 in compute credits for twelve months", detail="for: a registered company with a live website · notes about the programme go here and run long",
				card="none", tier="permanent", eligibility="conditions", now=now)
		sources = [
			("s", "S", lambda cfg, now: [{"id": i} for i in range(80)], build("ai-startup")),
			("f", "F", lambda cfg, now: [{"id": i} for i in range(80)], build("ai-free")),
		]
		status = {}
		cfg = {**self.cfg, "refresh_hours": 1}
		with mock.patch.object(self.R, "SOURCES", sources), mock.patch.object(self.R, "config", return_value=cfg):
			actions = self.R.run(None, status)
		items = status["research_feed"]["items"]
		self.assertEqual(sum(r["category"] == "ai-startup" for r in items), 40)
		self.assertEqual(sum(r["category"] == "ai-free" for r in items), 40)
		self.assertEqual(actions[0]["estimated_usd"], 0.0)
		size = len(json.dumps(status["research_feed"]))
		# Committed hourly: the two AI categories plus a 160-row ledger.
		self.assertLess(size, 70_000, size)
