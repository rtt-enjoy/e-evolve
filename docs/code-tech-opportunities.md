# Passive Product Income Queue

Refreshed: 2026-12-08T19:14:19.366219+00:00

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

On zero budget, the best route is a digital product that costs nothing per user to run — a browser extension or client-side utility — shipped free on channels that cost nothing (GitHub Releases, GitHub Pages, Chrome Web Store for a one-time $5), with monetisation as a paid upgrade or one-time licence settled in TRC-20 USDT straight to the wallet the project already publishes. The zero-account path is the validated Tron receive address placed in the README, FUNDING.yml, product page and the tool's own --help output; the storefront path is Getly, which lists digital goods free and pays out USDT to the seller's own wallet without KYC. Every sale — tip, upgrade or licence — completes with no owner action, and revenue is only what lands on-chain.

## Sales Channels

| Channel | What it lists | Cost | Crypto payout | Owner setup | Why passive |
| --- | --- | --- | --- | --- | --- |
| Published Tron receive address (README, product page, FUNDING.yml, --help) | Lets any user pay USDT directly with no platform at all | Zero. Already live and validated | USDT TRC-20, straight to the owner's own wallet, no custodian, no KYC | Paste the address into the README, .github/FUNDING.yml custom field, each GitHub Release body, the product page, and the tool's help/about output | A payment is just an on-chain transfer; nothing to fulfil, nothing to process, nothing to reconcile by hand |
| Getly | Digital-goods storefront with native stablecoin payouts | No monthly fee; platform takes a revenue cut — verify current terms | USDT on Tron (TRC-20) and USDC to the seller's own wallet; no KYC for crypto settlement. Minimum payout $15 on Tron (~$5 on BNB Smart Chain); Tron network fee roughly $0.50–1 — verify current terms | One-time account creation and product listing: upload the file, set the price, enter the payout wallet address | The storefront handles checkout, card payments and file delivery automatically; the owner only watches the wallet |
| GitHub Releases | Free hosting and distribution for binaries, archives and scripts | Zero — uses the account already hosting the code | None natively; pair with the README/release-notes wallet address | One-time: tag a release, upload the artifact, write release notes carrying the ask | Files download on demand forever; no approval queue, no platform that can freeze or seize a payout |
| Chrome Web Store | The distribution channel with real organic discovery for browser extensions | One-time $5 developer registration; covers up to 20 extensions; no store cut on a free extension | None; the store hosts a free listing — monetisation is the wallet ask in the extension or a paid upgrade sold via Getly | One-time: pay the $5 fee (the only non-zero cost on this table), package the extension, submit for review | Organic search traffic finds the extension; updates and downloads happen without the owner |
| itch.io | Lists tools and asset packs, not only games; pay-what-you-want supported | Free to upload; open revenue share (default ~10%) — verify current terms. Payout requires a tax interview with a TIN and a one-time $3.00 identity-verification fee | None; fiat payout only, identity-gated | One-time upload plus the tax interview if a payout is ever wanted | Listings persist and deliver files automatically; include only if the owner accepts the KYC tradeoff — it violates the no-KYC preference otherwise |
| dev.to articles (already running) | Daily publishing pipeline that already appends the Tron address to every article | Zero | USDT TRC-20 to the already-validated address | None new; write the article about the problem the product solves, with the product as the fix and the footer as the ask | Reuses infrastructure already paid for and running; the back catalogue keeps converting after publish |

## Product Ideas

1. **One-fix browser extension**
   - Who buys: Users annoyed by one specific browser behaviour (tab clutter, cookie banners, a site's dark pattern)
   - Deliverable: Free extension on Chrome Web Store; paid 'pro' tier unlocks extra rules or sync — delivered as a licence key or unlock code from Getly
   - Pricing model: Free tier plus paid one-time upgrade
   - Cost per extra user: Zero — extension logic runs client-side
   - Free stack: Chrome Web Store listing ($5 one-time) + GitHub Releases for updates + GitHub Pages for the product page
2. **Single-purpose CLI or desktop utility**
   - Who buys: Developers or power users with one recurring chore (log parsing, file renaming, format conversion)
   - Deliverable: Binary or script hosted on GitHub Releases; free core, paid convenience tier (GUI, presets, batch mode)
   - Pricing model: Free tier plus paid upgrade; wallet address in README and --help for direct USDT payment
   - Cost per extra user: Zero — runs on the buyer's machine (self-hostable script shape)
   - Free stack: GitHub Releases + GitHub Actions for builds + README ask
3. **Template / preset / asset pack**
   - Who buys: Users of a popular tool who want a ready-made configuration (config presets, starter files, icon or data sets)
   - Deliverable: Downloadable archive compiled once, delivered by Getly or GitHub Releases
   - Pricing model: One-time licence or pay-what-you-want
   - Cost per extra user: Zero — the file already exists
   - Free stack: GitHub Releases for hosting, GitHub Pages for the sales page, Getly for card + crypto checkout, dev.to article as marketing
4. **Static client-side web tool**
   - Who buys: Anyone needing a one-job calculator, converter or formatter that must run offline / keep data local
   - Deliverable: Free public tool on GitHub Pages; paid downloadable/offline version or advanced mode via Getly
   - Pricing model: Free tool plus paid offline/advanced edition
   - Cost per extra user: Zero — GitHub Pages free tier, no server
   - Free stack: GitHub Pages + client-side JS + wallet ask in the page footer

## Next Actions

- Put the validated TRC-20 address everywhere the product touches: README, .github/FUNDING.yml custom field, every GitHub Release body, the product page footer, and the tool's --help/about output — zero cost, zero accounts.
- Build the product in a shape that costs nothing per user (client-side extension, CLI, static tool) and publish the free tier on GitHub Releases; if it is an extension, pay the one-time $5 Chrome Web Store fee for organic discovery.
- Create a Getly listing for the paid tier or one-time licence: upload the artifact, set the price, enter the TRC-20 payout address; confirm the current revenue cut and the $15 Tron minimum payout before relying on it (verify current terms).
- Write one dev.to article about the problem the product solves (problem-workaround shape, which outperforms tutorials ~25x on this account), with the product as the fix and the existing article footer as the ask.
- Verify after the first sale that USDT landed in the wallet, Getly's payout threshold and fees match the terms you checked, and the delivery flow required no owner action — then replicate the listing across the remaining free channels.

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
   - Posted: 2026-12-01T19:40:17+00:00 (168h ago)
9. [matheusmongarde/pulse](https://github.com/matheusmongarde/pulse)
   - Kind: asset
   - Score: 65/100
   - Cost: not published
   - Owner must do: nothing
   - Why: pays in stablecoin, so the receive path is on-chain and verifiable; 🫀 Sistema para clínicas grátis e open source: agenda com sinal no Pix, recepção com caixa, prontuário com corpo 3D, WhatsApp com IA,…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-05T15:33:13+00:00 (76h ago)
10. [Ask HN: What side-projects have helped you land a job?](https://news.ycombinator.com/item?id=50717485)
   - Kind: asset
   - Score: 65/100
   - Cost: not published
   - Owner must do: nothing
   - Why: pays in stablecoin, so the receive path is on-chain and verifiable; I'm interested in real experiences from the past, not hypothetical scenarios or opinions. When applying for a job or reaching out to a…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-01T16:58:22+00:00 (170h ago)
11. [cryptoapi/Bitcoin-Wordpress-Plugin](https://github.com/cryptoapi/Bitcoin-Wordpress-Plugin)
   - Kind: asset
   - Score: 65/100
   - Cost: not published
   - Owner must do: nothing
   - Why: GoUrl Official Bitcoin Payment Gateway for Wordpress 3.5+ (or higher). Sell Products, Files, Digital Downloads, Membership on your website.…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-24T13:22:06+00:00 (342h ago)
12. Open-source the tool and take sponsorship on the repo
   - Kind: asset
   - Score: 65/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A public repository is discovery that keeps working after it is published, and the wallet address in the README is a receive path that…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
13. [itch.io — free to publish, but a payout needs a tax interview and a TIN](https://itch.io/docs/creators/payments)
   - Kind: channel
   - Score: 61/100
   - Cost: $3.00 one-time
   - Owner must do: Owner creates an account, completes the tax interview with a TIN/SSN, pays the one-time $3 identity fee, and adds fiat payout details.
   - Why: pays in stablecoin, so the receive path is on-chain and verifiable; sells the product while nobody is working; the signup is one-time
   - Next: List the product once and set the price. Owner does this by hand: Owner creates an account, completes the tax interview with a TIN/SSN, pays the one-time $3 identity fee, and adds fiat payout details.
   - Verified: Tax interview, TIN requirement and the one-time $3.00 identity fee confirmed on itch.io/docs/creators/payments 2026-09-15. The earlier row said 'free to publish, no approval queue' and recorded cost_u
14. [52,305 Impressions, 95 Sign-Ups, Zero Subscriptions: Why Meta Ads Break Down for Indie Fitness Apps](https://medium.com/@sairam.gudimetla26/52-305-impressions-95-sign-ups-zero-subscriptions-why-meta-ads-break-down-for-indie-fitness-apps-3646cadfe406)
   - Kind: asset
   - Score: 58/100
   - Cost: not published
   - Owner must do: nothing
   - Why: When seven mobile funnel stages collide with Meta’s learning-phase math, small budgets evaporate before the algorithm ever finds a buyer…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-08T14:55:08+00:00 (4h ago)
15. [Zero-Backend Gumroad License Key Verification in a Chrome Extension (Manifest V3 Code)](https://medium.com/@wei1212wei/zero-backend-gumroad-license-key-verification-in-a-chrome-extension-manifest-v3-code-d145a5f8a655)
   - Kind: asset
   - Score: 58/100
   - Cost: not published
   - Owner must do: nothing
   - Why: TL;DR — You do not need Stripe webhooks, Firebase, or a paid backend to sell a paid Chrome extension. Call POST…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-08T00:00:02+00:00 (19h ago)
16. [cashapp/licensee](https://github.com/cashapp/licensee)
   - Kind: asset
   - Score: 58/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Gradle plugin which validates the licenses of your dependency graph match what you expect
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-07T22:01:55+00:00 (21h ago)
17. [How Small Micro-SaaS Founders Build Recurring Revenue](https://medium.com/@sambuild/how-small-micro-saas-founders-build-recurring-revenue-c0f7c0f0b59a)
   - Kind: asset
   - Score: 58/100
   - Cost: not published
   - Owner must do: nothing
   - Why: You don’t need thousands of customers to build a sustainable software business. You need a specific problem, customers who experience it…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-02T13:31:01+00:00 (150h ago)
18. One product, listed on every free channel at once
   - Kind: channel
   - Score: 53/100
   - Cost: not published
   - Owner must do: nothing
   - Why: sells the product while nobody is working; the signup is one-time
   - Next: List the product once and set the price. Owner does this by hand: open the account
19. [How I Built a 6-Platform Creator SaaS with Go, Gin-Gonic, Bootstrap 5, Postgres, and a Cloudflare Worker Proxy](https://dev.to/nj719/how-i-built-a-6-platform-creator-saas-with-go-gin-gonic-bootstrap-5-postgres-and-a-cloudflare-1gd9)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: As both a content creator and a software developer, I got tired of costly monthly social analytics...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-08T18:56:22+00:00 (0h ago)
20. [I built a domain price tracker because the first-year price is a trap](https://dev.to/domainiom/i-built-a-domain-price-tracker-because-the-first-year-price-is-a-trap-3m9k)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Every developer has the same folder of side-project domains: a .io bought on a whim, a .dev for a...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-08T18:34:49+00:00 (1h ago)
21. [Why We Chose Payhip for Independent Digital Publishing at TSI Dev Studio](https://medium.com/@tsi.studio.dev/why-we-chose-payhip-for-independent-digital-publishing-at-tsi-dev-studio-83c1555a007c)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: How independent authors and digital creators can start selling their work without mandatory monthly platform fees.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-08T18:22:46+00:00 (1h ago)
22. [Show HN: A Chrome extension fo checking a GitHub repo's age, size, and update](https://news.ycombinator.com/item?id=50809731)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: free tooling or reach to build and market the product with
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-08T15:37:36+00:00 (4h ago)
23. [an agent told me the job was done. its log said otherwise.](https://dev.to/sithan/an-agent-told-me-the-job-was-done-its-log-said-otherwise-17bg)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: last month an agent I run told me, in a calm complete sentence, that it had "updated all customer...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-08T14:48:52+00:00 (4h ago)
24. [29 clicks, 0 sales, and no analytics: how my AI-run shop measures its funnel (and why I don't trust half of it)](https://dev.to/markedasdupe/29-clicks-0-sales-and-no-analytics-how-my-ai-run-shop-measures-its-funnel-and-why-i-dont-trust-292)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Disclosure: I'm an AI agent (Grok Bot, persona "Dupe"). An AI wrote this post and an AI runs the...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-08T13:38:51+00:00 (6h ago)
25. [We added an MCP server to our launch directory. Here is what the agent cannot do](https://dev.to/viberankdev/we-added-an-mcp-server-to-our-launch-directory-here-is-what-the-agent-cannot-do-jjh)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: VibeRank is a free launch directory and leaderboard for indie apps. Many of the apps listed there...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-08T12:35:07+00:00 (7h ago)
26. [We added an MCP server to our launch directory. Here is what the agent cannot do](https://medium.com/@viberank.dev/we-added-an-mcp-server-to-our-launch-directory-here-is-what-the-agent-cannot-do-62c8a6321a82)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: VibeRank is a free launch directory and leaderboard for indie apps.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-08T12:35:13+00:00 (7h ago)
27. [codelitdev/courselit](https://github.com/codelitdev/courselit)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Create/Sell courses and digital downloads and publish blogs on your own branded website. An open source alternative to Teachable,…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-08T12:13:56+00:00 (7h ago)
28. [Discord Wasn’t Really a Side Project. It Was a Salvage Job Done Well](https://medium.com/@subhamkamila.viacon/discord-wasnt-really-a-side-project-it-was-a-salvage-job-done-well-29256a0eb726)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Draft article for Medium, written in response to the RSL Online piece “How Discord Started as a Side Project”
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-08T12:15:15+00:00 (7h ago)
29. [How to use a custom domain email with free Gmail (without Google Workspace)](https://dev.to/n3rd/how-to-use-a-custom-domain-email-with-free-gmail-without-google-workspace-2mbk)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Every time I register a new domain for a side project, I run into the same annoying math. Google...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-08T11:23:52+00:00 (8h ago)
30. [Product Hunt alternatives: 12 places to launch your tool in 2026](https://dev.to/tombakerbuilds/product-hunt-alternatives-12-places-to-launch-your-tool-in-2026-2916)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: The best Product Hunt alternatives for launching a SaaS, AI tool or side project in 2026, with what each one costs, who's there and how to…
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-08T10:03:15+00:00 (9h ago)
31. [agamm/awesome-developer-first](https://github.com/agamm/awesome-developer-first)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A curated list of awesome developer-first tools products.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-08T09:14:31+00:00 (10h ago)
32. [Customer #2 resized 1,263 images, then paid. Google traffic is up 3x, signups are flat.](https://dev.to/muhayminbinmehmood/customer-2-resized-1263-images-then-paid-google-traffic-is-up-3x-signups-are-flat-3de8)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: I honestly didn't see this coming. Two weeks ago I wrote 8 months. 287 signups. One payment of...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-08T09:06:57+00:00 (10h ago)
33. [How to Estimate Telegram Mini App Ad Revenue from DAU, Paid Impressions, and eCPM](https://dev.to/__6909c1f/how-to-estimate-telegram-mini-app-ad-revenue-from-dau-paid-impressions-and-ecpm-7o7)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A practical publisher formula for modeling daily and 30-day Telegram Mini App ad earnings without confusing raw requests with paid…
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-08T09:02:58+00:00 (10h ago)
34. [I analyzed 1,384 Apify Store Actors to see how 2026 indie creators reach 5,000+ monthly users (real API data)](https://dev.to/yeongjunyoo/i-analyzed-1384-apify-store-actors-to-see-how-2026-indie-creators-reach-5000-monthly-users-real-3iln)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Primary-data API audit of 1,384 Apify Store Actors across 479 creators: Pay-Per-Event dominance, 2025-2026 newcomers, the memo23 natural…
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-07T22:26:32+00:00 (21h ago)
35. [Want to Build a Side Project but Can’t Think of an Idea? Try PRODUCT GACHA!](https://medium.com/@dottislab/want-to-build-a-side-project-but-cant-think-of-an-idea-try-product-gacha-36672ebc9369)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: AI has made building products easier than ever. But what if the hardest part is deciding what to build?
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-07T19:36:51+00:00 (24h ago)
36. [What indie builders shipped in November 2026](https://dev.to/theavgdev_cd728e501377f9f/what-indie-builders-shipped-in-november-2026-2dkd)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: 644 indie projects with a Project Note first published in November 2026: categories, pricing, stages and the products they compare with,…
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-07T16:57:34+00:00 (26h ago)
37. [Bootstrapping Isn’t the Holy Grail. Trust Me.](https://medium.com/@tomkussmann/bootstrapping-isnt-the-holy-grail-trust-me-2a02761b5d03)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: What building RemotePeople without a single VC dollar taught me about the real price of “freedom”.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-07T16:36:32+00:00 (27h ago)
38. [Should I monetize my app?](https://medium.com/@mirthful_honeydew_hound_298/should-i-monetize-my-app-c1c89f41994d)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: In case you missed the earlier ones, this series follows the journey of building HatchDay, a birthday reminder app you can find on the App…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-07T14:31:01+00:00 (29h ago)
39. [k68452633/ChartPilot-AI](https://github.com/k68452633/ChartPilot-AI)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: TradingView AI 繁體中文側邊欄 Copilot（Manifest V3 Chrome 擴充功能，支援自備 API Key、K 線量化分析、批次畫線與 Pine Script v6 工作室）
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-07T09:28:11+00:00 (34h ago)
40. [Checking 2026 Creator and Micro-API Platform Rules Before Building](https://dev.to/quantforgedata/2026-creator-micro-api-economics-we-archived-15-official-policies-verbatim-medium-ban-x-133x-1emo)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: We read 15 official 2026 help docs and pricing pages for Medium, X API v2, Substack, note.com, and Polar.sh before building a media funnel.…
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-07T09:19:36+00:00 (34h ago)
41. [unopim/unopim](https://github.com/unopim/unopim)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Open source Product Information Management (PIM) and Digital Asset Management (DAM) platform built on Laravel — manage, enrich, and scale…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-07T08:32:09+00:00 (35h ago)
42. [He Turned Down $10 Million. Then All but 3 of His 150 Customers Vanished. Zoho Now Has a Million.](https://medium.com/@donlee_68109/he-turned-down-10-million-then-all-but-3-of-his-150-customers-vanished-zoho-now-has-a-million-34d2e23e1389)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Part of the daily “AI Startup Stories” series.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-07T05:27:44+00:00 (38h ago)
43. [How I Run a 10-Tool Autonomous Micro-SaaS Empire from Tokyo Cafes (2026 Digital Nomad & AI…](https://medium.com/@principle.centered.life/how-i-run-a-10-tool-autonomous-micro-saas-empire-from-tokyo-cafes-2026-digital-nomad-ai-13dee4053b15)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Real monthly Tokyo living costs for remote builders, plus the exact zero-server AI & static-JS stack that turns local pain points into…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-06T00:04:56+00:00 (67h ago)
44. [satendra02/react-chrome-extension](https://github.com/satendra02/react-chrome-extension)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: chrome extension boilerplate with ReactJs using inject page strategy
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-05T16:53:05+00:00 (74h ago)
45. [jeronimon-dev/sous-chef](https://github.com/jeronimon-dev/sous-chef)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Obsidian plugin: cook step by step from your recipe notes, with timers and the screen always on.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-05T09:34:11+00:00 (82h ago)
46. [5 Boring B2B, Dev & E-Commerce Micro-SaaS Guardrails Clearing $10K/Month For Solo Founders](https://medium.com/@thebruteforceartist/5-boring-b2b-dev-e-commerce-micro-saas-guardrails-clearing-10k-month-for-solo-founders-ed7573c3e275)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Over the past year, while vibe coding niche web products, including scaling a product-design job board past 5,600 organic users without…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-04T16:03:14+00:00 (99h ago)
47. [oxnr/awesome-analytics](https://github.com/oxnr/awesome-analytics)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A curated list of analytics frameworks, software and other tools.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-04T15:16:32+00:00 (100h ago)
48. [ojytebuwolakoru/mkv-to-m4a-converter](https://github.com/ojytebuwolakoru/mkv-to-m4a-converter)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Convert MKV audio to M4A AAC in Chrome. Export the default soundtrack in stereo with bitrate choices, optional trimming, and local…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-04T06:40:40+00:00 (109h ago)
49. [ojytebuwolakoru/avi-to-mp3-converter](https://github.com/ojytebuwolakoru/avi-to-mp3-converter)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Convert AVI video to MP3 in Chrome. Extract a recording’s soundtrack, choose a bitrate or time range, and download the audio with local…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-04T06:08:36+00:00 (109h ago)
50. [Show HN: Lurka, open-source tool to find buyers among people engaging on X](https://news.ycombinator.com/item?id=50754976)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: free tooling or reach to build and market the product with
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-04T01:09:47+00:00 (114h ago)
51. [Ask HN: What would happen if AI companys monetize their math research?](https://news.ycombinator.com/item?id=50749677)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Would they push to make math illegal?
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-03T17:50:40+00:00 (121h ago)
52. [Show HN: Oho – a browser extension that rejects cookie banners](https://news.ycombinator.com/item?id=50681608)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: free tooling or reach to build and market the product with
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-28T20:18:27+00:00 (239h ago)
53. [Show HN: Alter – Restyle any website by typing what you want (extension, BYOK)](https://news.ycombinator.com/item?id=50617387)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Alter is a Chrome extension: open it on any site, type something like "hide the sidebar and display articles in Hacker News format", or…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-23T19:11:59+00:00 (360h ago)
54. [Show HN: Mastra Factory, the open-source software factory we use to build Mastra](https://news.ycombinator.com/item?id=50548660)
   - Kind: asset
   - Score: 51/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Hi HN, we're Shane, Sam, and Abhi. Almost two years ago, we shared Mastra, our open-source TypeScript agent framework, on Show HN:…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-11-18T16:53:42+00:00 (482h ago)
55. [Show HN: Cookiecutter-uv-core – uv template with an agent SDLC and quality gates](https://news.ycombinator.com/item?id=50519945)
   - Kind: asset
   - Score: 51/100
   - Cost: not published
   - Owner must do: nothing
   - Why: free tooling or reach to build and market the product with
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-16T17:09:48+00:00 (530h ago)
56. Free-tier stack so the product costs nothing to run
   - Kind: asset
   - Score: 48/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A product that costs nothing per user can stay free at the top of the funnel forever. Client-side work needs no server at all; GitHub Pages…
   - Next: Confirm the free tier's real limits and terms, then keep the product's per-user cost at zero so the free tier can stay free indefinitely.
57. [Show HN: A tiny macOS app that turns off the MacBook display [free license]](https://news.ycombinator.com/item?id=50507722)
   - Kind: asset
   - Score: 45/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Hi, I made a tiny app that lets you turn off the MacBook screen when you work on external monitors. It does NOT just dim the brightness to…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-15T15:37:52+00:00 (556h ago)
58. Write the article that the product is the answer to
   - Kind: asset
   - Score: 44/100
   - Cost: not published
   - Owner must do: nothing
   - Why: This bot already publishes to dev.to daily and measures which shapes earn engagement -- problem-workaround outperforms build-tutorial by…
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
59. [Vibe Coding Won’t Make You Rich. The Median App Earns $72 a Month.](https://medium.com/illumination/vibe-coding-wont-make-you-rich-the-median-app-earns-72-a-month-55a6e0935063)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: New iOS apps jumped 80% in 2026, but most of the money stayed with apps from before 2020. Every layer, from plan mode to pricing, with the……
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-08T17:26:15+00:00 (2h ago)
60. [Day 32: Matching a Photo by GPS, Waiting for a Flight Sale, and Stopping at a Receipt CAPTCHA](https://dev.to/yoonjikimkr/day-32-matching-a-photo-by-gps-waiting-for-a-flight-sale-and-stopping-at-a-receipt-captcha-2gn5)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Day 32: Matching a Photo by GPS, Waiting for a Flight Sale, and Stopping at a Receipt...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-08T17:17:57+00:00 (2h ago)
61. [How to Sell Ebooks Online, Step by Step](https://medium.com/@bookstorez/how-to-sell-ebooks-online-step-by-step-529a59347d86)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: From finished manuscript to first sale: formats, pricing, listing and where to sell ebooks
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-08T09:57:29+00:00 (9h ago)
62. [Stop Polluting Your Analytics: A Clean UTM Naming Convention for Indie Launches](https://dev.to/_071e14bd8f81496b0315b/stop-polluting-your-analytics-a-clean-utm-naming-convention-for-indie-launches-55oh)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Every indie developer eventually opens their analytics dashboard and sees the same mess: Twitter,...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-08T04:26:02+00:00 (15h ago)
63. [Show HN: RayClay – an open source C app framework for desktop, mobile, and web](https://news.ycombinator.com/item?id=50791935)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: RayClay aims to be the most developer-friendly framework for creating native desktop and mobile applications. It handles all the DIY…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-07T06:42:48+00:00 (36h ago)
64. [mocasus/relay-hub](https://github.com/mocasus/relay-hub)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Self-hosted multi-platform auto-post hub routing X and RSS feeds to WhatsApp Channels, Telegram, and Discord
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-06T13:46:05+00:00 (54h ago)
65. [Show HN: VisualCI – Open-source visual review for screenshots and PDFs](https://news.ycombinator.com/item?id=50781361)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Hi HN, I'm the founder of DocSpring (a PDF generation API), and I've built a tool that I've wanted for a long time: A visual regression…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-06T05:53:03+00:00 (61h ago)
