# Passive-Income Doctrine

**Read this first, every time this system evolves.** It is the standing brief for
what "evolve" means here, and it outranks any local cleverness a cycle proposes.

The goal is a workflow that earns continuously and routes the money to a crypto
wallet, with no human in the loop between the earning and the arrival. Everything
below is written to be applied, not admired.

---

## The finding that produced this document

On 2026-09-03, at cycle #1754, the numbers were:

| Measure | Value |
| --- | --- |
| Cycles run | 1,754 |
| Articles published | 10 |
| Lifetime views | 1,838 |
| Best single post | 1,562 views |
| **Lifetime earnings** | **$0.00** |

The system was not broken. Every module did its job. Articles were researched,
screened, written, gated for quality, and published to a real audience that read
them 1,838 times.

**The audience was never given a way to pay.** `devto.publish` sent a title, a
body, a description, and tags. It sent no address, no link, no ask. The wallet
poller in `status.py` read a balance that nothing on earth was going to change.

The code even documented its own surrender, in a comment that had been true long
enough to stop being questioned:

> `# dev.to pays nothing. Publishing is reach, not revenue`

That is half a sentence. dev.to pays nothing, correct. **dev.to readers can
pay**, and nobody had asked them.

---

## Principle 1 — Reach without a receive path earns exactly zero

This is not a rounding error or a conversion-rate problem. It is a **structural
zero**: no amount of additional reach multiplies into revenue when the multiplier
is absent. 1,838 views times no payment path is $0.00, and so is 1,838,000.

**Every future evolution that improves reach must state where the money enters.**
A cycle that makes articles better, more frequent, better-titled, or better-
targeted, and does not touch the receive path, is optimizing a number that is
being multiplied by zero.

Concretely, before shipping any earning-side change, answer these three:

1. Who pays?
2. Through what mechanism, with no human step in the middle?
3. How does the money reach the wallet, and how do we verify it landed?

If any answer is "eventually" or "the owner would have to", it is not passive
income. It may still be worth building — but log it honestly as reach or
research, not earning.

---

## Principle 2 — Rank channels by what runs unattended, not by upside

The tempting ideas are consistently the ones this stack cannot run. The
`mrr_ideas` module already learned this the expensive way: of twenty
recurring-revenue models it triaged, **eighteen** died on constraints, and the
survivors needed manual setup.

The binding constraints here are real and will not be argued away:

- **No server.** GitHub Actions, hourly, free tier. No inbound HTTP, so nothing
  can receive a webhook, host an endpoint, or serve an app.
- **No payment processor.** No Stripe, no merchant account, no KYC.
- **No outreach.** Cold email and social posting are refused in code, not merely
  unconfigured. This is a policy boundary and widening it needs an explicit
  owner decision.
- **No audience the bot controls.** It publishes to a platform it does not own.

Score a channel on this order, highest first:

| Rank | Property | Why it dominates |
| --- | --- | --- |
| 1 | Needs **no new secret** | A secret the owner must create is a manual step that may never happen |
| 2 | Needs **no owner action** per unit of income | Anything per-transaction is a job, not passive income |
| 3 | Works **within current policy** | A channel needing a policy change is blocked until a human decides |
| 4 | **Verifiable on-chain** | If arrival cannot be confirmed, the number is a guess |
| 5 | Scales with content **already being produced** | Reuses the working half instead of adding a second thing to maintain |

A channel that wins on 1–5 and earns a little beats a channel that would earn a
lot and needs the owner to open an account. The first compounds every cycle. The
second is a TODO.

---

## Principle 2b — A page that ranks work is not a page that ranks income

Principle 2's table is scored per *channel*. It does not, on its own, stop a
module from ranking the wrong **kind of thing** — and one did, for months.

`code_techs` rendered the dashboard's Leads page. It was built to answer *"who
is paying for work right now"*, so it fetched remote contract postings from
Himalayas and replies from the monthly Hacker News "Who is hiring" thread, and
ranked them by recency, demand intent, and whether a rate was quoted. On
2026-09-08 the live queue held:

| Measure | Value |
| --- | --- |
| Leads shown | 18 |
| Job postings (`demand`) | 17 |
| Free tooling (`supply`) | 1 |
| Top lead | a Product Engineer role at a marketing SaaS |
| Also present | "College Admissions Counselor", "Verkäufer (w/m/d) Remote" |

Every one of those is real, current, and correctly parsed. The module was
working. **The owner reported the page as pointing the wrong way**, and was
right: this is a passive-income system, and a freelance posting is the one
thing on the table that can never be passive.

Score it honestly on Principle 2 and it fails at row 2 — *needs no owner action
per unit of income*. A contract pays because the owner does the work; the
income stops the moment they stop. That is a job. It can be good, well-paid
work and still be the wrong answer to the question this project exists to ask.

The tell was in the scoring function, and it had been there all along:

```python
if any(word in text for word in ("passive income", "get rich", ...)):
    penalty += 15
```

The module **docked 15 points for the phrase "passive income"** — lumping the
project's own goal in with get-rich-quick spam. It was not mistuned. It was
aimed at a different target, and every cycle it faithfully hit that target.

The rules that came out of it:

1. **State the income shape, not just the channel.** Before ranking anything,
   say whether each row earns *while nobody works* or *because somebody works*.
   `code_techs` now splits every lead into `channel` (where the product gets
   paid) and `asset` (what builds or markets it), and weights `owner_action`
   highest of the five components.
2. **Detect sold-by-the-hour before any category default.** A lead tagged as a
   channel but describing work "billed per client, per project" scored 0.85 on
   `owner_action` purely from its category and beat a genuinely passive row.
   A test caught it. Category is a guess; what the lead *says* outranks it.
3. **Delete a wrong lane, do not demote it.** The obvious fix was to keep the
   job feeds behind a filter, scored last. That keeps two fetchers alive, keeps
   the wrong thing on screen, and leaves a later cycle a comment saying demand
   leads are valuable — an invitation to rebalance it back up. Both fetchers
   were removed and `TestFreelanceSourcesAreGone` guards the deletion.
4. **A channel that takes money must be verified, never scraped.** The
   replacement is a hand-checked static table, not a search. **Sellix was
   seized and shut down in 2024 and is still recommended across the web as the
   crypto storefront to use** — a scraped "best platform to sell with crypto"
   list would have put a dead payment processor at the top of the page. Every
   refusal is recorded in `_REFUSED_CHANNELS` with its reason.
5. **A cost of $0.00 is a fact; a missing cost is not.** `value_usd` suppresses
   zero to `None`, because a lead paying $0 has no published price. A *cost* of
   $0.00 is the opposite — free to list is the most useful value on a
   zero-budget page — so `_cost` and `_money` stay two functions with opposite
   defaults. Collapsing them would make an unverified platform read as free.
6. **A keyword scan that cannot read "no" reports a disclaimer as a charge.**
   The cost check docked the one storefront that pays USDT to the owner's own
   wallet, because its row honestly says **"no monthly fee"**. Before that,
   `"per month"` had caught its note that it settles *twice a month*. A
   substring is not a claim.

The generalisation, and the reason this sits beside Principle 2 rather than
inside it: **a module can pass every row of the channel table and still be
answering a question nobody asked.** The table checks whether a channel can run
unattended. It does not check that the thing being ranked is income at all.
When a page has been "working correctly" for months and the owner still says it
is not useful, suspect the question before the implementation.

The corollary for what replaced it: the storefront rows all need **one manual
signup, ever**. By Principle 2 that is a real cost and it is stated per row in
`manual_setup` rather than hidden — but it is a one-time step, not a
per-transaction one, which is exactly the distinction row 2 is drawing. A
signup the owner does once and then earns from indefinitely is on the right
side of that line; an hour of work per dollar is not.

---

## Principle 3 — The wallet address in the artifact is the baseline channel

Judged by Principle 2, an address printed in the published work wins on every
row. It needs no processor, no account, no policy change, no per-payment action,
and it is verifiable the moment the balance moves. It is also the only channel on
the list that works while the owner is asleep and has never logged in.

This is implemented in `bot/earning/payout.py` and attached in `devto.publish`,
so both products carry it and a future third product cannot ship without it.

Design rules that came out of building it, all of which are load-bearing:

- **Deterministic. Never an LLM call.** A model asked to write a payment footer
  can transpose a character. Money sent to a transposed address is burned. The
  footer is a template because determinism here is a correctness requirement.
- **Validate with a checksum, not a shape.** A regex on
  `^T[1-9A-HJ-NP-Za-km-z]{33}$` accepts an address with two characters swapped,
  and that address belongs to nobody. TRC-20 gets base58check; ERC-20 gets
  EIP-55 when mixed-case. **EIP-55 needs original Keccak-256, and
  `hashlib.sha3_256` is not it** — NIST changed the padding byte, so a check
  built on the stdlib silently rejects every valid checksummed address. That bug
  was written here and caught by the EIP's own test vectors before it shipped.
- **A malformed address publishes no footer.** A post without a footer earns
  nothing; a post with a broken address costs a reader real money. Those are not
  symmetric, so the failure mode is always "omit".
- **Attach after every quality gate.** The footer adds a heading and a fence.
  Attached before the gates it pads the word count and satisfies structural
  checks the draft failed, so a too-thin article publishes on boilerplate. Gates
  judge what the model wrote.
- **Off by default.** It publishes under the owner's byline. They opt in.
- **Do not name an amount.** A figure reads as a price for something already
  given away free, and it caps what a generous reader would have sent.

**Built is not the same as live, and that cost another five cycles.** The footer
shipped complete and tested on 2026-09-03 with `payout.enabled: false`, which was
the right default — it publishes under the owner's byline. But the doctrine's own
checklist then read `payout.live: false` for cycles #1755–#1759, and every article
published in that window still carried no ask. The structural zero had been
*fixed in code and left switched off*, which looks identical in the earnings
figures to never having built it.

The lesson generalises past this feature: **an opt-in earning path is not an
earning path until someone opts in.** `blocked_reason` existed precisely to make
that visible, and it said so plainly the whole time. Enabled on 2026-09-04, by
owner decision.

- **Check `payout.live`, not whether the module exists.** Checklist step 1 is
  worded that way on purpose.

**This is a baseline, not a ceiling.** Tips from a developer audience are
low-conversion by nature. The point is that the multiplier is no longer zero, so
reach work now has somewhere to land.

---

## Principle 3b — A masked address on a tip surface is still a structural zero

The dashboard row of the channel table was built on 2026-09-04. `docs/` is
already served publicly by GitHub Pages, the address is already checksum-
validated, and the page is regenerated every cycle — so it needed no new secret,
no owner action, and no policy change, exactly like the article footer.

One decision in it is worth recording, because the obvious implementation is
wrong in a way that fails silently.

`status["payout"]` deliberately carries **only the masked address**
(`JBMxGR…aEYD`), because `status.json` is committed and public and a receive
address has no business appearing in a log line or a research note. The tempting
move is to reuse that field for the dashboard tip box. **A reader cannot pay a
masked address.** A tip box built on it renders complete, looks finished, and
takes nothing — the same structural zero as 1,838 views with no footer, rebuilt
inside the fix for it.

So there are now two fields, and the split is the point:

- `status["payout"]` — the **diagnostic**. Masked. Answers "is the path live,
  and if not why". For the owner.
- `status["payout_public"]` — the **ask**. Full address. Exists only when
  `payout.public_snapshot()` confirms the footer is already publishing that same
  address to dev.to readers, so it never widens exposure beyond what every
  published article already carries. For the reader.

`TestPayoutPublicSnapshot.test_agrees_with_footer_on_whether_path_is_live` pins
the invariant that the two surfaces can never disagree about whether the path is
live.

**The trap that nearly shipped:** `status._secret_names()` treats any env var
whose name contains `WALLET` as a secret, which correctly catches
`SOLANA_WALLET_ADDRESS` — and would have redacted the tip address to
`[redacted]` on its way into `docs/status.json`. The page would have rendered a
polished tip box containing the word "redacted". `_restore_public_payout`
exempts exactly one field, and `TestPublicAddressSurvivesRedaction` pins that
the exemption stays that narrow: the address is still redacted in `errors`, in
`suggestions`, and everywhere else, and API keys are untouched.

Generalising: **when a field's whole purpose is to be published, redaction is a
bug, not a safeguard — and a redaction bug on a payment surface is invisible,
because the page still looks right.**

---

## Principle 3c — A receive path that only runs on new work skips the audience you already have

Built 2026-09-04, `bot/earning/backfill.py`.

The footer was attached inside `devto.publish`, which is a `POST`. It therefore
ran on new articles and on nothing else. Everything already published — the
posts that had spent months accumulating search traffic — kept exactly the ask
it was published with, which was none.

The numbers made this most of the problem, not an edge case:

| Measure | Value |
| --- | --- |
| Published posts carrying no ask | 11 |
| Views on them | 1,949 |
| Share on a single evergreen post | 1,652 (**85%**) |
| Views a new post adds | ~177 |

So **85% of every reader this project has ever had** was looking at a page with
no way to pay, and daily publishing would need eleven perfect consecutive days
just to match reach that already exists and keeps growing on its own. The
back catalogue is not a historical record; it is the traffic.

Scored on Principle 2 it wins every row — `PUT /api/articles/{id}` takes the
same `DEV_TO_API_KEY` that already publishes and already reads stats, no owner
action, editing our own article is the allowed action, on-chain like every other
tip, and it reuses writing that already exists. It needed no new capability at
all. **It was missed because the fix was filed under "publishing" and the
back catalogue is not published, it *was* published.** When a channel is added,
ask what it covers as well as what it does.

Four rules, each of which is the difference between this being safe to run
unattended and it being a liability:

- **It never edits prose.** The only mutation is appending the same
  deterministic footer `payout` already renders. No LLM call, for a sharper
  version of the reason `payout` has none: the quality gates run on drafts, so
  nothing downstream would catch a model quietly degrading a live post that
  earns real traffic.
- **A body it cannot safely reproduce is skipped.** A dev.to body opening with
  YAML front matter has its title and tags re-read from that block on save, and
  Forem's tag handling *clears the list first*. Nothing this bot publishes uses
  front matter, but "probably not" is not a basis for rewriting the account's
  best post, so those are detected and left alone. Only `body_markdown` is
  sent, so nothing else can be re-asserted from data this bot re-derived.
- **Idempotent, because it runs every hour forever.** `has_footer` is asked
  about the *live* body, not local history, so a hand-edited post is read as it
  actually is. This is also why `has_footer` now matches the configured heading
  and the address, not just the hardcoded default string: `footer()` renders
  `cfg["heading"]` while the check tested only the stock wording, so changing
  `payout.heading` would have made it blind to its own footers — a nuisance on
  the publish path, and on this path a loop appending a second footer to every
  post, every cycle, under the owner's byline.
- **Highest-traffic first**, because the distribution is top-heavy enough that
  the order is most of the value.

**Editing does not re-surface a post.** Forem preserves `published_at` on
update, so this adds an ask to what people already read rather than pushing old
posts back into the feed — it does not game distribution and does not
counterfeit the follow-up path, which deliberately publishes a *new* post.

---

## Principle 3d — A status field that reports success is code, and code has bugs

Found 2026-09-06, cycle #1773. `status["backfill"]` read:

```json
{"remaining": 0, "last_reason": "nothing_to_do", "updated_total": 0}
```

Checklist step 1 says to read exactly that field, and it said the job was done.
`payout.live` was `true`. Every row of the channel table was ticked. By every
indicator this document tells the owner to consult, every reader had a way to
pay.

Fetching the actual published posts said otherwise. **Not one of them carried a
footer.** The 1,722-view evergreen article — 84% of all lifetime reach — ended
at its `## Source` section with no ask, exactly as it had before `backfill.py`
was written. `updated_total: 0` had been sitting there the whole time saying so,
and it was read as "nothing needed doing".

The cause was one absent dictionary key. `devto_stats.fetch_published` builds
each post from an explicit field list, and `body_markdown` was not on it —
copied from the public article list serializer, which genuinely does not return
that field. The authenticated `me` endpoint uses a *different* template
(`me.json.jbuilder`) that does return it.

Nothing raised. `needs_footer` read the missing body as `""`, hit its own
`if not body.strip(): return False` guard — a guard written for the good reason
that an unreadable body must never be rewritten — and answered "this post is
fine" for every post on the account. The candidate list filtered to empty, and
an empty candidate list is indistinguishable from a finished job.

Three things generalise, and the third is the one that cost the cycles:

- **A guard that fails safe still fails.** Skipping a body we cannot read is
  correct. Reporting that skip as `nothing_to_do` is not. When a safety guard
  and a completion signal share an exit, the guard silently manufactures the
  completion.
- **Test the seam, not the modules.** Every backfill test passed throughout,
  because every one of them builds its post dicts by hand *with* a body. The
  bug lived precisely in the handoff no test crossed. `TestPublishedStatsCarryTheBody`
  now runs `fetch_published` → `needs_footer` end to end.
- **Verify against the artifact, not the status field.** Principle 3c already
  said to score a channel on what it *covers*. This is the sharper version:
  `remaining` is not the coverage, it is a **claim about** the coverage,
  produced by the same code whose work it describes. The only ground truth is
  the published post. One unauthenticated `GET` would have caught this at any
  point in the preceding cycles — and that check now belongs in the checklist,
  above reading any field this bot wrote about itself.

**`updated_total: 0` on a channel that is supposedly complete is the tell.** A
backfill that has finished its work and a backfill that never started both rest
at `remaining: 0`; only one of them ever wrote anything. Where a counter of work
done and a counter of work outstanding are both zero, the second is unverified,
not confirmed.

---

## Principle 3e — A manual verification step in an unattended system is a step that never happens

Built 2026-09-06, `bot/earning/receipt_check.py`.

Principle 3d ended with the right instruction and the wrong mechanism. It
concluded that the only ground truth is the published post, and told the owner
to go and fetch one by hand:

```bash
curl -s "https://dev.to/api/articles/<username>/<slug>" | grep -c "Support this work"
```

That check is correct and it costs one second. It also did not run, because
this is an unattended hourly system and there is no owner in the loop — which
is the entire premise of the project. A verification that depends on a human
remembering to run it has the same reliability as no verification at all, and
it fails in the more dangerous direction: the checklist now *reads* as though
the path is verified.

So the fix for a self-reporting blind spot is not a better instruction. It is
a second observer, running every cycle, that does not share the first one's
inputs.

**What makes it an independent observer, and not just more of the same code:**

- **It re-reads the artifact, never the caller's data.** `verify()` accepts the
  post list purely for ids and view counts. The body is always re-fetched. Hand
  it a post dict claiming a footer and it will still report the truth, which is
  pinned by `test_it_never_reads_the_body_it_was_handed`.
- **It sends no API key.** `GET /api/articles/{id}` is unauthenticated and
  returns `body_markdown`. Authenticating would route the read back through the
  account's own serializer — the very view the backfill already trusts, and the
  one whose missing field caused the outage. Sharing a serializer with the code
  under test is sharing its blind spot. Pinned by `test_it_sends_no_api_key`.
- **It never writes and never repairs.** Repair belongs to `backfill`. A
  verifier that also fixes things is once again reporting on its own work, which
  rebuilds the original problem one layer up.
- **"Could not read" is a third state.** `fetch_live_body` returns `None` for an
  unobservable post, never `""`. The original bug collapsed *unreadable* into
  *fine*; collapsing it into *broken* instead would be the same error pointed the
  other way, raising a false alarm on every post the next time a serializer
  changes. Both directions produce a confident wrong answer, so the honest
  answer is `unreachable`.

**The output that matters is `agrees_with_backfill`.** It sets the module's own
observation beside the claim `backfill` makes about itself. `false` means a
self-reported field is wrong — and the observation is the half to believe.

On the cycle it was built, run against the live account, it read:

| Measure | Value |
| --- | --- |
| Posts checked | 12 |
| Carrying an ask | 2 |
| **Carrying none** | **10** |
| Busiest post with no ask | 1,722 views |
| `backfill.remaining` claimed | **0** |

The two posts that did carry a footer were both published after
`payout.enabled` was turned on. That is the finding in one line: **the publish
path works and the back catalogue was never touched** — which is what
`backfill` exists to fix and what its own status field denied for fourteen
cycles.

**Generalising past this feature: any status field that reports on a channel
needs a second reader that does not share its inputs.** The test is not "is
this field written carefully" but "if this code did nothing at all, would this
field look any different". Where the answer is no, the field is decoration.

It also gets shown, not just logged. The dashboard tip card now carries the
observed count beside the address, because a tip card that renders complete
while readers see no ask is precisely the silent failure of Principle 3b.

## Principle 3f — A receive path is only as wide as the meter that reads it

Built 2026-09-08, `bot/earning/wallet_assets.py`.

Every principle so far asked whether the *reader* was given a way to pay. This
one asks whether the money would have been **seen** if they used it.

The footer publishes a Tron address. A Tron address is not a USDT account — it
accepts TRX and every TRC-20 token ever deployed. But the balance reader called
`balanceOf()` against the USDT contract and nothing else. So a reader who tipped
USDC or USDD — on the exact address printed in the article — sent money that
arrived on-chain and was reported as `$0.00`, permanently.

That is Principle 1's structural zero rebuilt one stage further in, and it fails
in the same dangerous direction as Principle 3d: nothing raises, nothing looks
wrong, and the failure *reinforces the wrong conclusion*. Because
`attribution.record_receipt` triggers on `wallet.last_received_usd > 0`, an
unseen tip is also an unattributed one — so checklist step 2 reads "still $0.00
with a live path → the problem is reach", and the next evolution goes off to
optimise the one stage that was already working.

**The ask was narrower than the address, too.** The footer said `USDT` and "a
small USDT tip", so a reader holding USDC on that same address read it as "wrong
token" and closed the tab. The channel was losing money at the ask *and* at the
meter, for the same reason: both had been written as though the address only
took one asset.

Both now derive from one table (`wallet_assets.STABLECOINS`), which is the load-
bearing part. The two failure modes are not symmetric:

- **Naming fewer assets than the wallet counts** turns away money that would
  have been accepted.
- **Naming more assets than the wallet counts** is worse — the tip arrives and
  reads as `$0.00`, which is exactly the silent loss this closes.

So the ask can never name an asset the meter does not read, because neither is
written by hand. Pinned by `TestAskMatchesWhatTheWalletCounts`.

**Stablecoins only, and deliberately no price feed.** Valuing TRX or an
arbitrary TRC-20 needs a USD price, and a price is an *estimate* — Principle 4.
It also fails continuously rather than once: a 100 TRX tip repriced every cycle
would make `received_total_usd` drift up and down while no money moved at all,
corrupting the single number this project trusts. A USD-pegged stablecoin needs
no feed, because 1 USDC is 1 USD by construction — that is face value, not an
estimate. Non-stable assets are therefore **observed and reported, never
valued**: TRX shows up in `wallet.other_assets` so the owner can see a tip
landed and convert it by hand, and contributes nothing to the dollar figure.
Reporting a receipt without inventing a number for it is the honest half of
Principle 4.

Two details worth keeping:

- **Decimals are per token.** USDD carries 18 where USDT and USDC carry 6. The
  single-asset reader's `/1e6` would have reported a 1 USDD tip as one trillion
  dollars. Symbols and decimals were read from each contract on-chain
  (`symbol()` / `decimals()`), not copied from a listing site.
- **"Unreadable" stays a third state**, as in `receipt_check`. An address that
  has never been activated is a real zero; a chain outage is `None` and holds
  the last known figure. Collapsing those would turn an outage into a phantom
  withdrawal.

Scored on Principle 2 it wins every row: TronGrid's account endpoint is keyless
(**no new secret**), no owner action, no policy change, verified on-chain by
construction, and it reuses the address already being published.

**The generalisation: a channel is only as wide as its narrowest stage.** The
doctrine had been scoring channels on whether the *ask* shipped. Ask, address,
and meter are three stages, and money is lost at whichever is narrowest —
silently, because each stage looks correct on its own.

---

## Principle 3g — A sample is not coverage, and the verifier needed one too

Built 2026-09-08, extending `bot/earning/receipt_check.py`.

Principle 3e built the second observer and closed the self-reporting blind spot.
It then acquired a narrower version of the same bug, in the one module this
document tells the owner to believe over every other field.

At cycle #1791 `status["receipt_check"]` read:

```json
{"checked": 5, "with_footer": 5, "without_footer": 0,
 "last_reason": "all_verified", "agrees_with_backfill": true}
```

Beside it, `article_stats.count: 12` — and the live account had **13** published
posts. So `all_verified` described 5 of 13, and the word doing the damage is
`all`.

`verify()` sorted by views and sliced `max_per_cycle`. There was no rotation and
no memory, so it was not five posts checked per cycle on a rolling basis — it
was **the same five posts, every cycle, forever**, and eight posts that could
not be observed in any cycle. A footer missing from post number nine was
undetectable by construction, not merely undetected.

Three things were wrong, and they compound:

- **`checked` is a sample size and was being read as coverage.** The cap is
  correct — it is what keeps this cheap and rate-limit-safe. Reporting the
  capped result as though it described the catalogue is what is not.
- **`agrees_with_backfill` compared incommensurable things.** `backfill.remaining`
  is a claim about *every* published post; the observation covered five. So
  `true` could stand while eight posts had never been read — agreement computed
  from evidence that could not have produced disagreement. It is now `None`
  until coverage is complete, because "not yet checkable" is the honest answer.
- **A gap would not have survived being found.** `without_footer` describes the
  current sample. Judging on it alone, the module would flag a broken post, then
  rotate on and report `all_verified` the next cycle — erasing the finding with
  the very mechanism that produced it.

What the checked-and-verified state actually rested on was luck. An independent
fetch of all 13 posts confirmed 13/13 genuinely carried the ask, so the answer
was right; it was simply not evidence. **A correct answer from a method that
could not have detected the error is indistinguishable from a wrong one, and it
is the more dangerous of the two, because it is never revisited.**

The fix keeps the cap and adds a denominator:

- **The busiest post is re-checked every cycle**, unconditionally. The
  distribution is top-heavy enough that a footer silently lost from the
  evergreen post outweighs the rest of the catalogue combined.
- **Remaining slots go to the least-recently-verified**, so every post is
  reached within `ceil(n / max_per_cycle)` cycles instead of never.
- **The verdict is stored per post, not just the timestamp.**
  `known_without_footer` counts every post observed to be missing an ask,
  whether or not it is in this cycle's sample, and clears only when that post is
  re-observed as repaired. Not on assumption, and not on rotation.
- **An observation expires** (`stale_after_hours`, 168). A post read once and
  never again is evidence about the day it was read; a footer can be lost to a
  hand-edit at any time. Without expiry `coverage_complete` would latch true
  forever on the strength of one old read.
- **Unreachable is still never aged as verified**, held across cycles now rather
  than within one. Stamping an unreadable post would let a permanently-404ing
  article drift out of the rotation and quietly stop being asked about — "could
  not read" collapsing into "fine" again, just slowly.

The dashboard carried the same defect and got the same fix: the tip card read
`all N checked posts carry it` from the sample, so it would have rendered a
finished-looking receive path on 38% coverage — Principle 3b's silent failure,
inside the card built to prevent it.

**The generalisation: any bounded scan reports on its bound, and the field name
must say so.** `checked` and `covered` are different questions whenever the cap
is smaller than the population, and the cap is always smaller by design. Where a
completion word (`all`, `complete`, `verified`, `nothing_to_do`) is computed from
a sample, it is Principle 3d wearing the verifier's clothes. Ask of any status
field: *what population does this number describe, and is that the population
the reader will assume?*

---

## Principle 3h — A channel the owner cannot open is a structural zero with a storefront in front of it

Found 2026-09-15, by the owner, not by the code.

The Research page recommended Gumroad and Substack. The owner went to sign up
for both and could not: **each demands government ID verification, and neither
settles crypto to a wallet the owner controls.** The report said "owner opens a
payment/subscription account by hand (Gumroad, Substack, Stripe)" and
`mrr_ideas` called that "an afternoon". It was not an afternoon. It was a door
that does not open.

Every scoring component was working. `owner_action` correctly saw a one-time
signup rather than per-sale labour. `cost_usd` correctly read $0.00, because
neither platform charges a listing fee. `setup_burden` grepped `manual_setup`
for the literal string `"kyc"` — which the rows did not contain, because nobody
had checked. So the page ranked two channels that, for this owner, could never
earn a cent, and ranked them on the strength of being free and one-time.

This is Principle 1's structural zero moved one stage earlier. Principle 1 asks
whether the reader was given a way to pay. Principle 3f asks whether the money
would have been seen. This asks a question before both: **can the owner open
the door at all?** A channel behind an identity gate the owner will not or
cannot pass has a zero multiplier for the same reason a post with no footer
does — and it fails in the familiar dangerous direction, because it looks
*better* than the alternatives on every other axis. Free, one-time, no
per-sale work. Perfect score, permanently zero.

What came out of it:

- **`identity_cost` is its own scored component (weight 20), not a phrase
  inside `setup_burden`.** Setup is work and identity is a gate; work scales
  with effort, a gate is binary. Blending them let a $0, one-time, ID-gated row
  outrank a no-KYC one.
- **Unknown scores below a stated "no".** An unverified platform that turns out
  to want a passport is exactly what cost the owner the afternoon, so silence
  scores 0.45 while a row that says "no KYC" out loud scores 1.0. Same
  convention as `_cost`: `None` is worse than a published `0.0`.
- **The negation bug, third occurrence.** `"per month"` once caught a
  settlement schedule; `"monthly fee"` then caught the words **"no monthly
  fee"**. Here the best channel on the table says **"no KYC process — there are
  no ID documents to upload"**, so a scan that cannot read "no" would have
  docked the single row that takes money without asking who the owner is,
  inverting the ranking this component exists to produce. Pinned by
  `test_no_kyc_wording_is_not_read_as_requiring_kyc`.
- **A stale row is a lie with a date on it.** The table listed itch.io as "free
  to publish, no approval queue", `cost_usd: 0.0`. Still true of *publishing*;
  false of *being paid*. A payout there needs a tax interview, a TIN/SSN, and a
  one-time $3 identity fee. Verified against itch.io's own payments doc. The
  row now says so and has fallen from the top of the page to below every
  account-free route.

**Three more Sellix-class platforms were found and recorded as refused**, all
still recommended in current listicles: **Coinbase Commerce** (permanently shut
down 2026-03-31 outside US/Singapore, no extensions), **CoinPayments** (exited
the EU/EEA 2026-07-01 under MiCA, now KYC for all users), and
**`kofi.network`** — which is *not* ko-fi.com, carries a "© 2026 Ko-fi" footer,
discloses no operator, and advertises wallet-to-wallet USDT. That last property
is exactly what would rank it near the top here, which is why it is written
down as refused rather than left to be rediscovered.

**The generalisation: score the door, not just the room.** Before ranking a
channel on what it pays, ask what it demands before it pays anything — and
verify that from the platform's own words, because "sign up" is what every one
of them says on the outside.

---

## Principle 3i — A source proposal is a reach proposal, and reach is measured here

Found 2026-09-15, from an owner request: use the link collection at
`github.com/fastfire/deepdarkCTI` to "build a more formidable passive income
system", one step per evolution cycle.

The request names a real, well-maintained repository — ~6k stars, 22 files of
curated cyber-threat-intelligence sources. It was refused, and the reasoning is
recorded here because the *shape* of the proposal will recur: someone points at
a large, high-quality source of material and asks for it to be turned into
income. Almost every such proposal is a **reach** proposal wearing an income
label, and this project already knows how to score reach.

What the repo actually contains, enumerated rather than assumed:

| File | Size | Contents |
| --- | --- | --- |
| `ransomware_gang.md` | 76 KB | Live ransomware leak-site `.onion` URLs |
| `forum.md` | 70 KB | Criminal forum `.onion` URLs |
| `telegram_threat_actors.md` | 59 KB | Threat-actor Telegram channels |
| `markets.md`, `telegram_infostealer.md` | 20 KB | Darknet markets, stolen-credential channels |
| `search_engines.md` | 6 KB | Tor search engines, all `.onion` |
| `cve_most_exploited.md` | 9 KB | CVE → public PoC exploit links |
| `commercial_services.md` | 0.7 KB | 7 paid CTI vendors |

Four independent disqualifiers, each sufficient on its own:

1. **The runtime cannot reach it.** GitHub Actions has no Tor daemon, so every
   `.onion` link is unreachable from the only environment this bot runs in.
   Adding one means editing `.github/workflows/evolve.yml` — the heartbeat, which
   is never evolved.
2. **It is reach-only.** Principle 1: it adds no place money enters. The tip
   footer already covers every published article, so this multiplies a channel
   that is already live rather than opening one.
3. **Sourcing from leak sites means republishing victim data.** This bot
   publishes unattended, hourly, under the owner's byline. Its gates check
   fabrication and tone; **no gate asks whether a paragraph names a breach
   victim**, and building one is a larger job than the feature it would guard.
4. **The legitimate slice is the smallest and is identity-gated.**
   `commercial_services.md` is 7 paid CTI vendors — subscriptions behind KYC,
   which Principle 3h scored as a structural zero the same day.

**The decisive argument was none of those four.** They are all *a priori*, and a
determined cycle could argue around each one — proxy the feeds, screen the
prose, buy one vendor seat. The measurement layer settles it without any
argument:

| Archetype | Count | Avg engagement |
| --- | --- | --- |
| `problem-workaround` | 4 | **615.8** |
| `build-tutorial` | 2 | 66.5 |
| `myth-correction` | 2 | 51.5 |
| `surprising-behavior` | 3 | 33.7 |
| **`security-privacy`** | **2** | **25.0** |
| `other` | 6 | 16.8 |

`security-privacy` is this account's **second-worst** archetype, earning roughly
**1/25th** of `problem-workaround` — the shape that produced the 2,284-view post
holding 82% of all lifetime reach. A CTI pivot steers the publishing engine
toward the losing archetype, against the account's own measured evidence.

The same test was then applied to the steelman, which is the part worth keeping.
Mainstream security feeds — Krebs, BleepingComputer, The Hacker News — are
keyless, policy-clean, and were probed live at `200 OK`. Every *a priori*
objection above dissolves. **They were refused anyway**, on the archetype
evidence alone: available and harmless is not the same as worth publishing.

The rules:

- **Score a source proposal as reach, then check reach against
  `article_interest`.** `interest_report()` already ranks what this audience
  pays attention to. A proposal that steers toward a low-mean archetype is
  refused on measurement, not on taste — and `count` is read first, because n=2
  is a weak signal and must be labelled one.
- **Refuse the steelman explicitly, or the refusal will not hold.** Recording
  only the `.onion` objection invites a later cycle to "fix" it with clean feeds
  and rebuild the same mistake, since the fix answers the stated objection
  perfectly. The reachable version is listed as refused beside it, for the same
  reason `kofi.network` is written down rather than left to be rediscovered.
- **"Step by step, one per cycle" does not make a wrong direction right.** The
  request asked for incremental delivery, which is a good default and the reason
  this file exists. But incrementalism applied to a channel that scores zero
  builds the zero more carefully. The cadence is not the thing to check first;
  the direction is.

---

## Principle 3j — The steering signal needs the same sample discipline as the verifier

Found 2026-09-15, cycle #1836, by working checklist step 1 to its end.

Steps 1 and 2 were clean for the first time: `receipt_check` reported
`covered: 20 / published_total: 20`, `coverage_complete: true`,
`known_without_footer: 0`, `agrees_with_backfill: true`. Every post on the
account carries an ask, and the wallet is a real `$0.00` with `other_assets`
empty. The doctrine's own answer to that state is Principle 5 step 3 —
**publish into the shapes the audience measurably prefers** — so the steering
loop is now load-bearing in a way it was not while the receive path was broken.

It was steering toward the wrong shape.

```
preferred_archetypes(status["article_interest"]) == ["problem-workaround", "build-tutorial"]
```

| Archetype | Count | Avg engagement |
| --- | --- | --- |
| `problem-workaround` | 4 | **615.8** |
| `build-tutorial` | **2** | **66.5** |
| `myth-correction` | 2 | 51.5 |
| `surprising-behavior` | 3 | 33.7 |
| `security-privacy` | 2 | 25.0 |

`build-tutorial` is promoted on **two posts averaging 66.5** — 9.3x below the
leader, and inside a noise band with three archetypes it "beats" at 51.5, 33.7
and 25.0, every one of them n≤3. It is also, by this file's own words, *"the
account's most common output and its weakest"*: the exact shape Principle 5
says the measurement exists to steer **away** from. Principle 3i refused an
entire source proposal on the strength of this table. The table was being
misread at its own call site the whole time.

Two mechanisms carried it, and the second is the damaging one:

- `_prefer_proven_archetypes` gave build-tutorial sources a `+8.0` ranking
  bonus over every other candidate.
- `_audience_guidance` put this in the writing prompt, verbatim:
  **"The 'build-tutorial' kind also performs well here."** A fabricated claim
  about the account's own readers, presented to the model under the header
  *"measured from this account's own published posts, not a guess"* — and
  weighted, by that same header, above the model's instinct.

**The cause is Principle 3g one module over.** `interest_report` computes
`count` for every row *specifically* so a caller can discount a thin one, and
this document says to read `count` first. `preferred_archetypes` sorted on
`avg_engagement` and never looked at `count` at all. The gate it did have
(`_MIN_CONFIDENT_SAMPLE`, 6) is an **account-level** check: it asks whether the
report is worth reading, not whether the row being steered toward has any posts
behind it. So a 2-post row rode in on a 19-post sample it contributed almost
nothing to — a denominator from one population answering a question about
another, which is exactly what `checked: 5` beside a 13-post account was doing.

And the tests all passed, for Principle 3d's reason: every fixture happened to
have the winner dominating a single rival, so no test ever crossed the seam
where a thin row outranks a thick one. One fixture was worse than neutral —
`test_steers_once_evidence_exists` asserted that steering turns on from **one**
post, against this module's own comment that a single post is a coincidence.
It has been strengthened to three earning posts, and
`test_a_single_post_is_not_evidence` now pins the opposite case so the old
fixture cannot come back without someone seeing what it claimed.

Three gates now, each catching what the others cannot:

- **The account needs `_MIN_CONFIDENT_SAMPLE` (6) posts** — is the report worth
  reading at all. Unchanged.
- **Each row needs `_MIN_ARCHETYPE_SAMPLE` (3) posts of its own** — a row
  cannot borrow the account's sample to look proven.
- **A runner-up needs `_RUNNER_UP_SHARE` (25%) of the leader's engagement** —
  because with five archetypes between 16.8 and 66.5, ordering inside that band
  is noise, and naming the top of a noise band "performs well here" is a claim
  the data cannot support. Count alone would not catch this: `surprising-behavior`
  clears n=3 and is still noise.

Live result: `["problem-workaround"]` alone, and the false sentence is gone from
the prompt. The `+12.0` bonus now concentrates on the one shape that earned it
instead of being split with the shape it should be avoiding.

**The generalisation: a number that steers production is a claim, and it needs
the same sample discipline this document already demands of numbers that report
on production.** Principles 3d–3g built second observers for every field that
says the channel is working. This is the mirror image — a field that says what
to *do next*, computed from a sample too thin to say it, and wrong in the
direction that quietly degrades the thing being optimised. Ask of any steering
signal what Principle 3g asks of any status field: **what population does this
number describe, and is it the population the caller will assume?**

---

## Principle 3k — A cycle that observed nothing must not republish the last verdict

`receipt_check` is the second observer the three principles above built, and the
checklist tells the owner to believe it over every self-reported field. At cycle
#1837 it reported this, in the committed `status.json`:

| Field | Value |
| --- | --- |
| `last_reason` | `no_posts` |
| `covered` / `published_total` | `20 / 20` |
| `coverage_complete` | `true` |
| `known_without_footer` | `0` |
| `agrees_with_backfill` | `true` |
| `oldest_check_age_hours` | `17.7` |

Every figure below the first line is from cycle **#1836**. dev.to returned no
published list that cycle — the same 429s already visible in
`backfill.skipped` — so `_run` took its `no_posts` exit, which set `last_reason`
and returned *before* `_coverage` ran. The coverage fields were not recomputed;
they were simply left where the previous cycle put them, and committed again
under a new cycle number.

**This is the module's own founding bug, one layer up.** `receipt_check` exists
because `backfill` reported `remaining: 0` while doing nothing. Here the
verifier reports `coverage_complete: true` while observing nothing — and it is
the field the checklist says to trust when the self-reported ones disagree.

The sharper half is what it did to expiry. Observations are supposed to go stale
after `stale_after_hours`, precisely so one old read cannot latch
`coverage_complete` true forever (Principle 3g). That expiry is computed inside
`_coverage` — the function the early return skipped. So the freshness clock did
not merely report a stale number, it **stopped**: a sustained dev.to outage would
hold `coverage_complete: true` at "17.7 hours old" indefinitely, and the one
mechanism designed to notice would never run.

The fix cannot be "call `_coverage` with an empty list". **An unavailable
catalogue is not an empty one**, and the empty denominator reports
`published_total: 0, known_without_footer: 0` — erasing a post already observed
to show readers no way to pay. That is the same third-state discipline
`fetch_live_body` applies to a single body (`None`, never `""`), owed to the
catalogue as well. The failure directions are not symmetric: a false
`coverage_complete` hides a broken receive path, and a false
`known_without_footer: 0` deletes a finding that was already correct.

So `_age_only` keeps the verdicts and moves only the clock. Retained
observations still expire on schedule, `known_without_footer` survives the
outage, and `coverage_complete` and `agrees_with_backfill` revert to `None` —
unknown, which is what they are. Fixed 2026-09-15.

**The generalisation: an early return is a code path that reports, and every
field it leaves untouched it implicitly re-asserts.** A status field is written
once per cycle and read as describing that cycle, so a guard clause that skips
the computation silently republishes the last successful answer under a fresh
timestamp. Principle 3d asks whether a field would look different if the code
did nothing; this asks the narrower version — **would this field look different
if the code bailed out early?** Where the answer is no, the bail-out is making a
claim it did not check. That applies to every guard in this codebase, not only
this one: the honest exit downgrades its own outputs to unknown on the way out.

---

## Principle 4 — Never let an estimate stand in for money

`devto.publish` reports `estimated_usd: 0.0` for a successful post, and it must
keep doing so even now that the post carries a tip address. The amount is
unknowable at publish time and arrives days later, if at all.

This project already deleted a fabricated per-article constant once. Attributing
a speculative dollar value to a post *because* it carries an address would be the
same lie in a new costume, and it would corrupt the one number that tells the
owner the truth.

**Real revenue is the on-chain balance. Only ever the on-chain balance.**

The corollary is that a wallet at `$0.00` is ambiguous, and ambiguity is a bug.
`$0.00` because nobody tipped, and `$0.00` because no footer was ever published,
demand opposite responses from the owner. So `status["payout"]` records which one
it is (`enabled`, `live`, `blocked_reason`) rather than leaving it to be inferred
from a zero. **Any future channel must report the same distinction.**

---

## Principle 5 — Measure the funnel, not the last stage

The reach loop (`devto_stats`) exists because the bot published blind for
hundreds of cycles. It found that `problem-workaround` articles earn roughly 25x
the engagement of `build-tutorial` — and `build-tutorial` was the most common
thing being published. That single measurement was worth more than any amount of
prompt tuning.

The same blindness applied one stage later. Views were measured; **what happened
after a reader reached the footer was not.** That was acceptable only while no
footer had ever shipped. Once one did, the first tip became the first evidence
this project has ever had about what readers actually pay for — and an
unattributed dollar teaches nothing.

`bot/earning/attribution.py` closes that gap, and the honest limit of it is
worth stating up front: **a TRC-20 transfer carries no memo.** Nobody tips
through a tracked link; they read a post, copy an address, and send from a
wallet this bot cannot see. So per-post attribution is not available, and
building something that claimed it would be Principle 4's fabrication in a new
costume.

What *is* available is the publishing context at the moment money arrived — which
posts were live, which was performing, which archetype and tags they carried.
That is correlation, and it is labelled as such: `confidence` is never better
than `"correlated"`, and `count` rides along with every total so an n=1 receipt
reads as one receipt. Across enough receipts the pattern is real evidence; the
first one is a data point.

The module follows the same rules as the rest of the earning layer:

- **Triggered by the wallet, never by a publish.** A record is written only when
  `wallet.last_received_usd > 0` — i.e. the chain confirmed money moved. Nothing
  in it can invent revenue, because nothing in it decides revenue happened.
- **Deterministic. No LLM call.** A model asked which post earned a tip would
  answer confidently with nothing behind it.
- **Never raises.** It is bookkeeping; losing a cycle over it would trade the
  working system for a note about the working system.

Order of work when revenue is still zero:
1. Make sure a receive path exists on everything published. *(done)*
2. **Confirm it is actually switched on** — `payout.live`, not "the code exists".
   *(done 2026-09-04; it sat built-and-disabled for five cycles)*
3. Publish consistently into the shapes the audience measurably prefers —
   and **check what `preferred_archetypes()` actually returns** before trusting
   that it is steering there. It named `build-tutorial`, this account's weakest
   shape, on n=2 until 2026-09-15 (Principle 3j). Read `count` per row, not
   just the ordering.
4. Only then tune the ask itself.

Tuning the wording of a footer that has had 40 impressions is noise. This project
has already reverted one over-tightened keyword screen for exactly this reason:
**do not optimize on a sample that cannot support the conclusion.**

---

## Principle 6 — Boundaries are constraints to design within, not obstacles

The blocked list is: social posting, trading, minting, payouts, cold outreach,
commenting on external issues. These are enforced in code and every one of them
is where the "obvious" income ideas lead.

Two source articles have now proposed exactly these routes — auto-posting
affiliate content, scraping leads for cold email, an AI automation agency — and
all were refused and recorded. That refusal record is a feature. It stops each
evolution from rediscovering the same blocked idea and burning a cycle on it.

**The discipline: treat the boundary as the design brief.** The interesting
question is never "how do we get permission to spam" but "what earns inside these
constraints that nobody bothered to build". The wallet footer was sitting inside
the boundary, needing no permission, for 1,754 cycles.

When a genuinely better channel does need a boundary widened, the move is to
**write it down as an owner decision with the tradeoff stated** — not to widen it
in a cycle.

---

## The standing checklist for the next evolution

Work this in order. Stop at the first honest "no".

1. **Is a receive path live on everything published?**
   Check `status["payout"].live`. If `false`, read `blocked_reason` and fix that
   before anything else — every other improvement is being multiplied by zero.
   *Live since 2026-09-04. It read `false` for five cycles after the code
   shipped, because the config flag was still off — so read the flag, not the
   filesystem.*
   **"Everything published" includes what was published before the path
   existed.** Check `status["backfill"].remaining` — while it is non-zero, posts
   that already have readers are still showing them no way to pay. Note that
   `status.json` is written at the *end* of a cycle, so a field can lag a config
   change by one run; the config flag is the truth, the snapshot is the report.

   **Then do not believe any of it, and read `status["receipt_check"]`.** Every
   field above is written by the same code whose work it reports, so all of
   them read "done" when that code silently does nothing (Principle 3d — this
   is exactly what happened, and `remaining: 0` covered it for cycles
   #1760–#1773).

   `receipt_check` is the second observer (Principle 3e): it re-reads the
   published articles through the *unauthenticated* dev.to API every cycle, so
   it shares no key and no serializer with the code that writes them. Read
   these three, in this order:

   - `receipt_check.known_without_footer` — posts observed to show a reader no
     way to pay. Non-zero is the problem, whatever else claims otherwise. Read
     this rather than `without_footer`, which describes only the posts sampled
     in the most recent cycle and returns to `0` as the rotation moves on.
   - `receipt_check.covered` / `published_total` — how much of the catalogue has
     actually been observed. **`checked` is a per-cycle sample size, not
     coverage** (Principle 3g): it read `5` beside a 13-post account while
     `last_reason` said `all_verified`. Coverage builds over
     `ceil(n / max_per_cycle)` cycles; until `coverage_complete` is `true`, the
     unverified remainder is unverified, not fine.
   - `receipt_check.agrees_with_backfill` — `false` means a self-reported field
     is wrong. **The observation is the half to believe.** `None` means coverage
     is not yet complete, so the comparison cannot honestly be made.
   - `receipt_check.unreachable` — posts it could not read at all. This is
     neither good nor bad news; it means that many posts are simply unverified,
     so do not count them as covered.
   - **`coverage_complete: None` means this cycle observed nothing at all**
     (Principle 3k) — dev.to returned no catalogue, so `covered` and
     `known_without_footer` are retained from the last cycle that could see,
     ageing toward `stale_after_hours` rather than being re-confirmed. Treat it
     as unknown, not as the previous `true`. `oldest_check_age_hours` keeps
     counting up through an outage and is the field that says how old the
     retained evidence now is; a large value beside `last_reason: no_posts`
     means the receive path has been unobserved for that long.

   This replaces the manual `curl` that the previous version of this checklist
   asked for, and it replaces it for a reason worth keeping: that curl was
   correct, cost one second, and **never ran**, because there is no human in
   this loop. If you want the manual version anyway, it is still the same call
   the module makes:

   ```bash
   curl -s "https://dev.to/api/articles/<username>/<slug>" \
     | grep -c "Support this work"
   ```

   `0` means no reader can pay, whatever `status.json` claims. Check the
   **highest-traffic** post specifically — the view distribution is top-heavy
   enough that it is most of the answer. And treat `updated_total: 0` beside
   `remaining: 0` as unverified rather than finished: a backfill that completed
   its work and one that never ran both rest at zero remaining, but only one of
   them ever wrote anything.
2. **Is money arriving?** Check `earnings.received_total_usd`.
   Once it is non-zero, `status["attribution"]` holds what was live when it
   landed — ranked by archetype and tag, with sample sizes. Read `count` before
   believing any ordering in it.
   **First check the meter, not the funnel.** `received_total_usd` counts only
   what the balance reader can see, and a stage that cannot see a tip reports
   the same `$0.00` as a reader who never tipped (Principle 3f — USDC and USDD
   tips read as zero until 2026-09-08). Look at `wallet.other_assets`: a
   non-empty entry there means money *did* arrive in an asset that is
   deliberately never valued, so the balance is not the whole story.

   - Still `$0.00`, `wallet.other_assets` empty, live path → the problem is
     reach or audience fit, not the ask. Go to Principle 5, step 2.
   - `wallet.other_assets` non-empty → someone paid in an unvalued asset. That
     is a real receipt; the dollar figure just refuses to guess at it.
   - Non-zero → start attributing it. Which post, archetype, tag?
3. **Is there an unbuilt channel that wins on Principle 2?**
   Score candidates on the five-row table. Build the one that needs no new
   secret and no owner action. Record the ones you refuse, and why.
4. **Did this cycle improve reach without touching the receive path?**
   That is allowed, but say so plainly in the summary. Do not log it as earning
   work.

   **And check the signal the reach work is steering on.** Once the receive
   path is verified end to end (step 1 clean), reach *is* the remaining work,
   so `article_interest` stops being a report and becomes a control input.
   Read `devto_stats.preferred_archetypes(status["article_interest"])` and
   check every row it returns against that row's own `count` — an archetype
   with fewer than 3 posts is riding on the account's sample, not its own
   (Principle 3j). The failure is silent and self-reinforcing: a thin row gets
   a source-ranking bonus *and* an "also performs well here" line in the
   writing prompt, so the bot publishes more of the shape, which keeps the row
   populated.

   **Then upgrade the prompts that write it, one step per cycle.** The prompt
   ledger in the evolution brief names the prompt losing the most drafts to a
   gate in the last 14 days. A draft a gate refuses is one post and one ask that
   never ship. Change the instruction, never the gate.
5. **Did anything start estimating revenue?** Delete it. On-chain or nothing.

---

## Candidate channels, scored

Kept here so each evolution does not re-derive the same list. Scored against
Principle 2.

| Channel | New secret | Owner action | Policy | Verdict |
| --- | --- | --- | --- | --- |
| Wallet address in published articles | none | none | allowed | **Built.** `bot/earning/payout.py` |
| Wallet address in the newsletter digest | none | none | allowed | **Built** — same `devto.publish` path |
| Wallet address on the public dashboard | none | none | allowed | **Built** 2026-09-04. `status["payout_public"]` + Overview tip card |
| Wallet address on the **back catalogue** | none | none | allowed | **Built** 2026-09-04, but it wrote nothing until 2026-09-06 — see Principle 3d |
| **Verification** that any of the above reached a reader | none | none | allowed | **Built** 2026-09-06, given real coverage 2026-09-08. `receipt_check.py` — not a channel, the thing that says whether the channels are real. It checked 5 of 13 posts and said `all_verified` until Principle 3g |
| **Reading every asset** the published address can receive | none | none | allowed | **Built** 2026-09-08. `wallet_assets.py` — USDC/USDD tips were arriving as `$0.00`; the ask now names what the meter reads |
| Wallet address in the dev.to **profile bio** | none | one settings edit, ever | allowed | **Owner action.** Not automatable: `users` is `only: %i[show]` in Forem's API routes and the only writer (`PATCH /api/admin/users/{id}`) is super-admin gated. A single manual edit at dev.to/settings then covers every profile visitor permanently |
| Sponsored-content slot in the newsletter | none | negotiates each deal | allowed to publish | **Deferred.** Income is real but every unit needs a human |
| dev.to → own static site, then ads | ad network account | signup + tax details | allowed | **Deferred.** Needs an account and an audience move |
| Affiliate links in articles | affiliate account | signup per program | allowed to publish | **Deferred.** Also risks the fabrication and tone gates |
| Paid newsletter tier | payment processor | account + KYC | allowed to publish | **Refused for now.** Processor is a hard blocker here |
| Auto-posting affiliate content to social | — | — | **blocked** | **Refused.** Needs a policy change |
| Scraped-lead cold email | — | — | **blocked** | **Refused.** Needs a policy change |
| Trading, minting, yield farming | — | — | **blocked** | **Refused.** Not a content business |
| Freelance / contract job postings | none | **every unit of income** | allowed | **Refused and removed 2026-09-08.** See Principle 2b |
| Digital product on a crypto-settling storefront | none | one signup, ever | allowed | **Researched 2026-09-08.** `_PRODUCT_CHANNELS` in `code_techs.py`. Owner decision: needs one account |
| Dark-web CTI feeds (`deepdarkCTI`) as an article source | none | none | **partly blocked** | **Refused 2026-09-15.** ~95% of its links are `.onion`, unreachable from Actions without editing the heartbeat workflow; sourcing from ransomware leak sites means republishing victim data through gates that check tone, not harm. It is also reach-only, into `security-privacy` — this account's **second-worst** archetype (25.0 avg engagement, n=2) against `problem-workaround`'s 615.8 (n=4). See Principle 3i |
| Keyless mainstream security feeds (Krebs, BleepingComputer, THN) | none | none | allowed | **Refused 2026-09-15.** Reachable and policy-clean (probed 200 OK), but pure reach work into the same losing archetype, with no new place money enters. Rejected on evidence, not on availability |

Every row that needs no new secret and no owner action is now built — and
"built" has now twice meant "not actually reaching readers", so read that word
with suspicion. What remains on the list needs either an account the owner must
open (ad network, affiliate program, payment processor) or a policy the owner
must widen (social posting, cold email). Those are owner decisions with the
tradeoff already stated here, not work a cycle may take on itself.

The profile-bio row is the one cheap exception and it is worth the owner's two
minutes: unlike every other deferred row it needs no account, no processor and
no policy change — just one edit to the Bio field at `dev.to/settings`, which
then carries the ask on every profile visit for good. The bot cannot do it, and
the API research confirming that is recorded above so no future cycle spends
another run rediscovering it.

**This table said exactly that once before and was wrong.** On 2026-09-04 it
claimed completeness while 85% of the audience — the back catalogue — still had
no ask on it, because the channel had been scored as "wallet address in
published articles" and nobody asked whether that covered posts published
before the code existed. The row was ticked on the mechanism, not the coverage.
Before trusting the sentence above, check `status["backfill"].remaining` and
`status["payout"].live` against reality rather than against this table.

So the next honest task is no longer a channel — it is **reach into a live
receive path**, per Principle 5, step 2: publish consistently into the shapes
the audience measurably prefers, and let `status["attribution"]` accumulate
enough receipts to say which of them earned.

---

## What this document is not

It is not a promise that the wallet fills up. A developer audience tips rarely,
and 1,838 lifetime views is a small sample from which to expect anything.

What changed is narrower and worth stating exactly: **the system now has a
complete path from a reader to the wallet, where before it had two working halves
and a gap.** Reach work compounds into something instead of nothing, and a
`$0.00` balance has become a measurement rather than a foregone conclusion.

Every future evolution should be able to point at which of these six principles
it served.
