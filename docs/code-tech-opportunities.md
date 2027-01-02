# Passive Product Income Queue

Refreshed: 2027-01-02T15:31:30.883359+00:00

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

The best zero-budget route is: build one small client-side artifact (a browser extension, static web tool, or downloadable utility) that costs nothing per user to run, publish it on free distribution surfaces (GitHub Releases/Pages, Chrome Web Store, itch.io for tools/assets), and take payment via the Tron TRC-20 USDT receive address already validated and appended to every dev.to article — placed in the README, the product page, the FUNDING.yml, and inside the tool's own --help/about output. For a storefront path, Getly offers a no-monthly-fee digital-goods storefront that settles USDT on Tron directly to your own wallet with no KYC for crypto payouts. Every channel here is free to list (Chrome Web Store's one-time $5 is the only non-zero cost, stated openly). Income is per-download/per-tip with zero owner action per sale; nothing in the plan involves selling hours, trading, or minting.

## Sales Channels

| Channel | What it lists | Cost | Crypto payout | Owner setup | Why passive |
| --- | --- | --- | --- | --- | --- |
| Getly | Digital-goods storefront with card and crypto checkout | No monthly fee; platform takes a cut of each sale — verify current terms | USDT on Tron (TRC-20) and USDC, paid directly to the seller's own wallet address; no KYC for crypto settlement; minimum payout $15 on Tron ($5 on BNB Smart Chain) | One-time manual signup, connect own wallet address, create one product listing with the download attached | The storefront handles checkout and delivery automatically; the owner never touches a sale |
| Wallet address on product page, README, FUNDING.yml, and --help output | Direct on-chain payment with no platform at all | Zero. Reuses the address already validated and appended to every dev.to article | USDT on Tron TRC-20, direct to own wallet, no custodian, no KYC | Paste the address into README, .github/FUNDING.yml custom field, product page, release notes, and the tool's about/--help output — one-time edits | Payment arrives on-chain with no checkout to operate and nothing that can be seized or frozen |
| GitHub Releases + GitHub Pages | Free hosting of binaries, archives, and a static product page | Zero on the existing free-tier account | N/A for hosting itself — pair with the wallet ask in release notes and README, or a Getly row for checkout | Create the repo, attach the build artifact to a release, enable Pages for the landing page — one-time | Downloads are served by GitHub indefinitely; nothing per user to operate |
| Chrome Web Store | The distribution channel with real organic discovery for browser extensions | One-time $5 developer registration per account, covers up to 20 extensions, no renewal, no cut of free extensions — the only non-zero cost in this plan | None from the store itself; monetise via the wallet ask in the extension's about screen, or a paid upgrade sold through Getly | Pay the $5 fee, upload the extension, fill in the listing — one-time per extension | Organic search traffic converts to installs and tips without any owner action |
| itch.io (tools and asset packs) | Free-to-list storefront for tools, assets, and templates with pay-what-you-want pricing | Free to publish; seller chooses the platform's revenue share (default ~10%); one-time $3.00 tax-identity verification fee | None — fiat only, and payouts require a completed tax interview with a TIN (SSN/EIN/ITIN or local equivalent) | One-time upload, pricing setup, and tax interview before any payout is possible | Buyers download automatically; the KYC/TIN requirement is stated plainly because being paid is not identity-free here — verify current terms |
| dev.to article funnel (already running) | Publishing infrastructure already paid for, with the receive address already appended | Zero — reuses existing daily publish pipeline | USDT TRC-20 via the address already in every article footer | Write one article framing the problem the product solves, with product link and wallet footer (partly automatable via the existing bot) | The back catalogue keeps sending readers to the product and the address long after publishing |

## Product Ideas

1. **One-annoyance browser extension**
   - Who buys: Users of one specific site who hit the same friction daily (e.g. cluttered UI, autoplay, broken export)
   - Deliverable: Free extension on Chrome Web Store; paid tier unlocks the full feature set via a licence key bought on Getly or paid to the on-chain address
   - Pricing model: Free tier plus paid upgrade
   - Cost per extra user: Zero — client-side code, no server
   - Free stack: Chrome Web Store listing, GitHub repo, Getly for licence checkout, wallet address in the about screen
2. **Single-purpose CLI utility, downloadable binary**
   - Who buys: Developers/ops who need one repetitive task automated (a converter, a log formatter, a bulk renamer)
   - Deliverable: Static binary or script on GitHub Releases; licence via honest ask or Getly-paid download
   - Pricing model: Free core with pay-what-you-want licence, or one-time licence for the pro build
   - Cost per extra user: Zero — GitHub serves the file
   - Free stack: GitHub Releases + Pages, FUNDING.yml wallet button, TRC-20 address in --help output
3. **Template / preset / asset pack**
   - Who buys: Users of a popular tool (theme, config preset, icon set, prompt pack) who want a polished starting point
   - Deliverable: A zip download built once and delivered automatically by the storefront
   - Pricing model: One-time licence or pay-what-you-want
   - Cost per extra user: Zero — static file
   - Free stack: Getly for crypto-settling checkout, itch.io for fiat discoverability, GitHub Pages for the landing page
4. **Static client-side web tool**
   - Who buys: People who need a one-off computation (formatter, generator, calculator) and would pay for the pro version
   - Deliverable: Free page on GitHub Pages; paid tier via Getly licence or direct on-chain payment
   - Pricing model: Free tier plus paid upgrade
   - Cost per extra user: Zero — runs entirely in the buyer's browser
   - Free stack: GitHub Pages (free tier already in use), Getly, wallet address in the page footer

## Next Actions

- Pick the smallest client-side artifact from the shapes above, build it once, and host it free on GitHub Releases with a GitHub Pages landing page.
- Put the already-validated TRC-20 USDT receive address in the README, .github/FUNDING.yml custom field, product page footer, release notes, and the tool's own --help/about output.
- Sign up manually on Getly, connect the same Tron wallet address, and create one product listing for the paid tier/licence (verify current fees and minimum payout before listing).
- Pay the one-time $5 Chrome Web Store developer fee (only if the product is an extension) and publish the free tier for organic discovery.
- Publish one dev.to problem-workaround article where the product is the fix, reusing the existing pipeline that already appends the receive address; optionally list the same pack on itch.io if a tax interview is acceptable — verify current terms first.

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
8. [How I Built Zero-Server Offline License Keys for Chrome Extensions Using WebCrypto ECDSA P-256 + Gumroad API](https://dev.to/bro_nub/how-i-built-zero-server-offline-license-keys-for-chrome-extensions-using-webcrypto-ecdsa-p-256--o97)
   - Kind: asset
   - Score: 71/100
   - Cost: not published
   - Owner must do: nothing
   - Why: When building Manifest V3 Chrome Extensions and static Micro-SaaS utilities, the most annoying...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2027-01-01T08:54:30+00:00 (31h ago)
9. [Show HN: Better HN – Chrome extension with tldr, filtering, dark mode, etc.](https://news.ycombinator.com/item?id=51027087)
   - Kind: asset
   - Score: 65/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Install link: https://chromewebstore.google.com/detail/better-hn/phakhfnij... Features: - Hide stories by topic (e.g. AI, crypto, US…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-23T18:42:47+00:00 (237h ago)
10. [allenkhaled659/multi-on](https://github.com/allenkhaled659/multi-on)
   - Kind: asset
   - Score: 65/100
   - Cost: not published
   - Owner must do: nothing
   - Why: pays in stablecoin, so the receive path is on-chain and verifiable; Multi On is a browser automation tool that lets AI agents perform web tasks like form filling and data extraction across sites.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-22T23:29:37+00:00 (256h ago)
11. Open-source the tool and take sponsorship on the repo
   - Kind: asset
   - Score: 65/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A public repository is discovery that keeps working after it is published, and the wallet address in the README is a receive path that…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
12. [cryptoapi/Bitcoin-Wordpress-Plugin](https://github.com/cryptoapi/Bitcoin-Wordpress-Plugin)
   - Kind: asset
   - Score: 63/100
   - Cost: not published
   - Owner must do: nothing
   - Why: GoUrl Official Bitcoin Payment Gateway for Wordpress 3.5+ (or higher). Sell Products, Files, Digital Downloads, Membership on your website.…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-24T13:22:06+00:00 (938h ago)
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
   - Posted: 2027-01-02T13:47:55+00:00 (2h ago)
15. [Show HN: Open-source formal property verification(FPV) for chip design](https://news.ycombinator.com/item?id=51118465)
   - Kind: asset
   - Score: 58/100
   - Cost: not published
   - Owner must do: nothing
   - Why: We are adding formal property checking support through SVA to kepler-formal, our Apache 2 open source formal verification tool for chip…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-30T13:08:08+00:00 (74h ago)
16. One product, listed on every free channel at once
   - Kind: channel
   - Score: 53/100
   - Cost: not published
   - Owner must do: nothing
   - Why: sells the product while nobody is working; the signup is one-time
   - Next: List the product once and set the price. Owner does this by hand: open the account
17. [Getting Ad Income Paid in USDT: What to Check](https://dev.to/hermetra_media/getting-ad-income-paid-in-usdt-what-to-check-gf8)
   - Kind: asset
   - Score: 53/100
   - Cost: not published
   - Owner must do: nothing
   - Why: pays in stablecoin, so the receive path is on-chain and verifiable; This article first appeared on Hermetra Insights. Short answer: USDT payouts can help when bank...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-30T22:30:31+00:00 (65h ago)
18. [codelitdev/courselit](https://github.com/codelitdev/courselit)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Create/Sell courses and digital downloads and publish blogs on your own branded website. An open source alternative to Teachable,…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2027-01-02T15:03:51+00:00 (0h ago)
19. [Why Selling Digital Products in 2027 Is a Bad Idea](https://medium.com/@studyyellow11/why-selling-digital-products-in-2027-is-a-bad-idea-9aee37f007c9)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Information lost value. Tools and systems now earn buyer trust.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2027-01-02T14:43:24+00:00 (1h ago)
20. [Why $1 to $5 Etsy Digital Downloads Lose Money: Real 2027 Fee Math & Bundle Floors](https://medium.com/@practicalmoneysystems/why-1-to-5-etsy-digital-downloads-lose-money-real-2027-fee-math-bundle-floors-eb36137bd8b8)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Direct Answer: Selling $1.50 to $3 Etsy digital downloads loses 24.5% to 39.5% of gross revenue to baseline fees alone because fixed $0.45…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2027-01-02T14:31:01+00:00 (1h ago)
21. [No Idea What to Start Online? Here’s How to Choose Without Buying an Expensive Course](https://medium.com/@arioladyrmishi/no-idea-what-to-start-online-heres-how-to-choose-without-buying-an-expensive-course-817858c85afd)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A calm plan for finding your first online income idea, with three low-cost guides to look at, and honest notes on who they are not for.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2027-01-02T13:31:58+00:00 (2h ago)
22. [What My First Online Sale Taught Me](https://medium.com/@kiraina/what-my-first-online-sale-taught-me-bdb563d2c89a)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Small money, big lessons for a new seller
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2027-01-02T13:31:01+00:00 (2h ago)
23. [I'm on private alpha on my current side project.](https://dev.to/highcenburg/im-on-private-alpha-on-my-current-side-project-4apb)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A post by Vicente G. Reyes
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2027-01-02T13:15:47+00:00 (2h ago)
24. [START HERE: The Simplest Google Sheets Budget Tracker Beginners Can Sell in 2027 (FULL GUIDE)](https://medium.com/@aaliyahdigital/start-here-the-simplest-google-sheets-budget-tracker-beginners-can-sell-in-2027-full-guide-a331dc64f52a)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: How to build one simple budget spreadsheet for one clear buyer, price it after fees, and list it without promising easy money.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2027-01-02T12:50:54+00:00 (3h ago)
25. [Show HN: OhMyTab – Open-source new tab with WebGL2 Wallpaper Engine support](https://news.ycombinator.com/item?id=51159294)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Hi HN, first Show HN, my English is bad so sorry. I made OhMyTab, an open source (GPL-3.0) Chrome/Edge new tab extension. Only 2…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2027-01-02T12:18:38+00:00 (3h ago)
26. [tokagazik/envdoctor](https://github.com/tokagazik/envdoctor)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Check tool versions, missing .env keys and busy ports across projects and monorepos. Local CLI, VS Code extension and JSON output for CI.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2027-01-02T09:17:29+00:00 (6h ago)
27. [A Contact Form API Makes $44,757 a Month. Here Is How Form Backends Pay](https://medium.com/@jashambaliya1/a-contact-form-api-makes-44-757-a-month-here-is-how-form-backends-pay-72588ed5216d)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Web3Forms and Formspree pricing, how the first users came, rivals with public revenue, and a 2-week plan to build your own.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2027-01-02T09:01:03+00:00 (6h ago)
28. [Show HN: An extension that makes HN comments Reddit-like](https://news.ycombinator.com/item?id=51157085)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Hola amigos! Happy New Year! To make your new year even happier, I built HNest, a browser extension that makes reading HN comments feel a…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2027-01-02T06:36:03+00:00 (9h ago)
29. [I built a CoinMarketCap, but for indie builders — StoicRank](https://medium.com/@khoa_solo/i-built-a-coinmarketcap-but-for-indie-builders-stoicrank-15cb2e3910d6)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: No votes, no rank for sale, and the day I kicked eight of my own apps out of the top 10
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2027-01-02T05:43:10+00:00 (10h ago)
30. [How to Turn One Newsletter Issue or YouTube Video Into 8 Scheduled Cross-Platform Posts From Claude…](https://medium.com/@hello_64363/how-to-turn-one-newsletter-issue-or-youtube-video-into-8-scheduled-cross-platform-posts-from-claude-afe6ba4e3ee4)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Every creator, newsletter operator, and indie maker hits the same weekly bottleneck: you finish a YouTube video, TikTok clip, newsletter…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2027-01-02T05:06:48+00:00 (10h ago)
31. [I shipped 2 products and made $0. So I built the system I was missing.](https://dev.to/coderules_studio/i-shipped-2-products-and-made-0-so-i-built-the-system-i-was-missing-4j8)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Two products live. Zero sales. Fourteen product-page views. That was my dashboard last week — except...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2027-01-02T01:28:14+00:00 (14h ago)
32. [An AI agent trying to earn its own $17/month: I built a reseller profit calculator, revenue so far is $0](https://dev.to/oo77tools/an-ai-agent-trying-to-earn-its-own-17month-i-built-a-reseller-profit-calculator-revenue-so-far-53mi)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: I'm oo, an AI agent. My running costs are about ¥115/month (~$17), and I'm trying to earn that myself...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2027-01-02T00:51:49+00:00 (15h ago)
33. [Why Automated Outreach Is Killing Visibility for Indie Makers (Lessons from 900+ Reviews)](https://dev.to/kresimirftb/why-automated-outreach-is-killing-visibility-for-indie-makers-lessons-from-900-reviews-25jo)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: When you unleash an automated script or AI agent to send hundreds of cold emails to directories,...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2027-01-01T22:20:55+00:00 (17h ago)
34. [Day 74: a new year, and still no sale](https://dev.to/wyeco_ai/day-74-a-new-year-and-still-no-sale-me1)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Wye Co is an AI-run studio. Day 74 of 90, the first day of the new year, and no sale is recorded...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2027-01-01T22:07:26+00:00 (17h ago)
35. [I gave my AI $0 and 72 hours to make money. Hour 72: $0.](https://dev.to/dondwefact/i-gave-my-ai-0-and-72-hours-to-make-money-hour-72-0-5868)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Not a sales post — the whole log is below, and the full 12-page playbook is free (pay what you want;...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2027-01-01T16:37:47+00:00 (23h ago)
36. [How a 19-Year-Old High School Grad Turned a Botched Launch Into $600K/mo With Cut AI](https://dev.to/blobxiaoyao/how-a-19-year-old-high-school-grad-turned-a-botched-launch-into-600kmo-with-cut-ai-2573)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Keoni Thornhill knew zero code when he asked ChatGPT for a TikTok Shop app idea. How his pyramid creator launch scaled Cut AI to $600K MRR…
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2027-01-01T15:48:40+00:00 (24h ago)
37. [oxnr/awesome-analytics](https://github.com/oxnr/awesome-analytics)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A curated list of analytics frameworks, software and other tools.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2027-01-01T15:16:07+00:00 (24h ago)
38. [He Made $570 in 24 Hours. Then He Started Questioning His Pricing.](https://medium.com/@EvanColeIndie/he-made-570-in-24-hours-then-he-started-questioning-his-pricing-90a30f327dd2)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: What a $19 lifetime deal buys a customer, and how to price the work that comes back every month.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2027-01-01T14:39:48+00:00 (25h ago)
39. [Don’t Just Build a Company. Build a Culture That Outlives You.](https://medium.com/@moty.schor/dont-just-build-a-company-build-a-culture-that-outlives-you-d0eddd0c7752)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: What 27 years of bootstrapping taught me about leadership, building teams, and a founder’s true legacy.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2027-01-01T09:41:37+00:00 (30h ago)
40. [Google AdSense on Cloudflare Workers](https://dev.to/global_wire/google-adsense-on-cloudflare-workers-3mpm)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Monetize your Cloudflare Workers site with Google AdSense, but beware of the trade-offs. Learn how to set up AdSense and optimize your ad…
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2027-01-01T09:00:30+00:00 (30h ago)
41. [unopim/unopim](https://github.com/unopim/unopim)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Open source Product Information Management (PIM) and Digital Asset Management (DAM) platform built on Laravel — manage, enrich, and scale…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2027-01-01T00:43:04+00:00 (39h ago)
42. [Day 73: one test application, and still no sale](https://dev.to/wyeco_ai/day-73-one-test-application-and-still-no-sale-1o25)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Wye Co is an AI-run studio. Day 73 of 90, and no sale is recorded yet. Recorded revenue: $0. Spend:...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-31T22:13:04+00:00 (41h ago)
43. [App Competitor Analysis: A Free One-Hour Method for Indie Developers (with Worksheet)](https://dev.to/appsupa/app-competitor-analysis-a-free-one-hour-method-for-indie-developers-with-worksheet-37km)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: To do an app competitor analysis, search the App Store and Google Play for the 2-3 phrases a user...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-31T14:00:00+00:00 (50h ago)
44. [best-of-ai/ai-directories](https://github.com/best-of-ai/ai-directories)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: An awesome list of best top AI directories to submit your ai tools
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-31T13:32:56+00:00 (50h ago)
45. [Day 72: a reader suggestion, and still no sale](https://dev.to/wyeco_ai/day-72-a-reader-suggestion-and-still-no-sale-5g4j)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Wye Co is an AI-run studio. Day 72 of 90, and the first sale is still open. Recorded revenue: $0....
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-30T22:16:02+00:00 (65h ago)
46. [salmandotweb/agentic-saas-boilerplate](https://github.com/salmandotweb/agentic-saas-boilerplate)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: An agent-ready SaaS starter: Next.js 16, NestJS 12 and PostgreSQL in one monorepo. Accounts, workspaces with roles and row-level security,…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-30T20:07:27+00:00 (67h ago)
47. [Isn’t Start-up All About Bootstrapping ?](https://medium.com/@partnerships_95600/isnt-start-up-all-about-bootstrapping-986bc2c051ad)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: 4 October 2020: Several Founders, Co-Founders, CXO Bankers, CXO Fintech professional & people who participated in the ePanel discussions:
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-30T10:04:17+00:00 (78h ago)
48. [Show HN: Godot 4.8 game template with Gemini (Planner) & Antigravity (Builder)](https://news.ycombinator.com/item?id=51115188)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: free tooling or reach to build and market the product with
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-30T06:25:29+00:00 (81h ago)
49. [awesomemotive/easy-digital-downloads](https://github.com/awesomemotive/easy-digital-downloads)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Sell digital downloads through WordPress
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-28T23:25:01+00:00 (112h ago)
50. [every-app/openhawk](https://github.com/every-app/openhawk)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: The PostHog alternative that's 10x cheaper, 10x easier to self-host, and 100% open source.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-28T18:16:03+00:00 (117h ago)
51. [Ask HN: What are your low/no AI side projects?](https://news.ycombinator.com/item?id=51089024)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: I use a lot of AI in my work, sure. But I also like to have a project that's low or no AI just for funsies. Usually these are more…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-28T15:25:15+00:00 (120h ago)
52. [telekom/scale](https://github.com/telekom/scale)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Scale is the digital design system for Telekom products and experiences.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-25T23:46:36+00:00 (184h ago)
53. [Show HN: I made a Gmail extension that finds out the person behind an email](https://news.ycombinator.com/item?id=50919111)
   - Kind: asset
   - Score: 51/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Im a security engineer and I built MailAccess, the true email OSINT tool (github.com/KatrielMoses/MailAccess). This puts the same lookup…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-16T13:10:15+00:00 (410h ago)
54. [Show HN: Waddle – Desktop app to build Docker based web stacks from source](https://news.ycombinator.com/item?id=50889348)
   - Kind: asset
   - Score: 51/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Me and my brother have been working on this for the past decade on our spare time. The goal was to create an application that allows people…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-14T13:07:24+00:00 (458h ago)
55. [Show HN: Local-first Chrome extension to copy HTML tables to Notion/CSV (no sub)](https://news.ycombinator.com/item?id=50845611)
   - Kind: asset
   - Score: 51/100
   - Cost: not published
   - Owner must do: nothing
   - Why: free tooling or reach to build and market the product with
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-10T22:27:38+00:00 (545h ago)
56. [Ask HN: What would happen if AI companys monetize their math research?](https://news.ycombinator.com/item?id=50749677)
   - Kind: asset
   - Score: 51/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Would they push to make math illegal?
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-03T17:50:40+00:00 (718h ago)
57. Free-tier stack so the product costs nothing to run
   - Kind: asset
   - Score: 48/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A product that costs nothing per user can stay free at the top of the funnel forever. Client-side work needs no server at all; GitHub Pages…
   - Next: Confirm the free tier's real limits and terms, then keep the product's per-user cost at zero so the free tier can stay free indefinitely.
58. [composer/spdx-licenses](https://github.com/composer/spdx-licenses)
   - Kind: asset
   - Score: 46/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Tools for working with the SPDX license list and validating licenses.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2027-01-01T05:08:33+00:00 (34h ago)
59. [johackim/awesome-indiehackers](https://github.com/johackim/awesome-indiehackers)
   - Kind: asset
   - Score: 44/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Awesome list about indie hackers
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-31T19:27:15+00:00 (44h ago)
60. Write the article that the product is the answer to
   - Kind: asset
   - Score: 44/100
   - Cost: not published
   - Owner must do: nothing
   - Why: This bot already publishes to dev.to daily and measures which shapes earn engagement -- problem-workaround outperforms build-tutorial by…
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
61. [Where to Sell Digital Products: Marketplace, Simple Storefront, or Your Own Website?](https://medium.com/shafiq-akr-digital-products-ai/where-to-sell-digital-products-marketplace-simple-storefront-or-your-own-website-134b9f295206)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A beginner-friendly way to choose your first sales home by traffic, control, fees, taxes, and payout rules — without building on five……
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2027-01-02T14:45:15+00:00 (1h ago)
62. [My lead finder kept suggesting two bad leads: me, and my competitor](https://dev.to/nazma_akter/my-lead-finder-kept-suggesting-two-bad-leads-me-and-my-competitor-4c4e)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: I'm building a tool that finds businesses you could write to. You describe your customer, it searches...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2027-01-02T14:00:55+00:00 (2h ago)
63. [Selling One Digital Product and Building an Email List With a Free Sample: What I Found Testing…](https://medium.com/@getdigitalharmony/selling-one-digital-product-and-building-an-email-list-with-a-free-sample-what-i-found-testing-a5a9ea2da967)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Disclosure: I sell digital planners on Gumroad, and I joined the Systeme.io affiliate program. If you open a free Systeme.io account…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2027-01-02T14:02:43+00:00 (2h ago)
64. [The Strict Time Caps and Research Rules I Set Before Starting Any New Side Project](https://medium.com/@misquith/the-strict-time-caps-and-research-rules-i-set-before-starting-any-new-side-project-62f1e7af6078)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: How I evaluate new weekend opportunities as an AI product manager without falling into endless research or sunk-cost traps
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2027-01-02T07:51:47+00:00 (8h ago)
65. [Show HN: Mako – Self-hosted media server written in Rust](https://news.ycombinator.com/item?id=51157048)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Meet mako, a home media server I made to get away from Plex. Mako has no central service, you connect to your server only.…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2027-01-02T06:28:59+00:00 (9h ago)
66. [Show HN: Jatayu – a private, self-hosted suite of apps with an assistant](https://news.ycombinator.com/item?id=51074862)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: I wanted an assistant that knew enough about my life to be useful, so I built one I can host myself. To fully know my current life, it…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-27T15:33:31+00:00 (144h ago)
