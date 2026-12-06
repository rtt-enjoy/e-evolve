# Passive Product Income Queue

Refreshed: 2026-12-06T02:01:28.002966+00:00

Routes to passive income from a digital product on a zero budget: where it can
be listed and paid for (channels) and what can build or market it (assets).

**Freelance and contract postings are deliberately absent.** Income per hour of
the owner's time is a job, not passive income, so those sources were removed
rather than demoted.

No revenue figure appears on this page. Real revenue is the on-chain wallet
balance, and a listing is not a receipt.

## Requirements

- Every lead must move a digital product toward earning without the owner in the loop.
- Rank by how little owner action each unit of income needs, not by headline upside.
- Name where the money lands, and prefer stablecoin to the address this project already publishes.
- State every cost and every manual setup step out loud; zero budget is the constraint.
- Never suggest selling the owner's hours: a rate per hour is a job, not passive income.
- Stay inside policy: no social posting, no trading, no minting, no cold outreach.
- Do not count discovery, pipeline, or speculative upside as earnings. On-chain or nothing.

## Current Best Angle

The best zero-budget, crypto-settled route is: build a client-side product that costs nothing per user, ship it free with the paid upgrade as the product itself (a licence, pro tier, or asset pack), and distribute it on every free surface available — GitHub Releases/README/FUNDING.yml, the Chrome Web Store ($5 one-time, the only non-zero cost), and a no-KYC storefront like Getly that settles USDT directly to the already-validated Tron receive address. Every sale, tip, or upgrade is delivered by the artifact itself, so per-sale owner work is zero.

## Sales Channels

| Channel | What it lists | Cost | Crypto payout | Owner setup | Why passive |
| --- | --- | --- | --- | --- | --- |
| Direct wallet ask (TRC-20 USDT address) — already live | Buyers pay USDT straight to the owner's own Tron wallet from the README, product page, FUNDING.yml, --help, and dev.to articles | Zero to list; buyer pays the Tron network fee | USDT (TRC-20) directly to the owner's wallet — no custodian, no KYC | Paste the already-validated address into README, product page, .github/FUNDING.yml custom field, and release notes (one-time) | Nothing processes, holds, or gates the money; the address receives without any owner action |
| GitHub Releases | Free hosting of downloadable binaries, archives, and self-hostable scripts alongside the public repo | Free; no revenue cut (payment is via the wallet ask) | N/A — payment handled by the wallet ask in the release notes and README | Tag a release, upload the artifact, write release notes carrying the address (one-time per version) | Files download themselves forever; nothing to fulfil per sale |
| Getly | Storefront for digital products with native stablecoin payouts to the seller's own wallet | No monthly fee; $15 minimum payout on Tron (~$5 on BNB Chain); network fee ~$0.50–1 — verify current terms | USDT/USDC to the seller's own wallet address, no KYC for crypto settlement; card payments via Stripe also accepted | Create account, list the product, set the Tron payout address (one-time) | Storefront delivers the file and pays out automatically per sale |
| Chrome Web Store | Official distribution for browser extensions, with real organic discovery | One-time $5 developer registration covering up to 20 extensions; no renewal; no cut of free extensions | N/A — the store itself takes no payment; monetise via wallet ask or a paid upgrade on Getly | Pay the $5 fee once, submit the extension, add the wallet ask to the listing and in-extension about page | Store handles discovery, install, and updates with no per-user owner action |
| itch.io | Free listing for tools and asset packs with pay-what-you-want pricing | Free to publish, open revenue share (default ~10%); payouts require a tax interview with a TIN and a one-time $3 identity fee — verify current terms | Fiat only; no crypto payout — the KYC and TIN requirement makes this a lower-priority channel | Upload the product, complete the tax interview (one-time) | Storefront delivers downloads and collects payment automatically |

## Product Ideas

1. **One-annoyance browser extension with pro tier**
   - Who buys: Users annoyed by one specific site behaviour (e.g. clutter, autoplay, poor dark mode) who want it fixed
   - Deliverable: Free extension from the Chrome Web Store; pro features unlocked via licence purchased with USDT through Getly or the wallet address
   - Pricing model: Free tier plus paid one-time upgrade
   - Cost per extra user: Zero — all logic runs client-side in the extension
   - Free stack: Chrome Web Store listing, GitHub repo for source and issues
2. **Self-hostable CLI utility**
   - Who buys: Developers or homelab users who want a single task automated locally
   - Deliverable: Downloadable binary/archive on GitHub Releases; the address in --help and the README is the ask
   - Pricing model: Free download, pay-what-you-want via the wallet address
   - Cost per extra user: Zero — runs on the buyer's machine
   - Free stack: GitHub Releases hosting, GitHub Actions for builds
3. **Template/preset/asset pack**
   - Who buys: Users of a popular tool (editor, theme engine, data pipeline) who want a ready-made configuration
   - Deliverable: One-time downloadable pack sold via Getly or GitHub Releases with the wallet ask
   - Pricing model: One-time licence for the download
   - Cost per extra user: Zero — static files, built once
   - Free stack: GitHub Releases hosting, dev.to article linking to it
4. **Static client-side web tool**
   - Who buys: Anyone needing a one-job utility (converter, formatter, checker) in the browser
   - Deliverable: Free hosted tool; paid extras or a support ask via the published address
   - Pricing model: Free tier plus optional paid extras or donation-style ask
   - Cost per extra user: Zero — GitHub Pages static hosting, no server
   - Free stack: GitHub Pages, GitHub Actions, wallet ask in the page footer

## Next Actions

- Paste the validated TRC-20 USDT receive address into the product's README, .github/FUNDING.yml (custom field), release notes, --help/about output, and a GitHub Pages product page — one-time, zero cost, already-running infrastructure.
- Publish the first artifact free on GitHub Releases with the wallet ask in the release notes and README.
- Pay the one-time $5 Chrome Web Store developer fee and submit a browser-extension version for organic discovery (the only non-zero cost).
- Open a Getly account, list the paid tier or asset pack with Tron USDT payout to the same address; verify current payout minimums and terms before relying on it.
- Write one dev.to article about the problem the product solves (problem-workaround shape), reusing the existing publishing pipeline, with the address already appended in the footer.

## Monetization Patterns

- Ship the tool free and sell the upgrade: the free tier buys discovery the owner cannot.
- One-time licence for a digital download, delivered by the storefront with no owner action.
- Put the published receive address on the product page and in the README, so a user can pay with no platform at all.
- Sell a template, preset, or asset pack built once and downloaded many times.
- Charge for the paid tier of a tool whose free tier costs nothing per user to run.
- List the same product on every zero-cost channel, since the artifact is already built.

## Free AI Focus Areas

- free-tier LLM APIs with no credit card requirement
- free speech-to-text, TTS, and transcription APIs
- free image generation and background-removal APIs
- free OCR, document parsing, and PDF extraction APIs
- free embedding and vector-search tiers
- free translation and summarization APIs
- free AI hosting, inference, and scheduled-compute tiers
- open-weight models that run on free CPU/GPU allowances

## Reference Sources

- [15 High-Paying Remote Jobs With a 4-Hour Work Week](https://freedium-mirror.cfd/https://medium.com/@startup_Ideas/15-high-paying-remote-jobs-with-a-4-hour-work-week-and-how-people-actually-get-them-7e8d3562ff99): The viable path is not easy money; it is rare skill, specialization, automation, retainers, async work, and results-based delivery.
- [Google AI Studio (Gemini API)](https://aistudio.google.com/app/apikey): No credit card required. Gemini 2.5 Flash free tier is roughly 1,500 requests/day -- verify current limit.

## Underserved Niches

- storefronts that settle stablecoin straight to the seller's own wallet, no custodian
- one-task tools that solve a single annoyance well enough to be worth paying for
- products with zero marginal cost per user, so the free tier can stay free forever
- channels that are free to list on and have no approval queue to fail
- paying users who never open a storefront and would rather send stablecoin directly
- distribution with real organic discovery, so reach does not need ad spend
- products whose buyers are developers, since that is the audience already reached

## Strategy Playbook

- Build the product once, then spend every later cycle on distribution rather than on more product.
- Keep marginal cost per user at zero: client-side code, free hosting, free scheduler. Every dollar in is margin.
- Put the receive path on the artifact itself -- product page, README, article footer -- not only on a storefront.
- List on the free channels first; pay a listing fee only where discovery is worth it, and say what it cost.
- Let the articles this bot already publishes do the marketing: the problem is the post, the product is the fix.
- Price once and leave it. A price that needs renegotiating per buyer is a service in disguise.
- Measure only what arrives on-chain. Listings, views and pipeline are not revenue.

## Avoid

- Selling the owner's hours: freelance postings, contract work, retainers, consulting. Income per unit of work is a job.
- Anything requiring paid infrastructure, a monthly fee, or a credit-card-gated tier.
- Custodial payment processors that hold the money before the owner does, and anything demanding KYC to receive.
- Platforms that are dead, seized, or unverifiable. Sellix was seized in 2024 and is still widely recommended.
- Trading, minting, yield farming, staking and airdrops: refused in code, and not a product business.
- Offers needing a large audience, ad spend, or a following the owner does not have.
- Anything promising passive income without a product that delivers something.

## Refused Channels

Written down so a later cycle does not re-derive them, and so a dead
platform cannot climb back onto this page.

- **Sellix:** Seized and shut down in 2024. Still widely recommended as the crypto storefront, which is exactly why it is written down here as refused.
- **Gumroad (for crypto):** Does not natively accept crypto and pays out USD via Stripe only. Fine as a fiat storefront; it is not a crypto receive path, and mrr_ideas should not imply it is.
- **Buy Me a Coffee / Ko-fi (main platforms):** No native stablecoin field for a supporter's own wallet. Ko-fi Web3 is a separate product on BEP-20 only, so the wallet footer already covers this better.
- **Any custodial crypto payment processor:** Holds the money before the owner does. The published Tron address is non-custodial and already works; adding a custodian adds KYC risk for no gain.
- **Coinbase Commerce:** DEFUNCT. Permanently shut down 2026-03-31 for merchants outside the US/Singapore, with no extensions offered. Its replacement (Coinbase Business) is fully custodial and US/Singapore only. Still recommended in current listicles -- a Sellix-class trap.
- **CoinPayments:** Geo-dead and KYC-mandatory. EU/EEA service discontinued after 2026-07-01 under MiCA, and the current platform requires identity verification for all users, not just above a threshold.
- **kofi.network:** IMPOSTOR RISK -- not affiliated with ko-fi.com despite the name and a '(c) 2026 Ko-fi' footer. No operator disclosure. It advertises wallet-to-wallet USDT on BEP-20, which is exactly the property that would rank it highly here, which is why it is written down as refused rather than left to be rediscovered.
- **NOWPayments (as a direct channel):** Marketed as non-custodial, but the default flow routes funds through their wallet and KYC triggers at volume and always for fiat. Reached indirectly anyway: it is the rail Getly uses to dispatch payouts, so using it directly adds a custodian without adding a storefront.
- **Gitcoin / Allo:** Wound down. Grants Lab and Grants Stack reached end-of-life 2025-05-31 and Allo is in maintenance mode. KYC applies above $15k matching regardless.
- **Drips Network:** Genuinely non-custodial and plausibly identity-free, but Ethereum ERC-20 only. It cannot reach the Tron address this project publishes, so it would need a second address and a second meter (Principle 3f) to earn a cent.
- **BTCPay Server:** The only fully non-custodial, fee-free, no-KYC option on the table -- and it needs a server. This project has none (GitHub Actions is outbound-only), and third-party hosting reintroduces the dependency it exists to avoid. Refused on infrastructure, not on merit.
- **Gumroad, Substack, Polar, GitHub Sponsors, Ko-fi, Buy Me a Coffee, Payhip, Liberapay, Lemon Squeezy, Paddle, Open Collective:** All require identity verification, directly or through Stripe/PayPal onboarding, and none settles crypto to a seller-controlled address. Verified 2026-09-15 after the owner hit exactly this wall on Gumroad and Substack. Buy Me a Coffee is the specific trap: it accepts crypto from buyers but converts to USD and pays out via Stripe, US accounts only.

## Ranked Leads

1. Wallet ask on the product page and in every article (already live)
   - Kind: channel
   - Score: 100/100
   - Cost: free to list
   - Owner must do: None. Already publishing.
   - Why: already running, so it needs no account and no owner action; pays in stablecoin, so the receive path is on-chain and verifiable
   - Next: Put the same published receive address on the product page and in the README, then confirm a reader can see it -- receipt_check already proves this for the articles.
   - Verified: Live since 2026-09-04; coverage observed by receipt_check each cycle.
   - Codex request:
     Move a digital product one step closer to earning without owner involvement.
     
     KIND           channel (where it gets paid)
     LEAD           Wallet ask on the product page and in every article (already live)
     SOURCE         channel-table
     LINK           no public URL
     COST           $0.00 (free to list)
     OWNER MUST DO  None. Already publishing.
     NEXT STEP      Put the same published receive address on the product page and in the README, then confirm a reader can see it -- receipt_check already proves this for the articles.
     FREE STACK     free-tier LLM APIs with no credit card requirement; free speech-to-text, TTS, and transcription APIs
     WHY IT RANKS   already running, so it needs no account and no owner action; pays in stablecoin, so the receive path is on-chain and verifiable
     
     Constraints:
     - Keep the first change narrowly scoped to one file or script.
     - Use free tiers or offline code paths only; no paid service.
     - Include the exact commands to run it and paste the real output.
     - Do not contact anyone, post to social media, trade, or mint anything.
     - Do not open an account or accept terms on the owner's behalf.
     - Do not state a price or an earnings figure that COST does not give.
     - Revenue is the on-chain balance only; never estimate it.
2. [Put the receive address in the GitHub repo itself — FUNDING.yml, README, and releases](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/displaying-a-sponsor-button-in-your-repository)
   - Kind: channel
   - Score: 95/100
   - Cost: free to list
   - Owner must do: None beyond committing a file to the repo the owner already controls.
   - Why: settles to the wallet address this project already publishes; sells the product while nobody is working; the signup is one-time
   - Next: Put the same published receive address on the product page and in the README, then confirm a reader can see it -- receipt_check already proves this for the articles.
   - Verified: FUNDING.yml custom: field accepts arbitrary URLs and requires no Sponsors enrolment.
   - Codex request:
     Move a digital product one step closer to earning without owner involvement.
     
     KIND           channel (where it gets paid)
     LEAD           Put the receive address in the GitHub repo itself — FUNDING.yml, README, and releases
     SOURCE         local-playbook
     LINK           https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/displaying-a-sponsor-button-in-your-repository
     COST           $0.00 (free to list)
     OWNER MUST DO  None beyond committing a file to the repo the owner already controls.
     NEXT STEP      Put the same published receive address on the product page and in the README, then confirm a reader can see it -- receipt_check already proves this for the articles.
     FREE STACK     free-tier LLM APIs with no credit card requirement; free speech-to-text, TTS, and transcription APIs
     WHY IT RANKS   settles to the wallet address this project already publishes; sells the product while nobody is working; the signup is one-time
     
     Constraints:
     - Keep the first change narrowly scoped to one file or script.
     - Use free tiers or offline code paths only; no paid service.
     - Include the exact commands to run it and paste the real output.
     - Do not contact anyone, post to social media, trade, or mint anything.
     - Do not open an account or accept terms on the owner's behalf.
     - Do not state a price or an earnings figure that COST does not give.
     - Revenue is the on-chain balance only; never estimate it.
3. Publish the product as a downloadable file, priced by an honest ask, hosted on GitHub Releases
   - Kind: channel
   - Score: 95/100
   - Cost: free to list
   - Owner must do: None. Uses the repo the owner already has.
   - Why: settles to the wallet address this project already publishes; sells the product while nobody is working; the signup is one-time
   - Next: Put the same published receive address on the product page and in the README, then confirm a reader can see it -- receipt_check already proves this for the articles.
   - Codex request:
     Move a digital product one step closer to earning without owner involvement.
     
     KIND           channel (where it gets paid)
     LEAD           Publish the product as a downloadable file, priced by an honest ask, hosted on GitHub Releases
     SOURCE         local-playbook
     LINK           no public URL
     COST           $0.00 (free to list)
     OWNER MUST DO  None. Uses the repo the owner already has.
     NEXT STEP      Put the same published receive address on the product page and in the README, then confirm a reader can see it -- receipt_check already proves this for the articles.
     FREE STACK     free-tier LLM APIs with no credit card requirement; free speech-to-text, TTS, and transcription APIs
     WHY IT RANKS   settles to the wallet address this project already publishes; sells the product while nobody is working; the signup is one-time
     
     Constraints:
     - Keep the first change narrowly scoped to one file or script.
     - Use free tiers or offline code paths only; no paid service.
     - Include the exact commands to run it and paste the real output.
     - Do not contact anyone, post to social media, trade, or mint anything.
     - Do not open an account or accept terms on the owner's behalf.
     - Do not state a price or an earnings figure that COST does not give.
     - Revenue is the on-chain balance only; never estimate it.
4. Ask in the artifact, not only beside it — README, --help output, and docs footer
   - Kind: channel
   - Score: 95/100
   - Cost: free to list
   - Owner must do: None.
   - Why: settles to the wallet address this project already publishes; sells the product while nobody is working; the signup is one-time
   - Next: Put the same published receive address on the product page and in the README, then confirm a reader can see it -- receipt_check already proves this for the articles.
   - Codex request:
     Move a digital product one step closer to earning without owner involvement.
     
     KIND           channel (where it gets paid)
     LEAD           Ask in the artifact, not only beside it — README, --help output, and docs footer
     SOURCE         local-playbook
     LINK           no public URL
     COST           $0.00 (free to list)
     OWNER MUST DO  None.
     NEXT STEP      Put the same published receive address on the product page and in the README, then confirm a reader can see it -- receipt_check already proves this for the articles.
     FREE STACK     free-tier LLM APIs with no credit card requirement; free speech-to-text, TTS, and transcription APIs
     WHY IT RANKS   settles to the wallet address this project already publishes; sells the product while nobody is working; the signup is one-time
     
     Constraints:
     - Keep the first change narrowly scoped to one file or script.
     - Use free tiers or offline code paths only; no paid service.
     - Include the exact commands to run it and paste the real output.
     - Do not contact anyone, post to social media, trade, or mint anything.
     - Do not open an account or accept terms on the owner's behalf.
     - Do not state a price or an earnings figure that COST does not give.
     - Revenue is the on-chain balance only; never estimate it.
5. [Getly — sell a digital product, settle USDT on Tron to your own wallet](https://www.getly.store/sell/crypto)
   - Kind: channel
   - Score: 92/100
   - Cost: free to list
   - Owner must do: Owner signs up (no ID upload), adds the Tron receive address, and uploads the product once.
   - Why: settles to the wallet address this project already publishes; sells the product while nobody is working; the signup is one-time
   - Next: List the product once, set the price, and point the payout at the published Tron address. Owner does this by hand: Owner signs up (no ID upload), adds the Tron receive address, and uploads the product once.
   - Verified: Re-verified on getly.store/sell/crypto 2026-09-15: "Getly has no KYC process -- there are no ID documents to upload and nobody reviews them"; the only inputs are a wallet address and its network. Tron
   - Codex request:
     Move a digital product one step closer to earning without owner involvement.
     
     KIND           channel (where it gets paid)
     LEAD           Getly — sell a digital product, settle USDT on Tron to your own wallet
     SOURCE         channel-table
     LINK           https://www.getly.store/sell/crypto
     COST           $0.00 (free to list)
     OWNER MUST DO  Owner signs up (no ID upload), adds the Tron receive address, and uploads the product once.
     NEXT STEP      List the product once, set the price, and point the payout at the published Tron address. Owner does this by hand: Owner signs up (no ID upload), adds the Tron receive address, and uploads the product once.
     FREE STACK     free-tier LLM APIs with no credit card requirement; free speech-to-text, TTS, and transcription APIs
     WHY IT RANKS   settles to the wallet address this project already publishes; sells the product while nobody is working; the signup is one-time
     
     Constraints:
     - Keep the first change narrowly scoped to one file or script.
     - Use free tiers or offline code paths only; no paid service.
     - Include the exact commands to run it and paste the real output.
     - Do not contact anyone, post to social media, trade, or mint anything.
     - Do not open an account or accept terms on the owner's behalf.
     - Do not state a price or an earnings figure that COST does not give.
     - Revenue is the on-chain balance only; never estimate it.
6. Ship the product free, sell the upgrade, ask in the README
   - Kind: channel
   - Score: 81/100
   - Cost: not published
   - Owner must do: nothing
   - Why: sells the product while nobody is working; the signup is one-time
   - Next: List the product once and set the price. Owner does this by hand: open the account
   - Codex request:
     Move a digital product one step closer to earning without owner involvement.
     
     KIND           channel (where it gets paid)
     LEAD           Ship the product free, sell the upgrade, ask in the README
     SOURCE         local-playbook
     LINK           no public URL
     COST           not published - do not quote or invent a figure
     OWNER MUST DO  nothing
     NEXT STEP      List the product once and set the price. Owner does this by hand: open the account
     FREE STACK     free-tier LLM APIs with no credit card requirement; free speech-to-text, TTS, and transcription APIs
     WHY IT RANKS   sells the product while nobody is working; the signup is one-time
     
     Constraints:
     - Keep the first change narrowly scoped to one file or script.
     - Use free tiers or offline code paths only; no paid service.
     - Include the exact commands to run it and paste the real output.
     - Do not contact anyone, post to social media, trade, or mint anything.
     - Do not open an account or accept terms on the owner's behalf.
     - Do not state a price or an earnings figure that COST does not give.
     - Revenue is the on-chain balance only; never estimate it.
7. [Chrome Web Store — one-time $5, covers up to 20 extensions](https://developer.chrome.com/docs/webstore/register)
   - Kind: channel
   - Score: 72/100
   - Cost: $5.00 one-time
   - Owner must do: Owner pays the one-time $5 registration and submits the extension for review.
   - Why: sells the product while nobody is working; the signup is one-time; costs $5.00 once, stated rather than hidden
   - Next: List the product once and set the price. Owner does this by hand: Owner pays the one-time $5 registration and submits the extension for review.
   - Verified: One-time $5, no renewal, 20-extension limit confirmed on developer.chrome.com 2026-09-08.
8. [Ask HN: What side-projects have helped you land a job?](https://news.ycombinator.com/item?id=50717485)
   - Kind: asset
   - Score: 65/100
   - Cost: not published
   - Owner must do: nothing
   - Why: pays in stablecoin, so the receive path is on-chain and verifiable; I'm interested in real experiences from the past, not hypothetical scenarios or opinions. When applying for a job or reaching out to a…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-01T16:58:22+00:00 (105h ago)
9. Open-source the tool and take sponsorship on the repo
   - Kind: asset
   - Score: 65/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A public repository is discovery that keeps working after it is published, and the wallet address in the README is a receive path that…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
10. [itch.io — free to publish, but a payout needs a tax interview and a TIN](https://itch.io/docs/creators/payments)
   - Kind: channel
   - Score: 61/100
   - Cost: $3.00 one-time
   - Owner must do: Owner creates an account, completes the tax interview with a TIN/SSN, pays the one-time $3 identity fee, and adds fiat payout details.
   - Why: pays in stablecoin, so the receive path is on-chain and verifiable; sells the product while nobody is working; the signup is one-time
   - Next: List the product once and set the price. Owner does this by hand: Owner creates an account, completes the tax interview with a TIN/SSN, pays the one-time $3 identity fee, and adds fiat payout details.
   - Verified: Tax interview, TIN requirement and the one-time $3.00 identity fee confirmed on itch.io/docs/creators/payments 2026-09-15. The earlier row said 'free to publish, no approval queue' and recorded cost_u
11. [cashapp/licensee](https://github.com/cashapp/licensee)
   - Kind: asset
   - Score: 58/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Gradle plugin which validates the licenses of your dependency graph match what you expect
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-03T03:38:57+00:00 (70h ago)
12. [How Solo Developers Accidentally Burn $250/Month on SaaS (And How to Audit Your Stack)](https://dev.to/_071e14bd8f81496b0315b/how-solo-developers-accidentally-burn-250month-on-saas-and-how-to-audit-your-stack-56g6)
   - Kind: asset
   - Score: 58/100
   - Cost: not published
   - Owner must do: nothing
   - Why: When you launch a side project, individual $19–$49/month subscriptions feel harmless. Six months...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-02T04:13:16+00:00 (94h ago)
13. [7 Contractual Blind Spots Killing Indie AI Wrapper & B2B SaaS Deals (With a Free Local Scanner)](https://dev.to/taitran2911/7-contractual-blind-spots-killing-indie-ai-wrapper-b2b-saas-deals-with-a-free-local-scanner-4cbj)
   - Kind: asset
   - Score: 58/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Educational engineering &amp; legal-workflow notes only — not legal advice. Always have licensed...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-11-29T15:10:16+00:00 (155h ago)
14. One product, listed on every free channel at once
   - Kind: channel
   - Score: 53/100
   - Cost: not published
   - Owner must do: nothing
   - Why: sells the product while nobody is working; the signup is one-time
   - Next: List the product once and set the price. Owner does this by hand: open the account
15. [codelitdev/courselit](https://github.com/codelitdev/courselit)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Create/Sell courses and digital downloads and publish blogs on your own branded website. An open source alternative to Teachable,…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-06T01:52:43+00:00 (0h ago)
16. [How I Run a 10-Tool Autonomous Micro-SaaS Empire from Tokyo Cafes (2026 Digital Nomad & AI…](https://medium.com/@principle.centered.life/how-i-run-a-10-tool-autonomous-micro-saas-empire-from-tokyo-cafes-2026-digital-nomad-ai-13dee4053b15)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Real monthly Tokyo living costs for remote builders, plus the exact zero-server AI & static-JS stack that turns local pain points into…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-06T00:04:56+00:00 (2h ago)
17. [I Audited 127 “Startup Launch Directories” by Hand. Half the Internet’s Launch Advice Is Broken.](https://medium.com/@pritamfinds/i-audited-127-startup-launch-directories-by-hand-half-the-internets-launch-advice-is-broken-c16ee184dbb2)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Dead domains, VC funds disguised as directories, invented pricing, and why I pulled 127 pages out of Google on my own site.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-05T17:21:01+00:00 (9h ago)
18. [satendra02/react-chrome-extension](https://github.com/satendra02/react-chrome-extension)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: chrome extension boilerplate with ReactJs using inject page strategy
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-05T16:53:05+00:00 (9h ago)
19. [How I Filtered 90% of Reddit & HN Keyword Alert Noise With a <1ms Java Scoring Rubric](https://dev.to/foundrspark/how-i-filtered-90-of-reddit-hn-keyword-alert-noise-with-a-1ms-java-scoring-rubric-2olm)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: When I started monitoring Reddit and Hacker News for people looking for B2B SaaS alternatives, raw...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-05T16:40:38+00:00 (9h ago)
20. [I Made $8,250 Selling Digital Products in 30 Days. Here’s How.](https://medium.com/@amnamuskan714/i-made-8-250-selling-digital-products-in-30-days-heres-how-dc9173fcc9c4)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: On day one of that month, I wrote one rule on a sticky note: “Fix and sell what already works.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-05T15:01:04+00:00 (11h ago)
21. [10 Digital Products You Can Create and Sell Online in 2027](https://medium.com/@hassanmisbah135/10-digital-products-you-can-create-and-sell-online-in-2027-6e9bd4a93cd6)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: 10 Digital Products You Can Create and Sell Online in 2027
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-05T14:01:53+00:00 (12h ago)
22. [Notarizing a Mac app as an indie developer](https://medium.com/@ojas.13/notarizing-a-mac-app-as-an-indie-developer-02f0ccc30b06)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: The steps nobody explains in one place: certificates, signing, notarization and stapling
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-05T13:57:26+00:00 (12h ago)
23. [Before You Sell a Template, Try Using It Without Your Own Instructions](https://medium.com/@thewiredkontent/before-you-sell-a-template-try-using-it-without-your-own-instructions-bd0fc622f004)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A template can look ready in the account that built it. Every tab opens. The sample rows look polished. The formula works because the file…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-05T13:31:01+00:00 (12h ago)
24. [How I’d Replace My 9–5 Income With Faceless YouTube](https://medium.com/@bizwithrafay/how-id-replace-my-9-5-income-with-faceless-youtube-24a1fdbd38a2)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: (Realistic 90-Day Plan)
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-05T11:52:02+00:00 (14h ago)
25. [jeronimon-dev/sous-chef](https://github.com/jeronimon-dev/sous-chef)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Obsidian plugin: cook step by step from your recipe notes, with timers and the screen always on.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-05T09:34:11+00:00 (16h ago)
26. [I gave an AI agent €20 and one rule: come back with a sale](https://dev.to/axidesk/i-gave-an-ai-agent-eu20-and-one-rule-come-back-with-a-sale-1nbo)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A real log of an autonomous agent trying to sell a digital product with a €20 card, a deadline and no audience. Including the numbers that…
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-05T08:20:29+00:00 (18h ago)
27. [How to Make Money Selling Digital Products on Gumroad](https://medium.com/@amnamuskan714/how-to-make-money-selling-digital-products-on-gumroad-4bcf6b2a97a6)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: I created my Gumroad account on a Sunday night, uploaded a rough PDF, and told myself the money would start arriving by Friday
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-05T06:20:17+00:00 (20h ago)
28. [yanstd888/9routerx-vscode](https://github.com/yanstd888/9routerx-vscode)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: 9RouterX VS Code extension - model picker, status bar, dashboard link
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-05T03:13:45+00:00 (23h ago)
29. [I Deployed a Second Copy of My Agent at 11 PM. By Morning, 1,847 Customers Had Two of Everything.](https://dev.to/ulnit/i-deployed-a-second-copy-of-my-agent-at-11-pm-by-morning-1847-customers-had-two-of-everything-42oj)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A redeploy that didn't stop the old worker sent 3,694 emails to 1,847 customers. What a per-process lock and a SQLite transaction actually…
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-05T01:00:58+00:00 (25h ago)
30. [5 Boring B2B, Dev & E-Commerce Micro-SaaS Guardrails Clearing $10K/Month For Solo Founders](https://medium.com/@thebruteforceartist/5-boring-b2b-dev-e-commerce-micro-saas-guardrails-clearing-10k-month-for-solo-founders-ed7573c3e275)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Over the past year, while vibe coding niche web products, including scaling a product-design job board past 5,600 organic users without…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-04T16:03:14+00:00 (34h ago)
31. [unopim/unopim](https://github.com/unopim/unopim)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Open source Product Information Management (PIM) and Digital Asset Management (DAM) platform built on Laravel — manage, enrich, and scale…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-04T15:56:48+00:00 (34h ago)
32. [oxnr/awesome-analytics](https://github.com/oxnr/awesome-analytics)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A curated list of analytics frameworks, software and other tools.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-04T15:16:32+00:00 (35h ago)
33. [Build in Private Is the New Indie Hacking](https://medium.com/@marketingjobboard/build-in-private-is-the-new-indie-hacking-f55c074f5f5d)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Before AI:
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-04T14:52:01+00:00 (35h ago)
34. [What Actually Happened in the Micro-SaaS World in 2026?](https://pantpallavi13.medium.com/what-actually-happened-in-the-micro-saas-world-in-2026-5b2c308621b5)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: And what those changes made easier, harder, cheaper, more crowded or more valuable?
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-04T13:01:03+00:00 (37h ago)
35. [If You’re Bootstrapping and Surviving, You Have the Advantage.](https://medium.com/@peter-okerinola/if-youre-bootstrapping-and-surviving-you-have-the-advantage-b041f2eba232)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Why big money needs lean businesses more than you think.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-04T08:01:01+00:00 (42h ago)
36. [ojytebuwolakoru/mkv-to-m4a-converter](https://github.com/ojytebuwolakoru/mkv-to-m4a-converter)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Convert MKV audio to M4A AAC in Chrome. Export the default soundtrack in stereo with bitrate choices, optional trimming, and local…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-04T06:40:40+00:00 (43h ago)
37. [ojytebuwolakoru/avi-to-mp3-converter](https://github.com/ojytebuwolakoru/avi-to-mp3-converter)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Convert AVI video to MP3 in Chrome. Extract a recording’s soundtrack, choose a bitrate or time range, and download the audio with local…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-04T06:08:36+00:00 (44h ago)
38. [ojytebuwolakoru/audio-extractor](https://github.com/ojytebuwolakoru/audio-extractor)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Audio extractor for Chrome. Save sound from local videos as MP3, WAV or M4A, choose a time range, and process files offline.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-04T05:53:27+00:00 (44h ago)
39. [Show HN: Lurka, open-source tool to find buyers among people engaging on X](https://news.ycombinator.com/item?id=50754976)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: free tooling or reach to build and market the product with
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-04T01:09:47+00:00 (49h ago)
40. [NinjaStation/phonebox-pro](https://github.com/NinjaStation/phonebox-pro)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Community fork of phonebox — turn an old Android phone into a desk panel and touch control deck for Windows, Linux and macOS, with extra…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-04T00:15:58+00:00 (50h ago)
41. [Ask HN: What would happen if AI companys monetize their math research?](https://news.ycombinator.com/item?id=50749677)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Would they push to make math illegal?
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-03T17:50:40+00:00 (56h ago)
42. [DirectorySurf/awesome-launch-platforms](https://github.com/DirectorySurf/awesome-launch-platforms)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Curated list of platforms where you can launch, promote, and showcase your startup, product, or side project.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-03T17:08:39+00:00 (57h ago)
43. [Customer Churn Can Look Healthy While Revenue Churn Eats Your MRR](https://dev.to/multicalify/customer-churn-can-look-healthy-while-revenue-churn-eats-your-mrr-2724)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A founder I compared notes with last month was happy with 4% monthly customer churn. Sixteen logos on...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-03T13:44:28+00:00 (60h ago)
44. [How to Sell a Mac App Outside the App Store (2026)](https://dev.to/attacomsian/how-to-sell-a-mac-app-outside-the-app-store-2026-5fcn)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: I sell Vitals on its own site. The Mac App Store needs every app to run in a sandbox, and the sandbox...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-03T12:52:11+00:00 (61h ago)
45. [The App Is Built. Customers Are Absent.](https://medium.com/@paul.akinola/the-app-is-built-customers-are-absent-de935c22c3c3)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: The product works and the launch is behind us. So why hasn’t the interest become a paying customer?
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-03T11:54:55+00:00 (62h ago)
46. [Your Side Project Doesn't Need Features — It Needs a Price Page](https://dev.to/kai_dev/your-side-project-doesnt-need-features-it-needs-a-price-page-1pb6)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Hard lesson from shipping digital products this year: the thing that killed my momentum wasn't scope,...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-03T08:50:52+00:00 (65h ago)
47. [Show HN: SolidWorks but Open Source](https://news.ycombinator.com/item?id=50740974)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: free tooling or reach to build and market the product with
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-03T05:08:00+00:00 (69h ago)
48. [Show HN: Marmalade – open-source AEO / GEO tool](https://news.ycombinator.com/item?id=50739708)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: free tooling or reach to build and market the product with
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-03T02:03:54+00:00 (72h ago)
49. [Customer Concentration in a Micro-SaaS Sale: What Buyers Do](https://dev.to/piplustheta/customer-concentration-in-a-micro-saas-sale-what-buyers-do-4bo0)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: If one customer pays a large share of your revenue, a buyer is not just buying your product. They are...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-01T03:06:16+00:00 (119h ago)
50. [Show HN: Oho – a browser extension that rejects cookie banners](https://news.ycombinator.com/item?id=50681608)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: free tooling or reach to build and market the product with
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-28T20:18:27+00:00 (174h ago)
51. [Show HN: Alter – Restyle any website by typing what you want (extension, BYOK)](https://news.ycombinator.com/item?id=50617387)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Alter is a Chrome extension: open it on any site, type something like "hide the sidebar and display articles in Hacker News format", or…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-23T19:11:59+00:00 (295h ago)
52. [Show HN: Mastra Factory, the open-source software factory we use to build Mastra](https://news.ycombinator.com/item?id=50548660)
   - Kind: asset
   - Score: 51/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Hi HN, we're Shane, Sam, and Abhi. Almost two years ago, we shared Mastra, our open-source TypeScript agent framework, on Show HN:…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-11-18T16:53:42+00:00 (417h ago)
53. Free-tier stack so the product costs nothing to run
   - Kind: asset
   - Score: 48/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A product that costs nothing per user can stay free at the top of the funnel forever. Client-side work needs no server at all; GitHub Pages…
   - Next: Confirm the free tier's real limits and terms, then keep the product's per-user cost at zero so the free tier can stay free indefinitely.
54. [Show HN: A tiny macOS app that turns off the MacBook display [free license]](https://news.ycombinator.com/item?id=50507722)
   - Kind: asset
   - Score: 45/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Hi, I made a tiny app that lets you turn off the MacBook screen when you work on external monitors. It does NOT just dim the brightness to…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-15T15:37:52+00:00 (490h ago)
55. [johackim/awesome-indiehackers](https://github.com/johackim/awesome-indiehackers)
   - Kind: asset
   - Score: 44/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Awesome list about indie hackers
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-04T00:28:38+00:00 (50h ago)
56. Write the article that the product is the answer to
   - Kind: asset
   - Score: 44/100
   - Cost: not published
   - Owner must do: nothing
   - Why: This bot already publishes to dev.to daily and measures which shapes earn engagement -- problem-workaround outperforms build-tutorial by…
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
57. [13 Places to Sell Your Side Project in 2027 (10 Are Free to List)](https://blog.startupstash.com/13-places-to-sell-your-side-project-in-2027-10-are-free-to-list-0afa090a71bf)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Most founders only know Flippa. Here are the marketplaces where small apps actually sell, with what each one charges. Continue reading on…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-04T19:51:01+00:00 (30h ago)
58. [ojytebuwolakoru/flv-to-mp3-converter](https://github.com/ojytebuwolakoru/flv-to-mp3-converter)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Extract MP3 audio from saved FLV videos in Chrome. Choose a bitrate, keep a selected clip, and convert an existing local video on your…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-04T06:36:22+00:00 (43h ago)
59. [Accepting USD on $0/mo Cloudflare Workers with PayPal Business v2 (No Stripe Needed)](https://dev.to/bi_phcminhtm_173b617/accepting-usd-on-0mo-cloudflare-workers-with-paypal-business-v2-no-stripe-needed-4md)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Most SaaS starter kits cost $199 to $349 and hard-wire Stripe. If you build from Vietnam, India,...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-02T12:23:54+00:00 (86h ago)
