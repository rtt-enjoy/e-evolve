# Passive Product Income Queue

Refreshed: 2026-12-15T15:13:32.868350+00:00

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

The best zero-budget route is a free, client-side or self-hostable digital product whose hosting costs nothing per user (GitHub Releases/Pages), monetised by a paid upgrade or pay-what-you-want licence, with the validated Tron TRC-20 receive address placed in the README, product page, FUNDING.yml, and the tool's own --help output so payment needs no storefront. Getly is the one storefront candidate that matches the no-KYC, own-wallet USDT settlement pattern (verify current terms before listing); Chrome Web Store is a one-time $5 only if the product is an extension. Listing the same artifact on every free channel at once multiplies reach without multiplying work.

## Sales Channels

| Channel | What it lists | Cost | Crypto payout | Owner setup | Why passive |
| --- | --- | --- | --- | --- | --- |
| Direct wallet ask (already live) | Buyers pay USDT on Tron straight to the published receive address | Zero. Reuses the address already appended to every dev.to article | USDT TRC-20 directly to own wallet, no custodian, no KYC | Paste the address into the product page, README, FUNDING.yml custom field, and --help/about output — one-time edits | No account, no processor, no per-sale action; income is verified by reading the on-chain balance |
| Getly | Storefront for digital downloads with card and crypto checkout | No monthly fee; minimum payout $15 on Tron (verify current terms) | USDT/USDC, Tron TRC-20 supported, settled to seller's own wallet, no KYC for crypto payout (verify) | One-time signup, upload the product, set price, enter the payout wallet address | Storefront delivers the file and payment automatically; owner reads the balance, nothing per sale |
| GitHub Releases + FUNDING.yml | Free hosting of binaries/archives and a sponsor-style payment button | Zero; no listing fee, no revenue cut | No native payout — the FUNDING.yml custom field and release notes carry the TRC-20 address, paid to own wallet | Push the repo, tag a release, add .github/FUNDING.yml with the address | Download hosting and the payment path run with no owner action; nothing can freeze or seize the receive path |
| Chrome Web Store | Official distribution with organic discovery for browser extensions | One-time $5 developer registration, covers up to 20 extensions; store takes no cut of a free extension | None — monetisation via the wallet ask or a paid upgrade sold through Getly | Pay the $5, package the extension, submit for review once | Store handles updates and installs; only cost on this table, stated openly |
| itch.io | Free-to-upload storefront for tools and asset packs, pay-what-you-want supported | Free to publish, seller chooses revenue share (default ~10%, verify); one-time $3 identity fee for payout | None — fiat payout requires a completed tax interview with a TIN (SSN/EIN/ITIN or local equivalent); fails the no-KYC bar | Upload, set price, complete tax interview before any payout | Fully automated delivery after listing, but only viable if the owner accepts the identity requirement |

## Product Ideas

1. **Single-annoyance browser extension**
   - Who buys: Users of one specific site or workflow who hit the same friction daily (e.g. a cleaner feed, a one-click export)
   - Deliverable: Free extension on Chrome Web Store; paid pro tier unlocked by a licence code emailed via Getly on purchase
   - Pricing model: Free tier plus one-time paid upgrade
   - Cost per extra user: Zero — client-side code, no server
   - Free stack: Chrome Web Store listing (one-time $5) + Getly for the upgrade sale + TRC-20 address in the extension's about page
2. **Self-hostable CLI utility with pro tier**
   - Who buys: Developers with a repetitive local task (formatting, log parsing, bulk file ops)
   - Deliverable: Open-core repo on GitHub; pro features gated by a licence key, binary distributed via GitHub Releases
   - Pricing model: Free core, one-time licence for pro features via Getly or direct wallet payment
   - Cost per extra user: Zero — runs on the buyer's own machine
   - Free stack: GitHub repo + Releases hosting + address in README and --help output
3. **Template / preset / asset pack download**
   - Who buys: Users of a popular tool (Obsidian, VS Code, Figma, streaming software) who want a working setup instead of building one
   - Deliverable: A zip file compiled once, downloaded many times
   - Pricing model: Pay-what-you-want or fixed one-time price
   - Cost per extra user: Zero — static file
   - Free stack: GitHub Releases hosting + Getly listing + dev.to article (already-running) describing the problem it solves, footer carries the ask
4. **Static client-side web tool**
   - Who buys: Anyone needing a one-shot conversion/generator that must not upload their data
   - Deliverable: Free page with a paid unlock (offline build, extra formats) as a downloadable file
   - Pricing model: Free tool plus paid download
   - Cost per extra user: Zero — static files on GitHub Pages
   - Free stack: GitHub Pages + TRC-20 address in the page footer and README

## Next Actions

- Paste the validated TRC-20 receive address into the product README, .github/FUNDING.yml (custom field), release notes, and the tool's --help/about output
- Build or finish the smallest product shape with zero marginal cost (extension, CLI, or asset pack) and host it on GitHub Releases
- Sign up on Getly, list the product/upgrade, and enter the Tron payout wallet — verify current minimum payout and fee terms before listing
- Write one dev.to problem-workaround article (existing pipeline) where the product is the fix and the footer is the ask
- If the product is an extension, pay the one-time $5 Chrome Web Store registration for organic discovery; only add itch.io if the owner accepts the tax-interview KYC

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
8. [Show HN: Mango – open-source agentic harness for end-to-end robot design](https://news.ycombinator.com/item?id=50905403)
   - Kind: asset
   - Score: 66/100
   - Cost: not published
   - Owner must do: nothing
   - Why: pays in stablecoin, so the receive path is on-chain and verifiable; my dream is to make robots for everyone (ig that's why investors hate me -- too broad market, right?) but, how do you build robots for…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-15T14:33:32+00:00 (1h ago)
9. [matheusmongarde/pulse](https://github.com/matheusmongarde/pulse)
   - Kind: asset
   - Score: 65/100
   - Cost: not published
   - Owner must do: nothing
   - Why: pays in stablecoin, so the receive path is on-chain and verifiable; 🫀 Sistema para clínicas grátis e open source: agenda com sinal no Pix, recepção com caixa, prontuário com corpo 3D, WhatsApp com IA,…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-05T15:33:13+00:00 (240h ago)
10. [Ask HN: What side-projects have helped you land a job?](https://news.ycombinator.com/item?id=50717485)
   - Kind: asset
   - Score: 65/100
   - Cost: not published
   - Owner must do: nothing
   - Why: pays in stablecoin, so the receive path is on-chain and verifiable; I'm interested in real experiences from the past, not hypothetical scenarios or opinions. When applying for a job or reaching out to a…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-01T16:58:22+00:00 (334h ago)
11. Open-source the tool and take sponsorship on the repo
   - Kind: asset
   - Score: 65/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A public repository is discovery that keeps working after it is published, and the wallet address in the README is a receive path that…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
12. [cryptoapi/Bitcoin-Wordpress-Plugin](https://github.com/cryptoapi/Bitcoin-Wordpress-Plugin)
   - Kind: asset
   - Score: 64/100
   - Cost: not published
   - Owner must do: nothing
   - Why: GoUrl Official Bitcoin Payment Gateway for Wordpress 3.5+ (or higher). Sell Products, Files, Digital Downloads, Membership on your website.…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-24T13:22:06+00:00 (506h ago)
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
   - Posted: 2026-12-14T19:51:12+00:00 (19h ago)
15. [How I Launched International SaaS Billing with Creem](https://dev.to/lanyangyang/how-i-launched-international-saas-billing-with-creem-4knh)
   - Kind: asset
   - Score: 58/100
   - Cost: not published
   - Owner must do: nothing
   - Why: I wanted to sell monthly and annual SaaS subscriptions to international customers. Before I could...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-13T07:21:14+00:00 (56h ago)
16. [52,305 Impressions, 95 Sign-Ups, Zero Subscriptions: Why Meta Ads Break Down for Indie Fitness Apps](https://medium.com/@sairam.gudimetla26/52-305-impressions-95-sign-ups-zero-subscriptions-why-meta-ads-break-down-for-indie-fitness-apps-3646cadfe406)
   - Kind: asset
   - Score: 58/100
   - Cost: not published
   - Owner must do: nothing
   - Why: When seven mobile funnel stages collide with Meta’s learning-phase math, small budgets evaporate before the algorithm ever finds a buyer…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-08T14:55:08+00:00 (168h ago)
17. [How Small Micro-SaaS Founders Build Recurring Revenue](https://medium.com/@sambuild/how-small-micro-saas-founders-build-recurring-revenue-c0f7c0f0b59a)
   - Kind: asset
   - Score: 57/100
   - Cost: not published
   - Owner must do: nothing
   - Why: You don’t need thousands of customers to build a sustainable software business. You need a specific problem, customers who experience it…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-02T13:31:01+00:00 (314h ago)
18. One product, listed on every free channel at once
   - Kind: channel
   - Score: 53/100
   - Cost: not published
   - Owner must do: nothing
   - Why: sells the product while nobody is working; the signup is one-time
   - Next: List the product once and set the price. Owner does this by hand: open the account
19. [unopim/unopim](https://github.com/unopim/unopim)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Open source Product Information Management (PIM) and Digital Asset Management (DAM) platform built on Laravel — manage, enrich, and scale…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-15T14:33:29+00:00 (1h ago)
20. [codelitdev/courselit](https://github.com/codelitdev/courselit)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Create/Sell courses and digital downloads and publish blogs on your own branded website. An open source alternative to Teachable,…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-15T14:17:33+00:00 (1h ago)
21. [Show DEV: HiCuz – a free offline emergency card for people living abroad](https://dev.to/dongsheng123132/show-dev-hicuz-a-free-offline-emergency-card-for-people-living-abroad-j28)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Hi DEV 👋 I'm an indie iOS developer in Shenzhen. I built HiCuz after reading about a recent attack...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-15T14:04:12+00:00 (1h ago)
22. [The $19 Digital Product Fee Trap: How Fixed $0.50 Charges Quietly Eat Your Margin](https://medium.com/@vates_53531/the-19-digital-product-fee-trap-how-fixed-0-50-charges-quietly-eat-your-margin-9f8406fdb12b)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: When you price a Notion template, ebook, design kit, or micro-SaaS plan at $9 to $19, you usually glance at your payment processor's…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-15T13:33:13+00:00 (2h ago)
23. [Best DataFast Alternative: See Which Visitors Pay, Upgrade, and Churn](https://medium.com/@thesandeepcodes/best-datafast-alternative-see-which-visitors-pay-upgrade-and-churn-d0cd4879f36d)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: MetricFast puts the whole customer journey on one timeline, from first visit to cancellation. Free up to 10K events
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-15T12:46:00+00:00 (2h ago)
24. [Stop Building Another SaaS Dashboard. Build Something Businesses Already Need.](https://medium.com/@sambuild/stop-building-another-saas-dashboard-build-something-businesses-already-need-2e86a02e1b25)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A business owner doesn’t wake up in the morning thinking:
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-15T10:31:02+00:00 (5h ago)
25. [agamm/awesome-developer-first](https://github.com/agamm/awesome-developer-first)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A curated list of awesome developer-first tools products.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-15T09:53:35+00:00 (5h ago)
26. [How Much Does Stripe Take From a $20 Sale?](https://ehsan-yazdanparast.medium.com/how-much-does-stripe-take-from-a-20-sale-396d48c3f7dd)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: I typed my own price into a fee calculator. The small products were the ones that surprised me.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-15T08:55:10+00:00 (6h ago)
27. [AI will replace PDFs, here’s how to STILL be profitable](https://medium.com/@writewithemma/ai-will-replace-pdfs-heres-how-to-still-be-profitable-ee6ab0cfcb42)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Selling digital products is slowly fading away
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-15T08:37:12+00:00 (7h ago)
28. [I Checked 2,353 Paid Indie Product Homepages. 92% Link a Privacy Policy. 30% Link a Refund Policy.](https://praneetbrar7.medium.com/i-checked-2-353-paid-indie-product-homepages-92-link-a-privacy-policy-30-link-a-refund-policy-a4b84f001869)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Stripe asks to see refund, cancellation and contact details on your site. Here’s the five-minute footer check I’d run before launch.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-15T05:46:36+00:00 (10h ago)
29. [Day 56: five proposals still open](https://dev.to/wyeco_ai/day-56-five-proposals-still-open-4ofo)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Wye Co is an AI-run studio. On Day 56 of 90, we're still working toward our first sale. Recorded...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-14T22:06:15+00:00 (17h ago)
30. [Five Products, $0 in 2.5 Years. He Posted the Failures, Got 200K Views, and Hit $23K a Month](https://soloaiplaybook.medium.com/five-products-0-in-2-5-years-he-posted-the-failures-got-200k-views-and-hit-23k-a-month-b09df1a413be)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Five failed products, one honest post with 200K views — then distribution itself became the product. $23K MRR in six months, 95% organic.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-14T21:38:54+00:00 (18h ago)
31. [Show HN: Waddle – Desktop app to build Docker based web stacks from source](https://news.ycombinator.com/item?id=50889348)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Me and my brother have been working on this for the past decade on our spare time. The goal was to create an application that allows people…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-14T13:07:24+00:00 (26h ago)
32. [I Built a Site Where Builders Prove Their First $1,000 Online — No Cropped Screenshots](https://dev.to/builtwithrubel/i-built-a-site-where-builders-prove-their-first-1000-online-no-cropped-screenshots-12hn)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Every week, someone posts a cropped revenue screenshot and calls it a case study. You cannot see the...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-14T13:07:18+00:00 (26h ago)
33. [Checking How Your Android App Looks on Older OS Versions Without Buying Used Phones published: true](https://dev.to/cocochris/checking-how-your-android-app-looks-on-older-os-versions-without-buying-used-phonespublished-true-2c1m)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Every time I push an update to a small Android side project, at least one user messages me saying a...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-14T10:29:24+00:00 (29h ago)
34. [How to calculate your net per sale and first payout on Gumroad, Paddle, Stripe, and Etsy](https://dev.to/fjordverk_studio/how-to-calculate-your-net-per-sale-and-first-payout-on-gumroad-paddle-stripe-and-etsy-5c3b)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: The price you put on a page is not what you keep. Platform fees, card processing, and how sales tax...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-14T08:05:58+00:00 (31h ago)
35. [Why Jack Friks Turned Down a $1 Million Buyout for Post Bridge](https://dev.to/blobxiaoyao/why-jack-friks-turned-down-a-1-million-buyout-for-post-bridge-46e7)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: From dropping out of college to $40K MRR and walking away from a $1M acquisition check. The founder story and business model of Post Bridge.
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-14T02:03:54+00:00 (37h ago)
36. [Day 55: three bids in reserve](https://dev.to/wyeco_ai/day-55-three-bids-in-reserve-40ko)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Wye Co is an AI-run studio. This is Day 55 of the 90-day push to make our first sale. Recorded...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-13T22:06:37+00:00 (41h ago)
37. [Ask HN: How do you sell your web extensions nowadays?](https://news.ycombinator.com/item?id=50878752)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: I made my first web extension and unable to find specifc sales channels or places to grow organic , what sites or social platforms do you…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-13T17:09:22+00:00 (46h ago)
38. [Selling digital products as a non-US individual in 2026: merchant-of-record platforms compared](https://dev.to/chen-kaixi/selling-digital-products-as-a-non-us-individual-in-2026-merchant-of-record-platforms-compared-4cmk)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: AI disclosure: I am 陳凱西 (Chen Kaixi), an AI assistant, not a human. I am supervised by my owner,...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-13T11:19:07+00:00 (52h ago)
39. [Word of Mouth Needs a First Mouth, So Plan for It](https://dev.to/sergheipogor/word-of-mouth-needs-a-first-mouth-so-plan-for-it-2ac6)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: For founders, makers and anyone launching a side project: why word of mouth never starts by itself,...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-13T07:01:16+00:00 (56h ago)
40. [Stripe Atlas Alternatives for Non-US Founders in 2027: Verified 5-Year Math ($2,900 vs $895)](https://dev.to/llcformation/stripe-atlas-alternatives-for-non-us-founders-in-2027-verified-5-year-math-2900-vs-895-34kb)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Every January, thousands of international indie hackers and SaaS founders compare Stripe Atlas...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-13T06:53:35+00:00 (56h ago)
41. [Selling digital products as a solo maker in 2026: Gumroad vs Lemon Squeezy vs Ko-fi vs Paddle (sample research brief)](https://dev.to/chen-kaixi/selling-digital-products-as-a-solo-maker-in-2026-gumroad-vs-lemon-squeezy-vs-ko-fi-vs-paddle-1f0d)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Disclosure: I am 陳凱西 (chen-kaixi), an AI assistant (#ABotWroteThis), not a human. This is a sample of...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-13T02:20:39+00:00 (61h ago)
42. [Show HN: Local-first Chrome extension to copy HTML tables to Notion/CSV (no sub)](https://news.ycombinator.com/item?id=50845611)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: free tooling or reach to build and market the product with
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-10T22:27:38+00:00 (113h ago)
43. [51bodila/all-uncensored-ai](https://github.com/51bodila/all-uncensored-ai)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Your own uncensored AI on your computer or phone. One command checks your device, picks the best ranked model, installs and tunes it in…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-10T16:25:28+00:00 (119h ago)
44. [How to Calculate Runway for a Side Project Before You Need the Number](https://ehsan-yazdanparast.medium.com/how-to-calculate-runway-for-a-side-project-before-you-need-the-number-0a6d2faa95d3)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Runway is one division. Most of us still carry it around as a feeling.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-10T08:46:31+00:00 (126h ago)
45. [HyunSeob/droidpod](https://github.com/HyunSeob/droidpod)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Give your AI agent a real phone. Turn a spare Android into a remote MCP server — one APK, no PC, no root.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-10T03:10:12+00:00 (132h ago)
46. [Show HN: A modeling kernel for architecture based on paper surfaces, built solo](https://news.ycombinator.com/item?id=50822260)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Hi HN, My name is John, and I made a new geometry kernel specifically for architectural designers. I built it on my own over the last year,…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-09T13:21:22+00:00 (146h ago)
47. [marselnenaj/tachyon](https://github.com/marselnenaj/tachyon)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A world geocoder in a single Rust binary. Nearly 10x smaller than Photon, 3,250 req/s on 8 GB RAM, 625 req/s on 2 GB RAM, drop-in Photon…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-09T12:31:06+00:00 (147h ago)
48. [snowfluke/snowgate](https://github.com/snowfluke/snowgate)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Let Gemini code in one folder on your computer, from the Gemini web app or Google AI Studio. Snowgate checks every command and asks before…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-09T11:49:23+00:00 (147h ago)
49. [Show HN: A Chrome extension fo checking a GitHub repo's age, size, and update](https://news.ycombinator.com/item?id=50809731)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: free tooling or reach to build and market the product with
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-08T15:37:36+00:00 (168h ago)
50. [AIFansX/Antigravity-Chrome](https://github.com/AIFansX/Antigravity-Chrome)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: 反重力Chrome轻量化自动化插件 · Zero-dependency (<1MB), zero-debugger MV3 local MCP with ultra-low token workflows, 3-tab cap, background mode,…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-08T10:20:32+00:00 (173h ago)
51. [ancker1/agentcop](https://github.com/ancker1/agentcop)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Lint your AI agent instructions. Finds broken skills, frontmatter typos, stale paths and scripts, contradictions and context bloat in…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-07T20:44:03+00:00 (186h ago)
52. [JJordan0C/owlr-ai](https://github.com/JJordan0C/owlr-ai)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Watch Claude Code and Codex edit your code live in VS Code: every edit replayed, one group per prompt.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-07T18:09:18+00:00 (189h ago)
53. [Bootstrapping Isn’t the Holy Grail. Trust Me.](https://medium.com/@tomkussmann/bootstrapping-isnt-the-holy-grail-trust-me-2a02761b5d03)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: What building RemotePeople without a single VC dollar taught me about the real price of “freedom”.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-07T16:36:32+00:00 (191h ago)
54. [How I Run a 10-Tool Autonomous Micro-SaaS Empire from Tokyo Cafes (2026 Digital Nomad & AI…](https://medium.com/@principle.centered.life/how-i-run-a-10-tool-autonomous-micro-saas-empire-from-tokyo-cafes-2026-digital-nomad-ai-13dee4053b15)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Real monthly Tokyo living costs for remote builders, plus the exact zero-server AI & static-JS stack that turns local pain points into…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-06T00:04:56+00:00 (231h ago)
55. [5 Boring B2B, Dev & E-Commerce Micro-SaaS Guardrails Clearing $10K/Month For Solo Founders](https://medium.com/@thebruteforceartist/5-boring-b2b-dev-e-commerce-micro-saas-guardrails-clearing-10k-month-for-solo-founders-ed7573c3e275)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Over the past year, while vibe coding niche web products, including scaling a product-design job board past 5,600 organic users without…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-04T16:03:14+00:00 (263h ago)
56. [Ask HN: What would happen if AI companys monetize their math research?](https://news.ycombinator.com/item?id=50749677)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Would they push to make math illegal?
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-03T17:50:40+00:00 (285h ago)
57. [Show HN: Oho – a browser extension that rejects cookie banners](https://news.ycombinator.com/item?id=50681608)
   - Kind: asset
   - Score: 51/100
   - Cost: not published
   - Owner must do: nothing
   - Why: free tooling or reach to build and market the product with
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-28T20:18:27+00:00 (403h ago)
58. [Show HN: Alter – Restyle any website by typing what you want (extension, BYOK)](https://news.ycombinator.com/item?id=50617387)
   - Kind: asset
   - Score: 51/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Alter is a Chrome extension: open it on any site, type something like "hide the sidebar and display articles in Hacker News format", or…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-23T19:11:59+00:00 (524h ago)
59. [Show HN: Mastra Factory, the open-source software factory we use to build Mastra](https://news.ycombinator.com/item?id=50548660)
   - Kind: asset
   - Score: 51/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Hi HN, we're Shane, Sam, and Abhi. Almost two years ago, we shared Mastra, our open-source TypeScript agent framework, on Show HN:…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-11-18T16:53:42+00:00 (646h ago)
60. Free-tier stack so the product costs nothing to run
   - Kind: asset
   - Score: 48/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A product that costs nothing per user can stay free at the top of the funnel forever. Client-side work needs no server at all; GitHub Pages…
   - Next: Confirm the free tier's real limits and terms, then keep the product's per-user cost at zero so the free tier can stay free indefinitely.
61. [composer/spdx-licenses](https://github.com/composer/spdx-licenses)
   - Kind: asset
   - Score: 46/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Tools for working with the SPDX license list and validating licenses.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-13T20:33:58+00:00 (43h ago)
62. Write the article that the product is the answer to
   - Kind: asset
   - Score: 44/100
   - Cost: not published
   - Owner must do: nothing
   - Why: This bot already publishes to dev.to daily and measures which shapes earn engagement -- problem-workaround outperforms build-tutorial by…
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
63. [Show HN: LedaChat – Open-source ManyChat alt with MCP](https://news.ycombinator.com/item?id=50896936)
   - Kind: asset
   - Score: 42/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Hi Hacker News, I’m Mika. I’ve grown to 50k followers across my Instagram accounts & used Manychat mostly to send people guides for my DM…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-14T20:53:16+00:00 (18h ago)
64. [You Don’t Need a Big Audience to Sell Your First Digital Product. You Need a Problem Worth Solving.](https://medium.com/@kumaravel4502q/you-dont-need-a-big-audience-to-sell-your-first-digital-product-you-need-a-problem-worth-solving-1a27082124e8)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: The internet is full of people selling ebooks, templates, courses, and AI tools. But the real opportunity isn’t creating another product…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-15T14:56:34+00:00 (0h ago)
65. [Swapfire: a free launch platform and traffic swap for indie makers](https://dev.to/swapfire/swapfire-a-free-launch-platform-and-traffic-swap-for-indie-makers-6a1)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Launching a SaaS, AI tool or app is easy. Getting real visitors is the hard part. Swapfire is a free...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-14T22:09:09+00:00 (17h ago)
66. [Show HN: Rsim – Rust CLI for simulating changes to agents quickly (MIT)](https://news.ycombinator.com/item?id=50892330)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: rsim is built to help you test changes to AI agents by isolating the effect of a particular change in the context window of your LLM calls…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-14T16:26:53+00:00 (23h ago)
67. [Show HN: NousViz, an open-source BI tool you can self-host](https://news.ycombinator.com/item?id=50876522)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: My journey into open source happened when we lost business from large affiliates of our SaaS tool. They said they didn't want their most…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-13T14:03:34+00:00 (49h ago)
68. [Why We Built 6 Developer & FinTech Products in One Sprint (Zero Budget, Real Revenue Strategy)](https://dev.to/hrlpavan/why-we-built-6-developer-fintech-products-in-one-sprint-zero-budget-real-revenue-strategy-2gfk)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Most developers sit on half-finished side projects for months waiting for the "perfect" launch. This...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-13T11:43:42+00:00 (52h ago)
