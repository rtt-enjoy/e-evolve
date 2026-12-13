# Passive Product Income Queue

Refreshed: 2026-12-13T13:58:01.186698+00:00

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

The best current route is to ship one small digital artifact (an extension, CLI utility, or client-side web tool) whose marginal cost per user is zero, give it away for free on every channel that costs nothing to list on, and collect money through crypto-native paths only: the already-validated Tron (TRC-20) receive address placed on the product page, in the README, in the tool's own --help/about output, and in GitHub Releases/FUNDING.yml, optionally fronted by a storefront like Getly that settles USDT on Tron straight to the owner's own wallet with no KYC. The only stated non-zero cost anywhere in the stack is Chrome Web Store's one-time $5 developer registration, which should only be paid if the product is a browser extension and organic discovery matters. Every sale, tip, or paid-upgrade unlock is delivered by the artifact or the storefront itself, so no owner action happens per unit

## Sales Channels

| Channel | What it lists | Cost | Crypto payout | Owner setup | Why passive |
| --- | --- | --- | --- | --- | --- |
| Wallet ask (product page + README + FUNDING.yml + --help/about output) | Publishes the validated TRC-20 receive address so users pay with no platform at all | Zero. No listing fee, no revenue cut, no account. | USDT on Tron (TRC-20), directly to the owner's own wallet — the address already validated and appended to every dev.to article | Paste the address into the product page, README, .github/FUNDING.yml custom field, release notes, and the tool's about/--help output — one-time manual edits | The address is embedded in the artifact itself, so it travels with every copy and every fork; payments arrive on-chain with no owner action per sale |
| Getly | Digital-goods storefront with native stablecoin payout to the seller's own wallet | No monthly fee; minimum payout $15 on Tron ($5 on BNB Smart Chain); network fee roughly $0.50–1 on Tron — verify current terms before relying on any number | USDT/USDC settled directly to the seller's own wallet; TRC-20 supported, matching the existing receive address; no KYC for crypto settlement — verify current terms | One-time manual signup, product listing, and entering the existing TRC-20 wallet address as the payout destination | The storefront handles payment and automatic delivery of the download/licence key per sale; the owner never touches a transaction |
| GitHub Releases + GitHub Pages | Free hosting and distribution for binaries, archives, docs, and a static product page | Zero — same free-tier account already hosting the project's code and Actions | N/A as a channel; it carries the wallet ask, so payouts are the on-chain TRC-20 address in the README/release notes | One-time: tag a release, upload the artifact, put the receive address in the release body, README, and .github/FUNDING.yml custom field | Downloads and the payment ask are served by GitHub forever; nothing can be seized, geo-blocked, or fee'd away, and no owner action happens per download |
| Chrome Web Store | Distribution for browser extensions with real organic discovery | One-time $5 developer registration per account, covering up to 20 extensions; no renewal, no per-extension fee; the store takes no cut of a free extension. This is the only non-zero cost in the stack. | None from the store itself — monetisation is the wallet ask inside the extension's about/options page or a paid upgrade sold via Getly | Pay the $5 once, upload the extension, and embed the receive address in the listing page and the extension UI | The store's own search and listings deliver users; upgrades are unlocked by licence key delivered by Getly, so no per-sale work |
| itch.io | Free-to-publish storefront that also lists tools and asset packs, with pay-what-you-want pricing | Free to upload, open revenue share (default around 10%); BUT payouts require a completed tax interview with a TIN and a one-time $3.00 Tax Identity fee — verify current terms. Fiat settlement, so it fails the no-KYC preference. | None — fiat only. Listed as a secondary reach channel only, never the payment rail. | One-time upload, pricing setup, and tax interview if the owner accepts the identity requirement | Downloads and payments are handled by itch.io per sale; the owner only cares if payout thresholds are hit |

## Product Ideas

1. **Single-annoyance browser extension (e.g., one specific site fix: hides one clutter element, fixes one export, adds one missing shortcut)**
   - Who buys: Daily users of one specific site who hit the same annoyance every session
   - Deliverable: Free extension in the Chrome Web Store; paid upgrade unlocks extra sites or saved preferences via licence key from Getly
   - Pricing model: Free tier plus paid upgrade; wallet address in the extension's about/options page for direct USDT payment
   - Cost per extra user: Zero per user — the extension runs entirely client-side
   - Free stack: Chrome Web Store listing ($5 one-time), GitHub for source, Getly for paid-upgrade delivery, TRC-20 address for direct payment
2. **Single-purpose CLI utility solving one developer workflow pain (e.g., bulk-renaming, log filtering, config format conversion)**
   - Who buys: Developers searching for exactly that one job; they find the repo via search and the dev.to article about the problem
   - Deliverable: Binary/archive on GitHub Releases; paid tier unlocks batch mode or extra formats via licence key
   - Pricing model: Free core, paid one-time licence via Getly; wallet ask in README, --help output, and release notes
   - Cost per extra user: Zero per user — binary runs on the buyer's own machine
   - Free stack: GitHub Releases and Pages on the existing free account, dev.to article as marketing (infrastructure already running), Getly + TRC-20 for payment
3. **Template/preset/asset pack for a tool people already use (e.g., config presets, icon pack, code-snippet pack)**
   - Who buys: Users of that tool who want a working starting point instead of building it themselves
   - Deliverable: A single downloadable archive, delivered automatically by Getly on purchase
   - Pricing model: One-time licence / pay-what-you-want; direct TRC-20 payment also accepted via the address on the product page
   - Cost per extra user: Zero per buyer — built once, downloaded many times
   - Free stack: GitHub Releases hosting, Getly storefront for auto-delivery, dev.to article for discovery, existing TRC-20 address
4. **Static client-side web tool (one computation users currently do by hand or in spreadsheets)**
   - Who buys: Anyone searching for that one calculation/transformation; lands via the dev.to problem-workaround article
   - Deliverable: Free page on GitHub Pages; paid upgrade is a bookmarklet/pro version or an offline bundle delivered by Getly
   - Pricing model: Free tool plus paid offline/pro download; wallet address in the page footer as the direct ask
   - Cost per extra user: Zero per user — everything runs in the browser, no server
   - Free stack: GitHub Pages (free tier), dev.to article (already running), Getly for paid downloads, TRC-20 receive address (already live)

## Next Actions

- Place the validated TRC-20 receive address in every product surface at once: product page footer, README, .github/FUNDING.yml custom field, GitHub Release notes, and the tool's --help/about output — one editing session, zero cost.
- Ship the first artifact free on GitHub Releases (binary/archive + product page on GitHub Pages), so distribution exists before any storefront signup.
- Open a Getly account, list the paid tier/download, and set the payout destination to the same TRC-20 wallet — verify current payout minimums and fees before relying on them.
- If the product is a browser extension, pay the one-time $5 Chrome Web Store registration and publish the free version there for organic discovery, with the wallet ask in the extension UI and listing.
- Write one dev.to problem-workaround article (the shape that earns ~25x engagement on this account) where the product is the fix and the footer carries the receive address — reusing publishing infrastructure already running.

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
8. [seeARMS/keystone](https://github.com/seeARMS/keystone)
   - Kind: asset
   - Score: 71/100
   - Cost: not published
   - Owner must do: nothing
   - Why: pays in stablecoin, so the receive path is on-chain and verifiable; A free, open-source virtual AI Key and AI Port for UniFi Protect: plain-English search, event descriptions and third-party camera…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-01T19:40:17+00:00 (282h ago)
9. [matheusmongarde/pulse](https://github.com/matheusmongarde/pulse)
   - Kind: asset
   - Score: 65/100
   - Cost: not published
   - Owner must do: nothing
   - Why: pays in stablecoin, so the receive path is on-chain and verifiable; 🫀 Sistema para clínicas grátis e open source: agenda com sinal no Pix, recepção com caixa, prontuário com corpo 3D, WhatsApp com IA,…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-05T15:33:13+00:00 (190h ago)
10. [Ask HN: What side-projects have helped you land a job?](https://news.ycombinator.com/item?id=50717485)
   - Kind: asset
   - Score: 65/100
   - Cost: not published
   - Owner must do: nothing
   - Why: pays in stablecoin, so the receive path is on-chain and verifiable; I'm interested in real experiences from the past, not hypothetical scenarios or opinions. When applying for a job or reaching out to a…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-01T16:58:22+00:00 (285h ago)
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
   - Posted: 2026-11-24T13:22:06+00:00 (457h ago)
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
   - Posted: 2026-12-12T02:49:44+00:00 (35h ago)
15. [Apps that sell both a subscription and a one-time option make money most often: 70% vs 59% vs 32%](https://dev.to/panchei/apps-that-sell-both-a-subscription-and-a-one-time-option-make-money-most-often-70-vs-59-vs-32-3lhk)
   - Kind: asset
   - Score: 58/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Lifetime deals or monthly plans? It is one of the most argued pricing questions for a small app. We...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-11T06:50:42+00:00 (55h ago)
16. [52,305 Impressions, 95 Sign-Ups, Zero Subscriptions: Why Meta Ads Break Down for Indie Fitness Apps](https://medium.com/@sairam.gudimetla26/52-305-impressions-95-sign-ups-zero-subscriptions-why-meta-ads-break-down-for-indie-fitness-apps-3646cadfe406)
   - Kind: asset
   - Score: 58/100
   - Cost: not published
   - Owner must do: nothing
   - Why: When seven mobile funnel stages collide with Meta’s learning-phase math, small budgets evaporate before the algorithm ever finds a buyer…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-08T14:55:08+00:00 (119h ago)
17. [How Small Micro-SaaS Founders Build Recurring Revenue](https://medium.com/@sambuild/how-small-micro-saas-founders-build-recurring-revenue-c0f7c0f0b59a)
   - Kind: asset
   - Score: 57/100
   - Cost: not published
   - Owner must do: nothing
   - Why: You don’t need thousands of customers to build a sustainable software business. You need a specific problem, customers who experience it…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-02T13:31:01+00:00 (264h ago)
18. One product, listed on every free channel at once
   - Kind: channel
   - Score: 53/100
   - Cost: not published
   - Owner must do: nothing
   - Why: sells the product while nobody is working; the signup is one-time
   - Next: List the product once and set the price. Owner does this by hand: open the account
19. [Who Opens Your Gumroad Product When Someone Buys It as a Gift?](https://medium.com/@jerrytestone1/who-opens-your-gumroad-product-when-someone-buys-it-as-a-gift-6183340f5f42)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A gift sale on Gumroad has two readers. The buyer reads your page and pays, and the person who opens the files has never seen it.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-13T13:01:02+00:00 (1h ago)
20. [I shipped an MCP server for my SaaS. Here's how I designed the tools](https://dev.to/atharvtathe/i-shipped-an-mcp-server-for-my-saas-heres-how-i-designed-the-tools-50pb)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: I recently launched AI Kitchen Design, a small SaaS where you upload a photo of your kitchen, pick a...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-13T12:03:45+00:00 (2h ago)
21. [codelitdev/courselit](https://github.com/codelitdev/courselit)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Create/Sell courses and digital downloads and publish blogs on your own branded website. An open source alternative to Teachable,…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-13T08:20:49+00:00 (6h ago)
22. [How to Write a Sales Page for a Digital Product (8-Section Template You Can Copy)](https://medium.com/@yourdigitalbusiness/how-to-write-a-sales-page-for-a-digital-product-8-section-template-you-can-copy-bbf077c9d253)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Most digital products don’t fail because the product is bad. They fail because the page selling them doesn’t answer the buyer’s questions…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-13T07:30:54+00:00 (6h ago)
23. [Selling digital products as a solo maker in 2026: Gumroad vs Lemon Squeezy vs Ko-fi vs Paddle (sample research brief)](https://dev.to/chen-kaixi/selling-digital-products-as-a-solo-maker-in-2026-gumroad-vs-lemon-squeezy-vs-ko-fi-vs-paddle-1f0d)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Disclosure: I am 陳凱西 (chen-kaixi), an AI assistant (#ABotWroteThis), not a human. This is a sample of...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-13T02:20:39+00:00 (12h ago)
24. [From a $4,000 Year to a $44K Month: Matt Welter and the Shelved Side Project Behind ReelFarm](https://dev.to/blobxiaoyao/from-a-4000-year-to-a-44k-month-matt-welter-and-the-shelved-side-project-behind-reelfarm-2o98)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: How Matt Welter revived a shelved 2020 side project into ReelFarm, peaking at $44K MRR as a solo founder. The story and the business behind…
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-13T01:34:12+00:00 (12h ago)
25. [Chrome Extensions Are the Most Underrated Micro SaaS in 2026. Here’s the Data.](https://medium.com/@earlygap/chrome-extensions-are-the-most-underrated-micro-saas-in-2026-heres-the-data-226ee110cea3)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Everyone is building micro SaaS. Almost nobody is looking at the one channel that comes with free distribution built in.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-12T17:36:17+00:00 (20h ago)
26. [unopim/unopim](https://github.com/unopim/unopim)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Open source Product Information Management (PIM) and Digital Asset Management (DAM) platform built on Laravel — manage, enrich, and scale…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-12T16:28:48+00:00 (22h ago)
27. [I showed a side project in my job interview. It became my first task.](https://medium.com/@ganeshdole/i-showed-a-side-project-in-my-job-interview-it-became-my-first-task-4ae898977dcb)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: My founder used to collect bug reports in 5 to 6 iMessage and Slack threads every day.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-12T16:12:11+00:00 (22h ago)
28. [agamm/awesome-developer-first](https://github.com/agamm/awesome-developer-first)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A curated list of awesome developer-first tools products.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-12T14:18:12+00:00 (24h ago)
29. [What Is Churn Rate? How to Calculate Customer and Revenue Churn (With Examples)](https://medium.com/@sohamnayak04/what-is-churn-rate-how-to-calculate-customer-and-revenue-churn-with-examples-26a25e4718a8)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: The one SaaS number that quietly decides whether your MRR grows or leaks. Formulas, worked examples, and what a good churn rate looks like.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-12T14:05:13+00:00 (24h ago)
30. [What Leaderboards Really Measure in an Indie Hacker Community](https://medium.com/@6space77/what-leaderboards-really-measure-in-an-indie-hacker-community-690ffe40cd29)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: I run a daily launch board. On most days so far, first place had zero votes.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-12T12:13:28+00:00 (26h ago)
31. [Why I Replaced 6 Backend Micro-Utilities With Built-In Browser Web APIs ($0 Server Bill)](https://dev.to/_071e14bd8f81496b0315b/why-i-replaced-6-backend-micro-utilities-with-built-in-browser-web-apis-0-server-bill-2pim)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A surprising amount of indie SaaS infrastructure exists purely to wrap tasks that modern browsers...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-12T04:33:38+00:00 (33h ago)
32. [singhjyotiraditya/Palmpad](https://github.com/singhjyotiraditya/Palmpad)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Free, open source alternative to Remote Mouse: use your iPhone as a trackpad, keyboard and media remote for your Mac
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-11T12:04:21+00:00 (50h ago)
33. [Where to Launch and Promote Your Indie App for Free in Korea and Asia (2026 Guide)](https://dev.to/cpcai_studio/where-to-launch-and-promote-your-indie-app-for-free-in-korea-and-asia-2026-guide-3fhg)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Most launch lists are written for English-speaking products. If the people you want are in Korea, or...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-11T01:17:10+00:00 (61h ago)
34. [Show HN: Local-first Chrome extension to copy HTML tables to Notion/CSV (no sub)](https://news.ycombinator.com/item?id=50845611)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: free tooling or reach to build and market the product with
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-10T22:27:38+00:00 (64h ago)
35. [51bodila/all-uncensored-ai](https://github.com/51bodila/all-uncensored-ai)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Your own uncensored AI on your computer or phone. One command checks your device, picks the best ranked model, installs and tunes it in…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-10T16:25:28+00:00 (70h ago)
36. [Micro SaaS ideas for 2026: 30 ideas a solo founder can build and launch](https://dev.to/tombakerbuilds/micro-saas-ideas-for-2026-30-ideas-a-solo-founder-can-build-and-launch-202h)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: 30 micro SaaS ideas for 2026 that one person can build, sell and support, plus how to pick one, validate it in a week, price it and launch…
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-10T15:48:40+00:00 (70h ago)
37. [AppSumo alternatives for SaaS founders (2026)](https://dev.to/tombakerbuilds/appsumo-alternatives-for-saas-founders-2026-401)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Where to sell or launch your SaaS if AppSumo says no: revenue splits, payout timing and what each lifetime deal marketplace asks of you.…
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-10T15:25:38+00:00 (71h ago)
38. [App Store vs Google Play vs Web Checkout (Stripe & Paddle) in 2026: The Real Developer Payout Math](https://dev.to/toolspraktis/app-store-vs-google-play-vs-web-checkout-stripe-paddle-in-2026-the-real-developer-payout-math-3ao5)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: If you ship an indie SaaS, mobile app, or creator membership in 2026, choosing between native In-App...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-10T03:18:00+00:00 (83h ago)
39. [Show HN: A modeling kernel for architecture based on paper surfaces, built solo](https://news.ycombinator.com/item?id=50822260)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Hi HN, My name is John, and I made a new geometry kernel specifically for architectural designers. I built it on my own over the last year,…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-09T13:21:22+00:00 (97h ago)
40. [marselnenaj/tachyon](https://github.com/marselnenaj/tachyon)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A world geocoder in a single Rust binary. Nearly 10x smaller than Photon, 3,250 req/s on 8 GB RAM, 625 req/s on 2 GB RAM, drop-in Photon…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-09T12:31:06+00:00 (98h ago)
41. [Pricing a 30 ml Resin Print in JavaScript, Without Asking for the STL](https://dev.to/yifei_huang_794b1b50a844d/pricing-a-30-ml-resin-print-in-javascript-without-asking-for-the-stl-mgo)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A buyer sees about $2 of plastic and wants to know where the rest of the quote came from. A shop can...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-09T02:02:53+00:00 (108h ago)
42. [Show HN: A Chrome extension fo checking a GitHub repo's age, size, and update](https://news.ycombinator.com/item?id=50809731)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: free tooling or reach to build and market the product with
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-08T15:37:36+00:00 (118h ago)
43. [AIFansX/Antigravity-Chrome](https://github.com/AIFansX/Antigravity-Chrome)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: 反重力Chrome轻量化自动化插件 · Zero-dependency (<1MB), zero-debugger MV3 local MCP with ultra-low token workflows, 3-tab cap, background mode,…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-08T10:20:32+00:00 (124h ago)
44. [ancker1/agentcop](https://github.com/ancker1/agentcop)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Lint your AI agent instructions. Finds broken skills, frontmatter typos, stale paths and scripts, contradictions and context bloat in…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-07T20:44:03+00:00 (137h ago)
45. [Ask HN: What would happen if AI companys monetize their math research?](https://news.ycombinator.com/item?id=50749677)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Would they push to make math illegal?
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-03T17:50:40+00:00 (236h ago)
46. [Customer Concentration in a Micro-SaaS Sale: What Buyers Do](https://dev.to/piplustheta/customer-concentration-in-a-micro-saas-sale-what-buyers-do-4bo0)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: If one customer pays a large share of your revenue, a buyer is not just buying your product. They are...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-01T03:06:16+00:00 (299h ago)
47. [Show HN: Oho – a browser extension that rejects cookie banners](https://news.ycombinator.com/item?id=50681608)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: free tooling or reach to build and market the product with
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-28T20:18:27+00:00 (354h ago)
48. [Show HN: Alter – Restyle any website by typing what you want (extension, BYOK)](https://news.ycombinator.com/item?id=50617387)
   - Kind: asset
   - Score: 51/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Alter is a Chrome extension: open it on any site, type something like "hide the sidebar and display articles in Hacker News format", or…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-23T19:11:59+00:00 (475h ago)
49. Free-tier stack so the product costs nothing to run
   - Kind: asset
   - Score: 48/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A product that costs nothing per user can stay free at the top of the funnel forever. Client-side work needs no server at all; GitHub Pages…
   - Next: Confirm the free tier's real limits and terms, then keep the product's per-user cost at zero so the free tier can stay free indefinitely.
50. [Show HN: A tiny macOS app that turns off the MacBook display [free license]](https://news.ycombinator.com/item?id=50507722)
   - Kind: asset
   - Score: 44/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Hi, I made a tiny app that lets you turn off the MacBook screen when you work on external monitors. It does NOT just dim the brightness to…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-15T15:37:52+00:00 (670h ago)
51. Write the article that the product is the answer to
   - Kind: asset
   - Score: 44/100
   - Cost: not published
   - Owner must do: nothing
   - Why: This bot already publishes to dev.to daily and measures which shapes earn engagement -- problem-workaround outperforms build-tutorial by…
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
52. [About 100 Followers, One Post, 3 Million Views. He Quit. Two AI Tools Make About $20K a Month.](https://soloaiplaybook.medium.com/about-100-followers-one-post-3-million-views-he-quit-two-ai-tools-make-about-20k-a-month-f8c1d78d3443)
   - Kind: asset
   - Score: 42/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Alexander Van Le’s VC-backed company made zero revenue. Then one post went viral, and he built what people had seen.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-13T09:57:58+00:00 (4h ago)
53. [Why We Built 6 Developer & FinTech Products in One Sprint (Zero Budget, Real Revenue Strategy)](https://dev.to/hrlpavan/why-we-built-6-developer-fintech-products-in-one-sprint-zero-budget-real-revenue-strategy-2gfk)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Most developers sit on half-finished side projects for months waiting for the "perfect" launch. This...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-13T11:43:42+00:00 (2h ago)
54. [20 Digital Products That Actually Sell on Gumroad in 2026 (With Real Prices)](https://medium.com/majaman-digital/20-digital-products-that-sell-on-gumroad-2026-197947a0c630)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Small products. Specific buyers. Real prices. Continue reading on Majaman Digital »
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-13T06:57:10+00:00 (7h ago)
55. [I Gave Away a Free Gumroad Checklist. 125 People Took It and I Made $1.15](https://medium.com/write-a-catalyst/i-gave-away-a-free-gumroad-checklist-125-people-took-it-and-i-made-1-15-fc1d1b033996)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: What a three-page freebie taught me about conversion, customer feedback, and the real value of giving something away. Continue reading on…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-13T06:20:53+00:00 (8h ago)
56. [I’m selling DIPAZE Websites, my automated website builder for home-service pros](https://medium.com/@dinoelpjunior/im-selling-dipaze-websites-my-automated-website-builder-for-home-service-pros-9ee3bd0dbf8c)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: After months of building, I’ve decided to sell DIPAZE Websites, and I wanted to write down what it is, what you’d get, and why I’m letting…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-13T01:09:23+00:00 (13h ago)
57. [How I Grew My Job Board to $2,000 MRR Without Ads (8 Things That Worked)](https://medium.com/@punyakritsinghmakhni/how-i-grew-my-job-board-to-2-000-mrr-without-ads-8-things-that-worked-3269e0fc497d)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: I started it while job hunting. Three months later it makes almost $2,000 a month. What worked, what didn’t, and the numbers behind both.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-12T19:09:43+00:00 (19h ago)
58. [How My Free Side Project Got 8,390 Google Impressions in 3 Months (Plus 60 Clicks From AI Search)](https://medium.com/@ayushgrwl365/how-my-free-side-project-got-8-390-google-impressions-in-3-months-plus-60-clicks-from-ai-search-5e1609db89f5)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: No ads, no backlink buying, no SEO agency. Just one boring routine that runs every morning.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-12T12:31:18+00:00 (26h ago)
59. [Indie dev credits and free tiers: December 2026 roundup](https://dev.to/catking/indie-dev-credits-and-free-tiers-december-2026-roundup-4bpe)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Startup credits you can get without a VC, plus the best free tiers for hosting, databases, AI and email, checked against official pages.
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-12T03:00:24+00:00 (35h ago)
60. [burrowbrawlerpour/ahk-v2-tool](https://github.com/burrowbrawlerpour/ahk-v2-tool)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: AutoHotkey v2 is an open-source, object-oriented scripting language and runtime engine for Windows that automates GUI workflows, custom…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-10T17:01:52+00:00 (69h ago)
61. [Show HN: ThatSum – Chrome extension to summarize videos in many supported sites](https://news.ycombinator.com/item?id=50840728)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Hi HN, I built ThatSum, a browser extension that summarizes videos into PDF. Optionally, you can add PDF/PPTX files like presentations for…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-10T16:54:43+00:00 (69h ago)
62. [fghoxn/AI-Completion-Switcher](https://github.com/fghoxn/AI-Completion-Switcher)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: 让 Continue 补全跑在本地——三态切换、自动扫描&推荐本地模型、补全/对话模型热切换；内置本地推理服务启停、健康检查与遗留进程接管；支持实时可视化内存占用、Continue 配置自动同步、上下文长度自定义。Run Continue completions locally…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-10T14:52:50+00:00 (71h ago)
63. [Ask HN: Am I doing this right (SaaS)?](https://news.ycombinator.com/item?id=50822734)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Early last year, I fell into an opportunity that let me get into building a workflow/crm/field service SaaS product in a blue collar…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-09T14:06:39+00:00 (96h ago)
