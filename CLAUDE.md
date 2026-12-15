# CLAUDE.md — E-Evolve

## Code Change Rules

1. **Don't assume. Don't hide confusion. Surface tradeoffs.**
2. **Minimum code that solves the problem. Nothing speculative.**
3. **Touch only what you must. Clean up only your own mess.**
4. **Define success criteria. Loop until verified.**

---

## Read Before Evolving: docs/passive-income-doctrine.md

**Every evolution starts by reading [`docs/passive-income-doctrine.md`](docs/passive-income-doctrine.md).**
It is the standing brief for what "evolve" means in this project and it outranks
any local improvement a cycle proposes. It carries the six principles, the
scored channel table (so each cycle stops re-deriving the same list), and the
ordered checklist to work through.

The one-line reason it exists: at cycle #1754 this bot had published 10 articles
to **1,838 real views** and earned **$0.00**, because nothing it published ever
gave a reader a way to pay. Reach and wallet were two working halves with a gap
between them. The load-bearing rules that came out of that:

1. **Reach without a receive path earns a structural zero.** Not a poor
   conversion rate — a zero multiplier. Any change that improves reach must say
   where money enters, or be logged honestly as reach work, not earning work.
2. **Rank channels by what runs unattended**, not by upside: no new secret > no
   owner action > within policy > verifiable on-chain > reuses existing output.
   A small channel that compounds beats a large one that needs the owner to open
   an account.
3. **Never let an estimate stand in for money.** `estimated_usd` stays `0.0` on
   a publish even though posts now carry a tip address. Real revenue is the
   on-chain balance, only ever the on-chain balance. And `$0.00` must say *why*
   — nobody tipped, or no footer shipped — because those need opposite fixes.
   When money does arrive, `status["attribution"]` records what was live at the
   time, labelled `correlated`: a TRC-20 transfer carries no memo, so per-post
   attribution is not available and must not be claimed.
4. **Boundaries are the design brief.** Social posting, trading, minting,
   payouts, and cold outreach are refused in code, and that is where every
   "obvious" income idea leads. The wallet footer sat *inside* the boundary,
   needing no permission, for 1,754 cycles. Look there first.
5. **Built is not live.** The footer shipped complete and tested on 2026-09-03
   with `payout.enabled: false`, and so published no ask for five more cycles.
   Check `status["payout"].live` — never "does the module exist". Enabled by
   owner decision on 2026-09-04.
6. **Live is not everywhere.** The footer was attached in `devto.publish`, a
   `POST`, so it reached new articles only — while 85% of all readers were on
   the back catalogue, still being shown no way to pay. A channel is scored on
   what it *covers*, not on what it does; check `status["backfill"].remaining`
   alongside `payout.live`. Fixed 2026-09-04 by `bot/earning/backfill.py`.
7. **A channel is only as wide as its narrowest stage.** Ask, address, and
   meter are three stages. The footer said "USDT" and the balance reader
   checked the USDT contract only -- while the published address is a *Tron*
   address that accepts any TRC-20. A USDC tip therefore arrived on-chain and
   read `$0.00` forever, and because `attribution` triggers on that same
   figure, the receipt went unattributed too, making the funnel look like a
   reach problem. Ask and meter now derive from one table
   (`wallet_assets.STABLECOINS`). Fixed 2026-09-08 by
   `bot/earning/wallet_assets.py`.
8. **A sample is not coverage — including the verifier's own.**
   `receipt_check` read the top 5 posts by views with no rotation, so with 13
   published posts the same five were checked every cycle and eight could never
   be observed in any cycle — while `last_reason` said `all_verified` and
   `agrees_with_backfill` compared a whole-catalogue claim against a 5-post
   sample. The answer happened to be right (13/13 genuinely carried the ask),
   which is worse than being wrong: a correct answer from a method that could
   not have detected the error never gets revisited. Read
   `receipt_check.covered` / `published_total` and `known_without_footer`, never
   `checked`. Fixed 2026-09-08; see Principle 3g.

---

## Project Overview

E-Evolve is a GitHub Actions bot that runs hourly and refreshes RAG, market research, and earning suggestions. It also proposes its own code changes: Phase 3 evolution is enabled, but every proposal lands on an `evolve/*` review branch and reaches `main` only when a human merges it. Zero server cost — runs entirely on GitHub Actions free tier.

Current operating policy: API keys are for RAG, research, market analysis, suggestions, draft text, and **publishing articles to dev.to**. The bot must not use keys to post to social media, place trades, mint NFTs, withdraw funds, or comment on external issues.

**Main AI engine: GLM (`GLM_API_KEY`, Z.ai / Zhipu) via `bot/llm.py`, owner directive 2026-10-31.** Every role tries GLM first, then Atria, then Anthropic/Gemini when their keys are set. The first GLM call of a run probes four hosts (Z.ai Coding Plan, Z.ai general, and the same pair on open.bigmodel.cn), because their keys are not interchangeable. It keeps the first host and model that accept the key. `glm-5.3-flash` leads (owner choice, 2026-10-31); the rest run strongest first, `glm-5.2` down to the free `glm-4.7-flash` / `glm-4.5-flash`, so a key with no balance (code 1113) still lands on a working model. `status["llm_engine"]` reports the GLM `main_model`, `endpoint`, `calls` and `disabled_reason`, with Atria under `fallback`. A metered general-API key with a balance pays per token for `glm-5.3-flash` ($0.15 / $0.50 per 1M). That is the one route here that can spend money, and the owner chose it by adding the key.

**First fallback: Atria (`Atria-Dawn`, ~1B free tokens).** When GLM is absent or latched off, every role prefers it: evolution (`upgrade`), research and lead briefs (`research`), and article/newsletter drafting (`post`). It needs `ATRIA_API_KEY`; without that secret, or once Atria answers 401/404 or a quota-spent 429, every role falls through to Anthropic or Gemini when one of those keys is set (otherwise the call fails), and the dashboard Engine panel marks the roles `fallback` (`llm_workflows.<role>.primary_active: false`). Read those fields, not `ROLE_PROVIDER`, to know what actually ran — a preference is not a live engine. The Engine panel's **Atria** card (and the sidebar pill) answer the two owner questions directly from `status["llm_engine"]`: is `ATRIA_API_KEY` set, and how many calls Atria actually answered last cycle.

**Removed 2026-11-04 by owner decision: Cerebras, Groq and OpenRouter.** Their provider code, model chains, secrets (`CEREBRAS_API_KEY`, `GROQ_API_KEY`, `OPENROUTER_API_KEY`), feature flags (`llm_cerebras`, `llm_groq`, `llm_openrouter`) and dashboard rows are gone, and a `TestRemovedProvidersStayRemoved` test pins it. The bot no longer has a free multi-model safety net: if GLM and Atria both fail and neither `ANTHROPIC_API_KEY` nor `GEMINI_API_KEY` is set, the call raises and the module records the failure. Do not re-add them without an explicit owner decision. The three repo secrets can be deleted in GitHub; `evolve.yml` still lists them as env lines, because the workflow is never edited without being asked, and they are ignored.

---

## Architecture

```
bot/main.py          ← 5-phase orchestrator (entry point)
bot/llm.py           ← LLM abstraction (GLM first, then Atria, then Anthropic/Gemini)
bot/status.py        ← Phase 1: load/save status.json, feature detection, wallet balance
bot/commands.py      ← Phase 2: owner commands (command.txt or GitHub Issues)
bot/evolution.py     ← Phase 3: LLM code proposals → review branch (never main)
bot/earnings.py      ← cumulative earnings tracker + weekly reset
bot/dashboard.py     ← writes docs/index.html + earnings-log.md
bot/git_utils.py     ← git commit helpers + commit_to_branch (review gate)
bot/github_secrets.py ← reads configured secret NAMES only (never values)
bot/tests.py         ← unittest suite: python -m unittest bot.tests
bot/earning/         ← products own a run(llm, status); support modules do not
  articles.py        ← [product] one dev.to article per day; follows up its own best post
  newsletter.py      ← [product] a weekly dev.to digest of several trending stories
  backfill.py        ← [product] retrofits the tip footer onto posts published before it existed
  receipt_check.py   ← [product] reads published posts back, unauthenticated, to prove readers see an ask
  code_techs.py      ← [product] passive product income: channel (gets paid) vs asset (builds/markets)
  mrr_ideas.py       ← [product] recurring-revenue idea triage (research/suggestion only)
  ctf_bounty.py      ← [product] CTF bounty research from CTFtime: the owner's standing research focus
  research_feed.py   ← [product] hackathons, crypto bounties, bug bounties, DEV challenges, free AI APIs, AI startup credits (research only)
  _shared.py         ← [support] config loading, cadence, feed parsing — used by all four
  devto.py           ← [support] the dev.to publish call + gates every post passes
  trending.py        ← [support] finds recent tech articles from free public feeds
  scraping.py        ← [support] readable text from a page (Scrapling parser, regex fallback)
  devto_stats.py     ← [support] reads own dev.to view counts (the reach feedback loop)
  payout.py          ← [support] the reader→wallet path: validated USDT address in every post
  attribution.py     ← [support] what was live when on-chain money arrived (correlated, never proof)
  wallet_assets.py   ← [support] every stablecoin the address can receive, not just USDT
frontend/            ← React + Vite dashboard, built to docs/ by .github/workflows/frontend.yml
.github/workflows/evolve.yml  ← hourly scheduler (never evolved). Cron is only a backup: GitHub
                               dropped it to one run per 3-6h, so the `chain` job re-dispatches
                               the workflow 60 min after each run starts
config/strategy.json ← tunable strategy parameters (the ONLY file in config/)
status.json          ← persisted bot state (auto-updated each cycle)
version.txt          ← current bot version (X.Y.Z)
command.txt          ← owner command input
```

---

## Cycle Flow (5 Phases)

```
Phase 0: Init LLM (GLM first, then Atria, then Anthropic > Gemini)
Phase 1: Status   — load status.json, detect active features from env secrets
Phase 2: Commands — read command.txt + GitHub Issues labelled "bot-command"
Phase 3: Evolution — LLM proposes code changes; applied to a sandbox, verified,
                    then committed to an evolve/* review branch for human merge
Phase 4: Research — refresh the CTF bounty list (CTFtime), the other prize and
                    bounty feeds (research_feed), the free-AI earning
                    queue and MRR idea triage,
                    draft + publish one article, then draft + publish the
                    weekly newsletter digest when due, then retrofit the tip
                    footer onto any post published before the footer existed
                    then read the published posts back to verify readers see an ask
Phase 5: Update   — save status.json, write dashboard, commit
```

---

## Safety Boundaries (runtime policy — enforced in code, not by the LLM)

Automatic code evolution is **enabled but human-gated**. Phase 3 lets the LLM
propose code changes, but nothing it writes can reach `main` on its own.

The gate, in order:

1. **Off unless enabled.** `evolution.enabled` in `config/strategy.json` must be
   `true`. Missing config means disabled — never the reverse.
2. **Path allowlist.** Writes only under `bot/`, `docs/`, `config/`,
   `requirements.txt`, `version.txt`. `.github/` and `.git/` are refused, and
   `..` traversal is rejected.
3. **Protected files.** `bot/main.py`, `bot/llm.py`, `bot/status.py`,
   `bot/commands.py`, `bot/evolution.py`, and `bot/git_utils.py` can never be
   written — the orchestrator and the sandbox itself are off limits.
4. **Change cap.** At most `MAX_CHANGES` (3) files per cycle. `max_changes` in
   config can lower this but never raise it.
5. **Syntax + import check.** Python is AST-parsed before writing and
   import-checked in a subprocess after. Failures get up to 2 LLM repair
   attempts, then the backup is restored.
6. **Review branch.** Verified changes are committed to
   `evolve/<version>-<utc>` via `git_utils.commit_to_branch`, then reverted on
   the working branch. The workflow pushes the branch but **never merges it**.
   `main` is unchanged until a human merges.

7. **Pruned, because nothing merges them.** One proposal an hour is one branch
   an hour, and by 2026-09-15 that was **69 open `evolve/*` branches, none
   merged** — `git branch -r --merged origin/main` returned empty. Their
   version numbers matched `main` purely because the bot bumps `version.txt`
   on the branch; the code never landed. All 69 were deleted, and the
   `Prune review branches` step in `evolve.yml` now runs each cycle on two
   rules: **merged into `main`** (the proposal landed, the branch is a
   leftover) and **older than `RETENTION_DAYS` (14)** — an unreviewed diff
   against a fortnight-old tree is not reviewable. `KEEP_NEWEST` (5) exempts
   the newest branches from the age rule, so a quiet fortnight still leaves
   something to review. It touches nothing outside `evolve/*`.

8. **Edits, not rewrites.** An existing file changes only through exact
   search/replace `edits` (each `old` must occur once, all or nothing). A full
   `content` rewrite that keeps under 60% of an existing file of 4 KB or more is
   refused. Full rewrites truncated `code_techs.py` by 2,069 lines and
   `payout.py` by 416, and four proposals replaced the doctrine with a stub.

**What the engine is asked** is built by `evolution.build_prompt()`, documented
in [`docs/evolution.md`](docs/evolution.md). The old prompt was a ~97 KB raw
status dump with no doctrine, no file list and no memory, and none of 65
proposals over three weeks was merged. The new prompt is a deterministic
**situation brief** naming the first unclean doctrine checklist step
(`checklist_step()`), the doctrine checklist and channel table quoted from the
file, the open `evolve/*` proposals not to repeat, a file inventory, and a
dead-end list in the system prompt. The schema requires `direction`, `evidence`,
`money_path` and `verify`, which are persisted to `last_evolution` and written into
the branch's commit body. `estimated_weekly_usd` is gone. An owner steers with
`evolution.direction` in `config/strategy.json` (standing) or `improve
suggestion TEXT` (one cycle). Secret-readiness fields are deliberately kept out
of the prompt: listing inactive secrets is how "enable Cerebras" got proposed
five times.

**Prompt work is one lever, not the forced default (owner directive 2026-10-19,
revised 2026-12-15).** `evolution._PROMPT_LEDGER` names every reader-facing
prompt (article draft, title rewrite, format revision, follow-up, audience
guidance, `devto.VOICE`, newsletter digest) with the `article_rejects` codes
that grade it, and `prompt_ledger()` picks the **prompt focus** from rejects in
the last 14 days, with the gate's own findings behind it. Engine failures
(`llm_error`, `empty_draft`) are listed apart, because no prompt edit moves
them. Owner directive 2026-12-15: evolution had become too simple — cycles of
near-identical one-line prompt tweaks — so the engine is now asked to expand
scope and be creative: propose a coherent, ambitious improvement (a feature,
mechanism, channel, product, reach experiment, structural fix, or substantive
prompt redesign) using up to 3 coordinated files, treat the prompt focus as
one clue rather than the default, and check `PRIOR PROPOSALS` plus
`RECENT MERGED PROPOSALS` so it does not circle a narrow theme. All sandbox
limits, evidence requirements, and policy boundaries are unchanged, the
instruction changes never the gate, and the prompt files still lead the
codebase snapshot. See `docs/evolution.md`.

`version.txt` is bumped **on the review branch only**; the running version
changes when you merge, not when the bot proposes. A branch that is never
merged is therefore deleted at 14 days along with its version bump — review
is opt-in, and unreviewed proposals expire rather than accumulate.

The engine is GLM, then Atria (`Atria-Dawn`), then Anthropic/Gemini when their keys are set.
The OpenRouter free chain that used to sit behind them was removed 2026-11-04.
Paid Qwen3.8 variants were evaluated and rejected: the upgrade role stays off paid engines
the owner did not choose.

What the bot may still do at runtime:

- **Allowed:** RAG, research, market analysis, suggestions, drafts, and
  publishing articles to dev.to.
- **Blocked:** social posting, trading, minting, payouts, and commenting on
  external issues. These are refused in code, not merely unconfigured.
- Secrets for blocked actions are treated as research context only and never
  activate a feature (see `status.FEATURE_MAP`).
- Secret *values* are never logged or persisted; `status._secret_values()`
  redacts them before write.

---

## Feature Activation

Features activate automatically when their secrets are present in env.

| Feature          | Required Secrets     |
|------------------|----------------------|
| `llm_glm`        | `GLM_API_KEY` (main engine) |
| `llm_atria`      | `ATRIA_API_KEY` (first fallback) |
| `llm_anthropic`  | `ANTHROPIC_API_KEY`  |
| `llm_gemini`     | `GEMINI_API_KEY`     |

`DEV_TO_API_KEY` enables live article publishing to dev.to (one article per day,
capped by `articles.max_articles_per_cycle`, and only in the owner's morning:
`articles.publish_from_hour`-`publish_until_hour` at `publish_utc_offset_hours`,
default 06:00-12:00 UTC+9). Without it, the articles module skips silently.

### Shared earning layer (bot/earning/_shared.py, bot/earning/devto.py)

Earning modules split into **products** (each exports `run(llm, status)` and is
called by the orchestrator) and **support** modules (imported by the products,
no `run`). Two support modules exist to stop the products from drifting apart:

- **`_shared.py`** — `load_config`, `hours_until_due`, `parse_dt`,
  `strip_html`, `xml_text`, `bounded_append`. Every module used to carry its own
  copy of these and **the copies had diverged**: `code_techs` held a `_parse_dt`
  that could not read RFC-822 RSS dates (so Reddit/HN `pubDate` silently
  returned `None`) and a `_strip_html` that stripped tags but left `<script>`
  bodies in place as if they were prose. Consolidation adopted the stronger
  implementation, so this was a bug fix, not only a cleanup.
- **`devto.py`** — the publish call plus the gates every dev.to post passes
  (`normalize`, `strip_fabricated_tables`, `fabrication_problems`,
  `tone_problems`, `strip_code_blocks`). `newsletter` used to import these as
  underscore-prefixed privates from `articles`; they are one product's internals
  no longer, so they are a public API here.

Rules for this layer:

- **Config is read at call time, never at import.** `articles` used to bind
  `_MIN_WORDS`, `_TITLE_MAX_CHARS`, and friends into module constants at import,
  which meant an owner's `config/strategy.json` edit could not take effect
  without a reimport, and a test had to monkeypatch a global to change one
  value. Every module now calls `_config()` per invocation. `_title_problems`
  and `_format_problems` take an optional `cfg` so a caller can inject one.
- **A helper used by two modules belongs in `_shared` or `devto`**, not copied
  into the second one and not imported across products through a private name.
- **Product-specific rules stay in the product.** `articles._format_problems`
  asserts essay structure; `newsletter._digest_problems` asserts digest
  structure. Those must not be merged.
- `articles.min_interval_hours` in `config/strategy.json` is **not read**:
  articles gate on the calendar date (one per *local* day, local = UTC +
  `publish_utc_offset_hours`), not an elapsed interval. A cycle outside the
  publish window returns before any LLM call, and `force articles N` ignores the
  window. The day is counted in the window's own offset because a 06:00-12:00
  UTC+9 morning straddles UTC midnight: counting UTC days let one morning publish
  twice. Until 2026-10-29 the post went out in whichever hourly cycle first got a
  clean draft, which was often the evening. `status["article_daily"].window`
  carries the label the dashboard shows. An offset, not a zone name, so no
  tzdata is needed on the runner; set `publish_until_hour <= publish_from_hour`
  to lift the restriction.

### Article sourcing (bot/earning/trending.py)

Articles are **never** written from a static topic list — that caused dozens of
identical posts on dev.to. Each article starts from a real trending piece:

1. `trending.fetch_candidates()` pulls tech stories from the last 24h via free,
   keyless public feeds: HN front page (Algolia API), TLDR, InfoQ, Lobsters,
   HackerNoon, dev.to, Smashing, GitHub Blog, Medium tag RSS, HackerRank blog,
   plus named engineering blogs whose masthead a developer recognises —
   Cloudflare, Netflix Tech, Stack Overflow, Martin Fowler, AWS Architecture,
   Google Cloud, GitLab, the Go/Rust/Python release blogs, Chrome for
   Developers, and Mozilla Hacks.
2. **Sources are ranked by editorial authority** (`trending._AUTHORITY`), not by
   recency alone. Every feed item used to score a flat `20`, which left ~26 of
   40 candidates tied and made recency the only tiebreak — so a random Medium
   tag-feed post ranked level with InfoQ, and the bot wrote articles from
   sources nobody has heard of (`kibotronics.net`, a 1978 essay on "solid state
   intelligence"). `_feed_score()` now returns authority + a small recency
   bonus. Medium tag feeds are open-submission and capped at
   `_MEDIUM_AUTHORITY` so they can never outrank an edited publication.
3. Open-submission sources — HN, HackerNoon, dev.to, and every Medium tag — pass
   three independent screens; curated single-publisher feeds are edited, so
   their scoping is trusted. The screens are separate on purpose: each catches
   something the others provably cannot.
   - `is_technical()` — **vocabulary.** The title has to carry a technical term
     on its own; an untechnical title is only rescued by a technical summary.
     This used to pour title and summary into one bag of words and accept a
     single hit anywhere, so one incidental word in a marketing blurb
     whitelisted the post. That is how **"Family Matching Outfits: How to
     Create Stylish Looks for Every Family Member"** — a dev.to clothing-store
     advert — was published as a story in a weekly developer digest, on a
     summary that happened to say "build" and "data".
   - `is_spam()` — **intent.** Vocabulary cannot catch promotional content:
     "MATLAB Online Training | MATLAB Training Courses Online" is full of real
     technical words. Rejects affiliate/listicle spam ("13 Reliable Platforms
     to Buy Gmail Accounts"), agency and course marketing ("Content Marketing
     Services in Noida", "Best PPC and SEO Company in Noida"), roundup padding
     ("100+ ChatGPT Prompts … The Ultimate Collection", "X vs Y vs Z"), and
     feeds in scripts this audience does not read.
   - `is_off_topic()` — **subject.** For posts that are neither keyword-poor nor
     overtly selling: clothing, diet, astrology, visas, and gambling fronts.
     "Shree Win Game Online" cleared the summary rule on a single mention of
     "security" in otherwise pure ad copy.

   **Tightening these is bounded by a false-negative cost.** Demoting generic
   terms (`ai`, `model`, `release`) to weak signals was tried and **reverted**:
   it dropped "Gemini 3.8 Flash", "Quasar 438B" and "Polars 2.0" off Hacker
   News — exactly the stories this bot exists to write about. An empty candidate
   pool is a worse failure than a mediocre source, so when a screen and a real
   article conflict, the article wins and the vocabulary gets the missing word.
4. **The bot's own posts are excluded** (`fetch_candidates(exclude_authors=…)`).
   One of the feeds is dev.to's programming tag, which is also where this bot
   publishes, so its own articles came back as "trending news" a day later. It
   wrote a take on its own top post and credited itself in a `## Source`
   section as though it were someone else's reporting. Following up on our own
   work is a real feature — `_generate_followup`, which recaps honestly and
   backlinks the parent — and this path must not counterfeit it. The account's
   URLs come from `devto_stats.account_urls()` (the dev.to API the stats loop
   already calls), are cached in `article_history.own_urls`, and are read by
   both products through `devto.own_post_urls()`: one account, one list, **no
   new secret and no hardcoded handle**, so it survives a rename.
5. `_pick_source()` takes the highest-ranked candidate not in
   `status["article_history"]`, so a source is used at most once, ever. If the
   candidate is on a paywalled host (`trending._PAYWALLED_HOSTS`) and its feed
   summary is too thin to write from, `trending.unlock_summary()` fetches the
   full text once via the public `freedium-mirror.cfd` mirror. If the mirror is
   down or returns nothing useful, that candidate is skipped and the next one is
   tried — the mirror is never required for a cycle to succeed.

   **Open sources get the same read (2026-11-16, reach work, not earning).** Most
   feeds carry a headline and a clause: a live pull found **29 of 40 candidates
   under 300 characters** (Hacker News 0, Lobsters 8), and the draft prompt then
   says "rely on the title" — a model writing from a headline invents the detail,
   which is what the `fabricated` gate exists to catch. So for the one candidate
   `_pick_source` returns, `trending.needs_body()` (open host, summary under
   `_MIN_SUMMARY_CHARS`) routes to `trending.fetch_source_text()`: one GET of the
   publisher's own page, text from `scraping.extract_text()`, capped at 6000
   characters. Measured live: the thin top pick went from 0 to 1,937 characters,
   and 15 of 16 thin open candidates were enriched.
   - **A failed read changes nothing.** Non-200, non-HTML, over 2 MB, a
     JS-rendered shell (a page that yields less than the feed already gave) or a
     network error all return the feed summary, and the source stays eligible. Do
     **not** add a skip condition: an empty pool is worse than a thin source.
   - **`scraping.py` is the one place that parses HTML.** Scrapling's `Selector`
     (lxml) reads the paragraphs of the densest content container and skips
     anything inside `nav`/`header`/`footer`/`aside`/`form`, link-heavy lists and
     `<style>` bodies; code blocks are capped at 600 characters. The three-regex
     extractor it replaced stopped at the first `</article>`. It is imported
     lazily, and a missing wheel or a parse failure falls back to that regex
     extractor, so the dependency can degrade quality but never the cycle.
   - **Parser only, HTTP stays on `requests`.** `scrapling>=0.5.1` without the
     `[fetchers]` extra. Its `Fetcher` (browser TLS impersonation) was measured
     against `requests` on 40 live source pages and lost: **25 of 40 answered
     200 against 40 of 40**, every Medium page refused 403. The browser engines
     (`StealthyFetcher`, `DynamicFetcher`) need `scrapling install` on the runner,
     which means editing `evolve.yml`; JS-only pages are therefore an owner
     decision, not something a cycle widens.
   - **Newsletter is untouched.** It skips page reads on purpose (~7 extra
     fetches per issue). Page text is untrusted input to the draft prompt, like a
     feed summary, and the same gates run on what the model writes.
   - This does nothing for `llm_error`, the largest reject cause (59 of 90).
6. The LLM writes an *improved, original* article on that subject. The system
   prompt forbids rewording and requires added value (working code, tradeoffs,
   failure modes) plus a `## Source` attribution section. It also fixes the
   **voice**: professional, plain and calm — short sentences (12-20 words),
   paragraphs under ~80 words, "you" with "I" only for judgement (never "we"),
   active voice, no hype, no filler, no meta narration ("In this article"). The
   voice block is `devto.VOICE`, shared verbatim by `articles` and `newsletter`
   so the two cannot drift. Headings are short, sentence case, and each `##`
   states an outcome, not a topic. The prompt also forbids inventing a bug,
   error, endpoint, model ID or flag: a 2026-10 post manufactured a DeepSeek
   streaming bug from a model card, with a typo'd API host in the fix.
7. Gates run before publishing, in this order:
   - `_strip_fabricated_tables()` — deletes invented spec tables (latency,
     parameter counts, prices) but keeps the surrounding prose. Deterministic,
     so it costs no LLM call.
   - `_fabrication_problems()` — **hard reject.** If invented figures survive in
     prose, publish nothing. Checked *before* `_revise_format()` so a doomed
     article costs one LLM call instead of two. It polices four claims:
     latency, pricing, throughput, and benchmark deltas.
     **Model parameter counts are deliberately not among them.** A rule matching
     bare sizes (`7B`, `70B`) was removed after it blocked two of three drafts on
     an LLM-hardware source while their prose was correct — "a 7B model in 4-bit
     sits around 4 GB" is standard notation quoting a published model, not an
     invented spec. That false rejection is why nothing published on 2026-09-01.
     Narrowing it was tried and abandoned: no regex over neighbouring words can
     tell a real model's size from a made-up one, and every attempt either kept
     rejecting correct prose or collapsed into a check that could never fire.
     The writing prompt still forbids fabricated parameter counts.
   - `_title_problems()` — **the reach gate.** A weak headline is why a good
     article gets no views, so the title is checked on its own and, if weak,
     rewritten by a cheap title-only call (`_revise_title`). If the rewrite is
     still weak, **publish nothing** — a title that cannot earn a click makes
     the body irrelevant. Rejects clickbait ("ultimate", "top N", "you need to
     know", "deep dive"), exclamation marks, shouted words, vague filler
     ("getting started", "better code"), colon-subtitle padding, and anything
     outside `title_min_chars`–`title_max_chars`. Real acronyms (JSON, HTTPS,
     SQLite) are allowlisted, so `_shouted_words` does not reject legitimate
     technical headlines.
   - `_format_problems()` — structure + `_tone_problems()` (hype, "simply/just",
     corporate jargon, exclamation marks, sentences averaging over 26 words)
     + `devto.style_problems()` (meta narration, stiff connectors like
     "Consequently", "delve"/"seamless", filler, paragraphs over 90 words).
     Only these trigger a revision call. The vetted title is re-applied
     afterwards, because `_revise_format` tends to echo the pre-gate one.
     **`style_problems` is revision-only and must never join `tone_problems`:**
     `newsletter._digest_problems` treats a tone problem as a hard reject, so
     one "Additionally" would cancel a weekly issue.
   - `devto.normalize()` is fence-aware: heading fixes run on prose only (they
     used to rewrite a column-0 `# comment` in code into `## comment`), every
     fence gets a blank line on both sides, and non-breaking hyphens/spaces
     become plain ones. `devto.publish` restores acronym casing in the title
     (`fix_title_casing`: "Pdf" → "PDF"), because Title Case mangles them and
     the title is replaced at several stages before that one call site.
   - `_boost_tags()` — tags are how dev.to distributes a post, so a post tagged
     only with niche slugs reaches nobody. Guarantees at least one high-traffic
     tag, preferring one proven on this account (`article_stats.winning_tags`)
     over the static default.
   - `_too_similar_to_source()`, `_duplicate_reason()`, `_ensure_attribution()`.

**Why a cycle published nothing (`status["article_rejects"]`).** `_generate_article`
has nine distinct failure exits, and every one used to return a bare `None`.
`run()` then reported all nine as *"no fresh trending source or LLM output
available"* — a message naming **sourcing**, which is usually not the cause. A
live check during a failing cycle found 40 fresh candidates and 0 duplicates
while that string was being written, so the one number the owner could see
pointed at the wrong stage.

Each exit now calls `_reject(code)`, and `_record_reject` persists both
`last_reason` and a running `counts` tally. The tally is the useful half: a
single reason says what happened today, while the counts say *which gate is
actually costing articles* — without them, a gate that quietly kills one draft
in three looks identical to one that has never fired. Codes: `no_llm`,
`no_source`, `llm_error`, `empty_draft`, `fabricated`, `weak_title`,
`revision_fabricated`, `duplicate`, `too_similar`.

`counts` is a lifetime tally, so a fix never shows in it. `recent` keeps the
last 50 rejects with `at` and the gate's `detail` (for example `too long (78
chars)`). The evolution prompt ledger grades prompts on that dated window.

`dashboard.write_log` was the other half of the same blind spot: its fallback
branch printed `"action recorded"` and discarded the action's `error`, which is
why 17 dev.to failures in `earnings-log.md` are indistinguishable from each
other. Failed actions now log their reason.

**If no fresh source is found or the LLM fails, the bot publishes nothing.**
There is deliberately no fallback article — a static fallback is what produced
the duplicate flood. Title matching is stemmed and stopword-stripped
(`trending.normalize_title`) so "Costs"/"Cost" and "Under"/"During" variants
cannot slip a repeat through.

### Reach feedback loop (bot/earning/devto_stats.py)

Views were low partly because the bot never looked at its own numbers — every
post was a blind guess. `devto_stats` closes that loop by reading
`GET /api/articles/me/published`, which returns `page_views_count`,
`positive_reactions_count`, `comments_count` **and `body_markdown`** for the
key's own articles.

`body_markdown` is on that list for one reason and must not be dropped as
"unused by stats": `backfill.needs_footer` reads it to decide whether a live
post already carries a tip footer. It was originally omitted — the field list
was modelled on the *public* article list serializer, which genuinely does not
return it, while the authenticated `me` endpoint uses `me.json.jbuilder` and
does. Nothing raised; `needs_footer` read the absent body as `""`, hit its
empty-body guard, and answered "already fine" for every post, so the backfill
reported `remaining: 0` while not one published post had an ask on it.
`TestPublishedStatsCarryTheBody` pins the seam.

- Read-only, and it reuses `DEV_TO_API_KEY`. **No new secret.**
- `engagement_score()` weights a reaction at 25 views and a comment at 50. Raw
  views alone rank a single lucky aggregator link above a post that genuinely
  landed, which is the wrong thing to imitate.
- `summarize()` writes `status["article_stats"]` (count, total/avg views, best
  post) so reach is visible in `status.json` instead of invisible.
- `winning_tags()` averages engagement per tag rather than summing it, so a tag
  used once on a hit is not buried by a tag used twenty times on quiet posts.
- Every function returns empty/None on failure. Stats are an optimisation: a
  dev.to outage must never stop the day's article.

**Which articles readers actually want (`interest_report`).** Tags were the only
feedback this loop produced, and on a young account they are close to noise —
one post that happened to land sets the "winning" tags for everything after it.
What predicts engagement is the *kind* of article, so `classify()` buckets each
post into an archetype (`problem-workaround`, `myth-correction`,
`surprising-behavior`, `build-tutorial`, `engineering-culture`,
`security-privacy`) and `interest_report()` ranks the archetypes by **mean**
engagement, reporting `count` alongside so an n=1 fluke is visible as one.

On the real account this immediately showed that `problem-workaround` earns
roughly 25x the engagement of `build-tutorial` — and `build-tutorial` was the
most common thing the bot published. That finding is the point of the feature.

The result feeds two places, and only once it is trustworthy:

- `articles._prefer_proven_archetypes()` re-ranks candidate sources. The
  archetype match is a **bounded bonus on top of** the authority score
  (`_ARCHETYPE_BONUS`), never a replacement for it. Sorting by archetype alone
  let a score-26 Medium post outrank a score-63 InfoQ story purely because its
  title contained "stop" — caught in end-to-end testing and fixed.
- `articles._audience_guidance()` appends the measured evidence to the writing
  prompt, so the article's angle and title are shaped by it. The prompt
  explicitly forbids mentioning the account or its statistics in the article.

`preferred_archetypes()` gates on three things, because each catches what the
others cannot. The account needs `_MIN_CONFIDENT_SAMPLE` (6) posts and some
archetype must have earned engagement — steering on an all-zero history would
entrench whatever was published first. **Each returned row then needs
`_MIN_ARCHETYPE_SAMPLE` (3) posts of its own**, and **a runner-up needs
`_RUNNER_UP_SHARE` (25%) of the leader's engagement**.

Those last two are not belt-and-braces. The account-level gate is a check on
whether the *report* is worth reading; it says nothing about the row being
steered toward, so a 2-post row rode in on a 19-post sample and the function
returned `["problem-workaround", "build-tutorial"]` — promoting
`build-tutorial`, this account's weakest shape, on n=2 / avg 66.5 against
n=4 / avg 615.8. That fed a `+8.0` source-ranking bonus **and** put
*"The 'build-tutorial' kind also performs well here"* into the writing prompt
under a header claiming it was measured. `interest_report` computes `count` for
exactly this reason and the caller ignored it. The margin rule catches what
count alone cannot: `surprising-behavior` clears n=3 at 33.7, which is noise
next to 615.8. Fixed 2026-09-15; see Principle 3j.

`status["article_interest"]` holds the report. Stats now refresh on **every**
path via `articles._refresh_stats()`, not just the follow-up path: the guards
for `followup_enabled` and `skip followup` used to return before the fetch, so
turning follow-ups off silently froze the reach data the fresh path depends on.

**Follow-up articles.** When a recent post has earned real attention,
the next article is a *deeper sequel* to it rather than a cold trending guess:

1. `_followup_target()` picks the best post within `followup_window_hours` (48)
   that cleared `followup_min_views` (40) and has not been followed up before.
2. `_generate_followup()` writes it under `_FOLLOWUP_SYSTEM` — `_SYSTEM` plus
   follow-up rules: recap the first post in at most two sentences, then add the
   depth it lacked (production edge cases, what is harder than it looks, what
   you'd do differently). Re-explaining the basics is explicitly forbidden.
3. `_titles_overlap()` discards a sequel whose title merely repeats the parent's.
4. `_ensure_backlink()` inserts the link to the parent after the opening
   paragraph — as context, not a trailing footnote — if the model dropped it.
5. The parent's id is recorded in `article_history.followed_up_ids`, so the same
   winner is not mined again while it remains the top performer.

A **new post** is published rather than editing the original in place: dev.to
does not re-surface edited posts in the feed, so an in-place edit gains almost
no new readers. Two live posts both rank, and the backlink sends the sequel's
readers to the original.

Both paths share one gate pipeline (`_finalize`), so the fresh and follow-up
articles cannot drift apart on fabrication, tone, title quality, or duplicates.
A failed follow-up falls through to the normal trending path — it never costs
the day's article.

### Reader → wallet path (bot/earning/payout.py)

The link that was missing for 1,754 cycles. See
[`docs/passive-income-doctrine.md`](docs/passive-income-doctrine.md) for the full
reasoning; the mechanics:

Every published post gains a short `## Support this work` footer carrying the
project's validated USDT receive address. It is attached inside
`devto.publish`, so **both products carry it from one call site** and a future
third product cannot ship without it — the same rule that put the dev.to gates
in `devto.py`.

Policy: this is not social posting, trading, minting, or a payout. It adds text
to an article, and article publishing is explicitly allowed. The bot never sends
funds and never touches a key — `SOLANA_WALLET_ADDRESS` is a *receive* address and
reading it is all the module does. **No new secret.**

- **Deterministic, never an LLM call.** A model asked to write a payment footer
  can transpose a character, and USDT sent to a transposed address is burned.
  Determinism here is a correctness requirement, not a cost saving.
- **Checksum validation, not shape validation.** A regex on
  `^T[1-9A-HJ-NP-Za-km-z]{33}$` accepts an address with two characters swapped,
  and that address belongs to nobody. `valid_tron_address` verifies the
  base58check double-SHA256; `valid_eth_address` verifies EIP-55 when the
  address is mixed-case.
- **EIP-55 needs original Keccak-256, and `hashlib.sha3_256` is not it.** NIST
  changed the padding byte between Keccak's submission and the SHA-3 standard,
  so a check built on the stdlib rejects *every* valid checksummed address. That
  bug was written here first and caught by the EIP's own four test vectors
  before it shipped. `payout.keccak256` implements the real thing in ~40 lines
  rather than adding `pycryptodome` to every Actions run for one address format
  the owner does not currently use. `test_keccak_differs_from_stdlib_sha3` exists
  to stop someone "simplifying" it back into the bug.
- **A malformed address publishes no footer.** A post without a footer earns
  nothing; a post with a broken address costs a reader real money. Not
  symmetric, so the failure mode is always *omit*, logged with a masked address.
- **Attached after every quality gate, deliberately.** The footer adds a heading
  and an untagged fence, which would trip `articles._format_problems` and pad
  the word count enough to carry a too-thin draft past `min_words`. Gates judge
  what the model wrote. `TestPayoutRunsAfterQualityGates` pins this; do not move
  the footer into `_finalize`.
- **`add_footer` never raises and never double-appends.** A footer is an
  enhancement — losing the day's article over it trades real reach for nothing.
- **Enabled** (`payout.enabled: true`) since 2026-09-04, by owner decision. It
  shipped `false` on 2026-09-03 — correct, because it publishes under the
  owner's byline — and that meant the structural zero was *fixed in code and
  left switched off* for cycles #1755-#1759, which looks identical in the
  earnings figures to never having built it. Read `status["payout"].live`, not
  whether the module exists.
- **No suggested amount.** A figure reads as a price for something already given
  away free, and caps what a generous reader would have sent.

`devto.publish` still reports `estimated_usd: 0.0`, and that is not an oversight.
The tip amount is unknowable at publish time and arrives days later, if at all;
attributing a speculative value to a post because it carries an address would be
the same fabricated-earnings lie this project already deleted once. **Real
revenue is the on-chain balance.**

`status["payout"]` (written by `status._snapshot_payout`) records `enabled`,
`live`, `network`, `address_masked`, and `blocked_reason`. This exists because
`$0.00` because nobody tipped and `$0.00` because no footer ever shipped look
identical in the earnings figures and need opposite responses from the owner.
`status["payout"]` holds only the *masked* address — `status.json` is committed
and the dashboard is public, and an address has no business in a log line.

`status["payout_public"]` is the deliberate exception and carries the **full**
address, because it feeds the dashboard tip box and **a reader cannot pay a
masked address** — a tip box built on `JBMxGR…aEYD` renders complete and takes
nothing, rebuilding the structural zero inside the fix for it.
`payout.public_snapshot()` returns `{}` unless the footer is already publishing
that same address to dev.to readers, so this never widens exposure beyond what
every published article carries.

**The trap:** `status._secret_names()` treats any env var containing `WALLET` as
a secret, so `SOLANA_WALLET_ADDRESS` was redacted to `[redacted]` on its way into
`docs/status.json` — a polished tip box containing the word "redacted", failing
silently because the page still looked right. `status._restore_public_payout`
exempts exactly that one field; `TestPublicAddressSurvivesRedaction` pins that
the address is still redacted in `errors`, `suggestions`, and everywhere else,
and that API keys are untouched. Do not widen that exemption.

**The same address is on the repo header.** `.github/FUNDING.yml` (owner-shipped
2026-10-19) puts a Sponsor button on the GitHub repo. Its `custom:` entry is a
tronscan link to the address, so there is no Sponsors enrolment and no KYC. GitHub
reads the file as it is, so the address is hardcoded there. If
`SOLANA_WALLET_ADDRESS` ever changes, update that file too. GitHub shows the button
only when **Settings → General → Features → Sponsorships** is ticked, and that is
an owner action.

### Back-catalogue retrofit (bot/earning/backfill.py)

The footer was attached inside `devto.publish`, which is a `POST` — so it ran on
new articles and on nothing else. Every post published before it existed kept
the ask it shipped with, which was none.

That was not an edge case. It was **11 posts holding 1,949 lifetime views, 1,652
of them (85%) on one evergreen article** — most of the readers this project has
ever had, looking at a page with no way to pay. At ~177 views per new post,
daily publishing needs eleven perfect consecutive days just to match reach that
already exists and keeps growing on its own.

It scores top marks on every Principle 2 row and needed no new capability:
`PUT /api/articles/{id}` takes the same `DEV_TO_API_KEY` that already publishes
and already reads stats (Forem scopes the lookup to the key's own articles), no
owner action, editing our own article is the allowed action, on-chain like every
other tip, and it reuses writing that already exists. **No new secret.**

- **Never edits prose, never calls an LLM.** The only mutation is appending the
  same deterministic footer `payout` renders. Sharper than the rule in `payout`:
  the quality gates run on *drafts*, so nothing downstream would catch a model
  quietly degrading a live post that already earns traffic.
- **Front-matter posts are skipped.** A dev.to body opening with YAML front
  matter has its title, tags and canonical_url re-read from that block on save,
  and Forem's tag handling clears the existing list first — so a body-only
  update can rewrite the title and wipe the tags of the account's best post.
  Nothing this bot publishes uses front matter, but that is not a safe basis for
  editing live posts unattended. `devto.has_front_matter` detects them.
- **Only `body_markdown` is sent**, so title, tags and description cannot be
  re-asserted from data this bot re-derived. Absent keys are left untouched.
- **Idempotent, because it runs hourly forever.** `payout.has_footer` is asked
  about the *live* body, not local history, so a hand-edited post reads as it
  actually is. This is why `has_footer` now takes a `cfg` and matches the
  configured heading (and the address) rather than only the hardcoded default:
  `footer()` renders `cfg["heading"]`, so changing `payout.heading` used to make
  the check blind to footers the module itself wrote — a stale-draft nuisance on
  the publish path, but on this path a loop appending a second footer to every
  post, every cycle, under the owner's byline.
- **Highest-traffic first**, because the view distribution is top-heavy enough
  that the ordering is most of the value.
- **Gated on `payout.footer()`.** If no ask is shipping to new readers, this
  must not invent one for old ones — the two surfaces cannot disagree.
- Bounded by `max_per_cycle` (3), and it stops at the first failed update rather
  than hammering a failing API.

**Editing does not re-surface a post.** Forem preserves `published_at` on
update, so this adds an ask to what people already read rather than pushing old
posts back into the feed. It does not game distribution and does not counterfeit
the follow-up path, which deliberately publishes a *new* post for that reason.

Like every other publish path it reports `estimated_usd: 0.0`: an ask is not a
receipt. State lives in `status["backfill"]` (`done_ids`, `remaining`,
`updated_total`, `last_reason`).

### Independent verification (bot/earning/receipt_check.py)

Every other signal about the receive path is the bot grading its own homework.
`backfill` derives `remaining` from the same `fetch_published` call it acts on,
so when that call dropped `body_markdown` the work and the claim about the work
were wrong *together* and agreed with each other. `payout.live` reports config,
not reality. `updated_total` counts write attempts this process made, not
footers a reader can see.

That is what hid a total failure for cycles #1760-#1773: `remaining: 0,
last_reason: "nothing_to_do"` — by the doctrine's own checklist, "every reader
can pay" — while not one of the account's 11 posts carried a footer, including
the 1,722-view article holding 84% of all lifetime reach.

The doctrine's answer (Principle 3d) was a manual `curl`. That check is correct
and costs one second, and it never ran, because this is an unattended hourly
system with no human in the loop. **A manual verification step in an unattended
system is a step that never happens** — and it fails in the dangerous direction,
because the checklist then reads as though the path were verified. This module
is that curl, run every cycle.

- **It re-reads the artifact, never the caller's data.** `verify()` takes the
  post list purely for ids and view counts; the body is always re-fetched. Hand
  it a post dict claiming a footer and it still reports the truth
  (`test_it_never_reads_the_body_it_was_handed`).
- **It sends no API key.** `GET /api/articles/{id}` is unauthenticated and
  returns `body_markdown` — verified against Forem's `me.json.jbuilder` and the
  public article-list partial, which differ in exactly the field that caused the
  outage. Authenticating would route the read back through the serializer the
  backfill already trusts, i.e. share its blind spot
  (`test_it_sends_no_api_key`). **No new secret; it needs no secret at all.**
- **It never writes and never repairs.** Repair belongs to `backfill`. A
  verifier that also fixes things is once again reporting on its own work,
  rebuilding the original problem one layer up.
- **"Could not read" is a third state.** `fetch_live_body` returns `None` for an
  unobservable post, never `""`. The original bug collapsed *unreadable* into
  *fine*; collapsing it into *broken* would be the same error pointed the other
  way, raising a false alarm on every post the next time a serializer changes.
  The honest answer is `unreachable`.
- **Deterministic, no LLM call.** The comparison is exact, and a model asked
  whether a footer is present would make the check itself unreliable.
- **A bounded scan reports on its bound.** `max_per_cycle` (5) makes each run a
  *sample*, and `verify()` used to sort by views and slice — no rotation, no
  memory. With 13 published posts that is not five-per-cycle rolling coverage,
  it is the same five forever and eight posts unobservable by construction,
  while `last_reason` read `all_verified`. Selection now keeps the busiest post
  every cycle (a footer lost from the evergreen post outweighs the rest of the
  catalogue) and gives the remaining slots to the least-recently-verified, so
  every post is reached within `ceil(n / max_per_cycle)` cycles.
- **The verdict is remembered per post, not just the timestamp.** A gap found in
  one cycle is not in the next cycle's sample, so a module judging on
  `without_footer` alone would find a broken post and then report `all_verified`
  one cycle later — erasing the finding with the rotation that produced it.
  `known_without_footer` persists and clears only on a fresh observation of that
  same post carrying the ask.
- **An observation expires** (`stale_after_hours`, 168). A post read once is
  evidence about the day it was read; a footer can be lost to a hand-edit at any
  time, and without expiry `coverage_complete` would latch true on one old read.
  `0` disables expiry.
- **An early exit downgrades its own outputs.** When dev.to returns no catalogue
  the `no_posts` path used to `return` before `_coverage` ran, so every coverage
  field survived untouched from the previous cycle — cycle #1837 committed
  `coverage_complete: true, covered: 20/20` from a cycle that read nothing, and
  because expiry is computed *inside* `_coverage`, the staleness clock stopped
  rather than running down. `_age_only` now re-ages the ledger on that path:
  verdicts and `known_without_footer` are kept (an *unavailable* catalogue is
  not an empty one — passing `[]` to `_coverage` would erase a real finding),
  while `coverage_complete` and `agrees_with_backfill` revert to `None`. See
  Principle 3k.
- **`agrees_with_backfill` is `None` until coverage is complete.**
  `backfill.remaining` is a claim about every post, so checking it against a
  5-post sample let `true` stand while eight posts had never been read —
  agreement computed from evidence that could not have produced disagreement.
- **Never raises**, and stays quiet when everything is fine — so the warning
  stands out on the cycle where it is not.
- Runs **after** `backfill` in Phase 4, so it observes this cycle's repairs
  rather than the state before them.

The load-bearing output is `agrees_with_backfill`, which sets this module's
observation beside the claim `backfill` makes about itself. On the cycle it was
built, run against the live account: 12 posts checked, **2 carrying an ask, 10
carrying none**, busiest offender at 1,722 views, while `backfill.remaining`
claimed `0`. The two that did carry a footer were both published after
`payout.enabled` was switched on — so the publish path works and the back
catalogue was never touched, which is exactly what `backfill` exists to fix and
what its own status field denied.

Generalising: **any status field that reports on a channel needs a second reader
that does not share its inputs.** The test is not "is this field written
carefully" but "if this code did nothing at all, would this field look any
different". Where the answer is no, the field is decoration.

The dashboard tip card shows the observed count beside the address, because a
tip card that renders complete while readers see no ask is precisely the silent
failure Principle 3b warns about.

### Multi-asset wallet reading (bot/earning/wallet_assets.py)

The footer publishes a **Tron address**, and a Tron address accepts TRX and
every TRC-20 token ever deployed. `status._fetch_usdt_balance` called
`balanceOf()` against the USDT contract and nothing else, so a reader who tipped
USDC or USDD on that exact address sent money that arrived on-chain and was
reported as `$0.00`, permanently.

That fails in the dangerous direction. `attribution.record_receipt` triggers on
`wallet.last_received_usd > 0`, so an unseen tip was also an unattributed one --
and the doctrine's checklist then reads "still $0.00 with a live path, so the
problem is reach", sending the next cycle to optimise the one stage that was
already working.

- **Ask and meter derive from one table.** `payout.accepted_assets()` builds the
  footer label from `wallet_assets.STABLECOINS`, so the published ask can never
  name an asset the balance reader does not count. The two failure directions
  are not symmetric: naming **fewer** assets turns away money the address would
  have taken (the footer said "USDT" and "a small USDT tip", so USDC holders
  read it as the wrong token); naming **more** is worse, because the tip arrives
  and reads as `$0.00`. `TestAskMatchesWhatTheWalletCounts` pins both.
- **Stablecoins only, and no price feed, ever.** Valuing TRX or an arbitrary
  TRC-20 needs a USD price, and a price is an estimate -- Principle 4. It also
  fails continuously: a 100 TRX tip repriced each cycle would make
  `received_total_usd` drift while no money moved. A USD-pegged stablecoin needs
  no feed, because 1 USDC is 1 USD by construction.
- **Non-stable assets are reported, never valued.** TRX lands in
  `wallet.other_assets` so the owner can see a tip arrived and convert it by
  hand, and contributes nothing to the dollar figure.
- **Decimals are per token.** USDD carries 18 where USDT and USDC carry 6; the
  old `/1e6` would have reported a 1 USDD tip as one trillion dollars. Symbols
  and decimals were read from each contract on-chain (`symbol()`/`decimals()`),
  not copied from a listing site.
- **"Unreadable" is a third state**, as in `receipt_check`. A never-activated
  address is a real zero; a chain outage returns `None` and holds the last known
  figure, so an outage cannot look like a withdrawal.
- **One chain read per cycle.** `status._read_wallet_balance` takes the balance
  and the breakdown from a single fetch, so the two cannot come from different
  reads and TronGrid is not called twice an hour for the same data.
- Keyless (TronGrid's `GET /v1/accounts/{address}`), so **no new secret**.

ERC-20 still reads USDT only via `_fetch_erc20_usdt`, and `accepted_assets()`
returns plain `"USDT"` for that network -- the ask matches the meter on both
chains.

### Revenue attribution (bot/earning/attribution.py)

Principle 5 of the doctrine says measure the funnel, not the last stage. Views
were measured and receipts were not — fine while no footer had ever shipped,
wrong the moment one did, because the first tip is the first evidence this
project has about what readers pay for.

**The honest limit, stated first: a TRC-20 transfer carries no memo.** Nobody
tips through a tracked link — they read a post, copy an address, and send from a
wallet this bot cannot see. Per-post attribution is therefore *not available*,
and building something that claimed it would be the fabricated-earnings lie this
project has already deleted twice.

What is available is the publishing context at the moment money arrived, and
that is all this module records:

- **Triggered by the wallet, never by a publish.** `record_receipt` returns
  `None` unless `wallet.last_received_usd > 0` — i.e. the chain confirmed money
  moved. It cannot create revenue, because `status._snapshot_wallet` decides
  whether revenue happened. Called after it, for that reason.
- **`confidence` is never better than `"correlated"`.** Pinned by
  `test_confidence_is_never_better_than_correlated`.
- **`count` accompanies every total** in `by_archetype` and `by_tag`, for the
  same reason `interest_report` does it: one receipt is not a trend, and the
  sample size is the only thing that stops a reader treating it as one.
- **Deterministic, no LLM call.** A model asked which post earned a tip answers
  confidently with nothing behind it.
- **Never raises.** Bookkeeping must not be able to take down a cycle; a receipt
  during a dev.to outage is still recorded, just with less context around it.
- History bounded by `attribution.history_limit` (200). Receipts are the rarest
  event here, so that is effectively "keep everything".

**This module produces no revenue.** It makes revenue legible when it arrives.
Until `earnings.received_total_usd` is non-zero it writes nothing at all, which
is the correct behaviour and not a bug to fix.

### Newsletter digest (bot/earning/newsletter.py)

A weekly "what shipped in tech" digest published to dev.to. Where `articles`
writes one deep piece about a single source, the newsletter writes one short
section about each of several sources. Same secret (`DEV_TO_API_KEY`), same
policy, same house style — it is a second product, not a second channel.

- Sources come from the same `trending.fetch_candidates()`, with
  `source_max_age_hours: 168` so a weekly issue sees the whole week.
- `_pick_sources()` takes the top `items_per_issue` (7) candidates not already in
  `status["newsletter_history"]`. A story is featured **at most once, ever**, and
  the account's own posts are excluded via `devto.own_post_urls()` like the
  articles path. This product had the worse version of that bug: it features
  seven stories an issue, so a self-post would be presented as one of the week's
  tech news. It also shipped the clothing advert that `is_off_topic()` now
  rejects — a digest paragraph on "Family Matching Outfits" ran as tech news.
- If fewer than `min_items` (4) fresh stories survive, **it publishes nothing** —
  and returns before calling the LLM, so a dead week costs zero LLM requests.
- **One LLM call per issue**, not one per story. This keeps request volume
  (and any metered GLM spend) down.
- It does *not* call `trending.unlock_summary()`; a digest paragraph does not
  need full paywalled text, and skipping it avoids ~7 extra HTTP fetches.
- Gates come from `devto` (`normalize`, `strip_fabricated_tables`,
  `fabrication_problems`, `tone_problems`), so the two modules cannot drift
  apart on fabrication or voice. Structural checks are local
  (`_digest_problems`), because `articles._format_problems` asserts essay rules
  (2+ code blocks, `## Key Takeaways`) a digest legitimately lacks.
- A dropped source link is repaired deterministically by `_ensure_sources()`
  rather than rejecting the whole issue; anything else fails the issue.
- Cadence is self-managed via `newsletter_daily.published_at` against
  `min_interval_hours` (168). The hourly pulse therefore yields one issue a week.
- History is deliberately **separate** from `article_history`: a story may be
  both a digest paragraph and, later, a full article.

Newsletter history and cadence live in `status["newsletter_history"]` and
`status["newsletter_daily"]`. Both are bounded by `history_limit`.

> **Not implemented, on purpose.** The source article that prompted this feature
> described three "autopilot income" systems. Systems 2 (auto-posting affiliate
> content to social platforms) and 3 (scraping leads and auto-sending cold email)
> were **rejected**: both require actions this project blocks in code, and
> widening those boundaries needs an explicit owner decision. Only the newsletter
> was built, and it publishes to dev.to — a channel already allowed.

### CTF bounty research (bot/earning/ctf_bounty.py)

Owner directive, 2026-10-29: research centres on Capture The Flag competitions
that pay a prize, aimed at an entry-level solver. The dashboard's Research page
leads with it and keeps the earlier free-AI / MRR research collapsed below.
Widened 2026-11-05 beyond CTF: see `research_feed` below. Its list uses the same
first-seen ledger and fresh-first selection (`_shared.stamp_from_ledger`,
`_shared.select_fresh_first`), `refresh_hours` is 3 and `status_max_items` 40.

- **Source is CTFtime's public event API** (`ctftime.org/api/v1/events/`):
  keyless, JSON, and the calendar organisers list on. **No new secret, no LLM
  call.** It answers 403 to the default requests agent, so a `User-Agent` is sent.
- **Research, not earning.** A CTF prize is paid per event for the owner's own
  solving: labour per unit, which fails Principle 2 row 2. It is listed because
  the owner asked, reports `estimated_usd: 0.0`, and never enters the Leads queue
  as a `channel`. Real revenue stays the on-chain balance.
- **Only events the owner can enter**: online, `restrictions == "Open"`, not over.
  Onsite finals and prequalified brackets are dropped.
- **`pays` / `crypto` read the organiser's free-text `prizes` field and nothing
  else.** "TBD" and "Certificates" are not prizes. A blockchain-themed CTF with a
  dollar prize is `pays`, not `crypto`.
- **Payout and KYC terms are not in the feed**, so every row says `kyc: "not
  published"` rather than leaving the field out where absence reads as "none". The
  owner cannot pass an identity check (see Principle 3h), so the rules page has to
  be read before registering. The 2026-10 survey of crypto-paying bounty sources
  found no confirmed no-KYC route; this module does not change that, it only makes
  the open CTFs visible.
- **Ranking** (`score`, 0-100): stated prize 40, crypto 25, beginner wording 15,
  Jeopardy format 10, starts soon 4-10. Jeopardy is the entry format;
  attack-defence needs a team and infrastructure.
- **An unreadable feed is not an empty month.** `fetch_events` returns `None`, the
  last good list is kept, and `last_reason` becomes `fetch_failed` so the page can
  say it is stale.
- Self-throttles to `ctf_bounty.refresh_hours` (3). State in `status["ctf_bounty"]`
  (`events`, `enterable`, `paying`, `crypto`, `beginner`, `first_seen`,
  `last_refresh_at`, `last_reason`), capped by `status_max_items` because
  `status.json` is committed hourly.

### Prize and bounty feeds (bot/earning/research_feed.py)

Owner directive, 2026-11-05: Research showed CTF bounties only; widen the field and
refresh much more per day. Four more keyless JSON feeds, **no new secret and no LLM
call**, all research and never earning (`estimated_usd: 0.0`, nothing summed, never
a Leads `channel`):

| Category | Source | What is kept |
|----------|--------|--------------|
| `hackathon` | Devpost `api/hackathons` | online, open or upcoming, not invite-only, not over; cash prize read from `prize_amount` (the feed wraps the figure in a `<span>`) |
| `crypto-bounty` | Superteam Earn `superteam.fun/api/listings` | fixed-reward bounties not yet closed or awarded; `variable` pay is a freelance gig and dropped |
| `bug-bounty` | Immunefi `public-api/bounties.json` | live programs that **do not ask for KYC** (the feed states it, and an ID check is the gate the owner cannot pass); `posted_at` is `launchDate`, never `updatedDate`, which changes daily on old programs |
| `challenge` | `dev.to/api/articles?username=devteam` | DEV's own "Join the X Challenge" invitations from the last 7 days; the post carries no deadline, so the page says when it was announced |

- **"When was this added" is the point, and it needs a ledger.** `stamp_first_seen`
  carries a stamp over from the *previous displayed list*, so a row a size cap
  dropped and a later refresh brought back was restamped "just now". `stamp_from_ledger`
  keeps `{source:id -> first seen}` for the **whole pool** in `state["first_seen"]`
  (45 days after a row leaves it, 500 entries), primed from the displayed rows on
  the first run after a deploy. `discovered_at` (the bot's clock) is never merged
  with `posted_at` / `starts_at` / `deadline` (the source's clock).
- **Daily churn is a selection problem.** `select_fresh_first` reserves
  `min_fresh_share` (0.5) of each category's `per_category_cap` (16) for rows first
  listed within `fresh_hours` (72), newest first, *before* the score cut. Without it
  a new row scores what it will score next week and the cap cuts it.
- **Content screen, owner rule.** Every row passes `_shared.prohibited_category`
  (the table moved out of `code_techs`, which keeps `_PROHIBITED_PATTERNS` as an
  alias) plus a research-only pattern for wagering and token promotion
  (`Premier League Predictions`, `$CHIMP Fair Launch` were both on Superteam).
  `source_stats[].screened` counts what it dropped.
- **An unreadable source is not an empty one.** A fetcher returns `None` on any
  failure; that source's last good rows are kept and `last_reason` is `partial`
  (`fetch_failed` when every source failed).
- **`kyc`** is `"not required"` only where the source states it (Immunefi);
  otherwise `"not published"`.
- **Probed and left out** (do not re-probe): Sherlock (finished contests, KYC), the
  HackerOne `bounty-targets-data` dump (19 MB, undated, ID-gated), GitHub
  `label:bounty` (bot spam), Devfolio (onsite in India), Algora and DoraHacks (no
  public JSON), Cantina (no API). Superteam's API ignored `skip`, `take` and `type` when probed
  (2026-11-05), so it yields its first ten rows; `source_stats` shows it.
- State in `status["research_feed"]`: `items`, `pool_total`, `source_stats`,
  `failed_sources`, `first_seen`, `last_refresh_at`, `last_reason`. Payload is
  bounded by a test (`test_status_payload_stays_bounded`), because `status.json` is
  committed hourly.

**AI access: free APIs and startup credits (owner directive, 2026-11-16: find as
many cheap or free AI model services as possible, startups first).** Two more
categories on the same page, from seven keyless sources, still **no new secret and
no LLM call**. They are **access, not prizes**: a row is a place to get model calls
cheaply, `pays` and `crypto` are always false, and nothing here is money.

| Category | Sources (all read once per refresh) | What a row is |
|----------|-------------------------------------|---------------|
| `ai-startup` | `aidenixai/bootstrapped-credits`, `doanbactam/awesome-builder-programs`, `avinash201199/awesome-startup-credits` (markdown tables on `raw.githubusercontent.com`) and the Sourcey JSON API `api.sourcey.com/v1/entities` (`ai-ml` plus AI-relevant `hosting-infra`) | a credit, discount or free-service programme for AI models and compute; `eligibility` is `open` / `conditions` / `gated` / `unstated` and the eligibility text is printed on the row |
| `ai-free` | `nejib1/Free-LLM` (permanent / renewable / trial tables with a card column), `open-free-llm-api/awesome-freellm-apis`, `mnfst/awesome-free-llm-apis` | a model API with a free tier; `card` is `none` / `signup` / `phone` / `card` / `unstated`, `tier` is `permanent` / `renewable` / `trial` |

- **Ranked by access, not prize.** `_ai_score`: no card > plain signup > phone check >
  card; permanent > renewable > trial. A startup programme ranks on how open it is
  to a solo company first, then credit or free service over discount, then size, so
  an open $1k programme outranks a gated $100k one. Rate limits are display only.
- **Gated programmes are listed and ranked down, not dropped.** That differs from
  Immunefi KYC rows, which are dropped, because the owner asked to see startup
  programmes and the eligibility is on the row. "raised under $10M" and "pre-Series B"
  are ceilings a small company passes, so they are *not* gate words (`_GATED`).
- **Parsers pin to what the lists publish and fail loudly.** A table layout that stops
  parsing yields no rows, so the fetcher returns `None` (unreadable, last good rows
  kept), never `[]`. Markdown comes from `raw.githubusercontent.com`, **not**
  `api.github.com`, whose anonymous 60/hour quota the Leads page already spends.
- **Content screen beyond the shared table.** `_AI_SCREEN` drops reverse-engineered
  or ToS-evading endpoints, leaked or shared key pools, jailbreak and "uncensored"
  access (`reverse-engineered`, `逆向`, `gpt4free`, ...). A 900-star free-LLM entry was
  literally a reverse-engineered ChatGPT proxy. False positives cost a row.
- **One offer, several lists.** `collect` merges a row listed by two sources: free APIs
  by normalised name or registrable host (`aistudio.google.com` and `ai.google.dev`
  are one free tier), startup programmes **by name only**, because Google's startup
  and student programmes share a host and are different offers. The earlier source
  in `SOURCES` keeps the row; `source_stats[].duplicates` counts the rest.
- **Wider cap, bigger ledger.** `ai_per_category_cap` is 40 (prize categories keep 16; the pool holds ~140 startup and ~80 free-API rows)
  and `ledger_max_entries` went 500 -> 900, because the pool grew from ~150 to ~450 and
  a ledger smaller than the pool restamps trimmed rows "just now".
  `TestAiAccessFeeds` pins the payload (< 70 KB for both categories).
- **Probed and left out:** GitHub repository search (shares the Leads quota), Sourcey's
  4.9 MB full dataset (the paged API is read instead), `dakshshah96/awesome-startup-credits`
  (last updated 2024-08), `freellm.net/api/providers` (404), and the RockChinQ
  `free-one-api` family (reverse-engineered, screened). Not built: tagging "AI startups
  that offer free access" as a separate flag, because none of the lists carries a
  startup field and inferring one would be a guess; the first-seen ledger already puts
  newly listed providers on top.

### MRR idea triage (bot/earning/mrr_ideas.py)

A recurring-revenue reality check. It scores business models against this
project's real constraints — zero server, no payment processing, no inbound
HTTP, no outreach channel — and records the few that survive in
`status["mrr_ideas"]` plus, explicitly, the ones it refuses and why.

**It renders no markdown report.** `docs/mrr-ideas.md` was removed 2026-09-15:
it restated state `status.json` already persists, and rewrote its own
`Refreshed:` timestamp on every refresh, so the file showed as modified on
every cycle whether or not the triage had changed. That is a committed artifact
churning for no reader. Do not reintroduce it — read `status["mrr_ideas"]`
(`viable`, `refused`, `ranked_ideas`, `owner_actions`).

- Suggestion-only. It never contacts anyone, processes a payment, or hosts a
  service. No new secret; it gates on `mrr_ideas.enabled` in strategy config.
- The triage is **deterministic** (`_triage` against `_BLOCKERS`), so refusals
  cost no LLM call and cannot be argued away by a model.
- The line is drawn at **delivery, not billing.** Every recurring-revenue model
  needs a way to charge — that is what MRR means — and the owner can open a
  Gumroad or Substack account by hand. So `payments` is a `_MANUAL_STEPS`
  prerequisite, not a blocker. Treating it as a blocker refused all 20 ideas and
  made the report useless; that was caught and fixed during implementation.
- **One LLM call per refresh**, and `refresh_hours: 48`, so the module costs
  about 0.5 free-tier requests a day. Every cheap gate — disabled, interval not
  due, nothing viable, no LLM client — returns before that call.
- A dead or failing LLM degrades to the deterministic triage rather than
  erroring: the refusal record is the useful half and it still gets written.
- State lives in `status["mrr_ideas"]` / `status["mrr_ideas_history"]`, bounded
  by `history_limit`.

> **Not implemented, on purpose.** The source article ("Top 20 Side Hustle
> Projects That Will Generate MRR in 2026") lists twenty models. Eighteen do not
> survive this stack's constraints, and the module records each refusal rather
> than pretending otherwise:
>
> - **Blocked by policy (7):** local-business AI automation agency, social media
>   management, SEO retainer, email marketing management, paid Discord/Slack
>   community, YouTube automation, and content repurposing. Every one needs cold
>   outreach to acquire a client or social posting to deliver, and both are
>   refused in code. This is the same decision already recorded for the
>   newsletter's source article; widening those boundaries needs an explicit
>   owner decision.
> - **Impossible on this infrastructure (9):** micro SaaS, bookkeeping, podcast
>   production, white-label SaaS reselling, no-code app dev, tutoring/coaching,
>   virtual assistant agency, a niche API/data feed, and a niche job board.
>   These need a human delivering a service, a paid platform, inbound HTTP, or a
>   credential the owner lacks. None exists here and none is free.
> - **Below the fit threshold (1):** online course membership — unblocked, but it
>   needs a pre-existing audience plus two manual setup steps, which scores
>   under `min_score`.
>
> The article's own critical first step — "find 10 people with the problem, talk
> to them, charge before building" — is outreach plus payment collection. The bot
> cannot do it, so the report tells the **owner** how to do it through inbound
> channels instead, and says plainly which part no automation here will cover.
>
> A **paid** API/data feed (idea 17) was also not built beyond being refused.
> GitHub Pages can serve static JSON for free, but a paid feed needs auth,
> metering, and billing, and a free feed earns nothing while adding a
> maintenance surface. That tradeoff is the owner's call, not a default.
>
> **This module produces no revenue by itself.** It produces a
> constraint-checked shortlist and a refusal record. With client acquisition and
> payment collection both outside the boundary, that is the ceiling for
> automation here — the article says as much: "none of these will work on
> autopilot in month one."

### Passive product income queue (bot/earning/code_techs.py)

Ranked routes to passive income from a **digital product**, rendered by the
dashboard's Leads page. Research and suggestion only: it never contacts anyone,
never opens an account, and every source is keyless.

**This module used to answer the wrong question, and the owner reported it.**
It ranked "who is paying for work right now" — freelance and contract postings
from Himalayas and the monthly HN "Who is hiring" thread. The live queue was
**17 job postings to 1 tooling lead**, topped by a College Admissions
Counsellor and a German retail role, on a dashboard for a passive-income
system. `_score` even docked 15 points for the phrase "passive income", so the
module was actively demoting the project's own goal.

Selling the owner's hours fails **Principle 2 row 2** outright: income per unit
of work needs the owner, which is a job, not passive income. No amount of
re-tuning fixes a page aimed at the wrong target, so the job fetchers were
**deleted, not demoted**. A lane scored below everything else still occupies
the page, still costs two fetchers to maintain, and still invites a later cycle
to "rebalance" it back up. `TestFreelanceSourcesAreGone` guards the deletion.

**Every lead is `channel` or `asset`.**

- **`channel`** — a place the product gets listed and paid for. This is where
  money enters, so half the page is reserved for it (`min_channel_share`).
- **`asset`** — free tooling or reach to build and market it with. GitHub, HN
  and Reddit answer this well and the first question not at all, so their rows
  are always assets. Labelling a discussion thread a channel would tell the
  owner to "list the product" on a Reddit post.

The old `demand`/`supply` names remain as aliases, and the dashboard folds them
onto the new pair, because `status.json` is committed — a rename with no alias
blanks the live page for a cycle.

**The channel table is curated, not fetched, and that is a correctness
requirement.** `_PRODUCT_CHANNELS` is a static table verified by hand against
each platform's own pages (2026-09-08), because a channel is a place that takes
money and **Sellix was seized and shut down in 2024 while still being
recommended across the web as the crypto storefront to use**. A scraped "best
platform to sell with crypto" list would have put a dead payment processor at
the top of the owner's page. Storefronts also do not change hourly, so fetching
them would spend requests to re-derive a constant. `_REFUSED_CHANNELS` records
what was rejected and why, so a later cycle does not re-derive it.

What the verification found, and why the ordering is what it is:

- **Getly** settles USDT on **Tron (TRC-20) directly to the seller's own wallet
  address**, no KYC for crypto payout and no monthly fee — the same network and
  asset this project already publishes a receive address for, so a sale lands
  in the wallet the dashboard already reads. Payout minimum $15 on Tron.
- **itch.io** is free to publish with no approval queue and an open revenue
  share the seller sets (0–100%). Fiat payout, so it is reach plus revenue
  rather than a crypto rail.
- **Chrome Web Store** costs a **one-time $5** per developer account, covering
  up to 20 extensions. It is the only non-zero cost on the table and is stated
  out loud rather than hidden — see `cost_usd` below.
- **Gumroad does not natively accept crypto** and pays out USD via Stripe only.
  Fine as a fiat storefront; it is not a crypto receive path, and `mrr_ideas`
  should not imply otherwise.
- The **wallet ask already shipping** in every article ranks first, because it
  needs no account at all and wins every Principle 2 row.

**`cost_usd` is a published figure or `None` — and `0.0` is real.** This is why
`_cost` exists alongside `_money` rather than reusing it. `_money` maps zero to
`None` because a lead paying $0 is a lead with **no published price**, and
blurring that is what put a fabricated "Pipeline value $5.6k" beside a real
on-chain balance of $0.00. A **cost** of $0.00 is the opposite: free to list is
the most useful value on the page. Same distinction, opposite default, so they
stay two functions. `manual_setup` states the one-time owner action per row,
because a channel is not live until the owner has opened the account.

**Scores follow Principle 2's ordering, not a job board's.** The weights were
recency + demand intent + value clarity, which ranks a fresh posting quoting an
hourly rate highest. Now: `owner_action` 32, `receive_path` 25, `zero_budget`
18, `setup_burden` 15, `recency` 10, minus penalties. `owner_action` is
weighted highest because it is the row separating income from a job, and
**sold-by-the-hour is detected before any category default** — a lead saying
"billed per client, per project" scored 0.85 for being tagged a channel and
beat a genuinely passive row until
`test_owner_action_outweighs_every_other_component` caught it. Recency applies
only to fetched assets: a hand-verified storefront is not less useful for
having been checked last week, and scoring it on a feed clock would punish the
trustworthy half of the page for not being a feed.

**A cost scan that cannot read "no" reports a disclaimer as a charge.** Two
false hits were found before this was right: `"per month"` caught Getly's note
that it settles *twice a month*, and then `"monthly fee"` caught the words
**"no monthly fee"** — docking the one row that pays USDT to the owner's own
wallet for disclosing that it is free. `_charges_a_subscription` checks the
window before each match for a negator. Same class of bug as
`_is_free_ai_lead`'s: a substring is not a claim.

**There is no money KPI anywhere, and no revenue estimate.** A listing is not a
receipt. Real revenue is the on-chain balance (Principle 4). The Leads tiles
count routes, free-to-start rows and rows needing setup — never dollars.

**`_is_free_ai_lead` needs proximity, not co-occurrence.** Both halves were
substring checks over the whole blob, and bare `"ai"` matches *contain*,
*available* and *email* — which is how "I spent a year making a Markdown editor
for Windows" became a free-AI earning lead. Now word-boundary matching on the
capability, with the free signal required within ±60 characters.

**Reddit is rate-limited to near-zero and that is a normal outcome.** Measured:
10 sequential `search.rss` calls returned **1×200 and 9×429**, and 2s spacing
returned **0/5**; no `Retry-After` is sent. One query per subreddit,
`max_reddit_requests: 3`, and a 429 **breaks** the loop — Reddit throttles the
IP, not the query, so continuing burns the budget on certain failures.
`r/freelance` and `r/WorkOnline` were dropped with the job feeds; the
subreddits now read are where people ship and sell small tools.

**GitHub is a supply source, and its queries must hit the right endpoint.**
`github_searches` are *repository* queries (`in:readme`, `stars:>200`) and were
once sent to `search/issues`, which ignores both qualifiers: the identical
query returns **12 junk issues** there and **511 real repositories** on
`search/repositories`. That is how a studio's roadmap and an "awesome ideas" PR
became the top three earning leads. It also must **not** send `sort=updated`:
that orders the thousands of loose `in:readme` hits by push time, so "awesome
browser extensions" returned `awesome-game-security` and a Black Friday deals
list. Best match (no `sort`) returned `awesome-browser-extensions-for-github`;
the `supply_max_age_days` cutoff already enforces freshness.
`TestGithubLeadsUseBestMatch` pins it.

**The HN fetcher returned 0 leads for its whole life (fixed 2026-11-03).** It
sent `tags=story,comment`, which Algolia reads as AND, so no item could match.
It now runs short `hn_searches` (`revenue`, `side project`, `micro-saas`, ...)
on `ask_hn` over `hn_max_age_days` (30, was 60) with `points>=hn_min_points` (5), and
keeps only titles starting "Ask HN" that `_HN_INCOME_RE` reads as about
earning. That yields threads like "Ask HN: Do you have side-projects that
generate >$500 revenue/month?". `status["code_tech_earning"].source_stats`
(fetched / ranked / shown per source) exists so a source that silently
returns nothing is visible on the Leads page.

**Only legal, non-prohibited content — owner rule, top priority
(2026-11-03).** A live refresh ranked a porn-site downloader plugin for the
query "chrome extension boilerplate". `_PROHIBITED_PATTERNS` in `code_techs.py`
(adult, piracy, gambling, fraud, malware/cheats, drugs/weapons) is checked in
`_rank` on **every** row, curated ones included, over title, body, labels and
URL. False positives are accepted on purpose: a lost legitimate row costs
little, one prohibited row on the owner's dashboard is the failure. Never
loosen a pattern to rescue a row. `TestLeadsShowOnlyLegalContent` checks each
category and a false-negative list. `LeadsSection.tsx` carries a short
backstop regex for snapshots written before the screen existed.

**Prompts are deterministic and lead-specific.** `_codex_prompt` fills labelled
slots (KIND, LEAD, COST, OWNER MUST DO, NEXT STEP, FREE STACK) from the lead's
real fields. The COST slot states the *absence* of a figure out loud, because a
prompt that merely omits it invites the reading model to invent one —
rebuilding the fabrication inside the field the owner acts on. It also forbids
opening an account or accepting terms on the owner's behalf. No per-lead LLM
call.

**Two caps, because `status.json` is committed hourly.** `max_items` (90) sizes
the markdown report; `status_max_items` (64, raised from 16 on 2026-11-03 and from
32 on 2026-11-05, both times because the owner asked for more on the Leads page)
sizes the committed snapshot; and
`prompt_top_n` (6) means only the leads worth acting on carry a ~1.3 KB prompt.
Both were lowered when realistic fixtures measured **36.7 KB against a 30 KB
budget** — the old fixtures were job postings, so after the redirect they no
longer exercised the fields that take up the room, and the budget test was
passing while the live payload breached it. `TestLeadStatusPayloadStaysBounded`
now uses the shape the queue actually holds. Its budget is now 85 KB for 64
rows (80 KB for the heavy fixtures); the live slice measured 64 KB, since rows
past `prompt_top_n` weigh ~0.8-1 KB. `status.json` is therefore ~30 KB larger per
commit than before 2026-11-05: the price of the extra rows, not a leak.

**The page changed little day to day, and the cause was selection, not fetching
(fixed 2026-11-05; owner: too little is refreshed daily, search deeply, favour
the newest).** A live refresh had `new_ranked_count: 8` and `new_count: 0`:
fresh rows were found and then cut at `status_max_items`, because a fetched asset
scores nearly the same at two hours and at two weeks (recency is 7 of 100), and
`pushed_at` made `vinta/awesome-python` look "3d old". Adding sources alone would
have fetched more and shown the same page. What changed, in order of importance:

- **A freshness quota in selection** (`_apply_channel_share`): `min_fresh_share`
  (0.5) of the page is reserved for non-channel rows posted within `fresh_hours`
  (72), newest first, then the rest fills by score. `_score` is untouched, so
  nothing that pins its weights moved. Defaults of 0 reproduce the old behaviour.
- **A per-source cap** (`per_source_cap`, 14 per feed family; curated rows are
  exempt) so one feed cannot fill the page.
- **GitHub new repositories** (`github_new_searches`: topic filters such as
  `topic:chrome-extension`, plus a `created:>` window of `github_new_days`, sorted
  by stars). `posted_at` is the repo's `created_at`, never its push time. Two guards
  came from measurement: `topic:developer-tools` sorted by stars returned six repos
  at exactly 300 stars and 0 forks (cracked "full working installer" software, a
  trading bot, an Instagram liker), so a new repo with 50+ stars and no forks is
  dropped and `trading` joined `_PROHIBITED_PATTERNS`. Forks and archived repos are
  skipped. Topics that returned nothing in 14 days (`micro-saas`, `indiehackers`,
  `digital-products`, `license-key`, `crypto-payments`) were left out rather than
  spending queries on them.
- **Show HN / Ask HN by date** (`_fetch_hn_show_leads`, `search_by_date`,
  `hn_show_searches`): a Show HN launch counts when its title names a product shape
  (`_PRODUCT_RE`), an Ask HN when `_HN_INCOME_RE` reads it as about earning.
- **dev.to** (`_fetch_devto_leads`, `state=fresh` per tag) and **Medium tag RSS**
  (`_fetch_medium_leads`): a post must be recent, be about earning
  (`_HN_INCOME_RE`) and pass `trending.is_spam` / `is_off_topic`. The tag alone is
  not enough (`saas` returned auth tutorials). The account's own posts come back
  through the same dev.to tags, so `run` drops every row whose URL is in
  `devto.own_post_urls()` (query and trailing slash ignored) before ranking.
- **Product Hunt, Lobsters, itch.io, Hashnode, Mastodon and Hugging Face Spaces
  were probed and left out.** Product Hunt's feed worked but 0 of its 50 latest
  taglines named a small-product shape (AI and SaaS launches); Hashnode's GraphQL
  endpoint redirected; the rest were off target, and the top Hugging Face trending
  Space was an "uncensored" model. Re-probing them costs a cycle for nothing.
- Every new fetcher goes through `_rank`, so `_prohibited` applies to it, sends
  no key, and never raises (`_http_get` returns `None` on any failure or 403/429).
  `refresh_hours` is 3. `status["code_tech_earning"].source_stats` lists the new
  families (`devto`, `medium`).
- Measured on live feeds through `run()`'s own path (`_rank` at `max_items`, then
  `_apply_channel_share` at `status_max_items`): rows posted within 72h went from
  8 of 32 to 34 of 64, within 24h from 3 to 24, new on the page from 0 to 45. An
  earlier measurement called `_rank` at 64 directly and over-reported (25 within
  24h): `run()` used to slice the score-ordered 90 down to 64, which cut the fresh
  rows first, and now selects the snapshot with the same quotas instead.
  `TestLeadsChangeFromDayToDay` pins the quota, the cap, the endpoints and the
  star-farm guard.
- The `awesome browser extensions` GitHub query was removed from
  `github_searches`: it returned `awesome-python`, `awesome-mac` and `YOURLS/awesome`,
  which are not leads and looked fresh because they are pushed daily.

**`discovered_at` is the first time the page held a lead, and `is_new` marks
rows the previous snapshot did not.** `_mark_new` carries `discovered_at` over
from the previous snapshot; it used to be restamped every refresh, so a
two-month-old storefront read "seen today". A first refresh flags nothing new.
`new_count` counts new rows on the page, and `new_ranked_count` counts them
across the ranked list.

> **`_outreach_draft` was removed, not repaired.** It generated a ready-to-send
> cold-outreach email per lead — for a channel this project refuses in code.
> All 8 live drafts quoted the fabricated price (*"the fixed price is
> $4500.00"*) and ended *"Payment address (SOLANA_WALLET_ADDRESS):
> [redacted]"*, because `status._secret_names()` redacts any env name
> containing `WALLET` and only `payout_public` is exempt: a polished draft
> whose payment line was the word "redacted", which is the silent failure
> Principle 3b names. Repairing it would mean widening that exemption to
> publish the receive address inside research notes for a blocked channel.
> `TestOutreachDraftIsGone` stops a later cycle reintroducing it.

**A note on `strip_html` (`_shared.py`).** It replaced HTML entities with a
space and never matched numeric ones, so a rate typed as `$120-160&#x2F;hr`
became `$120-160 hr` and was unrecognisable as a price. It now *decodes*
entities. This is shared by every earning module, so the fix is a general
improvement, not a leads-only one. `parse_dt` likewise gained a unix-epoch
branch, because some feeds report `pubDate` as an integer and without it a
fresh posting read as having no date at all.

Social posting, trading, minting, and payout secrets do not activate runtime
actions. If such keys exist, they are treated as research context only.

---

## LLM Client (bot/llm.py)

- Provider priority: `GLM_API_KEY` → `ATRIA_API_KEY` → `ANTHROPIC_API_KEY` → `GEMINI_API_KEY`
- **GLM is found by probe, not configured.** `_GLM_ENDPOINTS` lists the Coding Plan host first (flat fee), then the general API, on api.z.ai and then open.bigmodel.cn. `_resolve_glm()` sends a one-word, 8-token request to each until one answers. A 401, or codes 1000-1005/1220/1309/1315, means the key belongs to another host. Codes 1113, 1211, 1212, 1221 and 1311 mean this model is out of reach, so the next model is tried. 1302/1305 are rate limits, which still prove the key works there. Error answers are not billed. The probe runs once per process.
- **GLM failure handling** (`_call_glm`): a rejected key latches `auth_failed`. Any other 429 (1308/1310/1313/1316-1321, usage spent) latches `quota_spent`. 1113/1311 on a real call steps `_glm_model` down for the rest of the run. 1302/1305 skip GLM for that call only. A 400 (1261 prompt too long, 1301 flagged) carries `_GLM_SKIP_MARKER`, so `complete()` hands that call to Atria without three identical retries. Timeouts and outages also carry the marker, and two of them latch GLM off (`timeout` / `unreachable`). `_GLM_TIMEOUT` is `(15, 240)`. Every GLM request sends `thinking: {"type": "disabled"}`, because reasoning tokens count against `max_tokens`, except for GLM-5.3 models (`_GLM_ALWAYS_THINKS`). Z.ai refuses `disabled` there, so they get `thinking: enabled`, `reasoning_effort: "low"` and `_GLM_REASONING_HEADROOM` (8192) extra `max_tokens`. `_glm_thinking()` picks the fields for both the probe and real calls.
- **`evolution._MAX_READ_BYTES` needs a row per main provider.** It is keyed by `ROLE_PROVIDER["upgrade"]`, and a missing row falls back to the Anthropic row (60 KB). GLM has 200 KB like Atria; `test_evolution_gives_glm_the_full_snapshot_budget` pins it.
- **Atria endpoint: `https://discovery-api.intern-ai.org.cn/v1` (OpenAI-style, `POST /chat/completions`, `Authorization: Bearer $ATRIA_API_KEY`), model `Atria-Dawn`.** `_ATRIA_BASE_URL` in `bot/llm.py`. The same host serves an Anthropic-style API at its root (`https://discovery-api.intern-ai.org.cn`); this client does not use it. Moved off `api.atria-asi.ai` / `Atria-Dawn-Preview` on 2026-10-19 when the Preview was upgraded to Atria Dawn. The portal is `https://discovery.intern-ai.org.cn/` (Intern InkStone); keys are made under System Settings → API Key, allow 500 RPM, and **expire after 6 months** — an expired key reads as `disabled_reason: "auth_failed"`, not a code bug.
- **First fallback: Atria (`Atria-Dawn`, ~1B free tokens) for every role when GLM is absent or latched off.** On a 401, a quota-spent 429 (no `Retry-After`), or a 404, Atria is disabled for the rest of the run and each role falls through to Anthropic/Gemini when their keys are set. A per-minute 429 with `Retry-After` only falls through for that call.
- **Atria is slow — give it patience.** `_ATRIA_TIMEOUT` is `(15, 300)`: five minutes to answer, against 90s for an ordinary call. With the old shared 90s timeout a slow but working Atria was abandoned mid-answer, and a timeout then burned 3 retries. Now a timeout falls through to the next provider **for that call only**, with no retry, and after `_ATRIA_MAX_TIMEOUTS` (2) in one run Atria is latched off (`disabled_reason: "timeout"`). That bound is what keeps a stalled Atria inside the 55-minute job cap: at most ~10 minutes lost per cycle. Do not shorten the timeout to "speed up" a cycle — that turns Atria's slowness into a silent permanent fallback.
- **The dashboard names the engine that serves, not the one preferred.**
  `LLMClient.provider_for_role()` returns `atria` only when `ATRIA_API_KEY` is
  set and Atria has not been latched off this run; otherwise the first of
  `anthropic` / `gemini` that has a key, or `None`.
  `main.py` writes `llm_roles` from it, and `status._llm_workflows` adds
  `primary_active`, `serving`, `fallback_provider` and `fallback_model` per
  role. `ROLE_PROVIDER` says `glm` for every role whether or not the key
  exists, so reading it alone would show GLM on a dashboard running entirely
  on a fallback.
- **`status["llm_engine"]` records what the main engine did, not what it was
  meant to do.** `LLMClient.engine_report()` is written in Phase 5, *after*
  every LLM call, so an Atria quota spent mid-cycle is reported. Fields:
  `main_model`, `key_set` (was `ATRIA_API_KEY` present), `live`, `serving`,
  `disabled_reason` (`key_missing` / `auth_failed` / `quota_spent` /
  `model_not_found` / `timeout`) and `calls` — responses each provider actually returned,
  counted in `complete()`. It exists because the dashboard once showed
  another engine as "Main engine — live on every role" on a snapshot
  written before Atria was wired in: the panel read a *missing*
  `primary_active` as `true`. `frontend/src/utils/engine.ts` now reads
  `llm_engine` and, on a snapshot without it, says "Atria not reported" rather
  than naming another engine as main.
- **The dashboard reads the chain, it does not restate it.** `status.LLM_ROLE_WORKFLOWS`
  is derived from `llm.ROLE_PROVIDER` + `llm._GLM_MODELS` / `llm._ATRIA_MODELS` at call time, so the
  Engine panel can never advertise a model the client no longer calls. `bot/status.py` used to
  hardcode the model a second time, which left the UI naming a withdrawn model after the chains
  had already moved off it. Only role *purposes* are local to `status.py`.
- **`status.json` is a snapshot, not a source of truth.** The dashboard fetches
  `docs/status.json` at runtime, so a chain change only reaches the UI after the next cycle
  writes it. Changing a model without running a cycle leaves the old name on screen.
- Stepping down the model chain does **not** consume the 3-attempt retry budget — each model gets its
  own. (Before this was fixed, a 5-model chain gave up after 3 models.)
- On model-not-found or an empty response, `complete()` steps down the provider's model
  list (`_model_list_for`) before abandoning it. A 429 skips the provider at once.
- **An empty completion is a failure, not an answer.** Every provider routes its
  response through `_require_text`, which raises when a model answers HTTP 200
  with no content. All five API paths used to coerce that to `""` and return
  *successfully*, which broke the chain twice over: `complete()` returned on the
  first model so the rest of the chain was never tried, and `complete_json*`
  then re-sent the same prompt to the same dead model 3x before failing the
  cycle with the misleading `No valid JSON object found ... First 200 chars: ''`.
  That is what skipped evolution on cycle #1751 and produced both `empty_draft`
  article rejects. Every provider path now raises on empty output. An empty response is treated like a 404 — **step down the
  chain**, not retry the same model, because re-asking a model that just
  returned nothing usually returns nothing again and each wasted call spends quota.
- **A failure is final only when no candidate is left (owner directive, 2026-11-06).**
  The first model failing hands the call to the next candidate — the rest of that
  provider's model chain, then the next provider. Live evidence: GLM latched
  `quota_spent`, Atria timed out, Gemini answered `404 gemini-2.5-pro is no longer
  available to new users` and the cycle ended with `gemini-2.5-flash`/`-flash-lite`
  never asked. Three places were cutting the walk short, all fixed in `bot/llm.py`:
  - **Model chain.** `_MODEL_GONE_RE` recognises a retired model (404,
    `not_found_error`, "no longer available") and steps down at once. For wording it
    does not know, the generic retry path now also steps to the provider's next model
    after 3 failed attempts, with **one** attempt per later model (a fresh 3 each would
    multiply wall time against the 55-minute cap). Do not rely on adding phrases to the
    regex: each provider words it differently.
  - **GLM probe and real calls.** A usage-limit 429 (not 1302/1305) used to latch GLM
    `quota_spent` on the first answer, with 1 of 28 probe candidates asked. It is now
    recorded in `refused`, the walk continues, and GLM latches only when the whole
    chain failed, because the free Flash models may sit outside the limit. A real call
    steps `_glm_model` down the same way. Its message omits "429" on purpose, since
    `complete()` reads that as "skip the provider".
  - **Unparseable JSON.** `_parse_json_walk` gives each provider
    `_JSON_ATTEMPTS_PER_PROVIDER` (2) answers, then excludes it (`complete(exclude=…)`)
    and moves on. A provider returning truncated JSON is an HTTP success, so
    `complete()` alone never reached the next one. The final `ValueError` keeps the
    parse error when a later provider also fails. A single-provider setup now gets 2
    parse attempts, down from 3.
  Unchanged on purpose: 401/403 auth errors and 429 rate limits still skip the whole
  provider at once (`test_rate_limit_skips_the_provider_without_retrying`), and Atria's
  timeout latch stays — both already fall through to the next provider. True failure
  is `LLM failed on all providers` (or no key at all, which `main.py` still fails fast
  on). `TestFallbackContinuesWhileACandidateRemains` pins each case.
- **`complete_json*` stops reprompting once every provider is exhausted.** A
  reprompt only helps when a model returned *something* unparseable. When the
  whole chain is dead there is nothing left to ask, so the old 3 full chain
  walks spent 3x the requests to arrive at the same error (18 calls where 6 will
  do). Malformed-but-non-empty output is re-asked per provider, as above.
- To change the default engine, edit `_GLM_MODELS` (GLM chain) in `bot/llm.py`.
- Anthropic default model: `claude-sonnet-4-6` (fallback chain)
- All calls retry 3× with exponential backoff
- `complete_json()` appends JSON-only instruction and strips markdown fences

---

## Owner Commands

Write to `command.txt`, commit. Next cycle executes and clears them.
Also works via GitHub Issues with label `bot-command`.

```
force articles N         # publish N articles now, bypassing the daily cap (max 5).
                         # N is honoured: run() loops the publish path N times and
                         # stops at the first failure. It previously read the override
                         # as a bare cap-bypass flag and always published exactly one.
force newsletter         # publish a newsletter digest now, bypassing the weekly cadence
force mrr                # refresh the MRR idea triage now, bypassing the interval
force trade aggressive   # ignored: trading is disabled
force mint N             # ignored: minting is disabled
skip evolution           # skip Phase 3 evolution for this cycle
improve suggestion TEXT  # focus this cycle's evolution on that suggestion
reset earnings           # zero this_week_usd
post thread              # ignored: social posting is disabled
status report            # dump full status to workflow log
```

---

## State Schema (status.json)

```json
{
  "version": "X.Y.Z",
  "last_run": "ISO datetime",
  "total_runs": 0,
  "active_features": [],
  "inactive_features": [],
  "llm_provider": "glm|atria|anthropic|gemini",
  "earnings": {
    "total_usd": 0.0,
    "this_week_usd": 0.0,
    "last_cycle_usd": 0.0,
    "week_started": null,
    "breakdown": {}
  },
  "last_evolution": { "summary": "", "changes_applied": [], "suggestions": [] },
  "last_earning": { "actions": [], "total_usd": 0.0 },
  "suggestions": [],
  "errors": []
}
```

Keys prefixed `_` are runtime-only and not persisted.

Earning modules own their own sub-trees alongside the above: `article_daily` /
`article_history` / `article_stats` / `article_interest` (articles), `newsletter_daily` / `newsletter_history`
(newsletter), `code_tech_earning` (code_techs), `ctf_bounty` and `research_feed`
(CTF and the other prize feeds), and `mrr_ideas` /
`mrr_ideas_history` (mrr_ideas). Every list stored in these is bounded by the
module's `history_limit` so `status.json` cannot grow without end.

`code_tech_earning.opportunities` is bounded by `status_max_items` rather than a
history limit, because it is a live queue and not a log. Each lead carries
`kind` (`channel`/`asset`), `cost_usd` + `manual_setup` + `verified_note`,
`posted_at` + `discovered_at` + `age_hours`, and `score_parts`.

**`cost_usd` distinguishes free from unknown, and `0.0` is meaningful.** `0.0`
means the platform published no listing fee; `None` means no cost was published
at all. Do not collapse them — an unverified platform would then read as free.
This is the opposite convention to `value_usd`, where `0.0` is suppressed to
`None` because a lead paying $0 has no published *price*; see `_cost` vs
`_money`. `manual_setup` is the one-time owner action, and a channel is not
live until it is done.

**There is deliberately no money total anywhere.** A listing is not a receipt,
and real revenue is the on-chain balance (Principle 4).

`channel_count` / `asset_count` / `needs_setup_count` describe **the leads in
the snapshot**, not the longer ranked list — a count that exceeds what the page
can show is a claim the page cannot back up. `demand_count` / `supply_count`
are kept as pre-rename aliases so a dashboard build that has not shipped yet
reads something true instead of blanking for a cycle. `ranked_total` carries
how many ranked in total, and the remainder live in
`docs/code-tech-opportunities.md`. `refused_channels` records platforms
rejected and why — Sellix was seized in 2024 and is still widely recommended,
so a dead payment processor must not be able to climb back onto the page.
`article_history.own_urls` is the account's own dev.to post URLs, refreshed from
the API each cycle by `articles._refresh_stats` and read by **both** products
through `devto.own_post_urls()` so neither can source from itself.

`payout` is written by `status._snapshot_payout` and is not owned by an earning
module — it reports whether the reader→wallet path is live (`enabled`, `live`,
`network`, `address_masked`, `blocked_reason`). It holds only the *masked*
address, because `status.json` is committed and the dashboard is public.

`payout_public` is written by the same function from `payout.public_snapshot()`
and carries the **full** address for the dashboard tip box. It is absent
whenever the footer is not shipping, so the two surfaces cannot disagree about
whether the path is live. See the payout section above for why a masked address
is wrong here and how it survives `sanitize_for_git`.

`backfill` is owned by `bot/earning/backfill.py` and records the retrofit of the
tip footer onto already-published posts: `done_ids` (posts confirmed updated),
`remaining` (posts that still show readers no way to pay), `updated_total`,
`skipped` (id → error), `last_run`, `last_reason`. `remaining` is the field to
read — but it is a *claim* produced by the same code whose work it reports, so
`updated_total: 0` next to `remaining: 0` means unverified, not finished (one
`curl` of a published post is the ground truth; see Principle 3d). While it is
non-zero, reach the account already has is still earning a structural zero.

`receipt_check` is owned by `bot/earning/receipt_check.py` and is the only field
here that is **not** self-reported: `checked`, `with_footer`, `without_footer`,
`unreachable`, `missing` (the worst offenders, highest-traffic first),
`agrees_with_backfill`, `last_reason`, plus the coverage fields `covered`,
`published_total`, `unverified`, `coverage_complete`, `known_without_footer`,
`oldest_check_age_hours` and the `verified_ids` ledger
(`{id, at, ok}`, bounded by `history_limit`).
**Read `known_without_footer`, not `without_footer`, and `covered`, not
`checked`** — and treat `coverage_complete: None` as "this cycle saw nothing",
with `covered` retained from an earlier one and ageing out. `checked` and `without_footer` describe only the posts sampled in
the most recent cycle — the latter drops back to `0` as the rotation moves past
a broken post, while the former read `5` on a 13-post account under
`last_reason: "all_verified"`. It re-reads each published article through
the *unauthenticated* `GET /api/articles/{id}`, so it shares no key and no
serializer with the code that writes the footers. `without_footer > 0` means
readers can see posts with no way to pay right now, whatever `backfill.remaining`
says; `agrees_with_backfill: false` means one of the self-reported fields is
wrong and the observation is the half to believe. `unreachable` counts posts it
could not read — those are unverified, not covered.

`wallet` is written by `status._snapshot_wallet` and holds the on-chain truth:
`confirmed_usd` (live balance), `received_total_usd` (lifetime, survives a manual
withdrawal via `balance_high_water_usd`), plus `stablecoins` and `other_assets`.
`confirmed_usd` sums **only** USD-pegged stablecoins at face value.
`other_assets` records what arrived in an asset this project refuses to price
(TRX) -- read it before concluding from a `$0.00` balance that nobody paid, since
a receipt there is real money that the dollar figure declines to guess at. See
`bot/earning/wallet_assets.py`.

`llm_engine` is written by `main.py` from `LLMClient.engine_report()` at the end
of the cycle: `main_provider` (`glm`), `main_model` (the model the probe settled
on), `preferred_model` (`_GLM_MODELS[0]`), `refused` (each model the key was
refused on, with endpoint and Z.ai code), `endpoint` (the GLM host the key works
on), `key_set`, `live`, `serving`, `disabled_reason`, `calls`, and `fallback`
(Atria's `key_set`, `live`, `disabled_reason`). Read it — not `llm_provider` or
`ROLE_PROVIDER` — to know whether GLM is configured and whether it actually
served. When `main_model` differs from `preferred_model`, `refused` says why;
the Engine page prints that line instead of silently naming the lower model.
`llm_workflows.<role>.model` is the *preference*; the page shows the resolved
model for roles GLM served. The 2026-10-31 "still shows glm-5.2" report was a
snapshot written six minutes before the glm-5.3-flash commit.

`attribution` is written by `status._snapshot_attribution` (via
`bot/earning/attribution.py`) and records what was published when on-chain money
arrived: `receipts`, `receipt_count`, `total_attributed_usd`, `by_archetype`,
`by_tag`. A record is written **only** when `wallet.last_received_usd > 0`, so
nothing here can invent revenue. Every entry is `confidence: "correlated"` — a
TRC-20 transfer carries no memo, so this is which posts were live when money
landed, not proof of which one earned it. `count` accompanies every total so an
n=1 receipt cannot be read as a trend.

---

## Strategy Config (config/strategy.json)

`config/` holds **exactly one file**, and that is deliberate.
`bot/evolution.py` globs `config/*.json` into the codebase snapshot it sends the
evolution LLM, so anything left in that directory is read by the model as live
configuration. Four stale files were removed for that reason:

- `config/llm_providers.json` and `config/llm_workflows.json` were not valid
  JSON at all — they held Python dict reprs with single quotes, written by
  evolve cycles v1.26.0/v1.28.0 — and described per-role Gemini/Groq routing
  that the all-OpenRouter chain replaced long ago. Nothing ever read them.
- `config/error_handling.json` declared `research_suggestions_only` and blocked
  `publishing`, directly contradicting `strategy.json`'s
  `research_and_article_publishing`. Nothing read it either, but the evolution
  prompt did.
- `bot/utils/` (a `get_env` helper from evolve v1.32.12) was imported by nothing
  and only padded the same snapshot.

Before adding a file under `config/`, make sure something reads it.

Tunable by owner or changed here in Codex:

```json
{
  "articles":       { "max_articles_per_cycle": 1, "min_interval_hours": 6,
                      "source_max_age_hours": 24, "history_limit": 200, "min_words": 700,
                      "followup_enabled": true, "followup_window_hours": 48,
                      "followup_min_views": 40,
                      "title_min_chars": 25, "title_max_chars": 70 },
  "newsletter":     { "enabled": true, "min_interval_hours": 168, "items_per_issue": 7,
                      "min_items": 4, "source_max_age_hours": 168,
                      "history_limit": 200, "min_words": 500, "niche_focus": "" },
  "payout":         { "enabled": true, "address_env": "SOLANA_WALLET_ADDRESS",
                      "heading": "Support this work", "note": "...", "show_network": true },
  "backfill":       { "enabled": true, "max_per_cycle": 3, "history_limit": 200 },
  "receipt_check":  { "enabled": true, "max_per_cycle": 5, "stale_after_hours": 168,
                      "history_limit": 50 },
  "attribution":    { "enabled": true, "history_limit": 200 },
  "research_feed":  { "enabled": true, "refresh_hours": 3, "lookahead_days": 60,
                      "per_category_cap": 16, "min_fresh_share": 0.5, "fresh_hours": 72,
                      "devpost_pages": 3, "challenge_max_age_days": 7 },
  "mrr_ideas":      { "enabled": true, "refresh_hours": 48, "max_ideas": 8,
                      "min_score": 50, "history_limit": 100 },
  "code_techs":     { "enabled": true, "refresh_hours": 3, "max_items": 90,
                      "status_max_items": 64, "prompt_top_n": 6, "min_score": 40,
                      "min_channel_share": 0.5, "min_fresh_share": 0.5,
                      "fresh_hours": 72, "per_source_cap": 14,
                      "supply_max_age_days": 120,
                      "max_reddit_requests": 3, "auto_pursue": false,
                      "...": "searches, sources, product shapes" },
  "evolution":      { "enabled": true, "branch_prefix": "evolve", "max_changes": 3,
                      "direction": "" },
  "llm":            { "main_engine": "Atria-Dawn", "provider": "atria" },
  "research_policy":{ "allowed_actions": ["research", "suggestions", "drafts", "article publishing"],
                      "blocked_actions": ["social posting", "trading", "minting", "payouts"] }
}
```

---

## Versioning

- Patch bump: bug fixes
- Minor bump: new features
- Major bump: rewrites
- LLM proposes version in evolution response; rejected if not `X.Y.Z` format — auto-bumps patch instead

---

## Commit Convention

Prompt-driven repository changes must be committed and pushed before ending the
prompt whenever verification succeeds and the worktree has changes.

- Use Conventional Commit headers that satisfy commitlint defaults:
  `<type>(<scope>): <subject>`.
- Keep the header at 72 characters or less.
- Use lower-case types from the default commitlint set: `build`, `chore`, `ci`,
  `docs`, `feat`, `fix`, `perf`, `refactor`, `revert`, `style`, `test`.
- Keep the subject non-empty, lower-case where natural, and without a trailing
  period.
- If there are no file changes, do not create an empty commit.
- After committing, push the current branch to `origin`.

Examples for prompt-driven changes:

```
docs: document prompt commit workflow
fix(earning): handle empty article topics
```

Bot-generated cycle commits keep their existing operational format:

```
🧬 evolve vX.Y.Z: <summary>    ← evolution changes
📊 cycle #N +$X.XXXX Xs         ← state update each cycle
```

---

## Local Development

```bash
# Create .env with keys
cp .env.example .env   # if it exists, else create manually

# Install deps
pip install -r requirements.txt

# Run one cycle
python -m bot.main
```

---

## What Not to Do

- Never modify `.github/workflows/evolve.yml` unless explicitly asked — it is the heartbeat
- Never add secrets to code or logs
- Never widen evolution safety boundaries without explicit owner decision
- Never add speculative features (new earning modules, retry logic for impossible edge cases)
- Never mock external APIs in earning modules — failures surface as action errors, not crashes

---

## Bug Fixing Workflow

- Use `EVOLUTION_TODO.md` as the execution contract: resolve items in priority order, then update the file itself.
- Before fixing any bug, state the root cause hypothesis and which file/line. Do not edit until the diagnosis is stated.
- After multi-file changes, run `python -m py_compile bot/*.py bot/earning/*.py` and verify no import errors before declaring done.
- Never declare a fix complete without running one local cycle (`python -m bot.main`) or confirming the specific assertion that was failing now passes.

---

## Dashboard (frontend/ → docs/)

- The UI is the React/Vite app in `frontend/`, built into `docs/` by
  `.github/workflows/frontend.yml`. `bot/dashboard.py` only publishes the data
  (`docs/status.json`, `docs/earnings-log.md`) plus a fallback shell when no
  build exists. UI changes go in `frontend/src/`, never in built `docs/` files.
- **Rebuild and commit `docs/` with every UI change.** The public page serves
  the committed `docs/index.html` + `docs/assets/*`. A `frontend/src` commit
  without `pnpm build` never reaches the page. On 2026-11-03 that hid the
  Leads per-row source button and the spacing pass, and both looked lost.
  Record every UI change in `docs/frontend-dashboard.md` in the same commit.
- **Layout rules live in `docs/frontend-dashboard.md` → Design Principles**:
  compact by default, summary visible and detail one click away (`Fold` /
  `Disclosure`), hide empty cards, one owner page per fact, modifiers scoped per
  page. Read it before touching a page's layout.
- Colours are RGB-triplet tokens in the `:root` block of
  `frontend/src/styles/styles.css`, exposed to Tailwind as `accent`, `green`,
  `red`, etc. Never hardcode hex values.
- **Sync:** the page reads both the Pages copy of `status.json` and the raw file
  on `main` and keeps the newer `last_run`, because Pages lags a cycle commit by
  up to an hour. It polls every minute while visible, refetches on tab focus,
  and announces "Cycle #N landed" with what moved. See
  `docs/frontend-dashboard.md`.
- **A `status.json` key readers should see must be claimed** by a section in
  `frontend/src/sections/registry.ts`. There is no raw-snapshot `Data` page
  (removed 2026-11-05: it dumped internal state such as secret names and errors
  on a public page and served debugging, not income), so an unclaimed key is
  shown nowhere.
