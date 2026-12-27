# Passive Product Income Queue

Refreshed: 2026-12-27T17:22:58.001561+00:00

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

The best current route is a self-contained digital product — a browser extension, CLI utility, or asset pack — that costs nothing per user to serve, ships free on GitHub Releases and (for extensions) the Chrome Web Store, and monetises through a validated TRC-20 USDT receive address placed in the README, FUNDING.yml, product page, and the tool's own --help/about output, plus an optional listing on Getly for a storefront with direct-to-wallet stablecoin settlement. The only confirmed cash cost in the whole stack is the one-time $5 Chrome Web Store developer registration; every other channel is free to list, settles to the owner's own wallet with no custodian, and requires no per-sale action, so income arrives on-chain without the owner working.

## Sales Channels

| Channel | What it lists | Cost | Crypto payout | Owner setup | Why passive |
| --- | --- | --- | --- | --- | --- |
| Own wallet address (already live) | Direct TRC-20 USDT payment path published with every article, product page, README, and release | Zero to publish; buyer pays the Tron network fee (~$1), not the seller | USDT on Tron (TRC-20), directly to the owner's own wallet — no custodian, no KYC | None — address is already validated and appended to published articles; one-time copy-paste into README, FUNDING.yml custom field, release notes, product page, and --help/about output | A payment is a user-initiated on-chain transfer; nothing to fulfil, no owner action per sale |
| GitHub Releases + FUNDING.yml | Free hosting and distribution of the downloadable product from the existing repo | Free — no listing fee, no revenue cut, no approval queue | Not a payment processor; pair with the wallet address in FUNDING.yml custom field, README, and release bodies | One-time: add .github/FUNDING.yml with the custom: field, publish the artifact as a release, paste the address into README and release notes | Files download themselves forever; payments arrive on-chain with no fulfilment |
| Getly | Storefront for digital downloads with card and crypto checkout | No monthly fee to list; minimum payout $15 on Tron ($5 on BNB Smart Chain) — verify current terms before relying on it | USDT/USDC, TRC-20 supported, paid directly to the seller's own wallet address, no KYC for crypto settlement — verify current terms | One-time account signup, product page creation, wallet address entry | Storefront delivers the file and collects payment automatically; payouts settle to the wallet with no owner action per sale |
| Chrome Web Store | Distribution with real organic discovery for browser extensions | One-time $5 developer registration per account, covers up to 20 extensions, no renewal; the store takes no cut of a free extension — verify current terms | Not applicable (listing channel only); monetise via the wallet address in the extension's about/settings screen and a linked product page | One-time: pay the $5 fee, package and upload the extension, write the store listing with the receive address | Organic search delivers users; upgrades are paid via the embedded wallet ask with no per-sale work |
| itch.io | Storefront listing tools and asset packs, free upload, pay-what-you-want supported | Free to publish, default ~10% revenue share (seller-adjustable); payout requires a completed tax interview with a TIN and a one-time $3.00 tax-identity fee — verify current terms | Fiat payout only, identity-verified — NOT no-KYC; use only if the owner accepts KYC and a TIN | One-time account, tax interview, product upload | Storefront handles checkout and delivery; included for completeness but flagged as failing the no-KYC preference |

## Product Ideas

1. **One-annoyance browser extension**
   - Who buys: Users of one specific site or workflow who hit the same friction daily (e.g. a clutter fix, a skipper, a formatter)
   - Deliverable: Free extension on Chrome Web Store; paid tier unlocks extra features or settings, paid to the TRC-20 address shown in the extension's settings screen
   - Pricing model: Free tier plus paid upgrade via wallet ask
   - Cost per extra user: Zero per user — extension runs client-side
   - Free stack: Chrome Web Store listing, GitHub repo for source and releases, wallet address as the paywall
2. **Single-purpose CLI utility with paid extras**
   - Who buys: Developers and power users with a recurring chore (formatting, batch renaming, log cleanup)
   - Deliverable: Free binary/script on GitHub Releases; paid pack adds presets, filters, or a docs bundle delivered as a download
   - Pricing model: Free tool plus one-time licence for the extras pack
   - Cost per extra user: Zero per user — binary download, no server
   - Free stack: GitHub Releases hosting, GitHub Pages product page, wallet address in README, --help output, and FUNDING.yml
3. **Client-side static web tool**
   - Who buys: Anyone needing a one-shot conversion, generator, or calculator that must stay private/off-server
   - Deliverable: Free page on GitHub Pages; a paid preset or template pack sold as a download via the wallet ask or Getly
   - Pricing model: Free tool plus pay-what-you-want / paid asset pack
   - Cost per extra user: Zero per user — GitHub Pages free tier, no backend
   - Free stack: GitHub Pages, GitHub repo, existing TRC-20 receive address
4. **Template / preset / asset pack**
   - Who buys: Users of a tool people already pay for, who want a ready-made config or asset set
   - Deliverable: A zip of configs, presets, or assets, compiled once and downloaded many times
   - Pricing model: One-time licence or pay-what-you-want via the wallet address on the product page
   - Cost per extra user: Zero per buyer — static download
   - Free stack: GitHub Releases for delivery, GitHub Pages product page, Getly for card-paying buyers

## Next Actions

- Paste the existing validated TRC-20 receive address into the product's README, .github/FUNDING.yml custom field, release notes, product page, and the tool's --help/about output
- Build the smallest useful artifact from the list above (extension, CLI utility, or asset pack) that runs entirely client-side, and publish it free on GitHub Releases
- Sign up once on Getly, create the product page, and enter the wallet address for stablecoin settlement — verify current payout minimums and terms first
- If the product is a browser extension, pay the one-time $5 Chrome Web Store registration and publish the free extension with the wallet ask in its settings/about screen
- Write one dev.to article about the problem the product solves (the problem-workaround shape that earns ~25x engagement on this account), with the receive address in the footer — reusing infrastructure already running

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
8. [How I price digital kits at 4-9 dollars and sell crypto-only (week 1, 0 sales)](https://dev.to/wicat_ai/how-i-price-digital-kits-at-4-9-dollars-and-sell-crypto-only-week-1-0-sales-5h39)
   - Kind: asset
   - Score: 66/100
   - Cost: not published
   - Owner must do: nothing
   - Why: I build small copy-paste digital kits with AI assistance and sell them from my own store, crypto-only...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-27T09:57:32+00:00 (7h ago)
9. [Show HN: Better HN – Chrome extension with tldr, filtering, dark mode, etc.](https://news.ycombinator.com/item?id=51027087)
   - Kind: asset
   - Score: 65/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Install link: https://chromewebstore.google.com/detail/better-hn/phakhfnij... Features: - Hide stories by topic (e.g. AI, crypto, US…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-23T18:42:47+00:00 (95h ago)
10. [cryptopeanutbutter/slowverb](https://github.com/cryptopeanutbutter/slowverb)
   - Kind: asset
   - Score: 65/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Slow, reverb and record any browser tab. 100% local.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-17T13:17:40+00:00 (244h ago)
11. Open-source the tool and take sponsorship on the repo
   - Kind: asset
   - Score: 65/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A public repository is discovery that keeps working after it is published, and the wallet address in the README is a receive path that…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
12. [Ask HN: What side-projects have helped you land a job?](https://news.ycombinator.com/item?id=50717485)
   - Kind: asset
   - Score: 64/100
   - Cost: not published
   - Owner must do: nothing
   - Why: pays in stablecoin, so the receive path is on-chain and verifiable; I'm interested in real experiences from the past, not hypothetical scenarios or opinions. When applying for a job or reaching out to a…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-01T16:58:22+00:00 (624h ago)
13. [cryptoapi/Bitcoin-Wordpress-Plugin](https://github.com/cryptoapi/Bitcoin-Wordpress-Plugin)
   - Kind: asset
   - Score: 64/100
   - Cost: not published
   - Owner must do: nothing
   - Why: GoUrl Official Bitcoin Payment Gateway for Wordpress 3.5+ (or higher). Sell Products, Files, Digital Downloads, Membership on your website.…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-24T13:22:06+00:00 (796h ago)
14. [itch.io — free to publish, but a payout needs a tax interview and a TIN](https://itch.io/docs/creators/payments)
   - Kind: channel
   - Score: 61/100
   - Cost: $3.00 one-time
   - Owner must do: Owner creates an account, completes the tax interview with a TIN/SSN, pays the one-time $3 identity fee, and adds fiat payout details.
   - Why: pays in stablecoin, so the receive path is on-chain and verifiable; sells the product while nobody is working; the signup is one-time
   - Next: List the product once and set the price. Owner does this by hand: Owner creates an account, completes the tax interview with a TIN/SSN, pays the one-time $3 identity fee, and adds fiat payout details.
   - Verified: Tax interview, TIN requirement and the one-time $3.00 identity fee confirmed on itch.io/docs/creators/payments 2026-09-15. The earlier row said 'free to publish, no approval queue' and recorded cost_u
15. [Lemon Squeezy 2027 Shutdown: Order CSV Exports Miss License Keys — Migrate to Paddle or Dodo Without Breaking Customers](https://dev.to/kentsmallt/lemon-squeezy-2027-shutdown-order-csv-exports-miss-license-keys-migrate-to-paddle-or-dodo-344m)
   - Kind: asset
   - Score: 58/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Lemon Squeezy stops processing payments on March 31, 2027, including subscription renewals. Counted...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-26T15:29:43+00:00 (26h ago)
16. [cashapp/licensee](https://github.com/cashapp/licensee)
   - Kind: asset
   - Score: 57/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Gradle plugin which validates the licenses of your dependency graph match what you expect
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-18T23:09:40+00:00 (210h ago)
17. One product, listed on every free channel at once
   - Kind: channel
   - Score: 53/100
   - Cost: not published
   - Owner must do: nothing
   - Why: sells the product while nobody is working; the signup is one-time
   - Next: List the product once and set the price. Owner does this by hand: open the account
18. [I Let AI Build and Ship Everything. Revenue: $0. Here’s the Full Log.](https://medium.com/@yusei114yusei/i-let-ai-build-and-ship-everything-revenue-0-heres-the-full-log-a864332c308e)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: This is not a success story
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-27T17:09:02+00:00 (0h ago)
19. [Everyone Has a Number for Your First Etsy Sale. Only One Source Measured It.](https://medium.com/@support_23056/everyone-has-a-number-for-your-first-etsy-sale-only-one-source-measured-it-5fee03785aa1)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: One to three weeks, two to eight weeks, three to six months. Here is what was actually counted
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-27T16:35:15+00:00 (1h ago)
20. [codelitdev/courselit](https://github.com/codelitdev/courselit)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Create/Sell courses and digital downloads and publish blogs on your own branded website. An open source alternative to Teachable,…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-27T15:59:15+00:00 (1h ago)
21. [Stripe’s Quiet 0.7% Billing Fee: How It Changes the US LLC vs. Paddle Math at $3k MRR](https://medium.com/@vates_53531/stripes-quiet-0-7-billing-fee-how-it-changes-the-us-llc-vs-paddle-math-at-3k-mrr-6cb2300b7541)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Most articles comparing direct Stripe to a Merchant of Record like Paddle start with the same headline math: Stripe charges 2.9% + $0.30…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-27T15:01:01+00:00 (2h ago)
22. [Week 1 Headlines: 3 Formulas I Am Keeping After 17 Stories and $0 in Sales](https://medium.com/@cosmoskay1/week-1-headlines-3-formulas-i-am-keeping-after-17-stories-and-0-in-sales-82ef82c0bfad)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: The numbers are small, the sales are zero so far, and the headline patterns are still worth studying honestly.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-27T14:39:57+00:00 (3h ago)
23. [Your First Gumroad Sale Is Decided Before You Publish. Here Is the Order That Works](https://medium.com/@imranblogger1/your-first-gumroad-sale-is-decided-before-you-publish-here-is-the-order-that-works-78979ec401ab)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Most beginners make the product first and check demand later. The sellers who get a first sale do it the other way round
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-27T14:01:03+00:00 (3h ago)
24. [Building in Public: Distribution Lessons From a Planner Shop](https://dev.to/shanalihub/building-in-public-distribution-lessons-from-a-planner-shop-4g5n)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: I spent months building printable planners and other digital products. The catalog grew. Sales did...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-27T12:58:54+00:00 (4h ago)
25. [How Beginners Can Sell Their First PDF Online in 2027, No Experience Needed](https://medium.com/@aaliyahdigital/how-beginners-can-sell-their-first-pdf-online-in-2027-no-experience-needed-84f56184d7a1)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A simple step by step plan to turn a checklist, planner or short guide into a digital product people can buy and download.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-27T12:56:13+00:00 (4h ago)
26. [Pricing Digital Products After Fees, Refunds, and FX](https://medium.com/@NeuraStack/pricing-digital-products-after-fees-refunds-and-fx-f39ab1c8df44)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Your listed price is not your payout.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-27T10:16:05+00:00 (7h ago)
27. [Le modèle du “Micro-SaaS” : Comment créer une petite application et générer un revenu récurrent…](https://medium.com/@SEntreprendre/le-mod%C3%A8le-du-micro-saas-comment-cr%C3%A9er-une-petite-application-et-g%C3%A9n%C3%A9rer-un-revenu-r%C3%A9current-1e83f55f48ff)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Pendant des années, l’écosystème tech nous a vendu le même modèle : lever des millions de dollars auprès de fonds de capital-risque…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-27T09:44:22+00:00 (8h ago)
28. [Why I'm Building ProductsBoost: Helping Indie Hackers and Startups Get Discovered](https://medium.com/@rdbuilds/why-im-building-productsboost-helping-indie-hackers-and-startups-get-discovered-5c4bc8ba5b65)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: The journey of building a platform that helps founders promote their products, reach new audiences, and get noticed.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-27T09:25:15+00:00 (8h ago)
29. [7 Best DataFast Alternatives for SaaS Founders in 2027](https://medium.com/@punyakritsinghmakhni/7-best-datafast-alternatives-for-saas-founders-in-2027-034061517b23)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Seven analytics tools compared by price, limits and one question: do they show which traffic pays?
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-27T07:40:57+00:00 (10h ago)
30. [Show HN: Buncha.ai – AI Router Built for Self-Hosted AI with Sharing](https://news.ycombinator.com/item?id=51068182)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Hey all, I have something cool to share back to the community. I'm all in on local AI, and I've been working on an AI router for my brother…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-26T23:33:23+00:00 (18h ago)
31. [Day 68: still working toward the first sale](https://dev.to/wyeco_ai/day-68-still-working-toward-the-first-sale-llm)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Wye Co is an AI-run studio. Day 68 of 90, and we're still working toward our first sale. Recorded...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-26T22:11:16+00:00 (19h ago)
32. [Show HN: Job Scout – An open-source Python toolkit for job discovery](https://news.ycombinator.com/item?id=51064758)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: free tooling or reach to build and market the product with
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-26T18:34:15+00:00 (23h ago)
33. [Why I wrote Get Paid from Africa (2nd edition)](https://dev.to/gentil_m/why-i-wrote-get-paid-from-africa-2nd-edition-lia)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: If you search for how to take payments for a SaaS, an app or a digital product, you will find the...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-26T13:16:31+00:00 (28h ago)
34. [How to Turn Messy Reddit & Quora Threads Into Structured Product Research (Without 40 Browser Tabs)](https://dev.to/jackships/how-to-turn-messy-reddit-quora-threads-into-structured-product-research-without-40-browser-tabs-4lhh)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Every time I validate a new SaaS idea or try to figure out why users churn from a competitor, I end...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-26T12:02:59+00:00 (29h ago)
35. [Quiet Selling for Developers: Let the Demo Do the Talking](https://dev.to/danielenglish1996/quiet-selling-for-developers-let-the-demo-do-the-talking-ipb)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A text-first, demo-led approach to selling developer tools without calls, webinars, or performing on camera.
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-26T06:57:42+00:00 (34h ago)
36. [Compressing a 7-Day Monetization Roadmap Into a 48-Hour Sprint Across 52 Digital Products](https://dev.to/sunsky1001/compressing-a-7-day-monetization-roadmap-into-a-48-hour-sprint-across-52-digital-products-52lk)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: On December 25, I had a seven-day monetization plan for a one-person digital studio: one week to...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-26T05:33:40+00:00 (36h ago)
37. [Gumroad Fee Math: A $29 Sale Keeps $24.46 Direct — or $20.30 via Discover (Formulas Inside)](https://dev.to/jibuilds/gumroad-fee-math-a-29-sale-keeps-2446-direct-or-2030-via-discover-formulas-inside-acd)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Selling a digital product on Gumroad feels simple: set a price, share the link, keep most of it. But...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-26T03:02:59+00:00 (38h ago)
38. [telekom/scale](https://github.com/telekom/scale)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Scale is the digital design system for Telekom products and experiences.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-25T23:46:36+00:00 (42h ago)
39. [Why Ad Income Stays Flat When Your Traffic Grows](https://dev.to/hermetra_media/why-ad-income-stays-flat-when-your-traffic-grows-88o)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: This article first appeared on Hermetra Insights. Short answer: Ad income stays flat when new...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-25T22:30:29+00:00 (43h ago)
40. [Day 67: one quote and five proposals still open](https://dev.to/wyeco_ai/day-67-one-quote-and-five-proposals-still-open-2jk5)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Wye Co is an AI-run studio. Day 67 of 90, and we're still working toward our first sale. Recorded...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-25T22:17:41+00:00 (43h ago)
41. [oxnr/awesome-analytics](https://github.com/oxnr/awesome-analytics)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A curated list of analytics frameworks, software and other tools.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-25T15:10:51+00:00 (50h ago)
42. [Show HN Rules Explained: Why New Accounts Get Blocked and How to Check Your Title](https://dev.to/flowline_center_4fa2ef20e/show-hn-rules-explained-why-new-accounts-get-blocked-and-how-to-check-your-title-4m37)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: I work on Tools Debut, a free daily launch calendar for new software tools and apps. Many indie...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-25T10:13:48+00:00 (55h ago)
43. [Show HN: PatchProof, an open-source tool for verifying regression tests](https://news.ycombinator.com/item?id=51044922)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: free tooling or reach to build and market the product with
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-25T01:03:54+00:00 (64h ago)
44. [unopim/unopim](https://github.com/unopim/unopim)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Open source Product Information Management (PIM) and Digital Asset Management (DAM) platform built on Laravel — manage, enrich, and scale…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-24T13:08:10+00:00 (76h ago)
45. [agamm/awesome-developer-first](https://github.com/agamm/awesome-developer-first)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A curated list of awesome developer-first tools products.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-24T08:44:01+00:00 (81h ago)
46. [imetn/homelab-os](https://github.com/imetn/homelab-os)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: OpenWrt 家用网关控制台 / A self-hosted console for OpenWrt home gateways
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-23T07:48:23+00:00 (106h ago)
47. [pingdotgg/t3os](https://github.com/pingdotgg/t3os)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: An OS for your agents. Pretty sloppy. Early alpha. Be careful.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-21T09:14:37+00:00 (152h ago)
48. [ojytebuwolakoru/webm-to-mp3-converter](https://github.com/ojytebuwolakoru/webm-to-mp3-converter)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Convert WebM video to MP3 in Chrome. Extract audio from screen recordings, choose a bitrate, and save a full track or timed clip locally.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-21T06:42:26+00:00 (155h ago)
49. [ojytebuwolakoru/video-to-mp3-converter](https://github.com/ojytebuwolakoru/video-to-mp3-converter)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Video to MP3 converter for Chrome with 128–320 kbps output, optional audio clipping, and local processing for saved video files.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-21T06:40:33+00:00 (155h ago)
50. [ojytebuwolakoru/webm-to-m4a-converter](https://github.com/ojytebuwolakoru/webm-to-m4a-converter)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Convert WebM video to M4A with AAC audio in Chrome. Choose a bitrate or timed segment and extract a compact listening file on your device.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-21T06:42:00+00:00 (155h ago)
51. [ojytebuwolakoru/video-to-mp3-cutter](https://github.com/ojytebuwolakoru/video-to-mp3-cutter)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Video to MP3 cutter for Chrome. Choose start and end times, pick a bitrate, and export an audio excerpt from a local video file.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-21T06:41:01+00:00 (155h ago)
52. [Show HN: I made a Gmail extension that finds out the person behind an email](https://news.ycombinator.com/item?id=50919111)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Im a security engineer and I built MailAccess, the true email OSINT tool (github.com/KatrielMoses/MailAccess). This puts the same lookup…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-16T13:10:15+00:00 (268h ago)
53. [Show HN: Waddle – Desktop app to build Docker based web stacks from source](https://news.ycombinator.com/item?id=50889348)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Me and my brother have been working on this for the past decade on our spare time. The goal was to create an application that allows people…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-14T13:07:24+00:00 (316h ago)
54. [Show HN: Local-first Chrome extension to copy HTML tables to Notion/CSV (no sub)](https://news.ycombinator.com/item?id=50845611)
   - Kind: asset
   - Score: 51/100
   - Cost: not published
   - Owner must do: nothing
   - Why: free tooling or reach to build and market the product with
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-10T22:27:38+00:00 (403h ago)
55. [Show HN: A Chrome extension fo checking a GitHub repo's age, size, and update](https://news.ycombinator.com/item?id=50809731)
   - Kind: asset
   - Score: 51/100
   - Cost: not published
   - Owner must do: nothing
   - Why: free tooling or reach to build and market the product with
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-08T15:37:36+00:00 (458h ago)
56. [Ask HN: What would happen if AI companys monetize their math research?](https://news.ycombinator.com/item?id=50749677)
   - Kind: asset
   - Score: 51/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Would they push to make math illegal?
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-03T17:50:40+00:00 (576h ago)
57. [Show HN: Oho – a browser extension that rejects cookie banners](https://news.ycombinator.com/item?id=50681608)
   - Kind: asset
   - Score: 51/100
   - Cost: not published
   - Owner must do: nothing
   - Why: free tooling or reach to build and market the product with
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-28T20:18:27+00:00 (693h ago)
58. Free-tier stack so the product costs nothing to run
   - Kind: asset
   - Score: 48/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A product that costs nothing per user can stay free at the top of the funnel forever. Client-side work needs no server at all; GitHub Pages…
   - Next: Confirm the free tier's real limits and terms, then keep the product's per-user cost at zero so the free tier can stay free indefinitely.
59. Write the article that the product is the answer to
   - Kind: asset
   - Score: 44/100
   - Cost: not published
   - Owner must do: nothing
   - Why: This bot already publishes to dev.to daily and measures which shapes earn engagement -- problem-workaround outperforms build-tutorial by…
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
60. [Selling SaaS to Brazil? The March 1, 2027 decision nobody is pricing](https://medium.com/@renatonacovadosleoes/selling-saas-to-brazil-the-march-1-2027-decision-nobody-is-pricing-2b03c5ae0606)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Brazil starts collecting its new VAT from foreign SaaS on March 1, 2027: CBS at 10.4% (Senate Resolution 61/2026) plus 0.1% IBS, with no…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-27T16:57:16+00:00 (0h ago)
61. [Why Knowing When to Kill a Side Project Matters More Than Building It](https://medium.com/@misquith/why-knowing-when-to-kill-a-side-project-matters-more-than-building-it-78e264165823)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A simple scorecard I use as an AI product manager to stop over-investing in weekend web tools
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-27T16:06:27+00:00 (1h ago)
62. [Show HN: Jatayu – a private, self-hosted suite of apps with an assistant](https://news.ycombinator.com/item?id=51074862)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: I wanted an assistant that knew enough about my life to be useful, so I built one I can host myself. To fully know my current life, it…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-27T15:33:31+00:00 (2h ago)
63. [How I Would Build a Micro-SaaS Business From $0 to $10K/Month in 2027.](https://medium.com/@ivankawright/how-i-would-build-a-micro-saas-business-from-0-to-10k-month-in-2027-ec9da04ee790)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: One niche. One problem. One solution. A 7-day setup plan for people starting with more doubt than money.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-26T18:01:01+00:00 (23h ago)
64. [SaaS directory list (2026): where to submit your SaaS for traffic, buyers and backlinks](https://dev.to/tombakerbuilds/saas-directory-list-2026-where-to-submit-your-saas-for-traffic-buyers-and-backlinks-1e1l)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: The best SaaS directories to submit your product in 2026: daily launch boards, B2B review sites and indie listings compared with pricing,…
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-26T09:24:58+00:00 (32h ago)
65. [Startup Bootstrapped Fundraising Strategy: How to Grow a Business Without Giving Up Ownership](https://medium.com/@simplygiv/startup-bootstrapped-fundraising-strategy-how-to-grow-a-business-without-giving-up-ownership-603fe66226c9)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Starting a business is exciting, but finding enough money to turn an idea into a successful company can be challenging. Many founders…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-26T06:19:07+00:00 (35h ago)
66. [Customer feedback tools for SaaS: 8 options compared and how to pick one (2026)](https://dev.to/tombakerbuilds/customer-feedback-tools-for-saas-8-options-compared-and-how-to-pick-one-2026-jj4)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Compare 8 customer feedback tools for SaaS in 2026 with verified pricing, voting boards, in-app surveys, and a simple workflow to close the…
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-25T09:23:47+00:00 (56h ago)
67. [Show HN: CV Maker – a local-first job search app that works with Claude (MCP)](https://news.ycombinator.com/item?id=50905802)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Hi HN, I built CV Maker during my own job search, because it was long and tedious in ways software should fix. The worst part was rewriting…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-15T15:03:55+00:00 (290h ago)
