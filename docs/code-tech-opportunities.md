# Passive Product Income Queue

Refreshed: 2026-12-01T00:39:24.255989+00:00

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

The zero-budget, no-KYC route to passive product income is: build once, host on infrastructure already owned (GitHub Releases/Pages), and take money through the validated Tron receive address already appended to every dev.to article — placed in the README, FUNDING.yml, product page, and inside the tool itself (--help/docs footer). For storefront discovery, Getly is the standout: digital goods, no monthly fee, crypto payouts settle USDT on Tron directly to the seller's own wallet with no KYC (minimum payout $15 on Tron, verify current terms), matching the existing address and network exactly. The only non-zero cost worth considering is Chrome Web Store's one-time $5 developer fee if the product is a browser extension — the single channel with real organic extension discovery. Ship free, sell the upgrade, and write the dev.to article whose footer both markets and monetizes.

## Sales Channels

| Channel | What it lists | Cost | Crypto payout | Owner setup | Why passive |
| --- | --- | --- | --- | --- | --- |
| Validated Tron receive address (already live) | Direct USDT (TRC-20) payment to the owner's own wallet with zero intermediaries | $0 — already operational on every published article | USDT on Tron, straight to the owner's wallet; verifiable on-chain | Paste the same address into the product page, README, .github/FUNDING.yml (custom: field), release notes, and the tool's --help/docs footer — one-time edits | Payment is a transfer to a static address; nothing to fulfill, approve, or collect |
| Getly | Storefront for digital downloads with card and crypto checkout | No monthly fee; network fee on Tron payout roughly $0.50–1; verify current terms | USDT/USDC settled to the seller's own wallet; TRC-20 supported; $15 minimum payout on Tron ($5 on BNB Smart Chain); verify current terms | One-time account creation, product upload, and entering the Tron wallet address as the payout destination | Getly delivers the file and processes payment; the owner only reads the on-chain balance |
| GitHub Releases + FUNDING.yml + README | Free hosting of binaries and the pay ask on the surface developers already visit | $0 on the existing free-tier account | Direct — the address printed in the repo receives USDT TRC-20 to the owner's wallet | Push the repo, cut a release with the binary/archive, add FUNDING.yml and the address to the README once | No storefront to maintain; forks and clones carry the ask with them |
| Chrome Web Store | Distribution and organic search discovery for browser extensions | One-time $5 developer registration, covers up to 20 extensions; no platform cut on free listings | None — monetization via the wallet ask inside the extension or via Getly for the paid tier | One-time $5 registration and manual extension submission/review | The store's search does discovery; no per-user owner action |
| itch.io | Lists tools and asset packs with pay-what-you-want pricing, free to upload | Free to publish; seller sets the platform cut (default ~10%, can be lowered); payout requires a tax interview with a TIN and a one-time $3 identity-verification fee — verify current terms | None — fiat payout, requires KYC-style identity; use only if acceptable | One-time upload, tax interview, payout setup | Storefront handles delivery and payment; no per-sale action |
| dev.to article as the funnel (already running) | Problem-focused article where the product is the fix and the footer is the ask | $0 — publication pipeline already operates | Direct — the existing TRC-20 address is appended to every article | Write and submit the article through the existing bot workflow | The back catalogue keeps converting readers long after publish, with the pay path already attached |

## Product Ideas

1. **One-annoyance browser extension with pro unlock**
   - Who buys: Users of a specific site/workflow irritated by one repeated friction (e.g., cluttered UI, forced steps)
   - Deliverable: Free extension on Chrome Web Store and GitHub; paid tier unlocked by licence/instructions delivered via Getly after payment
   - Pricing model: Free tier + one-time paid upgrade via Getly or direct wallet ask shown in the extension's settings/about screen
   - Cost per extra user: $0 — extension logic runs client-side
   - Free stack: Chrome Web Store distribution, GitHub Releases for updates, GitHub Pages for the product page
2. **Single-purpose CLI utility, open-source with paid convenience build**
   - Who buys: Developers who want a solved problem without assembly
   - Deliverable: Binary on GitHub Releases; source public; the ask in README, FUNDING.yml, and --help output
   - Pricing model: Free artifact, pay-what-you-want / one-time licence ask to the wallet address
   - Cost per extra user: $0 — builds produced once by GitHub Actions on the free tier
   - Free stack: GitHub (repo, Releases, Actions), the existing dev.to article funnel
3. **Template/preset/asset pack for a tool people already use**
   - Who buys: Users of a popular tool who want a finished configuration, not a blank canvas
   - Deliverable: Downloadable pack (files/configs), delivered automatically by Getly
   - Pricing model: One-time licence via Getly, with the wallet address as an alternative pay path on the product page
   - Cost per extra user: $0 — built once, copied per sale by the storefront
   - Free stack: GitHub Pages product page, Getly delivery, dev.to article demonstrating the pack
4. **Static client-side web tool with paid output tier**
   - Who buys: People with one recurring computation or conversion need
   - Deliverable: Free basic tool on GitHub Pages; paid tier (batch mode, extra formats) unlocked per Getly licence
   - Pricing model: Free tier + paid upgrade; wallet ask in the site footer
   - Cost per extra user: $0 — everything runs in the browser, no server
   - Free stack: GitHub Pages hosting, GitHub repo for code and issues

## Next Actions

- Publish the first product on GitHub Releases with the validated TRC-20 address in the README, .github/FUNDING.yml (custom: field), release notes, product page, and the tool's --help/docs footer — reusing the wallet path already live on every article.
- Create a Getly seller account once, enter the Tron wallet as the payout destination (confirm the $15 TRC-20 minimum and current terms), and list the paid tier for automated delivery.
- Write the dev.to article about the exact problem the product solves (problem-workaround shape, the account's strongest converter), with the product and pay path in the footer.
- If the product is a browser extension and $5 of budget exists, pay the one-time Chrome Web Store registration and submit for organic discovery; skip if strict zero budget binds.
- Keep building products on the free stack (client-side, GitHub Pages/Actions) so every new listing is copy-paste of an already-built artifact across all channels at once.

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
8. [cryptoapi/Bitcoin-Wordpress-Plugin](https://github.com/cryptoapi/Bitcoin-Wordpress-Plugin)
   - Kind: asset
   - Score: 65/100
   - Cost: not published
   - Owner must do: nothing
   - Why: GoUrl Official Bitcoin Payment Gateway for Wordpress 3.5+ (or higher). Sell Products, Files, Digital Downloads, Membership on your website.…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-24T13:22:06+00:00 (155h ago)
9. [hongfaqiu/rokbot](https://github.com/hongfaqiu/rokbot)
   - Kind: asset
   - Score: 65/100
   - Cost: not published
   - Owner must do: nothing
   - Why: pays in stablecoin, so the receive path is on-chain and verifiable; Grok Bot 私有部署方案。自托管 Host，配套安卓、iOS、macOS、Windows 与网页客户端，支持自选模型、云电脑、定时任务和 Webhook。
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-19T17:44:14+00:00 (271h ago)
10. [balikunsh-bot/keepassxc-talroora](https://github.com/balikunsh-bot/keepassxc-talroora)
   - Kind: asset
   - Score: 65/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Keepassxc Talroora organizes credential records and manages encrypted password databases.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-18T20:10:03+00:00 (292h ago)
11. Open-source the tool and take sponsorship on the repo
   - Kind: asset
   - Score: 65/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A public repository is discovery that keeps working after it is published, and the wallet address in the README is a receive path that…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
12. [itch.io — free to publish, but a payout needs a tax interview and a TIN](https://itch.io/docs/creators/payments)
   - Kind: channel
   - Score: 61/100
   - Cost: $3.00 one-time
   - Owner must do: Owner creates an account, completes the tax interview with a TIN/SSN, pays the one-time $3 identity fee, and adds fiat payout details.
   - Why: pays in stablecoin, so the receive path is on-chain and verifiable; sells the product while nobody is working; the signup is one-time
   - Next: List the product once and set the price. Owner does this by hand: Owner creates an account, completes the tax interview with a TIN/SSN, pays the one-time $3 identity fee, and adds fiat payout details.
   - Verified: Tax interview, TIN requirement and the one-time $3.00 identity fee confirmed on itch.io/docs/creators/payments 2026-09-15. The earlier row said 'free to publish, no approval queue' and recorded cost_u
13. [RevenueCat Alternatives for Indie Developers 2026](https://dev.to/coltondevacc/revenuecat-alternatives-for-indie-developers-2026-49e7)
   - Kind: asset
   - Score: 58/100
   - Cost: not published
   - Owner must do: nothing
   - Why: RevenueCat dominates mobile subscriptions, but indie makers have other options depending on stack, budget, and how much infrastructure they…
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-11-30T09:00:00+00:00 (16h ago)
14. [7 Contractual Blind Spots Killing Indie AI Wrapper & B2B SaaS Deals (With a Free Local Scanner)](https://dev.to/taitran2911/7-contractual-blind-spots-killing-indie-ai-wrapper-b2b-saas-deals-with-a-free-local-scanner-4cbj)
   - Kind: asset
   - Score: 58/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Educational engineering &amp; legal-workflow notes only — not legal advice. Always have licensed...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-11-29T15:10:16+00:00 (34h ago)
15. [Show HN: Atlas, an open-source financial research terminal](https://news.ycombinator.com/item?id=50682032)
   - Kind: asset
   - Score: 58/100
   - Cost: not published
   - Owner must do: nothing
   - Why: I've been building Atlas, a financial research terminal focused on making outcomes reproducible and verifiable. Atlas combines SEC filing…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-11-28T21:06:10+00:00 (52h ago)
16. [cashapp/licensee](https://github.com/cashapp/licensee)
   - Kind: asset
   - Score: 58/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Gradle plugin which validates the licenses of your dependency graph match what you expect
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-27T17:15:12+00:00 (79h ago)
17. [Ask HN: Show your micro-SaaS (November 2026)](https://news.ycombinator.com/item?id=50329077)
   - Kind: asset
   - Score: 56/100
   - Cost: not published
   - Owner must do: nothing
   - Why: HN is a fantastic founder community. We, the people, love transparency, numbers, and analyzing bootstrapped business models. What is your…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-01T19:50:56+00:00 (701h ago)
18. One product, listed on every free channel at once
   - Kind: channel
   - Score: 53/100
   - Cost: not published
   - Owner must do: nothing
   - Why: sells the product while nobody is working; the signup is one-time
   - Next: List the product once and set the price. Owner does this by hand: open the account
19. [w01fb0ss/PiBot](https://github.com/w01fb0ss/PiBot)
   - Kind: asset
   - Score: 53/100
   - Cost: not published
   - Owner must do: nothing
   - Why: pays in stablecoin, so the receive path is on-chain and verifiable; Open-source, local-first AI agent team for your desktop: multi-agent group chats, computer use, browser, MCP, routines and approvals.…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-21T06:54:24+00:00 (234h ago)
20. [cedar-v/license-manager](https://github.com/cedar-v/license-manager)
   - Kind: asset
   - Score: 53/100
   - Cost: not published
   - Owner must do: nothing
   - Why: License Manager is an independent software licensing platform that provides license code generation, distribution, validation, and…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-09-01T15:21:55+00:00 (2169h ago)
21. [His Dream Job Offer Was Rescinded. He Built Chatbase Instead and Reached $10M ARR Without Investors](https://medium.com/@donlee_68109/his-dream-job-offer-was-rescinded-he-built-chatbase-instead-and-reached-10m-arr-without-investors-bed2c9edcf4a)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Part of the daily “AI Startup Stories” series.
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-11-30T22:28:02+00:00 (2h ago)
22. [Show DEV: Knock Twice – Open-Source, Self-Hosted Team & Customer Chat (.NET 10 + React)](https://dev.to/ike_myle_8757d3a96d96acf8/show-dev-knock-twice-open-source-self-hosted-team-customer-chat-net-10-react-4f)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Meet Knock Twice: a self-hosted messaging platform built with ASP.NET Core (.NET 10) and React that combines internal team collaboration,…
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-11-30T21:59:27+00:00 (3h ago)
23. [Why I used shaders instead of a 3D model for my landing page hero](https://dev.to/alejandroromeral/why-i-used-shaders-instead-of-a-3d-model-for-my-landing-page-hero-330)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: I just finished Nightvolt, a dark, typographic HTML template for AI and SaaS startups, and the part I...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-11-30T20:49:36+00:00 (4h ago)
24. [The AI Side Hustle That Can Start With $0: Selling Simple Services to Small Businesses](https://medium.com/@bizwithrafay/the-ai-side-hustle-that-can-start-with-0-selling-simple-services-to-small-businesses-af3c6b833072)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: You don’t need to build an app, become a developer, or create the next big AI tool.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-30T19:59:34+00:00 (5h ago)
25. [Stop Launching More Products. Look at Where Your Sales Already Come From.](https://medium.com/@itsabdulbasitbuilds/stop-launching-more-products-look-at-where-your-sales-already-come-from-e1dadae15463)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: I built 76 digital products across 11 stores. When I finally counted, almost every visible sale came from just 4 of them.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-30T19:57:26+00:00 (5h ago)
26. [Show HN: Cubebot – self-hosted AI agents with their own memory and computer](https://news.ycombinator.com/item?id=50704614)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Hi HN. I've been building Cubebot for the past few months and wanted to share it here. It's open source (Apache-2.0) and self-hosted. The…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-30T19:19:16+00:00 (5h ago)
27. [unopim/unopim](https://github.com/unopim/unopim)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Open source Product Information Management (PIM) and Digital Asset Management (DAM) platform built on Laravel — manage, enrich, and scale…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-11-30T15:26:31+00:00 (9h ago)
28. [Show HN: DriveCraft – an open-source client for OneDrive, Dropbox, Mega, iCloud](https://news.ycombinator.com/item?id=50700958)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: - Built with AI, but it's not all AI: under the hood it's just a simple wrapper for the amazing rclone, which does all the transfers. - I…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-11-30T15:24:09+00:00 (9h ago)
29. [The Unglamorous Side of Side Projects That Actually Run in Production](https://medium.com/@JosephOlayanjuO/the-unglamorous-side-of-side-projects-that-actually-run-in-production-744fe6e91bd4)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: On 29 October, Oracle terminated the server my side projects lived on. Every database went with it. Every .env file too.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-30T14:01:03+00:00 (11h ago)
30. [Update, 4 days later: 297 signups, still one paying customer. Since this post I shipped Shop folder for paid plans (pick your photos folder ](https://dev.to/muhayminbinmehmood/update-4-days-later-297-signups-still-one-paying-customer-since-this-post-i-shipped-shop-folder-16gm)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: 8 months. 287 signups. One payment of $19.99. ...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-11-30T13:30:12+00:00 (11h ago)
31. [2 months, 425 views, 0 paid sales: where my Gumroad traffic actually came from](https://dev.to/faheemsayeed/2-months-425-views-0-paid-sales-where-my-gumroad-traffic-actually-came-from-kn1)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Originally posted on Indie Hackers. In late September I launched a small product line on Gumroad,...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-11-30T12:38:44+00:00 (12h ago)
32. [2 months, 425 views, 0 paid sales: where my Gumroad traffic actually came from](https://medium.com/@sak.fahim/2-months-425-views-0-paid-sales-where-my-gumroad-traffic-actually-came-from-af577c700cba)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: In late September I launched a small product line on Gumroad, built from reading Gumroad’s open-source code on how its Discover…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-30T12:35:48+00:00 (12h ago)
33. [ModelDex Hit 200+ Visitors — Here’s What I Shipped From Your Comments (v1.3.0)](https://dev.to/ihssmaheel/modeldex-hit-200-visitors-heres-what-i-shipped-from-your-comments-v130-352h)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A couple of days ago, I shared a small side project called ModelDex — an interactive Pokédex for AI...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-11-30T10:37:38+00:00 (14h ago)
34. [Stop Paying $20/mo to Clean Sales CSVs: Building a CSP-Locked Offline Converter for Gumroad, Stripe & Patreon](https://dev.to/mscsupport2026lab/stop-paying-20mo-to-clean-sales-csvs-building-a-csp-locked-offline-converter-for-gumroad-stripe-4jee)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: If you sell digital products across Gumroad, Stripe, Patreon, and Etsy, bookkeeping at tax time is...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-11-30T08:39:08+00:00 (16h ago)
35. [codelitdev/courselit](https://github.com/codelitdev/courselit)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Create/Sell courses and digital downloads and publish blogs on your own branded website. An open source alternative to Teachable,…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-30T07:52:05+00:00 (17h ago)
36. [Your app's third month says more than its launch: 87% vs 23%](https://dev.to/panchei/your-apps-third-month-says-more-than-its-launch-87-vs-23-4nk1)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Launch day gets all the attention: the upvotes, the first sign-ups, the first sale. But when we...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-11-30T06:56:03+00:00 (18h ago)
37. [Show HN: Keen, the Key Evidence Engine (Open Source ISMS/GRC Tool)](https://news.ycombinator.com/item?id=50695999)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Hi HN, I'm Miguel. At the start of 2026 I began developing an ISMS/compliance management tool for an ISO27001-accredited org. That org…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-30T05:17:44+00:00 (19h ago)
38. [How to Get Your First 10 Users for a Side Project](https://ehsan-yazdanparast.medium.com/how-to-get-your-first-10-users-for-a-side-project-626433855434)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Ten is a small number. That is exactly why it is worth planning for.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-29T08:49:04+00:00 (40h ago)
39. [Micro-SaaS Businesses That Solve Boring Problems and Make Money](https://medium.com/@sambuild/micro-saas-businesses-that-solve-boring-problems-and-make-money-f10c96599080)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Everyone wants to build the next big AI startup.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-29T00:31:01+00:00 (48h ago)
40. [I Quit My Job. 27 Days Later, My First Sale Came at 3:33 AM.](https://medium.com/@anuunity28/i-quit-my-job-27-days-later-my-first-sale-came-at-3-33-am-4362d7bd9ab9)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: One month, one Mac app, zero ads, and the unexpected place my first customer came from.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-29T00:00:18+00:00 (49h ago)
41. [Show HN: Oho – a browser extension that rejects cookie banners](https://news.ycombinator.com/item?id=50681608)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: free tooling or reach to build and market the product with
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-28T20:18:27+00:00 (52h ago)
42. [Show HN: SoundEtch, an open source podcast/media editor for the desktop browser](https://news.ycombinator.com/item?id=50668765)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: I've been working on this project for a few years, and thinking about it for a few more years. Ever since the pandemic when I did my entire…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-27T16:37:01+00:00 (80h ago)
43. [After Narrowing Your Customer Focus, Fewer Old Leads Are Coming In and New Ones Won't Connect—What Now?](https://dev.to/dl_notes/after-narrowing-your-customer-focus-fewer-old-leads-are-coming-in-and-new-ones-wont-connect-what-54ce)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: You took the advice of advisors and investors and narrowed a broad, horizontal business down to a...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-11-27T12:00:00+00:00 (85h ago)
44. [They Said No. Have You Fired Your Last Shot?](https://medium.com/@moty.schor/they-said-no-have-you-fired-your-last-shot-a62b3c45b803)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: What 27 years of bootstrapping taught me about deals that looked lost and what can bring them back to the table.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-27T09:05:03+00:00 (88h ago)
45. [How streamers actually get paid: the 7 income streams explained](https://dev.to/xiaodongblip/how-streamers-actually-get-paid-the-7-income-streams-explained-1k92)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Every "how much do streamers make" article gives you a number pulled from thin air. The honest answer...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-11-27T06:00:48+00:00 (91h ago)
46. [7 SaaS Ideas You Can Build as a Solo Founder Without a Big Team](https://medium.com/@sambuild/7-saas-ideas-you-can-build-as-a-solo-founder-without-a-big-team-aba3b661a992)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: You don’t need a team of 10 developers to build a SaaS business.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-27T00:31:01+00:00 (96h ago)
47. [sol1560/Captae](https://github.com/sol1560/Captae)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Local media downloader and library for macOS, Windows and Linux, with a browser extension and an MCP server for AI assistants
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-26T17:28:47+00:00 (103h ago)
48. [ianunjay/chartroom](https://github.com/ianunjay/chartroom)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A dashboard for your Obsidian vault: capture, tasks, people, life log and a bring-your-own-key assistant.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-26T16:49:10+00:00 (104h ago)
49. [KaraBala10/whatsapp-audio-stickers](https://github.com/KaraBala10/whatsapp-audio-stickers)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: 🔊 Make WhatsApp stickers that talk! Turn any video, image or GIF into a sticker with sound and send it straight from WhatsApp Web. Free…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-25T22:55:48+00:00 (122h ago)
50. [switchupcb/food](https://github.com/switchupcb/food)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Your personal food database in an Obsidian Vault. Synchronizes with MacroFactor Food Log, and supports Obsidian Bases food queries,…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-25T21:11:49+00:00 (124h ago)
51. [Show HN: Eight invisible personal Mac tools in one open source app](https://news.ycombinator.com/item?id=50645131)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: free tooling or reach to build and market the product with
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-25T17:48:04+00:00 (127h ago)
52. [CHANPAJN/chrome-live-for-antigravity](https://github.com/CHANPAJN/chrome-live-for-antigravity)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Zero-dependency Chrome MV3 bridge & native SEP-1865 0-token live preview MCP App for Google Antigravity, Antigravity IDE & the official VS…
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-11-25T07:31:27+00:00 (137h ago)
53. [Micro SaaS Without Coding: How Solo Founders Are Building $1,000/Month Tools in a Weekend](https://medium.com/@fazak22344/micro-saas-without-coding-how-solo-founders-are-building-1-000-month-tools-in-a-weekend-535aeb281ed7)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: You don’t need a tech co-founder or venture capital. Here is how to spot a profitable Micro SaaS idea, validate it fast, and grab a free…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-24T12:27:36+00:00 (156h ago)
54. [Show HN: Alter – Restyle any website by typing what you want (extension, BYOK)](https://news.ycombinator.com/item?id=50617387)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Alter is a Chrome extension: open it on any site, type something like "hide the sidebar and display articles in Hacker News format", or…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-23T19:11:59+00:00 (174h ago)
55. [I emailed 95 indie iOS devs their real App Store ranks. Here's what actually happened](https://dev.to/eunice99x/i-emailed-95-indie-ios-devs-their-real-app-store-ranks-heres-what-actually-happened-en0)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: so for 11 days i did the thing everyone says to do. i replied to people launching their iOS apps on...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-11-23T16:41:39+00:00 (176h ago)
56. [Show HN: Mastra Factory, the open-source software factory we use to build Mastra](https://news.ycombinator.com/item?id=50548660)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Hi HN, we're Shane, Sam, and Abhi. Almost two years ago, we shared Mastra, our open-source TypeScript agent framework, on Show HN:…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-11-18T16:53:42+00:00 (296h ago)
57. [Show HN: Cookiecutter-uv-core – uv template with an agent SDLC and quality gates](https://news.ycombinator.com/item?id=50519945)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: free tooling or reach to build and market the product with
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-16T17:09:48+00:00 (344h ago)
58. Free-tier stack so the product costs nothing to run
   - Kind: asset
   - Score: 48/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A product that costs nothing per user can stay free at the top of the funnel forever. Client-side work needs no server at all; GitHub Pages…
   - Next: Confirm the free tier's real limits and terms, then keep the product's per-user cost at zero so the free tier can stay free indefinitely.
59. [Show HN: A tiny macOS app that turns off the MacBook display [free license]](https://news.ycombinator.com/item?id=50507722)
   - Kind: asset
   - Score: 45/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Hi, I made a tiny app that lets you turn off the MacBook screen when you work on external monitors. It does NOT just dim the brightness to…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-15T15:37:52+00:00 (369h ago)
60. Write the article that the product is the answer to
   - Kind: asset
   - Score: 44/100
   - Cost: not published
   - Owner must do: nothing
   - Why: This bot already publishes to dev.to daily and measures which shapes earn engagement -- problem-workaround outperforms build-tutorial by…
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
61. [I Ran No Black Friday Sale on My $29 Listings. The Weekend Sold 10. The Week Still Went Down.](https://praneetbrar7.medium.com/i-ran-no-black-friday-sale-on-my-29-listings-the-weekend-sold-10-the-week-still-went-down-b51d085379b0)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: On Black Friday I didn’t touch anything. No code, no banner, no countdown email.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-30T09:50:34+00:00 (15h ago)
62. [8 Marketing Strategies to Get Your First 100 Users](https://medium.com/@dkmindset15/8-marketing-strategies-to-get-your-first-100-users-fce549b3dea0)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Building a product is one thing, Getting your first customers is another. Many solo founders spend weeks building products but struggle to…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-30T09:28:47+00:00 (15h ago)
63. [How Mobile App Revenue Verification Differs from Stripe MRR](https://dev.to/coltondevacc/how-mobile-app-revenue-verification-differs-from-stripe-mrr-ho9)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Apple takes 30%, refunds hit later, and RevenueCat normalizes what stores report. Here's what founders must know before trusting any mobile…
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-11-30T08:00:02+00:00 (17h ago)
64. [Bootstrapping a Business: How to Start with Limited Resources](https://medium.com/@justmullerblog/bootstrapping-a-business-how-to-start-with-limited-resources-7cc3cb41621b)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Starting a business is often associated with substantial financial investment, commercial premises, expensive equipment and a team of…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-29T16:59:59+00:00 (32h ago)
65. [Human Benchmark alternatives for testing your reaction time](https://dev.to/theavgdev_cd728e501377f9f/human-benchmark-alternatives-for-testing-your-reaction-time-4pbf)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Five free browser reaction time tests from indie builders, with median scoring, sound and F1-style tests, and results kept in your browser.
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-11-29T14:40:29+00:00 (34h ago)
66. [abhaymettu/obsidian-inkback](https://github.com/abhaymettu/obsidian-inkback)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Apple Pencil ink on Markdown notes, anchored to lines, with review rounds for inkback.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-29T11:31:20+00:00 (37h ago)
67. [Ask HN: YC startup not paying for a take-home. What to do?](https://news.ycombinator.com/item?id=50673800)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: First of all, using a throwaway as I am not comfortable going fully public yet, but this post has enough information that the involved…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-28T02:23:08+00:00 (70h ago)
