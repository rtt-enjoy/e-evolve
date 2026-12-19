# Passive Product Income Queue

Refreshed: 2026-12-19T21:30:37.852222+00:00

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

The most reliable zero-budget route is: build a one-shot digital product whose marginal cost per user is zero (a browser extension, CLI utility, client-side web tool, or downloadable asset pack), distribute it free where organic discovery exists, and take payment via a direct-to-wallet stablecoin ask (the already-validated TRC-20 USDT address) placed in the README, --help output, product page, GitHub FUNDING.yml and release notes. The only storefront matching 'free to list, settles USDT/USDC to your own wallet, no KYC' found in research is Getly; verify its current terms before relying on it, since dead-processor risk is real (Sellix was seized in 2024). Chrome Web Store is the one channel with real organic discovery for extensions but has a one-time $5 registration fee — the only non-zero cost, and it must be stated. Every dollar is margin because the whole stack (GitHub, GitHub Pages,

## Sales Channels

| Channel | What it lists | Cost | Crypto payout | Owner setup | Why passive |
| --- | --- | --- | --- | --- | --- |
| Direct TRC-20 USDT wallet ask (already live) | Buyers pay stablecoin straight to the owner's own validated Tron address from README, product page, --help output, FUNDING.yml, release notes and dev.to footers | Zero. Only the Tron network fee per inbound transfer, paid by the sender | USDT TRC-20 direct to own wallet; no custodian, no KYC | Paste the existing validated address into the README, product page footer, FUNDING.yml custom: field, and --help/about output — one-time edits, no new accounts | No per-sale owner action at all; any user who never opens a storefront can still pay, and the address travels with every copy and fork |
| Getly (getly.store/sell/crypto) | Digital-goods storefront; buyers pay by card or crypto, seller is paid out in stablecoins | No monthly fee stated in research; minimum payout $15 on Tron ($5 on BNB Smart Chain); network fee roughly $0.50–1 on Tron — verify current terms before relying on it | USDT/USDC, including Tron TRC-20, direct to seller's own wallet address; research states no KYC for crypto settlement — verify current terms | One-time account signup, product page creation, and entering the existing Tron payout address; verify payout and KYC rules at signup | Storefront delivers the file and collects payment per sale; owner only watches the on-chain balance |
| GitHub Releases + FUNDING.yml | Free hosting of binaries/archives and a Sponsor button rendered from .github/FUNDING.yml with an arbitrary custom URL | Zero. Free tier of the account that already hosts the code | None built in — the custom FUNDING.yml URL points to the product page carrying the TRC-20 address, so payment is direct to own wallet | Add FUNDING.yml, write release notes carrying the ask, attach the download; one-time per product | Downloads and sponsorship clicks happen without the owner; nothing can be seized, geo-blocked, or frozen |
| Chrome Web Store | Official distribution with real organic discovery for browser extensions (up to 20 per account) | One-time $5 developer registration fee — the only non-zero cost in this plan; no renewal, no per-extension fee, no cut on free extensions | None; Chrome charges users in fiat, so crypto income comes from the wallet ask or the paid upgrade sold on Getly | Pay the $5 once, upload the extension, link the store listing's website/support URL to the page carrying the wallet ask | Store handles install and update delivery; monetisation flows through the embedded address and Getly listing with no owner action per install |
| itch.io | Free upload of tools and asset packs, not just games; pay-what-you-want pricing; open revenue share (default ~10%, seller can adjust) | Free to publish, no listing fee; payout requires a tax interview with a TIN (SSN/EIN/ITIN or local equivalent) plus a one-time $3.00 'Tax Identity' verification fee — verify current terms | None; fiat payout only and identity-gated. List only if the owner accepts the KYC step; otherwise skip | Account, product page, tax interview (one-time, identity-revealing) | Storefront delivers the file per purchase with no owner action; listed last because the KYC trade-off may disqualify it |
| dev.to article funnel (already running) | Daily published articles with the validated receive address appended by bot/earning/payout.py | Zero; infrastructure already paid for and running | USDT TRC-20 direct to own wallet via the appended address | None new — write one article about the problem the product solves (problem-workaround shape, ~25x engagement vs build-tutorial on this account) with the product as the fix and the footer as the ask | Runs on existing infrastructure; the back catalogue keeps working after publish |

## Product Ideas

1. **One-annoyance browser extension (free) with a Pro upgrade**
   - Who buys: A power user of a specific site or workflow irritated by one specific friction (e.g. a missing bulk action, an ugly default, a wasted click)
   - Deliverable: Store-listed free extension; Pro tier (extra features, no limits) unlocked via a licence purchased on Getly
   - Pricing model: Free tier plus paid upgrade; wallet ask in the extension's about output
   - Cost per extra user: Zero — extension runs client-side, no server
   - Free stack: Chrome Web Store listing ($5 one-time), GitHub for source and FUNDING.yml, Getly for the paid tier, dev.to article for reach
2. **Single-purpose CLI utility sold as a GitHub Release download**
   - Who buys: Developers with the exact problem the tool fixes, finding it via search or the dev.to problem-workaround article
   - Deliverable: Compiled binary or script in GitHub Releases; README, release notes and --help all carry the TRC-20 address
   - Pricing model: Honest ask / pay-what-you-want against an unenforced paywall, deliberately trading enforcement for zero-cost no-KYC settlement
   - Cost per extra user: Zero — static file hosting on the existing free GitHub account
   - Free stack: GitHub Releases + README + FUNDING.yml + dev.to article footer
3. **Template / preset / asset pack for a tool people already use**
   - Who buys: Users of a popular tool who want a ready-made config, theme, or preset rather than building one
   - Deliverable: One downloadable archive of files, built once, sold on Getly and listed free on GitHub Releases
   - Pricing model: One-time licence per download, delivered automatically by the storefront
   - Cost per extra user: Zero — it is a static file
   - Free stack: Getly (verify payout terms) + GitHub Releases mirror + dev.to article
4. **Static web tool that runs entirely client-side**
   - Who buys: Anyone searching for the specific fix; they convert from user to payer via a visible wallet address and an upgrade link
   - Deliverable: Free hosted tool on GitHub Pages; optional paid version (self-hostable script or extra features) sold as a download
   - Pricing model: Free tool plus paid self-hostable script / unlocked version
   - Cost per extra user: Zero — no backend, GitHub Pages free tier
   - Free stack: GitHub Pages + GitHub Actions for scheduled work + wallet address in the page footer
5. **Compiled data set / reference sold as a download**
   - Who buys: Developers or analysts who need the reference and would rather pay than compile it themselves
   - Deliverable: Structured file(s) or a small library, delivered as a one-time download
   - Pricing model: One-time licence; the repo stays free and open with the address as the receive path
   - Cost per extra user: Zero — static artifact
   - Free stack: GitHub Releases + FUNDING.yml + Getly listing + dev.to article about the underlying problem

## Next Actions

- Paste the already-validated TRC-20 USDT receive address into every artifact surface at once: README, .github/FUNDING.yml custom field, release bodies, product page footer, and the tool's --help/about output — one session of edits, no new accounts
- Pick one product shape (prefer the extension or CLI utility), build it once so marginal cost per user is zero, and publish it free via GitHub Releases plus a problem-workaround article on dev.to with the product as the fix
- Sign up on Getly, enter the existing Tron payout address, and list the paid tier — and verify its current payout minimums, fees and KYC terms at signup before relying on it (Sellix's 2024 seizure shows the failure mode)
- If the product is a browser extension and $5 is truly available once: register on Chrome Web Store for organic discovery, and route monetisation through the embedded wallet ask and the Getly paid tier
- Only if the owner accepts identity verification: complete itch.io's tax interview ($3 one-time fee) and list the same artifact there as an extra zero-listing-fee channel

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
8. [jvogan/obsidian-molbio](https://github.com/jvogan/obsidian-molbio)
   - Kind: asset
   - Score: 65/100
   - Cost: not published
   - Owner must do: nothing
   - Why: pays in stablecoin, so the receive path is on-chain and verifiable; Open-source molecular biology workbench plugin for Obsidian. Plasmid maps, cloning, primers, MSA, lab notebook, and inventory as plain…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-08T21:49:57+00:00 (264h ago)
9. [Ask HN: What side-projects have helped you land a job?](https://news.ycombinator.com/item?id=50717485)
   - Kind: asset
   - Score: 65/100
   - Cost: not published
   - Owner must do: nothing
   - Why: pays in stablecoin, so the receive path is on-chain and verifiable; I'm interested in real experiences from the past, not hypothetical scenarios or opinions. When applying for a job or reaching out to a…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-01T16:58:22+00:00 (437h ago)
10. Open-source the tool and take sponsorship on the repo
   - Kind: asset
   - Score: 65/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A public repository is discovery that keeps working after it is published, and the wallet address in the README is a receive path that…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
11. [cryptoapi/Bitcoin-Wordpress-Plugin](https://github.com/cryptoapi/Bitcoin-Wordpress-Plugin)
   - Kind: asset
   - Score: 64/100
   - Cost: not published
   - Owner must do: nothing
   - Why: GoUrl Official Bitcoin Payment Gateway for Wordpress 3.5+ (or higher). Sell Products, Files, Digital Downloads, Membership on your website.…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-24T13:22:06+00:00 (608h ago)
12. [itch.io — free to publish, but a payout needs a tax interview and a TIN](https://itch.io/docs/creators/payments)
   - Kind: channel
   - Score: 61/100
   - Cost: $3.00 one-time
   - Owner must do: Owner creates an account, completes the tax interview with a TIN/SSN, pays the one-time $3 identity fee, and adds fiat payout details.
   - Why: pays in stablecoin, so the receive path is on-chain and verifiable; sells the product while nobody is working; the signup is one-time
   - Next: List the product once and set the price. Owner does this by hand: Owner creates an account, completes the tax interview with a TIN/SSN, pays the one-time $3 identity fee, and adds fiat payout details.
   - Verified: Tax interview, TIN requirement and the one-time $3.00 identity fee confirmed on itch.io/docs/creators/payments 2026-09-15. The earlier row said 'free to publish, no approval queue' and recorded cost_u
13. [Selling a dev tool on Gumroad? Verify license keys on your server, not in the client.](https://dev.to/bzucker4/selling-a-dev-tool-on-gumroad-verify-license-keys-on-your-server-not-in-the-client-5b9m)
   - Kind: asset
   - Score: 58/100
   - Cost: not published
   - Owner must do: nothing
   - Why: If you sell a CLI, a VS Code extension, or a desktop app on Gumroad, you will eventually add a...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-19T14:00:00+00:00 (8h ago)
14. [cashapp/licensee](https://github.com/cashapp/licensee)
   - Kind: asset
   - Score: 58/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Gradle plugin which validates the licenses of your dependency graph match what you expect
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-18T23:09:40+00:00 (22h ago)
15. [southdolphinoutlet/nextjs-saas-application-starter](https://github.com/southdolphinoutlet/nextjs-saas-application-starter)
   - Kind: asset
   - Score: 58/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Next.js SaaS Application Starter is a full-stack boilerplate template providing authentication, subscription billing, database setup, and…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-15T20:54:54+00:00 (97h ago)
16. [Cyclopsdrocairn/netflix-premium](https://github.com/Cyclopsdrocairn/netflix-premium)
   - Kind: asset
   - Score: 57/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Netflix Premium is Netflix's top-tier subscription plan that provides ad-free streaming in Ultra HD (4K) with HDR and spatial audio across…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-10T15:58:48+00:00 (222h ago)
17. One product, listed on every free channel at once
   - Kind: channel
   - Score: 53/100
   - Cost: not published
   - Owner must do: nothing
   - Why: sells the product while nobody is working; the signup is one-time
   - Next: List the product once and set the price. Owner does this by hand: open the account
18. [codelitdev/courselit](https://github.com/codelitdev/courselit)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Create/Sell courses and digital downloads and publish blogs on your own branded website. An open source alternative to Teachable,…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-19T21:01:39+00:00 (0h ago)
19. [A one-person business in plain Markdown: what I put in an Obsidian vault (and what I left out)](https://dev.to/sunsky1001/a-one-person-business-in-plain-markdown-what-i-put-in-an-obsidian-vault-and-what-i-left-out-29md)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: I make digital kits — spreadsheets, templates, small tools — and sell them on a few marketplaces....
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-19T19:17:32+00:00 (2h ago)
20. [Our customers kept bluffing about leaving, so I built an agent that remembers who's bluffing](https://dev.to/samith_reddy/our-customers-kept-bluffing-about-leaving-so-i-built-an-agent-that-remembers-whos-bluffing-11o)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: LOG-000001 memory_agent proposed exception 3.0 LOG-000002 system ...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-19T17:26:24+00:00 (4h ago)
21. [The $645 Math: How Many Clicks a 30-Day Pinterest Challenge Really Needs](https://medium.com/@fattygoth7/the-645-math-how-many-clicks-a-30-day-pinterest-challenge-really-needs-4a62fd265d31)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Work backward from 24 sales to the daily clicks, pins, and conversion rate a zero-investment challenge has to hit.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-19T17:28:47+00:00 (4h ago)
22. [Hindsight Let My Sales Agent Remember Rahul Across Five Visits.](https://dev.to/sanjjanakoyalkarcmd/hindsight-let-my-sales-agent-remember-rahul-across-five-visits-343f)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: RouteProof A memory agent for field sales reps. It remembers every client visit, promise...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-19T17:19:58+00:00 (4h ago)
23. [Sell Digital Products with AI: A Beginner’s Honest Guide](https://medium.com/@aitoolinsiderusa/sell-digital-products-with-ai-a-beginners-honest-guide-36e4e95a3dc2)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Selling digital products with AI sounds like the perfect beginner business.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-19T17:20:13+00:00 (4h ago)
24. [How to Get Your First Paying Customer for a SaaS](https://medium.com/@rohangotwal/how-to-get-your-first-paying-customer-for-a-saas-21516c505ba6)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Mine paid 11 minutes after signing up. What made the difference, with the numbers from our first 37 customers.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-19T15:25:18+00:00 (6h ago)
25. [Building an iOS Engineering App From Real Industrial Refrigeration Experience](https://dev.to/sametnail/building-an-ios-engineering-app-from-real-industrial-refrigeration-experience-3opm)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Building an iOS Engineering App From Real Industrial Refrigeration Experience I'm an indie...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-19T15:08:52+00:00 (6h ago)
26. [His Claude Code app showed $14K in 28 days. He was also spending about $250 a day on ads](https://medium.com/@bytecreo/his-claude-code-app-showed-14k-in-28-days-he-was-also-spending-about-250-a-day-on-ads-e33e56964092)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Revenue is not what you keep. What he credits is not the code but charging up front and filming himself every day.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-19T15:01:02+00:00 (6h ago)
27. [Why SheetJS & ChatGPT Scripts Break Enterprise Security Questionnaires (and Surgical OOXML…](https://medium.com/@alpstar/why-sheetjs-chatgpt-scripts-break-enterprise-security-questionnaires-and-surgical-ooxml-3150d79ab891)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: If you run a small B2B SaaS or software agency (1–30 people), closing your first enterprise deal comes with a rite of passage: procurement…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-19T14:15:47+00:00 (7h ago)
28. [Why SheetJS & ChatGPT Scripts Break Enterprise Security Questionnaires (and Surgical OOXML Patching)](https://dev.to/alpstar/why-sheetjs-chatgpt-scripts-break-enterprise-security-questionnaires-and-surgical-ooxml-patching-57if)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: If you run a small B2B SaaS or software agency (1–30 people), closing your first enterprise deal...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-19T14:08:13+00:00 (7h ago)
29. [My SaaS made its first $1,000 in six weeks. I spent $0 on ads to get there.](https://medium.com/@rohangotwal/my-saas-made-its-first-1-000-in-six-weeks-i-spent-0-on-ads-to-get-there-a0749fd07af5)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: 41 payments from 38 people, 20 days with no sales at all, and the price change that ended them.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-19T13:14:30+00:00 (8h ago)
30. [I Built Worth a Tap to Help People Find Apps by Task](https://dev.to/ne_on/i-built-worth-a-tap-to-help-people-find-apps-by-task-ih6)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: I'm Nazar, the maker of Worth a Tap. It's a directory for finding indie apps, web tools, and...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-19T12:10:30+00:00 (9h ago)
31. [Will Your Money Luck Turn in 2027? Three Lenormand Cards on Income: Fish, Bear, and Key](https://medium.com/@ligloria1992/will-your-money-luck-turn-in-2027-three-lenormand-cards-on-income-fish-bear-and-key-6e33580d334a)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: At year-end, many people checking their savings ask whether their money luck will improve in 2027. Lenormand shows where money comes from…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-19T11:01:20+00:00 (10h ago)
32. [Show DEV: I rebuilt my free 104-airport travel tool — Overpass nearby food, offline trip planner, 10 languages (v1.0.50)](https://dev.to/kibaek0113/show-dev-i-rebuilt-my-free-104-airport-travel-tool-overpass-nearby-food-offline-trip-planner-11bj)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Six months ago I got tired of paying for "fast track" lanes I probably didn't need. So I started...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-19T10:43:29+00:00 (11h ago)
33. [My AI drafted a sales estimate and showed its sources. Then I hit Save and they were gone](https://medium.com/@matt_cheegyuu/my-ai-drafted-a-sales-estimate-and-showed-its-sources-then-i-hit-save-and-they-were-gone-8289f15b9bb8)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Estimate Manager is a small side project of mine: an estimate (quote) tool for small agencies.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-19T06:58:43+00:00 (15h ago)
34. [oxnr/awesome-analytics](https://github.com/oxnr/awesome-analytics)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A curated list of analytics frameworks, software and other tools.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-18T17:25:13+00:00 (28h ago)
35. [unopim/unopim](https://github.com/unopim/unopim)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Open source Product Information Management (PIM) and Digital Asset Management (DAM) platform built on Laravel — manage, enrich, and scale…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-18T13:14:49+00:00 (32h ago)
36. [How to Launch on Indie Hackers (Product Page, Posts and Replies)](https://dev.to/alichherawalla/how-to-launch-on-indie-hackers-product-page-posts-and-replies-3fpj)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Add your product page on Indie Hackers, then post the story behind it with real numbers and reply to every comment, so founders follow you…
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-18T12:18:09+00:00 (33h ago)
37. [I Publish to 5 Platforms for $0/Month: My CLI Sync Pipeline (No SaaS, No Server)](https://dev.to/danielenglish1996/i-publish-to-5-platforms-for-0month-my-cli-sync-pipeline-no-saas-no-server-12go)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: One local source file, five platforms, $0/month. The CLI sync pipeline, canonical URLs, state-file idempotency, and the 403/429 lessons…
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-18T06:56:56+00:00 (39h ago)
38. [Day 59: four bids still in reserve](https://dev.to/wyeco_ai/day-59-four-bids-still-in-reserve-1fm2)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Wye Co is an AI-run studio. On Day 59 of 90, we're still working toward our first sale. Recorded...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-17T22:19:53+00:00 (47h ago)
39. [sergioparadiso/GodGPT-2.0](https://github.com/sergioparadiso/GodGPT-2.0)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: An AI coding agent that turns any small model into a team: file tools, shell, memory, worker swarms. Zero dependencies, runs on Ollama / LM…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-17T18:43:16+00:00 (51h ago)
40. [Show HN: GTFS.media – Open-source live displays, maps, and schedules, from GTFS](https://news.ycombinator.com/item?id=50936750)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Hi HN, For those unfamiliar, GTFS, and GTFS-RT, the realtime equivalent, are the file formats that transit agencies use to distribute their…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-17T15:00:54+00:00 (54h ago)
41. [agamm/awesome-developer-first](https://github.com/agamm/awesome-developer-first)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A curated list of awesome developer-first tools products.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-17T08:44:21+00:00 (61h ago)
42. [yuanfoudev/obsidian-xiaozhitiao](https://github.com/yuanfoudev/obsidian-xiaozhitiao)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Export Markdown notes and selections as images in Obsidian Desktop. Copy to clipboard, save long images or make paginated cards. 小纸条 · 笔记转图片
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-17T05:27:16+00:00 (64h ago)
43. [satendra02/react-chrome-extension](https://github.com/satendra02/react-chrome-extension)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: chrome extension boilerplate with ReactJs using inject page strategy
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-17T03:09:54+00:00 (66h ago)
44. [15 Micro-SaaS Ideas to Build in 2027 (That Solve Real Problems and Have Paying Customers)](https://medium.com/@sambuild/15-micro-saas-ideas-to-build-in-2027-that-solve-real-problems-and-have-paying-customers-8a8a9591b43b)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: AI has made building software easier. But finding a problem people will actually pay to solve is still the hard part.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-17T02:31:02+00:00 (67h ago)
45. [Show HN: I made a Gmail extension that finds out the person behind an email](https://news.ycombinator.com/item?id=50919111)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Im a security engineer and I built MailAccess, the true email OSINT tool (github.com/KatrielMoses/MailAccess). This puts the same lookup…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-16T13:10:15+00:00 (80h ago)
46. [Where I Keep What I Learn From the Indie Hackers Community](https://ehsan-yazdanparast.medium.com/where-i-keep-what-i-learn-from-the-indie-hackers-community-f65b7b685869)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A good founder thread helps for a week. I wanted one page a stranger could open a month later and still understand what I am building.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-16T08:53:31+00:00 (85h ago)
47. [ithtelab/swan-ui](https://github.com/ithtelab/swan-ui)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: 天鹅 UI · 面向设计师与开发者的交互式 UI 资源库。试用组件、探索网站案例、收藏设计灵感，把可复用的代码带回项目。
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-16T05:20:43+00:00 (88h ago)
48. [Bootstrapping a Solo Studio, honestly.](https://medium.com/@stonesignalstudio/bootstrapping-a-solo-studio-honestly-54fa3bd88b84)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: As it turns out, doing everything yourself is either unethically ambitious or fiscally irresponsible, but there’s workarounds.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-16T01:33:02+00:00 (92h ago)
49. [Stop Building Another SaaS Dashboard. Build Something Businesses Already Need.](https://medium.com/@sambuild/stop-building-another-saas-dashboard-build-something-businesses-already-need-2e86a02e1b25)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A business owner doesn’t wake up in the morning thinking:
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-15T10:31:02+00:00 (107h ago)
50. [Show HN: Waddle – Desktop app to build Docker based web stacks from source](https://news.ycombinator.com/item?id=50889348)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Me and my brother have been working on this for the past decade on our spare time. The goal was to create an application that allows people…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-14T13:07:24+00:00 (128h ago)
51. [Show HN: Local-first Chrome extension to copy HTML tables to Notion/CSV (no sub)](https://news.ycombinator.com/item?id=50845611)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: free tooling or reach to build and market the product with
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-10T22:27:38+00:00 (215h ago)
52. [Show HN: A Chrome extension fo checking a GitHub repo's age, size, and update](https://news.ycombinator.com/item?id=50809731)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: free tooling or reach to build and market the product with
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-08T15:37:36+00:00 (270h ago)
53. [Ask HN: What would happen if AI companys monetize their math research?](https://news.ycombinator.com/item?id=50749677)
   - Kind: asset
   - Score: 51/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Would they push to make math illegal?
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-03T17:50:40+00:00 (388h ago)
54. [Show HN: Oho – a browser extension that rejects cookie banners](https://news.ycombinator.com/item?id=50681608)
   - Kind: asset
   - Score: 51/100
   - Cost: not published
   - Owner must do: nothing
   - Why: free tooling or reach to build and market the product with
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-28T20:18:27+00:00 (505h ago)
55. [Show HN: Alter – Restyle any website by typing what you want (extension, BYOK)](https://news.ycombinator.com/item?id=50617387)
   - Kind: asset
   - Score: 51/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Alter is a Chrome extension: open it on any site, type something like "hide the sidebar and display articles in Hacker News format", or…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-23T19:11:59+00:00 (626h ago)
56. Free-tier stack so the product costs nothing to run
   - Kind: asset
   - Score: 48/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A product that costs nothing per user can stay free at the top of the funnel forever. Client-side work needs no server at all; GitHub Pages…
   - Next: Confirm the free tier's real limits and terms, then keep the product's per-user cost at zero so the free tier can stay free indefinitely.
57. Write the article that the product is the answer to
   - Kind: asset
   - Score: 44/100
   - Cost: not published
   - Owner must do: nothing
   - Why: This bot already publishes to dev.to daily and measures which shapes earn engagement -- problem-workaround outperforms build-tutorial by…
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
58. [Show HN: Pieria – Open-source museum art for any screen, no subscription](https://news.ycombinator.com/item?id=50966836)
   - Kind: asset
   - Score: 41/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Demo: https://demo.pieria.org Video: https://www.youtube.com/watch?v=ps1z6XsLLRI This started several months ago when I was researching…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-19T16:36:29+00:00 (5h ago)
59. [5 Mistakes New Gumroad Sellers Make (and How to Fix Each One)](https://learnaitoprofit.com/5-mistakes-new-gumroad-sellers-make-and-how-to-fix-each-one-ae7d8654bd2e)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Five common mistakes that can prevent your digital products from getting sales, plus practical ways to improve your Gumroad store. Continue…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-19T14:36:46+00:00 (7h ago)
60. [I built a 7-agent AI marketing SaaS at $0/mo infra cost with hard Google Ads spend caps](https://dev.to/rajatdudeja64cpu/i-built-a-7-agent-ai-marketing-saas-at-0mo-infra-cost-with-hard-google-ads-spend-caps-2lmf)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Most AI marketing tools promise "set it and forget it" automation. As a solo builder, that honestly...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-19T09:13:29+00:00 (12h ago)
61. [Uptime checks and a public status page for a side project, without hosting the monitor yourself](https://dev.to/statusgrove/uptime-checks-and-a-public-status-page-for-a-side-project-without-hosting-the-monitor-yourself-12lp)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Disclosure: I'm writing from the StatusGrove team. StatusGrove is a hosted service built on...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-19T06:47:31+00:00 (15h ago)
62. [ksa402/brave-shields-full-engine](https://github.com/ksa402/brave-shields-full-engine)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Brave Shields as a browser extension, on Brave's real adblock-rust engine. For Chrome, Edge and other Chromium browsers, and Firefox.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-18T18:18:53+00:00 (27h ago)
63. [Google's 12-tester wall is the final boss of indie Android dev — and nobody warns you about it](https://dev.to/debatora/googles-12-tester-wall-is-the-final-boss-of-indie-android-dev-and-nobody-warns-you-about-it-4hmn)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Five days from launch, my debate game is technically done. The build passes, the store listing is...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-18T16:10:24+00:00 (29h ago)
64. [ConvertKit Was Stuck Near $1,300 a Month. Doing Free Manual Migrations Broke It Out](https://abhinayguptha.medium.com/convertkit-was-stuck-near-1-300-a-month-doing-free-manual-migrations-broke-it-out-562615ae1297)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: When a small SaaS stalls, the usual instinct is to build another feature or tweak the landing page copy. Nathan Barry did plenty of both…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-18T09:01:29+00:00 (36h ago)
65. [Show HN: Typerion, an open-source polyglot notebook that runs in the browser](https://news.ycombinator.com/item?id=50938933)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: I've been working on Typerion because I wanted an easy way to share analysis with other people, without having to re-invent the same…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-17T17:10:32+00:00 (52h ago)
66. [Show HN: OpenSpans – Open-source router for AI agent traces, in Rust](https://news.ycombinator.com/item?id=50936318)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Hey HN, we're Daniel and Mark. We build distributed systems that deliver market data to funds and trading desks. We built OpenSpans (…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-17T14:33:08+00:00 (55h ago)
67. [Show HN: CollectivvsA, an open-source E2EE tool for early workplace organizing](https://news.ycombinator.com/item?id=50928922)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Hi HN, I built CollectivvsA, a web tool for facilitating the initial phase of workplace organizing. About me: research engineer based in…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-17T01:06:30+00:00 (68h ago)
68. [Show HN: CV Maker – a local-first job search app that works with Claude (MCP)](https://news.ycombinator.com/item?id=50905802)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Hi HN, I built CV Maker during my own job search, because it was long and tedious in ways software should fix. The worst part was rewriting…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-15T15:03:55+00:00 (102h ago)
