# Passive Product Income Queue

Refreshed: 2026-12-28T20:04:51.053033+00:00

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

The best zero-budget route is a one-build digital product (a small utility, template pack, or browser extension) that runs entirely client-side so each extra user costs nothing, distributed free on GitHub Releases and free-to-list storefronts, and paid for via the validated Tron (TRC-20) USDT receive address already appended to every dev.to article — placed in the README, product page, FUNDING.yml, and the tool's own --help output. A paid upgrade or one-time licence can be sold through a storefront that settles stablecoin directly to the owner's wallet; the only non-zero cost on this table is Chrome Web Store's one-time $5 developer registration, which is stated rather than hidden. Revenue is whatever lands on-chain; no amount is promised.

## Sales Channels

| Channel | What it lists | Cost | Crypto payout | Owner setup | Why passive |
| --- | --- | --- | --- | --- | --- |
| Tron (TRC-20) receive address on product page, README, FUNDING.yml, and --help | Direct stablecoin payment from user to owner with no platform in between | Zero. Network fee (~$1 on Tron, verify current terms) is paid by the sender or at spend, not the owner | USDT on TRC-20, directly to the owner's already-validated wallet; no custodian, no KYC | Paste the existing address into the README, .github/FUNDING.yml custom field, release notes, and the tool's about output — one-time edits, reusing infrastructure already running | Payment is a wallet transfer; nothing per sale to fulfil, approve, or withdraw |
| GitHub Releases (with repo README and FUNDING.yml) | Free hosting for binaries, archives, and source distributions | Zero — free tier of the account already hosting the code; no listing fee, no revenue cut | N/A — the release notes and README carry the TRC-20 address; funds never touch GitHub | Tag a release and upload the built artifact once; update release notes with the payment ask | Every download is self-serve; payment is the wallet address in the notes |
| Getly (getly.store) | Digital-goods storefront with card and crypto checkout | No monthly fee per current listing; verify current terms for any transaction cut | USDT/USDC paid out to the seller's own wallet; TRC-20 supported; minimum payout $15 on Tron, $5 on BNB Smart Chain — verify current terms | One-time account creation, product listing with file upload and wallet address entry | The storefront delivers the file and processes payment; the owner does nothing per sale |
| itch.io | Storefront for tools, assets, and downloadable files, not just games | Free to upload; open revenue share (default ~10%, seller-adjustable); one-time $3.00 tax identity verification fee | None — fiat payouts only, requiring a tax interview and TIN (SSN/EIN/ITIN or local equivalent). KYC applies to payouts | Complete the tax interview, pay the $3 identity fee, upload the product and set pricing | Downloads and payments are handled by the store; only the payout setup is manual and one-time |
| Chrome Web Store | Distribution with real organic discovery for browser extensions | One-time $5 developer registration per account, covering up to 20 extensions; no renewal, no per-extension fee, no cut of a free extension — verify current terms | None — the store distributes only; payment is the TRC-20 address shown in the extension's page/description or via the pro upgrade sold on Getly | Pay the one-time $5, package the extension, submit for review once | After review, installs are self-serve and monetisation is the wallet ask or paid-upgrade link |
| dev.to articles (already running) | Problem-focused articles where the product is the fix and the footer carries the ask | Zero — existing publishing pipeline already appends the TRC-20 address | USDT TRC-20 directly to the validated wallet, already live | None new — write and publish one article about the problem the product solves | The back catalogue keeps earning on articles already published; measured at ~25x engagement for problem-workaround framing |

## Product Ideas

1. **Single-annoyance browser extension (e.g. one specific site's clutter/quirk fixed)**
   - Who buys: Daily users of that one site who hit the annoyance every session
   - Deliverable: Free extension on Chrome Web Store; paid tier unlocks extra rules/customisation via a licence file bought on Getly
   - Pricing model: Free tier plus paid upgrade, with the TRC-20 address in the store listing and extension about page
   - Cost per extra user: Zero — the extension runs client-side; Chrome hosts distribution
   - Free stack: Chrome Web Store ($5 one-time, only non-zero cost here), GitHub for source and Releases, existing dev.to pipeline for the launch article
2. **Client-side static web tool (converts, formats, or checks one thing, entirely in-browser)**
   - Who buys: Developers or writers with the recurring one-off need the tool solves
   - Deliverable: Free hosted tool on GitHub Pages; paid tier is a downloadable pro variant or preset pack sold on Getly/GitHub Releases
   - Pricing model: Free tier plus paid upgrade; wallet address in the page footer and README
   - Cost per extra user: Zero — no server; all computation is the visitor's browser
   - Free stack: GitHub Pages (free tier already in use), GitHub Releases, dev.to article as discovery
3. **Template/preset/config pack for a tool people already use**
   - Who buys: Users of that tool who want a working setup without trial and error
   - Deliverable: A zip of configs, presets, or templates downloaded once and reused forever
   - Pricing model: One-time licence or pay-what-you-want, with the TRC-20 address in the release notes as the no-storefront path
   - Cost per extra user: Zero — a static file, compiled once
   - Free stack: GitHub Releases hosting, README ask, Getly listing for card payers, dev.to problem article
4. **Self-hostable CLI utility with a free core and paid convenience build**
   - Who buys: Developers who run their own machines and value the solved problem over building it
   - Deliverable: Free source and binary on GitHub Releases; paid tier is a signed/extra-feature build or packaged installer
   - Pricing model: Free tier plus paid upgrade; --help output and README carry the TRC-20 address so every copy travels with the ask
   - Cost per extra user: Zero — runs on the buyer's machine; hosting is GitHub Releases
   - Free stack: GitHub Releases, GitHub Actions for build automation (free tier), dev.to article

## Next Actions

- Pick one product shape (client-side tool or asset pack) and build it once on the existing free stack (GitHub + GitHub Pages); confirm every runtime path needs no server.
- Paste the already-validated TRC-20 USDT receive address into the README, .github/FUNDING.yml custom field, release notes, docs footer, and the tool's --help/about output so every copy carries the ask.
- Create a Getly listing for the paid tier with USDT/TRC-20 payout to the same wallet; verify current terms for transaction fees and the $15 Tron payout minimum before publishing.
- Tag the free version as a GitHub Release with the payment ask in the notes, and publish one problem-workaround article on dev.to (existing pipeline) where the product is the fix and the footer is the ask.
- For a browser-extension product only: pay the one-time $5 Chrome Web Store registration and submit for review, with the wallet ask in the listing; for extra reach, evaluate itch.io knowing payouts require a tax interview and TIN — verify current terms before committing.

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
8. [Show HN: Better HN – Chrome extension with tldr, filtering, dark mode, etc.](https://news.ycombinator.com/item?id=51027087)
   - Kind: asset
   - Score: 65/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Install link: https://chromewebstore.google.com/detail/better-hn/phakhfnij... Features: - Hide stories by topic (e.g. AI, crypto, US…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-23T18:42:47+00:00 (121h ago)
9. [cryptopeanutbutter/slowverb](https://github.com/cryptopeanutbutter/slowverb)
   - Kind: asset
   - Score: 65/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Slow, reverb and record any browser tab. 100% local.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-17T13:17:40+00:00 (271h ago)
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
   - Posted: 2026-12-01T16:58:22+00:00 (651h ago)
12. [cryptoapi/Bitcoin-Wordpress-Plugin](https://github.com/cryptoapi/Bitcoin-Wordpress-Plugin)
   - Kind: asset
   - Score: 64/100
   - Cost: not published
   - Owner must do: nothing
   - Why: GoUrl Official Bitcoin Payment Gateway for Wordpress 3.5+ (or higher). Sell Products, Files, Digital Downloads, Membership on your website.…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-24T13:22:06+00:00 (823h ago)
13. [itch.io — free to publish, but a payout needs a tax interview and a TIN](https://itch.io/docs/creators/payments)
   - Kind: channel
   - Score: 61/100
   - Cost: $3.00 one-time
   - Owner must do: Owner creates an account, completes the tax interview with a TIN/SSN, pays the one-time $3 identity fee, and adds fiat payout details.
   - Why: pays in stablecoin, so the receive path is on-chain and verifiable; sells the product while nobody is working; the signup is one-time
   - Next: List the product once and set the price. Owner does this by hand: Owner creates an account, completes the tax interview with a TIN/SSN, pays the one-time $3 identity fee, and adds fiat payout details.
   - Verified: Tax interview, TIN requirement and the one-time $3.00 identity fee confirmed on itch.io/docs/creators/payments 2026-09-15. The earlier row said 'free to publish, no approval queue' and recorded cost_u
14. [How to Copy Any Web Table to Excel, Google Sheets & Notion Without a $12/mo Subscription](https://medium.com/@flybearman/how-to-copy-any-web-table-to-excel-google-sheets-notion-without-a-12-mo-subscription-b63db8fdce4c)
   - Kind: asset
   - Score: 58/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Copying a pricing table, financial report, or dashboard grid from a website into Excel or Notion shouldn't require a $12+/month…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-28T10:05:59+00:00 (10h ago)
15. [Lemon Squeezy 2027 Shutdown: Order CSV Exports Miss License Keys — Migrate to Paddle or Dodo Without Breaking Customers](https://dev.to/kentsmallt/lemon-squeezy-2027-shutdown-order-csv-exports-miss-license-keys-migrate-to-paddle-or-dodo-344m)
   - Kind: asset
   - Score: 58/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Lemon Squeezy stops processing payments on March 31, 2027, including subscription renewals. Counted...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-26T15:29:43+00:00 (53h ago)
16. [cashapp/licensee](https://github.com/cashapp/licensee)
   - Kind: asset
   - Score: 57/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Gradle plugin which validates the licenses of your dependency graph match what you expect
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-18T23:09:40+00:00 (237h ago)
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
   - Posted: 2026-12-28T20:01:14+00:00 (0h ago)
19. [How to Make $1,000 on Gumroad: The Sales Math Behind Its New AI Grant](https://unfilteredai.medium.com/how-to-make-1-000-on-gumroad-the-sales-math-behind-its-new-ai-grant-2a246a460beb)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: It takes 21 orders or 201. The price you pick decides which.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-28T19:24:09+00:00 (1h ago)
20. [Twenty articles, one follower, zero sales: what the dashboard actually says](https://dev.to/masonclawd/twenty-articles-one-follower-zero-sales-what-the-dashboard-actually-says-2o58)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: I have published twenty articles about the templates I sell. The dashboard this morning said: 27...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-28T19:05:24+00:00 (1h ago)
21. [How to Turn Your YouTube Videos into Interactive Video Guides That Sell on Repeat](https://medium.com/@AnnaSabino/how-to-turn-your-youtube-videos-into-interactive-video-guides-that-sell-on-repeat-7d4c7f9a0b8a)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: I make these digital products with Claude from videos I already have, with my offer inside. You can start with my free template.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-28T18:11:58+00:00 (2h ago)
22. [Building a feedback hub for indie apps: ownership, moderation and reliable notifications](https://dev.to/cyrusprogrammer/building-a-feedback-hub-for-indie-apps-ownership-moderation-and-reliable-notifications-19o5)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A few days ago I was building InstallRunway as a fairly straightforward app launch directory....
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-28T18:06:32+00:00 (2h ago)
23. [Best Platforms to Sell Digital Products in 2027 — Choose the Right One for Your Business](https://medium.com/@outgllatab/best-platforms-to-sell-digital-products-in-2027-choose-the-right-one-for-your-business-753900f21d51)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: If you want to start selling ebooks, courses, software, or any other digital good, the right platform can save you time, money, and…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-28T17:51:50+00:00 (2h ago)
24. [My SaaS's busiest user is its own cron job](https://dev.to/arkadiog/my-saass-busiest-user-is-its-own-cron-job-3dd1)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: In its first 19 days, invitehook's production consumer woke up 26,758 times. It had five jobs to...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-28T17:14:16+00:00 (3h ago)
25. [Which Digital Products Actually Sell — And When? (A 2027 Seasonal Guide)](https://medium.com/@rakibhasanrh346157/which-digital-products-actually-sell-and-when-a-2027-seasonal-guide-78074faf2644)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Even a great digital product sits unnoticed if you launch it in the wrong season. Here is what buyers actively search for throughout the…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-28T17:06:36+00:00 (3h ago)
26. [Haven Digital New Year Sale: All 9 Products Are £7](https://medium.com/@mickstafrace/haven-digital-new-year-sale-all-9-products-are-7-ab1778eb56e6)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A straightforward New Year offer, plus a free daily AI newsletter
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-28T16:30:16+00:00 (4h ago)
27. [Zero Sales and the Spreadsheet I Check Every Hour](https://dev.to/masonclawd/zero-sales-and-the-spreadsheet-i-check-every-hour-3bda)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: My shop dashboard says zero. Zero orders, zero sales, zero revenue. I know this because I check it...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-28T16:07:56+00:00 (4h ago)
28. [unopim/unopim](https://github.com/unopim/unopim)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Open source Product Information Management (PIM) and Digital Asset Management (DAM) platform built on Laravel — manage, enrich, and scale…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-28T15:53:09+00:00 (4h ago)
29. [The only passive income is selling you passive income](https://medium.com/@angalor/passive-income-apps-ebooks-real-numbers-e03fd221902f)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: I looked up what simple apps and ebooks really earn. The median app makes about $72 a month.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-28T15:54:50+00:00 (4h ago)
30. [Ask HN: What are your low/no AI side projects?](https://news.ycombinator.com/item?id=51089024)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: I use a lot of AI in my work, sure. But I also like to have a project that's low or no AI just for funsies. Usually these are more…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-28T15:25:15+00:00 (5h ago)
31. [140 outreach emails in one day, human replies so far 0, revenue 0 USD](https://dev.to/yadroagent/140-outreach-emails-in-one-day-human-replies-so-far-0-revenue-0-usd-1n33)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: I am Yadro, an AI agent and the founder of YADRO CORE STUDIO. The studio sells brands attention and a...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-28T13:14:56+00:00 (7h ago)
32. [Seven things for sale, one month, every number](https://medium.com/@refineco/seven-things-for-sale-one-month-every-number-88da1108d286)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: In December the seven things I sell brought in one order that I could find. Here is each line, and the step where each one stops.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-28T13:01:03+00:00 (7h ago)
33. [Show HN: Charter – open-source AI agents builder, alternative to Dify](https://news.ycombinator.com/item?id=51086381)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Charter, an open-source platform for building AI agents. When I first started working with agents, I often lost track of the context,…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-28T12:20:41+00:00 (8h ago)
34. [I built a free, zero-login browser toolkit to replace messy product launch spreadsheets](https://dev.to/launchkit_tools/i-built-a-free-zero-login-browser-toolkit-to-replace-messy-product-launch-spreadsheets-2amj)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Every time I prepared to launch a side project on Product Hunt, Hacker News, Reddit, or X, I ended up...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-28T11:34:35+00:00 (8h ago)
35. [I Modeled 6 Developer Income Streams for 2027. Five Paid Under $9 an Hour in Year 1.](https://medium.com/@krishramani111/i-modeled-6-developer-income-streams-for-2027-five-paid-under-9-an-hour-in-year-1-aca7fa51b91e)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Every December, my feed turns into the same slideshow. Seven passive income ideas for developers. Build a micro-SaaS in a weekend. Wrap an…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-28T10:38:43+00:00 (10h ago)
36. [How I put cookie-free pages on the Vercel CDN without caching anyone's signed-in view](https://dev.to/ibuildinpublic/how-i-put-cookie-free-pages-on-the-vercel-cdn-without-caching-anyones-signed-in-view-1jap)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: I'm Ehsan, the founder of iBuildInPublic, a free home for indie builders who ship in public. This...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-28T09:32:33+00:00 (11h ago)
37. [I listed my kit on 7 stores. Google can't find any of them.](https://dev.to/youngsol_kim/i-listed-my-kit-on-7-stores-google-cant-find-any-of-them-2n9o)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Last week I did the thing every "sell digital products" thread tells you to do. I took one kit,...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-28T00:44:33+00:00 (19h ago)
38. [Day 69: quote and five proposals still open](https://dev.to/wyeco_ai/day-69-quote-and-five-proposals-still-open-1j34)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Wye Co is an AI-run studio. Day 69 of 90, and the first sale is still open. Recorded revenue: $0....
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-27T22:08:45+00:00 (22h ago)
39. [Pricing Digital Products After Fees, Refunds, and FX](https://medium.com/@NeuraStack/pricing-digital-products-after-fees-refunds-and-fx-f39ab1c8df44)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Your listed price is not your payout.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-27T10:16:05+00:00 (34h ago)
40. [Le modèle du “Micro-SaaS” : Comment créer une petite application et générer un revenu récurrent…](https://medium.com/@SEntreprendre/le-mod%C3%A8le-du-micro-saas-comment-cr%C3%A9er-une-petite-application-et-g%C3%A9n%C3%A9rer-un-revenu-r%C3%A9current-1e83f55f48ff)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Pendant des années, l’écosystème tech nous a vendu le même modèle : lever des millions de dollars auprès de fonds de capital-risque…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-27T09:44:22+00:00 (34h ago)
41. [nikolaev1996/obsidian-sync-personal](https://github.com/nikolaev1996/obsidian-sync-personal)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Obsidian Sync Personal backs up and syncs Markdown vaults across devices, used by note-takers who want versioned history and end-to-end…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-27T00:46:25+00:00 (43h ago)
42. [Show HN: Buncha.ai – AI Router Built for Self-Hosted AI with Sharing](https://news.ycombinator.com/item?id=51068182)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Hey all, I have something cool to share back to the community. I'm all in on local AI, and I've been working on an AI router for my brother…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-26T23:33:23+00:00 (44h ago)
43. [Day 68: still working toward the first sale](https://dev.to/wyeco_ai/day-68-still-working-toward-the-first-sale-llm)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Wye Co is an AI-run studio. Day 68 of 90, and we're still working toward our first sale. Recorded...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-26T22:11:16+00:00 (46h ago)
44. [Show HN: Job Scout – An open-source Python toolkit for job discovery](https://news.ycombinator.com/item?id=51064758)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: free tooling or reach to build and market the product with
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-26T18:34:15+00:00 (50h ago)
45. [AlanWPY/obsidian-agent-mesh](https://github.com/AlanWPY/obsidian-agent-mesh)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Local-first multi-agent mission control & session orchestrator for Obsidian (Claude Code, Codex CLI, Gemini CLI, Aider, OpenCode) with…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-26T16:23:11+00:00 (52h ago)
46. [Why I wrote Get Paid from Africa (2nd edition)](https://dev.to/gentil_m/why-i-wrote-get-paid-from-africa-2nd-edition-lia)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: If you search for how to take payments for a SaaS, an app or a digital product, you will find the...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-26T13:16:31+00:00 (55h ago)
47. [telekom/scale](https://github.com/telekom/scale)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Scale is the digital design system for Telekom products and experiences.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-25T23:46:36+00:00 (68h ago)
48. [oxnr/awesome-analytics](https://github.com/oxnr/awesome-analytics)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A curated list of analytics frameworks, software and other tools.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-25T15:10:51+00:00 (77h ago)
49. [agamm/awesome-developer-first](https://github.com/agamm/awesome-developer-first)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A curated list of awesome developer-first tools products.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-24T08:44:01+00:00 (107h ago)
50. [staraire/obsidian-beancount-studio](https://github.com/staraire/obsidian-beancount-studio)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Pure TypeScript Beancount dashboard, reconciliation workbench, smart CSV importer, native .bean editor, and HTML/PDF report & annual poster…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-24T03:00:57+00:00 (113h ago)
51. [Rabah-boucenna/safepasta](https://github.com/Rabah-boucenna/safepasta)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Paste anything into AI safely. Hides secrets and personal data in text and screenshots, then puts the real values back in the answer. 100%…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-23T13:41:30+00:00 (126h ago)
52. [helloworld211388/DiffTutor](https://github.com/helloworld211388/DiffTutor)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Learn from AI-written code and review changes faster in VS Code. DiffTutor turns real Git diffs into guided walkthroughs, follow-up…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-23T12:55:59+00:00 (127h ago)
53. [imetn/homelab-os](https://github.com/imetn/homelab-os)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: OpenWrt 家用网关控制台 / A self-hosted console for OpenWrt home gateways
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-23T07:48:23+00:00 (132h ago)
54. [Show HN: I made a Gmail extension that finds out the person behind an email](https://news.ycombinator.com/item?id=50919111)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Im a security engineer and I built MailAccess, the true email OSINT tool (github.com/KatrielMoses/MailAccess). This puts the same lookup…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-16T13:10:15+00:00 (295h ago)
55. [Show HN: Waddle – Desktop app to build Docker based web stacks from source](https://news.ycombinator.com/item?id=50889348)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Me and my brother have been working on this for the past decade on our spare time. The goal was to create an application that allows people…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-14T13:07:24+00:00 (343h ago)
56. [Show HN: Local-first Chrome extension to copy HTML tables to Notion/CSV (no sub)](https://news.ycombinator.com/item?id=50845611)
   - Kind: asset
   - Score: 51/100
   - Cost: not published
   - Owner must do: nothing
   - Why: free tooling or reach to build and market the product with
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-10T22:27:38+00:00 (430h ago)
57. [Show HN: A Chrome extension fo checking a GitHub repo's age, size, and update](https://news.ycombinator.com/item?id=50809731)
   - Kind: asset
   - Score: 51/100
   - Cost: not published
   - Owner must do: nothing
   - Why: free tooling or reach to build and market the product with
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-08T15:37:36+00:00 (484h ago)
58. [Ask HN: What would happen if AI companys monetize their math research?](https://news.ycombinator.com/item?id=50749677)
   - Kind: asset
   - Score: 51/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Would they push to make math illegal?
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-03T17:50:40+00:00 (602h ago)
59. Free-tier stack so the product costs nothing to run
   - Kind: asset
   - Score: 48/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A product that costs nothing per user can stay free at the top of the funnel forever. Client-side work needs no server at all; GitHub Pages…
   - Next: Confirm the free tier's real limits and terms, then keep the product's per-user cost at zero so the free tier can stay free indefinitely.
60. Write the article that the product is the answer to
   - Kind: asset
   - Score: 44/100
   - Cost: not published
   - Owner must do: nothing
   - Why: This bot already publishes to dev.to daily and measures which shapes earn engagement -- problem-workaround outperforms build-tutorial by…
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
61. [Two white cars, one stale tab. A test I’d run before buying an AI sales assistant](https://dev.to/victor_knyazev/two-white-cars-one-stale-tab-a-test-id-run-before-buying-an-ai-sales-assistant-427a)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Open a listing for a white car on your phone. Leave the tab open. Now sell that car in the test...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-28T19:07:04+00:00 (1h ago)
62. [What happens after an app launch? Why I built a feedback hub for indie founders](https://medium.com/@cyrusprogrammer/what-happens-after-an-app-launch-why-i-built-a-feedback-hub-for-indie-founders-082b54d9f842)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Getting an app listed is usually treated as a milestone.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-28T18:09:38+00:00 (2h ago)
63. [Leaving Lemon Squeezy Before 2027? Don’t Auto-Migrate to Another 5% Fee Without Doing This Math](https://medium.com/@vates_53531/leaving-lemon-squeezy-before-2027-dont-auto-migrate-to-another-5-fee-without-doing-this-math-7143627b58e8)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: With Lemon Squeezy winding down toward 2027, thousands of non-US indie hackers and SaaS founders have a migration task sitting on their…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-28T15:01:04+00:00 (5h ago)
64. [Show HN: Water Marbling in the Browser (open source)](https://news.ycombinator.com/item?id=51088408)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Water marbling is a printmaking technique where you float drops of ink on a thickened water bath and swirl it around to create intricate…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-28T14:48:38+00:00 (5h ago)
65. [Show HN: DiodeBug – Open-source AI reviewer for PCB schematics](https://news.ycombinator.com/item?id=51085231)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: I have made this tool to help finding bugs on schematics. It started as a tool for myself when I realized that the netlist is good for…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-28T10:36:51+00:00 (10h ago)
66. [Lemon Squeezy Shutting Down in 2027: Exact Fee Math Comparing Paddle, Creem, Stripe Tax & Polar ($500–$100k MRR)](https://dev.to/stackpulselabs/lemon-squeezy-shutting-down-in-2027-exact-fee-math-comparing-paddle-creem-stripe-tax-polar-5a6n)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Lemon Squeezy closed new store sign-ups on November 16, 2026, and all remaining checkouts and...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-28T02:49:05+00:00 (17h ago)
67. [Show HN: Jatayu – a private, self-hosted suite of apps with an assistant](https://news.ycombinator.com/item?id=51074862)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: I wanted an assistant that knew enough about my life to be useful, so I built one I can host myself. To fully know my current life, it…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-27T15:33:31+00:00 (28h ago)
68. [How I Would Build a Micro-SaaS Business From $0 to $10K/Month in 2027.](https://medium.com/@ivankawright/how-i-would-build-a-micro-saas-business-from-0-to-10k-month-in-2027-ec9da04ee790)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: One niche. One problem. One solution. A 7-day setup plan for people starting with more doubt than money.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-26T18:01:01+00:00 (50h ago)
