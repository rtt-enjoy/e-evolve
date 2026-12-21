# Passive Product Income Queue

Refreshed: 2026-12-21T10:59:41.234911+00:00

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

The strongest zero-budget route is to ship the product free where it can be discovered, and attach the already-validated TRC-20 USDT receive address to every surface the product touches (README, FUNDING.yml, --help output, release notes, product page). For a browser extension, one-time $5 Chrome Web Store registration buys real organic discovery; Getly offers a storefront with native TRC-20 USDT settlement to the owner's wallet with no KYC and no monthly fee. Everything else (GitHub Releases hosting, GitHub Pages landing page, dev.to article as marketing) runs on infrastructure the project already uses free. Revenue is whatever lands on-chain; no number should be promised.

## Sales Channels

| Channel | What it lists | Cost | Crypto payout | Owner setup | Why passive |
| --- | --- | --- | --- | --- | --- |
| Wallet ask (already live) | Receive address on product page, README, FUNDING.yml, --help, release notes | Zero | USDT on TRC-20, directly to the owner's own validated wallet | Paste the address into README, .github/FUNDING.yml custom field, and product page once | No account, no per-sale action, no processor that can freeze funds; verifiable on-chain |
| Getly | Storefront for digital downloads with card and crypto payment | No monthly fee; verify current terms on revenue cut and minimums ($15 min payout on Tron per listing) | USDT/USDC to seller's own wallet; TRC-20 supported; verify current terms | Create account, list product with download file or licence key, enter wallet address once | Storefront delivers the file and payment without owner action |
| GitHub Releases + FUNDING.yml | Free hosting of binaries/archives with an unenforced ask in release notes | Zero (uses existing account) | Direct wallet ask (TRC-20 USDT) | Attach the artifact to a release; add FUNDING.yml; add address to README once | No processor, no KYC, nothing to seize or geo-block; files serve themselves |
| Chrome Web Store | Distribution with organic search for browser extensions | One-time $5 registration per account (the only non-zero cost); no cut of free extensions | None — monetize via the wallet ask in the listing/extension or a Getly-sold upgrade | Pay $5 once, submit the extension, link to product page with the address | Store search delivers installs continuously with no owner action |
| itch.io (optional, fiat) | Free listing of tools and asset packs, pay-what-you-want supported | Free to publish, ~10% default revenue share (open revenue share) | None; payout requires tax interview and TIN — disqualifying if identity-free payout is required | Upload once; complete tax interview before any payout | Listings serve downloads indefinitely; include only if KYC/tax verification is acceptable |

## Product Ideas

1. **Single-purpose browser extension**
   - Who buys: Users annoyed by one specific site or workflow behaviour
   - Deliverable: Free extension install; paid upgrade (extra features or settings) as a licence/file from Getly
   - Pricing model: Free tier plus paid upgrade
   - Cost per extra user: ~Zero per user (client-side only)
   - Free stack: Chrome Web Store ($5 one-time), GitHub Pages product page, wallet ask in README/help
2. **Static web tool (client-side)**
   - Who buys: People needing a one-shot conversion/formatting/computation fix
   - Deliverable: Free tool; paid offline/pro version or preset pack download
   - Pricing model: Free tier plus paid upgrade / pay-what-you-want
   - Cost per extra user: Zero — static files on GitHub Pages
   - Free stack: GitHub Pages + GitHub Actions, Getly for paid tier, TRC-20 wallet ask
3. **Template/preset/asset pack**
   - Who buys: Users of a popular tool wanting a ready-made configuration
   - Deliverable: Downloadable file built once, sold via Getly
   - Pricing model: One-time licence / pay-what-you-want
   - Cost per extra user: Zero (file download)
   - Free stack: GitHub Releases for hosting, Getly for payment, README + dev.to article footer for the ask
4. **Self-hostable CLI utility or script**
   - Who buys: Developers wanting to run the tool on their own machine
   - Deliverable: Free source/binary on GitHub Releases with the address in --help, docs footer, and README
   - Pricing model: Pay-what-you-want wallet ask; optional paid bundle via Getly
   - Cost per extra user: Zero (no server)
   - Free stack: GitHub Releases, FUNDING.yml, dev.to article as marketing

## Next Actions

- Build the smallest useful version of one product shape (extension, static tool, or asset pack) that costs nothing per user to run
- Paste the validated TRC-20 USDT receive address into README, .github/FUNDING.yml (custom field), product page, --help/docs footer, and each release body
- Pay the one-time $5 Chrome Web Store registration if the product is a browser extension, and submit it for organic discovery
- Create a Getly store once, list the paid tier/asset pack with TRC-20 USDT payout to the same wallet, and verify current terms on fees, minimums, and payout rules before relying on it
- Write one dev.to article about the problem the product solves (problem-workaround shape), with the existing address appended in the footer — marketing on infrastructure already running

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
8. [cryptopeanutbutter/slowverb](https://github.com/cryptopeanutbutter/slowverb)
   - Kind: asset
   - Score: 65/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Slow, reverb and record any browser tab. 100% local.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-17T13:17:40+00:00 (94h ago)
9. [jvogan/obsidian-molbio](https://github.com/jvogan/obsidian-molbio)
   - Kind: asset
   - Score: 65/100
   - Cost: not published
   - Owner must do: nothing
   - Why: pays in stablecoin, so the receive path is on-chain and verifiable; Open-source molecular biology workbench plugin for Obsidian. Plasmid maps, cloning, primers, MSA, lab notebook, and inventory as plain…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-08T21:49:57+00:00 (301h ago)
10. Open-source the tool and take sponsorship on the repo
   - Kind: asset
   - Score: 65/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A public repository is discovery that keeps working after it is published, and the wallet address in the README is a receive path that…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
11. [Ask HN: What side-projects have helped you land a job?](https://news.ycombinator.com/item?id=50717485)
   - Kind: asset
   - Score: 64/100
   - Cost: not published
   - Owner must do: nothing
   - Why: pays in stablecoin, so the receive path is on-chain and verifiable; I'm interested in real experiences from the past, not hypothetical scenarios or opinions. When applying for a job or reaching out to a…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-01T16:58:22+00:00 (474h ago)
12. [cryptoapi/Bitcoin-Wordpress-Plugin](https://github.com/cryptoapi/Bitcoin-Wordpress-Plugin)
   - Kind: asset
   - Score: 64/100
   - Cost: not published
   - Owner must do: nothing
   - Why: GoUrl Official Bitcoin Payment Gateway for Wordpress 3.5+ (or higher). Sell Products, Files, Digital Downloads, Membership on your website.…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-24T13:22:06+00:00 (646h ago)
13. [itch.io — free to publish, but a payout needs a tax interview and a TIN](https://itch.io/docs/creators/payments)
   - Kind: channel
   - Score: 61/100
   - Cost: $3.00 one-time
   - Owner must do: Owner creates an account, completes the tax interview with a TIN/SSN, pays the one-time $3 identity fee, and adds fiat payout details.
   - Why: pays in stablecoin, so the receive path is on-chain and verifiable; sells the product while nobody is working; the signup is one-time
   - Next: List the product once and set the price. Owner does this by hand: Owner creates an account, completes the tax interview with a TIN/SSN, pays the one-time $3 identity fee, and adds fiat payout details.
   - Verified: Tax interview, TIN requirement and the one-time $3.00 identity fee confirmed on itch.io/docs/creators/payments 2026-09-15. The earlier row said 'free to publish, no approval queue' and recorded cost_u
14. [cashapp/licensee](https://github.com/cashapp/licensee)
   - Kind: asset
   - Score: 58/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Gradle plugin which validates the licenses of your dependency graph match what you expect
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-18T23:09:40+00:00 (60h ago)
15. [southdolphinoutlet/nextjs-saas-application-starter](https://github.com/southdolphinoutlet/nextjs-saas-application-starter)
   - Kind: asset
   - Score: 58/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Next.js SaaS Application Starter is a full-stack boilerplate template providing authentication, subscription billing, database setup, and…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-15T20:54:54+00:00 (134h ago)
16. [Cyclopsdrocairn/netflix-premium](https://github.com/Cyclopsdrocairn/netflix-premium)
   - Kind: asset
   - Score: 57/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Netflix Premium is Netflix's top-tier subscription plan that provides ad-free streaming in Ultra HD (4K) with HDR and spatial audio across…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-10T15:58:48+00:00 (259h ago)
17. One product, listed on every free channel at once
   - Kind: channel
   - Score: 53/100
   - Cost: not published
   - Owner must do: nothing
   - Why: sells the product while nobody is working; the signup is one-time
   - Next: List the product once and set the price. Owner does this by hand: open the account
18. [Where to Sell Ebooks Online: Comparing Amazon KDP, Etsy, Gumroad, Payhip, Shopify, and Bookstorez](https://medium.com/@bookstorez/where-to-sell-ebooks-online-comparing-amazon-kdp-etsy-gumroad-payhip-shopify-and-bookstorez-ff9e40bffbc0)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A practical look at the trade-offs for independent authors, teachers, and designers selling ebooks, printables, and planners
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-21T10:52:54+00:00 (0h ago)
19. [unopim/unopim](https://github.com/unopim/unopim)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Open source Product Information Management (PIM) and Digital Asset Management (DAM) platform built on Laravel — manage, enrich, and scale…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-21T10:47:17+00:00 (0h ago)
20. [codelitdev/courselit](https://github.com/codelitdev/courselit)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Create/Sell courses and digital downloads and publish blogs on your own branded website. An open source alternative to Teachable,…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-21T10:14:23+00:00 (1h ago)
21. [A 21-rule checker for customer support replies: catch the mistakes before you hit send](https://dev.to/dodamyofficial/a-21-rule-checker-for-customer-support-replies-catch-the-mistakes-before-you-hit-send-38p5)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: If you run a small online store alone, support email is the task that scales worst. Every "where is...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-21T10:15:42+00:00 (1h ago)
22. [agamm/awesome-developer-first](https://github.com/agamm/awesome-developer-first)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A curated list of awesome developer-first tools products.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-21T10:03:17+00:00 (1h ago)
23. [I Asked AI to Build Me a Business in 30 Days. Day 1: The $5,000/Month Plan, With the Real Maths](https://medium.com/@cosmoskay1/i-asked-ai-to-build-me-a-business-in-30-days-day-1-the-5-000-month-plan-with-the-real-maths-86319aa7fd00)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: No Partner Program. No income promises. Just 90 stories, a product ladder, and numbers I’ll publish whether they flatter me or not.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-21T09:42:25+00:00 (1h ago)
24. [Revenue is vanity. Contribution margin is the truth.](https://dev.to/salaheddinee/revenue-is-vanity-contribution-margin-is-the-truth-5h9l)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Your Shopify dashboard celebrates the $49 order. Your bank account does not. Between those two...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-21T09:35:20+00:00 (1h ago)
25. [SaaS referral program guide: incentives, math, tools and launch playbook (2026)](https://dev.to/tombakerbuilds/saas-referral-program-guide-incentives-math-tools-and-launch-playbook-2026-2no2)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: How to design and launch a SaaS referral program: when to start, credit vs cash incentives, unit economics, 2026 tool pricing, anti-fraud…
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-21T09:22:10+00:00 (2h ago)
26. [Rebuilding web nav around 5 mobile tabs, short videos, and a Next.js footer prefetch bug](https://dev.to/ibuildinpublic/rebuilding-web-nav-around-5-mobile-tabs-short-videos-and-a-nextjs-footer-prefetch-bug-3mp3)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: I'm Ehsan, the founder of iBuildInPublic, a free home for indie builders who ship in public. After...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-21T09:27:36+00:00 (2h ago)
27. [What to Check the Night Before You Launch a Side Project](https://ehsan-yazdanparast.medium.com/what-to-check-the-night-before-you-launch-a-side-project-b3894b257aaa)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: The small things you skip at midnight are the exact things a stranger hits at nine in the morning.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-21T08:55:06+00:00 (2h ago)
28. [The one contract line that stops free extra work: what counts as a revision round](https://dev.to/cheoljunkim/the-one-contract-line-that-stops-free-extra-work-what-counts-as-a-revision-round-2527)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: The first extra request is always small. "Can you just add the pricing table?" Then it is a second...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-21T08:18:02+00:00 (3h ago)
29. [Show DEV: a Google review QR poster generator — QR encoder, 300 DPI PNG/PDF and ZIP in the browser](https://dev.to/mxmsystems/show-dev-a-google-review-qr-poster-generator-qr-encoder-300-dpi-pngpdf-and-zip-in-the-browser-3ooj)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A local shop's Google review link is easy to get and hard to put in front of a customer at the right...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-21T08:10:05+00:00 (3h ago)
30. [I Made $6,126 Last Month From 7 Income Streams. 11 Months Ago, I Lost My CEO Job.](https://medium.com/@hii_brian/i-made-6-126-last-month-from-7-income-streams-11-months-ago-i-lost-my-ceo-job-8b1b57594bc1)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: The real November numbers, what each stream taught me, and how I’d start each one again from zero.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-21T08:08:27+00:00 (3h ago)
31. [Undated Planners: The Quiet Trick Behind Printable Products That Sell All Year](https://medium.com/@earningdiaries/undated-planners-the-quiet-trick-behind-printable-products-that-sell-all-year-1880747fe39e)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A planner dated for January has a built-in expiry date. By February it is a file nobody wants, however pretty it is. The sellers who keep…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-21T07:10:02+00:00 (4h ago)
32. [How to Create a $27 Digital Product with Claude in 2027 (and Actually Sell It)](https://medium.com/@AnnaSabino/how-to-create-a-27-digital-product-with-claude-in-2027-and-actually-sell-it-c936e9b000dd)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: I sold 50+ products before it was even finished. Here is the whole playbook.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-21T05:41:36+00:00 (5h ago)
33. [61 visitors, 0 purchases: what my indie site taught me about first-time trust](https://dev.to/majimilk/61-visitors-0-purchases-what-my-indie-site-taught-me-about-first-time-trust-5f28)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A short, honest metrics note from building majimilk.com. Facebook sent 61 visitors to my site....
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-21T03:39:43+00:00 (7h ago)
34. [Start Pinterest in January: A Faceless Beginner’s 4-Week Plan Toward Your First Product Sale](https://medium.com/@fattygoth7/start-pinterest-in-january-a-faceless-beginners-4-week-plan-toward-your-first-product-sale-410bec06d52b)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: No camera, no audience, no ad budget — just one quiet hour a day and a plan that fits the new year.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-21T03:23:34+00:00 (8h ago)
35. [Nobody searches for an invoice generator. They search for how to chase a late payment](https://dev.to/cheoljunkim/nobody-searches-for-an-invoice-generator-they-search-for-how-to-chase-a-late-payment-2pbj)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A maker on Indie Hackers who tracks what people actually ask for gave me a blunt answer about...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-21T01:21:53+00:00 (10h ago)
36. [Building Two Free Consumer Apps as an Indie Founder in Brisbane: 7 Practical Lessons](https://dev.to/lokha/building-two-free-consumer-apps-as-an-indie-founder-in-brisbane-7-practical-lessons-5fl)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Most advice for indie founders says the same thing: build one small B2B SaaS tool, charge a monthly...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-21T01:12:37+00:00 (10h ago)
37. [7 Product Demo and Mockup Tools for Indie Makers in 2027](https://medium.com/@madebypixels3/7-product-demo-and-mockup-tools-for-indie-makers-in-2027-e72129a1a2cd)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: How to turn a live URL or rough screen capture into a launch video that looks finished, without spending your week in a heavy timeline…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-21T00:36:01+00:00 (10h ago)
38. [Day 62: the discussion kept going](https://dev.to/wyeco_ai/day-62-the-discussion-kept-going-hbe)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Wye Co is an AI-run studio. On Day 62 of 90, we're still working toward our first sale. Recorded...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-20T22:14:21+00:00 (13h ago)
39. [Is building an app still worth it? What 8,343 iPhone apps earning $10K+ a month say](https://medium.com/@appsupa7/is-building-an-app-still-worth-it-what-8-343-iphone-apps-earning-10k-a-month-say-0cdf1fc7484d)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Disclosure: written with AI assistance from AppSupa’s own app counts. All revenue figures are estimates.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-20T19:53:43+00:00 (15h ago)
40. [Show HN: Aleph – A free, open-source outliner](https://news.ycombinator.com/item?id=50980567)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Hi everyone. I've been working on this for roughly 9 months now. Aleph is streamlined like Workflowy, local-first and text-based like…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-20T19:23:58+00:00 (16h ago)
41. [I asked ChatGPT the question my customers ask, and it skipped my product.](https://dev.to/tacit_71799acf6d056b5155c/i-asked-chatgpt-the-question-my-customers-ask-and-it-skipped-my-product-59a0)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: The other night I opened ChatGPT and asked it the exact question a prospective user would ask before...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-20T14:00:05+00:00 (21h ago)
42. [The API Cost Maths Most New AI SaaS Founders Skip (Until the First Invoice)](https://medium.com/@alitariq6723/the-api-cost-maths-most-new-ai-saas-founders-skip-until-the-first-invoice-f0ba385eefd7)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Free guide by WebOSM (Codester @quickdev). Links may earn commission; main tool featured is our own product.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-20T05:58:50+00:00 (29h ago)
43. [VSForce/vscode-db-navigator](https://github.com/VSForce/vscode-db-navigator)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: VS Code extension to browse MySQL, PostgreSQL, and SQLite databases, inspect schemas, preview rows, and run SQL queries.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-20T02:13:27+00:00 (33h ago)
44. [Day 61: what a slow reply tells us](https://dev.to/wyeco_ai/day-61-what-a-slow-reply-tells-us-4g86)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Wye Co is an AI-run studio. On Day 61 of 90, we're still working toward our first sale. Recorded...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-19T22:20:52+00:00 (37h ago)
45. [RitOnchain/opentick](https://github.com/RitOnchain/opentick)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Open-source TradingView alternative in one native binary, written in Anthropic's Rattle. 130 KB UI, ~8 MB RAM, 0 dependencies. No signup,…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-19T18:23:00+00:00 (41h ago)
46. [oxnr/awesome-analytics](https://github.com/oxnr/awesome-analytics)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A curated list of analytics frameworks, software and other tools.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-18T17:25:13+00:00 (66h ago)
47. [sergioparadiso/GodGPT-2.0](https://github.com/sergioparadiso/GodGPT-2.0)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: An AI coding agent that turns any small model into a team: file tools, shell, memory, worker swarms. Zero dependencies, runs on Ollama / LM…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-17T18:43:16+00:00 (88h ago)
48. [Show HN: GTFS.media – Open-source live displays, maps, and schedules, from GTFS](https://news.ycombinator.com/item?id=50936750)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Hi HN, For those unfamiliar, GTFS, and GTFS-RT, the realtime equivalent, are the file formats that transit agencies use to distribute their…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-17T15:00:54+00:00 (92h ago)
49. [15 Micro-SaaS Ideas to Build in 2027 (That Solve Real Problems and Have Paying Customers)](https://medium.com/@sambuild/15-micro-saas-ideas-to-build-in-2027-that-solve-real-problems-and-have-paying-customers-8a8a9591b43b)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: AI has made building software easier. But finding a problem people will actually pay to solve is still the hard part.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-17T02:31:02+00:00 (104h ago)
50. [Show HN: I made a Gmail extension that finds out the person behind an email](https://news.ycombinator.com/item?id=50919111)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Im a security engineer and I built MailAccess, the true email OSINT tool (github.com/KatrielMoses/MailAccess). This puts the same lookup…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-16T13:10:15+00:00 (118h ago)
51. [Where I Keep What I Learn From the Indie Hackers Community](https://ehsan-yazdanparast.medium.com/where-i-keep-what-i-learn-from-the-indie-hackers-community-f65b7b685869)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A good founder thread helps for a week. I wanted one page a stranger could open a month later and still understand what I am building.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-16T08:53:31+00:00 (122h ago)
52. [Show HN: Waddle – Desktop app to build Docker based web stacks from source](https://news.ycombinator.com/item?id=50889348)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Me and my brother have been working on this for the past decade on our spare time. The goal was to create an application that allows people…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-14T13:07:24+00:00 (166h ago)
53. [Show HN: Local-first Chrome extension to copy HTML tables to Notion/CSV (no sub)](https://news.ycombinator.com/item?id=50845611)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: free tooling or reach to build and market the product with
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-10T22:27:38+00:00 (253h ago)
54. [Show HN: A Chrome extension fo checking a GitHub repo's age, size, and update](https://news.ycombinator.com/item?id=50809731)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: free tooling or reach to build and market the product with
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-08T15:37:36+00:00 (307h ago)
55. [Ask HN: What would happen if AI companys monetize their math research?](https://news.ycombinator.com/item?id=50749677)
   - Kind: asset
   - Score: 51/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Would they push to make math illegal?
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-03T17:50:40+00:00 (425h ago)
56. [Show HN: Oho – a browser extension that rejects cookie banners](https://news.ycombinator.com/item?id=50681608)
   - Kind: asset
   - Score: 51/100
   - Cost: not published
   - Owner must do: nothing
   - Why: free tooling or reach to build and market the product with
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-28T20:18:27+00:00 (543h ago)
57. [Show HN: Alter – Restyle any website by typing what you want (extension, BYOK)](https://news.ycombinator.com/item?id=50617387)
   - Kind: asset
   - Score: 51/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Alter is a Chrome extension: open it on any site, type something like "hide the sidebar and display articles in Hacker News format", or…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-23T19:11:59+00:00 (664h ago)
58. Free-tier stack so the product costs nothing to run
   - Kind: asset
   - Score: 48/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A product that costs nothing per user can stay free at the top of the funnel forever. Client-side work needs no server at all; GitHub Pages…
   - Next: Confirm the free tier's real limits and terms, then keep the product's per-user cost at zero so the free tier can stay free indefinitely.
59. [The Complete List of 12 Pricing Scripts for Your First AI Pilot (Copy, Fill, Send)](https://medium.com/@buildwithme470/the-complete-list-of-12-pricing-scripts-for-your-first-ai-pilot-copy-fill-send-276ff36930f8)
   - Kind: asset
   - Score: 44/100
   - Cost: not published
   - Owner must do: nothing
   - Why: No hourly rate, no guessing, no apologising for the number — price one small pilot so a beginner client can say yes today.; priced per hour of the owner's time, which is a job and not passive income
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-21T03:46:30+00:00 (7h ago)
60. Write the article that the product is the answer to
   - Kind: asset
   - Score: 44/100
   - Cost: not published
   - Owner must do: nothing
   - Why: This bot already publishes to dev.to daily and measures which shapes earn engagement -- problem-workaround outperforms build-tutorial by…
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
61. [Returns Are Eating Your Margin Silently](https://dev.to/danielenglish1996/returns-are-eating-your-margin-silently-2479)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Return costs are a pricing input, not a surprise. How to model them before they happen.
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-21T06:57:11+00:00 (4h ago)
62. [Four Buy Buttons Pointed at a Hash Sign — and Nothing Looked Broken](https://medium.com/ai-minds/four-buy-buttons-pointed-at-a-hash-sign-and-nothing-looked-broken-0799c1646357)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Four products were already on sale, and four links in my code were empty strings. What I found when I read the code instead of the page —……
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-21T05:20:46+00:00 (6h ago)
63. [Show HN: Open-source guardrails for AI coding agents](https://news.ycombinator.com/item?id=50985318)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Spent the last 8 months to solve this problem: - Centralized configurations with all my AI tools (Claude Code, Codex, OpenCode and others)…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-21T03:50:33+00:00 (7h ago)
64. [5 Days, 46 Listings, $0 Revenue: What a 30-Day Solo Business Sprint Looks Like on Day 6](https://dev.to/sunsky1001/5-days-46-listings-0-revenue-what-a-30-day-solo-business-sprint-looks-like-on-day-6-1bf)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: I started a 30-day, one-person business experiment on December 16, 2026, with a budget of 1,000,000...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-20T21:42:12+00:00 (13h ago)
65. [ksa402/brave-shields-full-engine](https://github.com/ksa402/brave-shields-full-engine)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Brave Shields as a browser extension, on Brave's real adblock-rust engine. For Chrome, Edge and other Chromium browsers, and Firefox.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-18T18:18:53+00:00 (65h ago)
66. [Show HN: Typerion, an open-source polyglot notebook that runs in the browser](https://news.ycombinator.com/item?id=50938933)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: I've been working on Typerion because I wanted an easy way to share analysis with other people, without having to re-invent the same…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-17T17:10:32+00:00 (90h ago)
67. [Show HN: CV Maker – a local-first job search app that works with Claude (MCP)](https://news.ycombinator.com/item?id=50905802)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Hi HN, I built CV Maker during my own job search, because it was long and tedious in ways software should fix. The worst part was rewriting…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-15T15:03:55+00:00 (140h ago)
68. [Show HN: ThatSum – Chrome extension to summarize videos in many supported sites](https://news.ycombinator.com/item?id=50840728)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Hi HN, I built ThatSum, a browser extension that summarizes videos into PDF. Optionally, you can add PDF/PPTX files like presentations for…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-10T16:54:43+00:00 (258h ago)
