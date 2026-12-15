export type Action = {
	platform?: string;
	success?: boolean;
	/** A gate held the draft back on purpose: not a breakage. */
	skipped?: boolean;
	reject_code?: string;
	title?: string;
	topic?: string;
	symbol?: string;
	error?: string;
	url?: string;
	estimated_usd?: number;
	value_usd?: number;
	withdrawn_usd?: number;
	tx_id?: string | null;
};

export type Suggestion = {
	/** When the bot first proposed it (carried over by title). */
	discovered_at?: string;
	title?: string;
	description?: string;
	secret_needed?: string;
	/** The one step only the owner can take (evolution brief schema). */
	owner_action?: string;
	/** Pre-brief schema only; absent on suggestions written since 2026-10-19. */
	free_tier?: boolean;
	estimated_weekly_usd?: number;
	how_to?: string[];
};

/** How a lead's price was established. `none` means nobody published one. */
export type LeadValueBasis = 'posted_salary' | 'stated_rate' | 'none';

/**
 * `channel` = a place the product gets listed and paid for. `asset` = free
 * tooling or reach to build and market it with.
 *
 * These replaced `demand`/`supply`. That pair described a freelance queue:
 * `demand` meant somebody is hiring, which is not passive income -- income per
 * unit of the owner's work is a job. The old names are still accepted because
 * `status.json` is committed and a snapshot written before the rename carries
 * them.
 */
export type LeadKind = 'channel' | 'asset' | 'demand' | 'supply';

export type CodeTechOpportunity = {
	title?: string;
	url?: string;
	source?: string;
	/** Who is paying, when the source names them. Rarely set for a channel. */
	buyer?: string;
	kind?: LeadKind;
	score?: number;
	score_parts?: Record<string, number>;
	/**
	 * null when no price was published -- never 0. A zero sums into totals and
	 * sorts as the cheapest lead; null forces the UI to render an em dash.
	 */
	value_usd?: number | null;
	value_basis?: LeadValueBasis;
	value_note?: string;
	/** When the market posted it, vs when this bot saw it. */
	posted_at?: string | null;
	discovered_at?: string;
	age_hours?: number | null;
	reason?: string;
	next_step?: string;
	codex_prompt?: string;
	/**
	 * What the owner pays to use this channel. Unlike `value_usd`, `0` is
	 * meaningful here and means free to list -- so this renders as "Free",
	 * never as an em dash. null means no cost was published.
	 */
	cost_usd?: number | null;
	/** The one-time step the owner must do by hand. Empty means none. */
	manual_setup?: string;
	/** When and where this row's terms were last checked by hand. */
	verified_note?: string;
	pursued?: boolean;
	/** True when this refresh is the first to put the lead on the page. */
	is_new?: boolean;
};

/** Per source: rows fetched, rows that cleared min_score, rows on the page. */
export type LeadSourceStat = {
	source?: string;
	fetched?: number;
	ranked?: number;
	shown?: number;
};

export type FreeAiService = {
	name?: string;
	what_it_does?: string;
	free_tier?: string;
	credit_card_required?: string;
	earn_with_it?: string;
	price_guide?: string;
};

export type EarningIdea = {
	idea?: string;
	who_pays?: string;
	deliverable?: string;
	price_usd?: string;
	time_to_first_dollar?: string;
	free_stack?: string;
};

/** What the current demand leads have in common, and what to sell into it. */
export type MarketTheme = {
	/** First refresh that produced this theme. */
	discovered_at?: string;
	theme?: string;
	evidence?: string;
	offer?: string;
};

export type OnlineAiBrief = {
	summary?: string;
	market_themes?: MarketTheme[];
	free_ai_services?: FreeAiService[];
	easy_earning_ideas?: EarningIdea[];
	owner_actions?: string[];
};

export type ReferenceSource = {
	title?: string;
	url?: string;
	takeaway?: string;
};

export type CodeTechEarning = {
	enabled?: boolean;
	last_refresh_at?: string;
	daily_target_usd?: number;
	refresh_hours?: number;
	opportunities?: CodeTechOpportunity[];
	/** Counts describe the leads in this snapshot, not the full ranked list. */
	channel_count?: number;
	asset_count?: number;
	/** Rows needing a one-time signup or fee before they can earn anything. */
	needs_setup_count?: number;
	/** Pre-rename aliases; still written so an older build reads something true. */
	demand_count?: number;
	supply_count?: number;
	priced_count?: number;
	/** How many leads ranked in total; the rest are in the markdown report. */
	ranked_total?: number;
	/** Rows on the page that the previous refresh did not hold. */
	new_count?: number;
	new_ranked_count?: number;
	source_stats?: LeadSourceStat[];
	requirements?: string[];
	focus?: string[];
	free_ai_focus?: string[];
	strategy_playbook?: string[];
	avoid_patterns?: string[];
	monetization_patterns?: string[];
	product_shapes?: string[];
	/** Platforms refused, and why -- so a dead one cannot return to the page. */
	refused_channels?: { name?: string; why?: string }[];
	reference_sources?: ReferenceSource[];
	online_ai_brief?: OnlineAiBrief;
};

/** One recurring-revenue model that survived the constraint matrix. */
export type MrrIdea = {
	/** First refresh that produced this idea. */
	discovered_at?: string;
	name?: string;
	why_this_stack_fits?: string;
	narrow_niche?: string;
	first_proof_artifact?: string;
	who_pays?: string;
	monthly_price_usd?: string;
	runway_to_first_dollar?: string;
	owner_must_do_by_hand?: string;
};

/** A model the triage kept, before the LLM brief expands on it. */
export type MrrViableModel = {
	/** First refresh that kept this model. */
	discovered_at?: string;
	name?: string;
	mrr_model?: string;
	source_note?: string;
	bot_role?: string;
	score?: number;
	manual_steps?: string[];
};

/** A model this stack cannot support, with the reason. */
export type MrrRefusedModel = {
	/** First refresh that refused this model. */
	discovered_at?: string;
	name?: string;
	mrr_model?: string;
	reason?: string;
};

export type MrrIdeas = {
	enabled?: boolean;
	last_refresh_at?: string;
	refresh_hours?: number;
	constraints?: string[];
	summary?: string;
	ranked_ideas?: MrrIdea[];
	validation_steps?: string[];
	owner_actions?: string[];
	viable?: MrrViableModel[];
	refused?: MrrRefusedModel[];
	llm_used?: boolean;
};

/** One row from research_feed: a stated prize the owner could enter for. */
export type ResearchFeedRow = {
	id: string;
	category: 'hackathon' | 'crypto-bounty' | 'bug-bounty' | 'challenge' | 'ai-startup' | 'ai-free';
	source: string;
	title?: string;
	url?: string;
	/** AI access rows only: card needed, how long it lasts, how open the programme is. */
	card?: 'none' | 'signup' | 'phone' | 'card' | 'unstated';
	tier?: 'permanent' | 'renewable' | 'trial' | '';
	eligibility?: 'open' | 'conditions' | 'gated' | 'unstated';
	/** The organiser's own prize text. A claim, never summed or valued. */
	prize?: string;
	detail?: string;
	pays?: boolean;
	crypto?: boolean;
	/** "not required" only when the source says so; otherwise "not published". */
	kyc?: string;
	beginner?: boolean;
	/** When the bot first listed the row (first-seen ledger). */
	discovered_at?: string;
	/** The source's own clocks, kept apart from `discovered_at`. */
	deadline?: string | null;
	starts_at?: string | null;
	posted_at?: string | null;
	score?: number;
};

export type CtfEvent = {
	/** When the page first listed this event. */
	discovered_at?: string;
	id?: number;
	title?: string;
	url?: string;
	ctftime_url?: string;
	start?: string;
	finish?: string;
	live?: boolean;
	days_until_start?: number;
	format?: string;
	weight?: number;
	participants?: number;
	/** The organiser's own prize text. A claim, not a promise. */
	prizes?: string;
	pays?: boolean;
	crypto?: boolean;
	beginner?: boolean;
	/** Always "not published": the feed carries no payout or identity terms. */
	kyc?: string;
	score?: number;
};

export type Status = {
	version?: string;
	last_run?: string;
	total_runs?: number;
	active_features?: string[];
	inactive_features?: string[];
	llm_provider?: string;
	operation_mode?: string;
	external_action_policy?: {
		mode?: string;
		allowed?: string[];
		blocked?: string[];
	};
	llm_roles?: Record<string, string>;
	configured_github_secrets?: string[];
	secret_readiness?: Record<string, {
		active?: boolean;
		present_count?: number;
		required_count?: number;
		missing?: string[];
		present?: string[];
	}>;
	earnings?: {
		/** Live on-chain stablecoin balance of the receive wallet. Real money. */
		confirmed_usd?: number;
		/** Lifetime sum of observed balance increases. Survives manual withdrawals. */
		received_total_usd?: number;
		/** Increase observed during the last cycle. */
		last_received_usd?: number;
		source?: string;
		/** Activity value, NOT revenue: publishing reach, no payment attached. */
		total_usd?: number;
		this_week_usd?: number;
		last_cycle_usd?: number;
		week_started?: string;
		breakdown?: Record<string, number>;
		/** Trend spark of real wallet receipts. */
		history?: number[];
	};
	wallet?: {
		configured?: boolean;
		address_masked?: string | null;
		network?: string | null;
		confirmed_usd?: number;
		received_total_usd?: number;
		last_received_usd?: number;
		last_received_at?: string | null;
		checked_at?: string | null;
		stale?: boolean;
		error?: string | null;
	};
	/**
	 * Whether the reader-to-wallet path is live, and if not, why. Masked
	 * address only — this is the diagnostic, not the ask.
	 */
	payout?: {
		enabled?: boolean;
		live?: boolean;
		network?: string | null;
		address_masked?: string | null;
		blocked_reason?: string | null;
	};
	/**
	 * The tip box. Present only when the same address is already being
	 * published in every article footer, and carries the address in FULL —
	 * a masked address renders a tip box nobody can pay.
	 */
	payout_public?: {
		address?: string;
		network?: string;
		heading?: string;
		note?: string;
		asset?: string;
	};
	/**
	 * What a reader actually sees on the published posts, read back through
	 * the unauthenticated dev.to API. Every other field here is written by the
	 * code whose work it reports — `backfill.remaining` read 0 for fourteen
	 * cycles while no post on the account carried an ask. This one looked.
	 *
	 * `agrees_with_backfill: false` means a self-reported field is wrong, and
	 * the observation is the half to believe.
	 */
	receipt_check?: {
		/** Posts read this cycle. A sample size, capped by max_per_cycle — not coverage. */
		checked?: number;
		with_footer?: number;
		/** Missing an ask *within this cycle's sample*. Use known_without_footer for the catalogue. */
		without_footer?: number;
		unreachable?: number;
		/** Published posts with a fresh observation on record. */
		covered?: number;
		published_total?: number;
		unverified?: number;
		coverage_complete?: boolean | null;
		/**
		 * Posts observed to carry no ask, whether or not they were in this
		 * cycle's sample. A gap must not disappear because the rotation moved
		 * on — that would erase the finding with the mechanism that found it.
		 */
		known_without_footer?: number;
		oldest_check_age_hours?: number | null;
		verified_ids?: Array<{ id?: number; at?: string; ok?: boolean }>;
		missing?: Array<{
			id?: number;
			title?: string;
			views?: number;
			url?: string;
		}>;
		last_run?: string | null;
		last_reason?: string | null;
		agrees_with_backfill?: boolean | null;
	};
	/**
	 * Publishing context captured when on-chain money arrived. Correlated,
	 * never proof: a Solana transfer carries no memo.
	 */
	attribution?: {
		receipts?: Array<{
			at?: string;
			amount_usd?: number;
			network?: string | null;
			confidence?: string;
			context?: {
				posts_live?: number;
				total_views?: number;
				best_title?: string | null;
				best_url?: string | null;
				best_views?: number;
				winning_tags?: string[];
				best_archetype?: string | null;
				footer_network?: string | null;
			};
		}>;
		receipt_count?: number;
		total_attributed_usd?: number;
		last_receipt_at?: string | null;
		by_archetype?: Array<{ archetype?: string; count?: number; usd?: number }>;
		by_tag?: Array<{ tag?: string; count?: number; usd?: number }>;
		note?: string;
	};
	last_evolution?: {
		summary?: string;
		changes_applied?: Array<{ file?: string; reason?: string }>;
		suggestions?: Suggestion[];
		error?: string | null;
		error_type?: string;
		version_bumped_to?: string;
		/** Review branch the proposal was parked on; null when nothing was committed. */
		branch?: string | null;
		proposed_version?: string;
		/** The rationale a reviewer needs, persisted beside the diff (evolution._RATIONALE_KEYS). */
		direction?: string;
		evidence?: string[] | string;
		money_path?: string;
		verify?: string;
	};
	last_evolution_branch?: string | null;
	evolution_pending_review?: boolean;
	last_earning?: {
		actions?: Action[];
		total_usd?: number;
	};
	suggestions?: Suggestion[];
	errors?: string[];
	last_cycle_seconds?: number;
	github_repo?: string;
	wallet_balance?: number;
	llm_workflows?: Record<string, {
		provider?: string;
		model?: string;
		purpose?: string;
		active?: boolean;
		secret?: string;
		/** Where the role lands when the main engine (GLM) is absent or latched off. */
		fallback_provider?: string;
		fallback_model?: string;
		/** False when the preferred provider's key is missing: the fallback is serving. */
		primary_active?: boolean;
		serving?: string;
	}>;
	/** What the main engine actually did last cycle (LLMClient.engine_report). */
	llm_engine?: {
		main_provider?: string;
		main_model?: string;
		/** First model in the GLM chain; differs from main_model when the key was refused on it. */
		preferred_model?: string;
		/** Models the key was refused on this run, with Z.ai's business code. */
		refused?: Array<{ model?: string; endpoint?: string; code?: string; message?: string }>;
		/** Resolved GLM host the key works on; null until the first GLM call. */
		endpoint?: string | null;
		/** Whether the main engine's key (GLM_API_KEY) was present this cycle. */
		key_set?: boolean;
		/** Key set and not latched off by auth/quota/404 during the run. */
		live?: boolean;
		serving?: string;
		/** key_missing | auth_failed | quota_spent | model_not_found | timeout | unreachable, or null. */
		disabled_reason?: string | null;
		/** Responses each provider actually returned last cycle. */
		calls?: Record<string, number>;
		/** The engine behind the main one (Atria), reported the same way. */
		fallback?: {
			provider?: string;
			model?: string;
			key_set?: boolean;
			live?: boolean;
			disabled_reason?: string | null;
		};
	};
	article_daily?: {
		date?: string;
		published?: number;
		/** Morning publish window, e.g. "06:00-12:00 UTC+9", or "any hour". */
		window?: string;
	};
	/** CTF bounty research (bot/earning/ctf_bounty.py). Research, never earnings. */
	ctf_bounty?: {
		source?: string;
		last_refresh_at?: string;
		/** ok | fetch_failed | disabled. fetch_failed means `events` is the last good list. */
		last_reason?: string;
		fetched?: number;
		enterable?: number;
		paying?: number;
		crypto?: number;
		beginner?: number;
		events?: CtfEvent[];
	};
	/** Prize and bounty feeds beyond CTF (bot/earning/research_feed.py). Research, never earnings. */
	research_feed?: {
		last_refresh_at?: string;
		/** ok | partial | fetch_failed | disabled. partial: a failed source keeps its last good rows. */
		last_reason?: string;
		failed_sources?: string[];
		/** Candidates found before the per-category cap. */
		pool_total?: number;
		source_stats?: Array<{ source: string; label?: string; fetched?: number; kept?: number; screened?: number; duplicates?: number; ok?: boolean }>;
		items?: ResearchFeedRow[];
	};
	/** Reach, read back from the dev.to API (devto_stats.summarize). */
	article_stats?: {
		count?: number;
		total_views?: number;
		avg_views?: number;
		best_title?: string;
		best_views?: number;
		best_url?: string;
		winning_tags?: string[];
	};
	/** Engagement per article archetype; `count` is the sample behind each mean. */
	article_interest?: {
		archetypes?: Array<{
			archetype?: string;
			count?: number;
			avg_engagement?: number;
			avg_views?: number;
			best_title?: string;
		}>;
		best_archetype?: string;
		worst_archetype?: string;
		sample_size?: number;
	};
	/** Which quality gate held drafts back, as a running tally. */
	article_rejects?: {
		last_reason?: string;
		last_detail?: string;
		last_at?: string;
		counts?: Record<string, number>;
		total?: number;
	};
	article_history?: {
		source_urls?: string[];
		source_titles?: string[];
		titles?: string[];
		followed_up_ids?: number[];
		own_urls?: string[];
	};
	newsletter_daily?: {
		enabled?: boolean;
		date?: string;
		published_at?: string;
		published?: number;
		last_item_count?: number;
		last_title?: string;
		last_url?: string;
	};
	newsletter_history?: {
		source_urls?: string[];
		source_titles?: string[];
	};
	/** Retrofit of the tip footer onto old posts. Self-reported: see receipt_check. */
	backfill?: {
		done_ids?: number[];
		skipped?: Record<string, string>;
		updated_total?: number;
		last_run?: string;
		last_reason?: string;
		remaining?: number;
	};
	mrr_ideas_history?: { names?: string[] };
	code_tech_earning?: CodeTechEarning;
	mrr_ideas?: MrrIdeas;

	/** New keys the bot adds over time land here and surface in the Data explorer. */
	[key: string]: unknown;
};
