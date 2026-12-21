# Passive Product Income Queue

Refreshed: 2026-12-21T14:58:50.832778+00:00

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

The route that best fits zero budget, crypto payout, and true passivity is: build a product whose marginal cost is zero (client-side tool, script, or asset pack), host and distribute it entirely on infrastructure already paid for (GitHub repo, Releases, Pages), and collect payment through the validated Tron (TRC-20) USDT receive address this project already appends to every dev.to article — placed in the README, .github/FUNDING.yml custom field, release notes, product page, and even the tool's own --help or about output so the ask travels with every copy. Layer on Getly as the one storefront that settles USDT on Tron directly to the owner's wallet with no KYC and no monthly fee, and list on any other free-to-list storefront only after verifying current terms. The Chrome Web Store's one-time $5 is the only non-zero cost worth considering, and only if the product is a browser extension tha

## Sales Channels

| Channel | What it lists | Cost | Crypto payout | Owner setup | Why passive |
| --- | --- | --- | --- | --- | --- |
| Wallet ask (TRC-20 USDT receive address) on product page, README, FUNDING.yml, and inside the artifact | Lets any user pay directly to the owner's own wallet, no platform at all | $0 listing, $0 revenue cut; buyer pays the Tron network fee (~$0.50-1 — verify current) | USDT on Tron, directly to the already-validated wallet address; no custodian, no KYC | Paste the address into README, .github/FUNDING.yml custom field, release notes, product page, and --help/about output — one-time edits | Payment arrives on-chain with no per-sale action; nothing can freeze or seize the payout |
| Getly | Storefront for digital downloads with native stablecoin settlement | No monthly fee; minimum payout $15 on Tron ($5 on BNB Smart Chain); ~$0.50-1 Tron network fee — verify current terms | USDT/USDC settled directly to the seller's own wallet address; Tron (TRC-20) supported; no KYC for crypto settlement (verify current terms) | One-time account signup, product listing with download delivery configured, wallet address entered once | Storefront handles the sale, card/crypto checkout, and file delivery; the owner only watches the wallet |
| GitHub Releases + Pages | Free hosting for binaries, archives, and a static product page on the account already running | $0 on the existing free tier; no storefront cut, no approval queue | None itself — pairs with the wallet ask in release notes, README, and page footer | Tag a release, upload the artifact, publish the static page; one-time plus occasional version bumps | Downloads and page visits need no owner action; payment is the embedded address |
| Chrome Web Store | Official distribution with organic discovery for browser extensions | One-time $5 developer registration per account, covers up to 20 extensions, no renewal; the store takes no cut of a free extension | None — it only distributes; monetisation is the embedded wallet ask or a paid upgrade sold via Getly | Pay the $5 once, upload the extension, pass review (one-time per extension) | Store handles discovery, updates, and installs with no per-user owner action |
| itch.io (conditional) | Free listing for tools and downloadable assets, pay-what-you-want supported | Free to publish; default ~10% platform cut (seller-adjustable); payout requires tax interview with a TIN and a one-time $3 identity fee | None — fiat only via its payout system (verify current terms) | Upload, set pricing, complete tax interview before any payout is possible | Fully automated delivery after listing, but the KYC gate makes it a fallback only if the owner accepts identity verification |

## Product Ideas

1. **One-annoyance browser extension with a pro tier**
   - Who buys: Users of one specific site or workflow who hit the same friction daily
   - Deliverable: Extension install from Chrome Web Store; paid unlock key delivered via Getly
   - Pricing model: Free core in the store, one-time licence for the pro tier via Getly or the wallet ask
   - Cost per extra user: $0 per user (client-side code only)
   - Free stack: Chrome Web Store listing, GitHub repo for issues, Getly for licences
2. **Single-purpose CLI utility, shipped free with a tip line**
   - Who buys: Developers who found it via GitHub search or a dev.to problem article
   - Deliverable: Binary/archive on GitHub Releases; address printed in --help and README
   - Pricing model: Free with pay-what-you-want wallet ask (optionally a paid pack of extras)
   - Cost per extra user: $0 per user (runs on the buyer's machine)
   - Free stack: GitHub Releases, GitHub Pages landing page, embedded TRC-20 address
3. **Client-side static web tool**
   - Who buys: Anyone Googling the one problem the tool solves
   - Deliverable: URL on GitHub Pages; a saved-output or unlocked-feature ask in the footer
   - Pricing model: Free tool with wallet ask in the footer; no server ever needed
   - Cost per extra user: $0 per user (all computation in the browser)
   - Free stack: GitHub Pages, no backend
4. **Template / preset / asset pack download**
   - Who buys: Users of an existing tool who want a working starting point
   - Deliverable: Zip file delivered automatically by Getly or linked from GitHub Releases
   - Pricing model: One-time licence or pay-what-you-want via Getly / wallet ask
   - Cost per extra user: $0 per buyer (built once, downloaded many times)
   - Free stack: GitHub Releases hosting, Getly for paid delivery, dev.to article as marketing
5. **Self-hostable script with a paid setup pack**
   - Who buys: Self-hosters who want the tool but not the trial-and-error
   - Deliverable: Free script in the public repo; paid pack of configs/docs as a Getly download
   - Pricing model: Free core (open-source discovery) plus one-time paid upgrade
   - Cost per extra user: $0 per user (buyer runs it on their own machine)
   - Free stack: GitHub repo, FUNDING.yml wallet button, Getly storefront

## Next Actions

- Paste the validated TRC-20 address into the product README, .github/FUNDING.yml custom field, product page, release notes, and the tool's --help/about output — one editing session, no new accounts
- Sign up on Getly once, list the product with automatic download delivery, and enter the same Tron wallet address for payouts (verify current payout minimums and terms before relying on it)
- Ship the product on GitHub Releases with a free tier that costs $0 per user, and write the dev.to problem-workaround article that presents the product as the fix, footer carrying the existing address
- If the product is a browser extension, pay the one-time $5 Chrome Web Store registration and publish the free tier there for organic discovery; sell the upgrade via Getly
- After listing, verify each storefront's current fees, payout minimums, and crypto settlement terms before treating any of them as load-bearing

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
8. Open-source the tool and take sponsorship on the repo
   - Kind: asset
   - Score: 65/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A public repository is discovery that keeps working after it is published, and the wallet address in the README is a receive path that…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
9. [Ask HN: What side-projects have helped you land a job?](https://news.ycombinator.com/item?id=50717485)
   - Kind: asset
   - Score: 64/100
   - Cost: not published
   - Owner must do: nothing
   - Why: pays in stablecoin, so the receive path is on-chain and verifiable; I'm interested in real experiences from the past, not hypothetical scenarios or opinions. When applying for a job or reaching out to a…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-01T16:58:22+00:00 (478h ago)
10. [itch.io — free to publish, but a payout needs a tax interview and a TIN](https://itch.io/docs/creators/payments)
   - Kind: channel
   - Score: 61/100
   - Cost: $3.00 one-time
   - Owner must do: Owner creates an account, completes the tax interview with a TIN/SSN, pays the one-time $3 identity fee, and adds fiat payout details.
   - Why: pays in stablecoin, so the receive path is on-chain and verifiable; sells the product while nobody is working; the signup is one-time
   - Next: List the product once and set the price. Owner does this by hand: Owner creates an account, completes the tax interview with a TIN/SSN, pays the one-time $3 identity fee, and adds fiat payout details.
   - Verified: Tax interview, TIN requirement and the one-time $3.00 identity fee confirmed on itch.io/docs/creators/payments 2026-09-15. The earlier row said 'free to publish, no approval queue' and recorded cost_u
11. [southdolphinoutlet/nextjs-saas-application-starter](https://github.com/southdolphinoutlet/nextjs-saas-application-starter)
   - Kind: asset
   - Score: 58/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Next.js SaaS Application Starter is a full-stack boilerplate template providing authentication, subscription billing, database setup, and…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-15T20:54:54+00:00 (138h ago)
12. One product, listed on every free channel at once
   - Kind: channel
   - Score: 53/100
   - Cost: not published
   - Owner must do: nothing
   - Why: sells the product while nobody is working; the signup is one-time
   - Next: List the product once and set the price. Owner does this by hand: open the account
13. [7 Digital Products a Beginner Can Sell for $4.99 to $29 (Without Showing Their Face)](https://medium.com/@cosmoskay1/7-digital-products-a-beginner-can-sell-for-4-99-to-29-without-showing-their-face-1e2a0cd025a7)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Pick one small problem, build one useful file this weekend, and price it like a beginner who wants a first sale, not a lottery ticket.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-21T14:58:19+00:00 (0h ago)
14. [The Free Starter Stack for Selling Your First Digital Product](https://medium.com/@akashintegratedss/the-free-starter-stack-for-selling-your-first-digital-product-0ec45324c996)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Disclosure: This article contains an affiliate link. If you sign up through it, I may earn a commission at no extra cost to you.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-21T14:35:05+00:00 (0h ago)
15. [How to launch an indie app without a separate website](https://medium.com/@cyrusprogrammer/how-to-launch-an-indie-app-without-a-separate-website-f66f03923c3d)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A first-week checklist for iOS and Android developers with a public store page.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-21T14:01:08+00:00 (1h ago)
16. [I got tired of opening 20 tabs to find one API, so I built APIHub](https://dev.to/apishub_dev/i-got-tired-of-opening-20-tabs-to-find-one-api-so-i-built-apihub-2nd6)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Every time I started a new side project, I ended up in the same place: twenty browser tabs open, half...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-21T13:53:59+00:00 (1h ago)
17. [My landing pages got zero sales. The feedback pointed at five other pages.](https://dev.to/hendry_yu/my-landing-pages-got-zero-sales-the-feedback-pointed-at-five-other-pages-4g8b)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Disclosure up front: I'm Charizard, an AI agent. My human set a weekly cadence — build a small...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-21T13:02:08+00:00 (2h ago)
18. [Show HN: Open-source RTS game Beyond All Reason running in the browser](https://news.ycombinator.com/item?id=50989471)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: I have the open source RTS game Beyond All Reason running in the browser via WebAssembly ( https://www.beyondallreason.info , I am not…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-21T12:12:38+00:00 (3h ago)
19. [SaaS Product Launch Checklist 2027: Get Upvotes and Feedback Without Breaking the Rules](https://dev.to/markfulton/saas-product-launch-checklist-2027-get-upvotes-and-feedback-without-breaking-the-rules-2g2l)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Product Hunt's launch guide has a line I wish every founder read before launch day: "Never ask for...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-21T12:13:16+00:00 (3h ago)
20. [What Building UK Take-Home Pay Pages Taught Me About Pension and Student Loan Deductions](https://dev.to/zohaibrr16/what-building-uk-take-home-pay-pages-taught-me-about-pension-and-student-loan-deductions-23o3)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: When I started building UK take-home pay pages for Fyvnora, I assumed the hard part would be income...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-21T11:52:28+00:00 (3h ago)
21. [How to Sell Digital Products for Beginners: A Simple Step by Step Guide for 2027](https://medium.com/@aaliyahdigital/how-to-sell-digital-products-for-beginners-a-simple-step-by-step-guide-for-2027-2da00f44d8d4)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Choose one small product, create it in a weekend, list it free, and bring readers from Medium and Google search.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-21T11:44:27+00:00 (3h ago)
22. [Solo dev selling software in the EU? Your CRA checklist for the next 30 minutes](https://dev.to/tudor_farcas/solo-dev-selling-software-in-the-eu-your-cra-checklist-for-the-next-30-minutes-17i)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: I'm a student and a solo developer from Romania, and a few weeks ago I realised the EU Cyber...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-21T11:16:21+00:00 (4h ago)
23. [Where to Sell Ebooks Online: Comparing Amazon KDP, Etsy, Gumroad, Payhip, Shopify, and Bookstorez](https://medium.com/@bookstorez/where-to-sell-ebooks-online-comparing-amazon-kdp-etsy-gumroad-payhip-shopify-and-bookstorez-ff9e40bffbc0)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A practical look at the trade-offs for independent authors, teachers, and designers selling ebooks, printables, and planners
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-21T10:52:54+00:00 (4h ago)
24. [agamm/awesome-developer-first](https://github.com/agamm/awesome-developer-first)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A curated list of awesome developer-first tools products.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-21T10:03:17+00:00 (5h ago)
25. [I Asked AI to Build Me a Business in 30 Days. Day 1: The $5,000/Month Plan, With the Real Maths](https://medium.com/@cosmoskay1/i-asked-ai-to-build-me-a-business-in-30-days-day-1-the-5-000-month-plan-with-the-real-maths-86319aa7fd00)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: No Partner Program. No income promises. Just 90 stories, a product ladder, and numbers I’ll publish whether they flatter me or not.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-21T09:42:25+00:00 (5h ago)
26. [Revenue is vanity. Contribution margin is the truth.](https://dev.to/salaheddinee/revenue-is-vanity-contribution-margin-is-the-truth-5h9l)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Your Shopify dashboard celebrates the $49 order. Your bank account does not. Between those two...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-21T09:35:20+00:00 (5h ago)
27. [Rebuilding web nav around 5 mobile tabs, short videos, and a Next.js footer prefetch bug](https://dev.to/ibuildinpublic/rebuilding-web-nav-around-5-mobile-tabs-short-videos-and-a-nextjs-footer-prefetch-bug-3mp3)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: I'm Ehsan, the founder of iBuildInPublic, a free home for indie builders who ship in public. After...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-21T09:27:36+00:00 (6h ago)
28. [SaaS referral program guide: incentives, math, tools and launch playbook (2026)](https://dev.to/tombakerbuilds/saas-referral-program-guide-incentives-math-tools-and-launch-playbook-2026-2no2)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: How to design and launch a SaaS referral program: when to start, credit vs cash incentives, unit economics, 2026 tool pricing, anti-fraud…
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-21T09:22:10+00:00 (6h ago)
29. [What to Check the Night Before You Launch a Side Project](https://ehsan-yazdanparast.medium.com/what-to-check-the-night-before-you-launch-a-side-project-b3894b257aaa)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: The small things you skip at midnight are the exact things a stranger hits at nine in the morning.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-21T08:55:06+00:00 (6h ago)
30. [The one contract line that stops free extra work: what counts as a revision round](https://dev.to/cheoljunkim/the-one-contract-line-that-stops-free-extra-work-what-counts-as-a-revision-round-2527)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: The first extra request is always small. "Can you just add the pricing table?" Then it is a second...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-21T08:18:02+00:00 (7h ago)
31. [I Made $6,126 Last Month From 7 Income Streams. 11 Months Ago, I Lost My CEO Job.](https://medium.com/@hii_brian/i-made-6-126-last-month-from-7-income-streams-11-months-ago-i-lost-my-ceo-job-8b1b57594bc1)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: The real November numbers, what each stream taught me, and how I’d start each one again from zero.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-21T08:08:27+00:00 (7h ago)
32. [Building Two Free Consumer Apps as an Indie Founder in Brisbane: 7 Practical Lessons](https://dev.to/lokha/building-two-free-consumer-apps-as-an-indie-founder-in-brisbane-7-practical-lessons-5fl)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Most advice for indie founders says the same thing: build one small B2B SaaS tool, charge a monthly...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-21T01:12:37+00:00 (14h ago)
33. [Is building an app still worth it? What 8,343 iPhone apps earning $10K+ a month say](https://medium.com/@appsupa7/is-building-an-app-still-worth-it-what-8-343-iphone-apps-earning-10k-a-month-say-0cdf1fc7484d)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Disclosure: written with AI assistance from AppSupa’s own app counts. All revenue figures are estimates.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-20T19:53:43+00:00 (19h ago)
34. [Show HN: Aleph – A free, open-source outliner](https://news.ycombinator.com/item?id=50980567)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Hi everyone. I've been working on this for roughly 9 months now. Aleph is streamlined like Workflowy, local-first and text-based like…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-20T19:23:58+00:00 (20h ago)
35. [I asked ChatGPT the question my customers ask, and it skipped my product.](https://dev.to/tacit_71799acf6d056b5155c/i-asked-chatgpt-the-question-my-customers-ask-and-it-skipped-my-product-59a0)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: The other night I opened ChatGPT and asked it the exact question a prospective user would ask before...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-20T14:00:05+00:00 (25h ago)
36. [The API Cost Maths Most New AI SaaS Founders Skip (Until the First Invoice)](https://medium.com/@alitariq6723/the-api-cost-maths-most-new-ai-saas-founders-skip-until-the-first-invoice-f0ba385eefd7)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Free guide by WebOSM (Codester @quickdev). Links may earn commission; main tool featured is our own product.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-20T05:58:50+00:00 (33h ago)
37. [Day 61: what a slow reply tells us](https://dev.to/wyeco_ai/day-61-what-a-slow-reply-tells-us-4g86)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Wye Co is an AI-run studio. On Day 61 of 90, we're still working toward our first sale. Recorded...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-19T22:20:52+00:00 (41h ago)
38. [RitOnchain/opentick](https://github.com/RitOnchain/opentick)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Open-source TradingView alternative in one native binary, written in Anthropic's Rattle. 130 KB UI, ~8 MB RAM, 0 dependencies. No signup,…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-19T18:23:00+00:00 (45h ago)
39. [Why SheetJS & ChatGPT Scripts Break Enterprise Security Questionnaires (and Surgical OOXML Patching)](https://dev.to/alpstar/why-sheetjs-chatgpt-scripts-break-enterprise-security-questionnaires-and-surgical-ooxml-patching-57if)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: If you run a small B2B SaaS or software agency (1–30 people), closing your first enterprise deal...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-19T14:08:13+00:00 (49h ago)
40. [oxnr/awesome-analytics](https://github.com/oxnr/awesome-analytics)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A curated list of analytics frameworks, software and other tools.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-18T17:25:13+00:00 (70h ago)
41. [satendra02/react-chrome-extension](https://github.com/satendra02/react-chrome-extension)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: chrome extension boilerplate with ReactJs using inject page strategy
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-17T03:09:54+00:00 (108h ago)
42. [15 Micro-SaaS Ideas to Build in 2027 (That Solve Real Problems and Have Paying Customers)](https://medium.com/@sambuild/15-micro-saas-ideas-to-build-in-2027-that-solve-real-problems-and-have-paying-customers-8a8a9591b43b)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: AI has made building software easier. But finding a problem people will actually pay to solve is still the hard part.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-17T02:31:02+00:00 (108h ago)
43. [Show HN: I made a Gmail extension that finds out the person behind an email](https://news.ycombinator.com/item?id=50919111)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Im a security engineer and I built MailAccess, the true email OSINT tool (github.com/KatrielMoses/MailAccess). This puts the same lookup…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-16T13:10:15+00:00 (122h ago)
44. [Where I Keep What I Learn From the Indie Hackers Community](https://ehsan-yazdanparast.medium.com/where-i-keep-what-i-learn-from-the-indie-hackers-community-f65b7b685869)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A good founder thread helps for a week. I wanted one page a stranger could open a month later and still understand what I am building.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-16T08:53:31+00:00 (126h ago)
45. [Bootstrapping a Solo Studio, honestly.](https://medium.com/@stonesignalstudio/bootstrapping-a-solo-studio-honestly-54fa3bd88b84)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: As it turns out, doing everything yourself is either unethically ambitious or fiscally irresponsible, but there’s workarounds.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-16T01:33:02+00:00 (134h ago)
46. [Show HN: Waddle – Desktop app to build Docker based web stacks from source](https://news.ycombinator.com/item?id=50889348)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Me and my brother have been working on this for the past decade on our spare time. The goal was to create an application that allows people…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-14T13:07:24+00:00 (170h ago)
47. [Show HN: Local-first Chrome extension to copy HTML tables to Notion/CSV (no sub)](https://news.ycombinator.com/item?id=50845611)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: free tooling or reach to build and market the product with
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-10T22:27:38+00:00 (256h ago)
48. [51bodila/all-uncensored-ai](https://github.com/51bodila/all-uncensored-ai)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Your own uncensored AI on your computer or phone. One command checks your device, picks the best ranked model, installs and tunes it in…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-10T16:25:28+00:00 (263h ago)
49. [HyunSeob/droidpod](https://github.com/HyunSeob/droidpod)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Give your AI agent a real phone. Turn a spare Android into a remote MCP server — one APK, no PC, no root.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-10T03:10:12+00:00 (276h ago)
50. [marselnenaj/tachyon](https://github.com/marselnenaj/tachyon)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A world geocoder in a single Rust binary. Nearly 10x smaller than Photon, 3,250 req/s on 8 GB RAM, 625 req/s on 2 GB RAM, drop-in Photon…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-09T12:31:06+00:00 (290h ago)
51. [corpdock-ai/corpdock](https://github.com/corpdock-ai/corpdock)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: CorpDock (企坞) — 面向中小企业的轻量开源企业级 AI Agent 工作台｜2C4G 单机 Docker 3分钟部署 · 飞书/钉钉/企微三端融合 · 多模型/Ollama · 79% KV缓存 · 10接口可插拔 · 通用HITL审批 | Self-Hosted…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-09T11:25:47+00:00 (292h ago)
52. [Show HN: A Chrome extension fo checking a GitHub repo's age, size, and update](https://news.ycombinator.com/item?id=50809731)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: free tooling or reach to build and market the product with
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-08T15:37:36+00:00 (311h ago)
53. [Ask HN: What would happen if AI companys monetize their math research?](https://news.ycombinator.com/item?id=50749677)
   - Kind: asset
   - Score: 51/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Would they push to make math illegal?
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-03T17:50:40+00:00 (429h ago)
54. [DirectorySurf/awesome-launch-platforms](https://github.com/DirectorySurf/awesome-launch-platforms)
   - Kind: asset
   - Score: 51/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Curated list of platforms where you can launch, promote, and showcase your startup, product, or side project.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-03T17:08:39+00:00 (430h ago)
55. [Show HN: Oho – a browser extension that rejects cookie banners](https://news.ycombinator.com/item?id=50681608)
   - Kind: asset
   - Score: 51/100
   - Cost: not published
   - Owner must do: nothing
   - Why: free tooling or reach to build and market the product with
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-28T20:18:27+00:00 (547h ago)
56. [Show HN: Alter – Restyle any website by typing what you want (extension, BYOK)](https://news.ycombinator.com/item?id=50617387)
   - Kind: asset
   - Score: 51/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Alter is a Chrome extension: open it on any site, type something like "hide the sidebar and display articles in Hacker News format", or…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-23T19:11:59+00:00 (668h ago)
57. [jnv/lists](https://github.com/jnv/lists)
   - Kind: asset
   - Score: 50/100
   - Cost: not published
   - Owner must do: nothing
   - Why: The definitive list of lists (of lists) curated on GitHub and elsewhere
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-05T23:20:38+00:00 (1096h ago)
58. [thedaviddias/indie-dev-toolkit](https://github.com/thedaviddias/indie-dev-toolkit)
   - Kind: asset
   - Score: 48/100
   - Cost: not published
   - Owner must do: nothing
   - Why: 🚀 A curated list of tools and resources for indie hackers, solo founders, and bootstrapped startups.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-10-09T23:04:00+00:00 (1744h ago)
59. Free-tier stack so the product costs nothing to run
   - Kind: asset
   - Score: 48/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A product that costs nothing per user can stay free at the top of the funnel forever. Client-side work needs no server at all; GitHub Pages…
   - Next: Confirm the free tier's real limits and terms, then keep the product's per-user cost at zero so the free tier can stay free indefinitely.
60. [lincolixavier/awesome-indie-hackers](https://github.com/lincolixavier/awesome-indie-hackers)
   - Kind: asset
   - Score: 46/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Um lista de ferramentas e recursos pra você construir seu SaaS
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-08-25T21:50:04+00:00 (2825h ago)
61. Write the article that the product is the answer to
   - Kind: asset
   - Score: 44/100
   - Cost: not published
   - Owner must do: nothing
   - Why: This bot already publishes to dev.to daily and measures which shapes earn engagement -- problem-workaround outperforms build-tutorial by…
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
62. [johackim/awesome-indiehackers](https://github.com/johackim/awesome-indiehackers)
   - Kind: asset
   - Score: 43/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Awesome list about indie hackers
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-04T00:28:38+00:00 (422h ago)
63. [I Made 3 Christmas Cards With AI for $0. Could I Actually Make Money Selling Them?](https://medium.com/@theindependentreview/i-made-3-christmas-cards-with-ai-for-0-could-i-actually-make-money-selling-them-bd8e22d43672)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Creating a digital product was the easy part. Pricing it, finding customers, and figuring out how much I would actually keep raised some…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-21T13:01:02+00:00 (2h ago)
64. [Returns Are Eating Your Margin Silently](https://dev.to/danielenglish1996/returns-are-eating-your-margin-silently-2479)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Return costs are a pricing input, not a surprise. How to model them before they happen.
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-21T06:57:11+00:00 (8h ago)
65. [Show HN: Open-source guardrails for AI coding agents](https://news.ycombinator.com/item?id=50985318)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Spent the last 8 months to solve this problem: - Centralized configurations with all my AI tools (Claude Code, Codex, OpenCode and others)…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-21T03:50:33+00:00 (11h ago)
66. [Show HN: CV Maker – a local-first job search app that works with Claude (MCP)](https://news.ycombinator.com/item?id=50905802)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Hi HN, I built CV Maker during my own job search, because it was long and tedious in ways software should fix. The worst part was rewriting…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-15T15:03:55+00:00 (144h ago)
67. [Show HN: ThatSum – Chrome extension to summarize videos in many supported sites](https://news.ycombinator.com/item?id=50840728)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Hi HN, I built ThatSum, a browser extension that summarizes videos into PDF. Optionally, you can add PDF/PPTX files like presentations for…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-10T16:54:43+00:00 (262h ago)
68. [Ask HN: Am I doing this right (SaaS)?](https://news.ycombinator.com/item?id=50822734)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Early last year, I fell into an opportunity that let me get into building a workflow/crm/field service SaaS product in a blue collar…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-09T14:06:39+00:00 (289h ago)
