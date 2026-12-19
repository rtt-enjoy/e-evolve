# Passive Product Income Queue

Refreshed: 2026-12-19T11:01:14.507159+00:00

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

The best zero-budget route is to build the product once, ship the core free on GitHub Releases (which hosts files free, forever, no approval), and attach the already-validated TRC-20 USDT receive address inside the artifact itself -- README, --help output, docs footer -- so payment needs no platform, no account, and no per-sale action. Layer one crypto-native storefront on top: Getly lists digital goods free, settles USDT/USDC to the seller's own wallet with no KYC and no monthly fee (minimum payout $15 on Tron; other terms -- verify current terms), and it handles card-paying buyers who would never send a chain transaction. Distribution is the free channels: GitHub Releases, the repo itself (README, FUNDING.yml, release notes), dev.to articles the project already publishes, and -- only if the product is a browser extension and the one-time $5 is acceptable -- the Chrome Web Store, the on

## Sales Channels

| Channel | What it lists | Cost | Crypto payout | Owner setup | Why passive |
| --- | --- | --- | --- | --- | --- |
| Wallet ask on the product page, README, --help, and release notes | Prints the validated TRC-20 USDT address wherever the product is seen or run, so a user can pay with no platform at all. | Zero. No listing fee, no cut, no account. | USDT on Tron (TRC-20), direct to the existing receive address; nothing custodial. | Paste the same address already appended to dev.to articles into the README, the --help output, a docs footer, and each release body -- one editing pass. | Payment is a chain transfer to a static address; there is no intermediary to trigger, so no owner action exists per sale. |
| GitHub Releases + repository (README, FUNDING.yml, releases) | Hosts the downloadable product and its source free, with no storefront, no approval queue, no identity check. | Zero on the free tier; no per-download fee. | None built in; the address in FUNDING.yml's custom: field, the README, and each release body is the receive path. | Create the release, write the README and FUNDING.yml once; the account that hosts the code is the only account needed. | Downloads are served by GitHub; the ask travels inside the artifact, so every copy and fork carries the receive address. |
| Getly | Digital-goods storefront that lists the paid upgrade and delivers it to the buyer automatically. | Free to list, no monthly fee; minimum payout $15 on Tron ($5 on BNB Smart Chain) with a roughly $0.50-1 Tron network fee -- other fee details, verify current terms. | USDT/USDC including TRC-20, paid out to the seller's own wallet address, no KYC for crypto settlement. | One signup, one product listing, and entering the existing Tron address as the payout address. | The storefront delivers the file on purchase, so a sale is a buyer-side action that settles on-chain without the owner. |
| Chrome Web Store (only if the product is an extension) | Distributes the extension to the only audience searching for extensions, with real organic discovery. | One-time $5 developer registration per account, no renewal, no per-extension fee, covers up to 20 extensions; the store takes no cut of a free extension. | None; monetisation is the wallet ask inside the extension or a paid upgrade sold through Getly. | Pay the $5 once, upload the extension, publish -- the only non-zero cost in this plan. | A free listing is served by the store; the upgrade and the address inside the extension do the earning. |
| dev.to articles (already running) | Publishes the problem-focused article where the product is the fix, with the receive address already appended by the existing pipeline. | Zero; the publishing infrastructure is already paid for. | The existing TRC-20 footer address. | Write one article about the problem the product solves; the footer ask is already automated. | Articles in the back catalogue keep being read, and the footer ask keeps being shown, with no further work. |
| itch.io (fallback only) | Lists tools and asset packs free to upload with pay-what-you-want pricing and no approval queue. | Free to publish; open revenue sharing lets the seller choose the platform's cut (default around 10%) -- verify current terms. | Fiat only; payout requires a completed tax interview with a TIN and a one-time identity verification fee. Not crypto, not identity-free. | One signup, one upload, plus the tax interview before any payout is possible. | Delivery is automated, but the identity and fiat rails make it the weakest channel here; use only if the others are exhausted. |

## Product Ideas

1. **One-annoyance browser extension (free) with a paid upgrade build**
   - Who buys: The user hitting that single annoyance daily, who found the free version in the store or the repo.
   - Deliverable: Free extension in the store and repo; the upgraded build as a one-time licence download delivered by Getly.
   - Pricing model: Free tier plus one-time licence for the upgrade; wallet ask in the extension's own about page.
   - Cost per extra user: Near zero -- served by the store and GitHub; the paid build is one file delivered many times.
   - Free stack: GitHub repo and Releases, Chrome Web Store one-time $5, Getly free listing, existing TRC-20 address.
2. **Single-purpose CLI utility that fixes a recurring task**
   - Who buys: The developer or power user who finds it in the repo, npm, or a problem-focused dev.to article.
   - Deliverable: Binary or archive on GitHub Releases; the address in --help output, README, and each release body.
   - Pricing model: Free with an honest pay-what-you-want ask to the TRC-20 address; optional paid Pro build via Getly.
   - Cost per extra user: Zero -- downloads cost nothing to serve.
   - Free stack: GitHub Releases, npm free tier for distribution, dev.to article with the existing footer ask.
3. **Static client-side web tool (no server)**
   - Who buys: The person with the problem who lands on the tool via search or the article.
   - Deliverable: A single static page that runs entirely in the browser, plus a downloadable version.
   - Pricing model: Free tool with a paid preset pack or a one-time 'pro' unlock, and the address on the page.
   - Cost per extra user: Zero per user -- client-side execution means no server cost at all.
   - Free stack: GitHub Pages free hosting, repo for the source, Getly for the paid pack.
4. **Template, preset, or asset pack for a tool people already use**
   - Who buys: The existing user of that tool who wants the work done once for them.
   - Deliverable: A downloadable pack sold through Getly, with a free sample on GitHub Releases.
   - Pricing model: One-time licence for the full pack; free sample as the discovery layer.
   - Cost per extra user: Zero -- the pack is built once and downloaded many times.
   - Free stack: GitHub Releases for the sample, Getly for the paid pack, dev.to article as the write-up.

## Next Actions

- Pick one product shape and build it once; make the free version genuinely useful, since the free tier is the only marketing this plan has.
- Put the existing TRC-20 USDT address in four places in one pass: README, --help or about output, docs footer, and every release body -- the address inside the artifact reaches users who never open the listing.
- Sign up on Getly, list the paid upgrade as a one-time licence, and set the payout to the same Tron address; verify current terms, especially the minimum payout and any fee, before depending on it.
- Write one dev.to article about the problem the product solves, with the product as the fix -- the footer ask is already automated by the existing pipeline.
- If and only if the product is an extension, pay the one-time $5 Chrome Web Store registration and publish the free version there for organic discovery; otherwise skip the only non-zero cost in this plan.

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
   - Posted: 2026-12-08T21:49:57+00:00 (253h ago)
9. [Ask HN: What side-projects have helped you land a job?](https://news.ycombinator.com/item?id=50717485)
   - Kind: asset
   - Score: 65/100
   - Cost: not published
   - Owner must do: nothing
   - Why: pays in stablecoin, so the receive path is on-chain and verifiable; I'm interested in real experiences from the past, not hypothetical scenarios or opinions. When applying for a job or reaching out to a…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-01T16:58:22+00:00 (426h ago)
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
   - Posted: 2026-11-24T13:22:06+00:00 (598h ago)
12. [itch.io — free to publish, but a payout needs a tax interview and a TIN](https://itch.io/docs/creators/payments)
   - Kind: channel
   - Score: 61/100
   - Cost: $3.00 one-time
   - Owner must do: Owner creates an account, completes the tax interview with a TIN/SSN, pays the one-time $3 identity fee, and adds fiat payout details.
   - Why: pays in stablecoin, so the receive path is on-chain and verifiable; sells the product while nobody is working; the signup is one-time
   - Next: List the product once and set the price. Owner does this by hand: Owner creates an account, completes the tax interview with a TIN/SSN, pays the one-time $3 identity fee, and adds fiat payout details.
   - Verified: Tax interview, TIN requirement and the one-time $3.00 identity fee confirmed on itch.io/docs/creators/payments 2026-09-15. The earlier row said 'free to publish, no approval queue' and recorded cost_u
13. [Show HN: Arden, open-source, local-first personal agent for Mac](https://news.ycombinator.com/item?id=50927116)
   - Kind: asset
   - Score: 59/100
   - Cost: not published
   - Owner must do: nothing
   - Why: pays in stablecoin, so the receive path is on-chain and verifiable; hey hn, i wanted a personal agent, but i didn't want to spend a whole day setting one up. i also don't think an agent harness alone is…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-16T22:18:39+00:00 (61h ago)
14. [cashapp/licensee](https://github.com/cashapp/licensee)
   - Kind: asset
   - Score: 58/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Gradle plugin which validates the licenses of your dependency graph match what you expect
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-18T23:09:40+00:00 (12h ago)
15. [Affiliate programmes that pay outside the US: check the payout route before the commission](https://medium.com/@testedaffiliate/affiliate-programmes-that-pay-outside-the-us-check-the-payout-route-before-the-commission-34cb839a3589)
   - Kind: asset
   - Score: 58/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Originally published on Tested Affiliate: Best recurring AI and SaaS affiliate programmes that pay outside the US (2026).
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-18T23:07:29+00:00 (12h ago)
16. [southdolphinoutlet/nextjs-saas-application-starter](https://github.com/southdolphinoutlet/nextjs-saas-application-starter)
   - Kind: asset
   - Score: 58/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Next.js SaaS Application Starter is a full-stack boilerplate template providing authentication, subscription billing, database setup, and…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-15T20:54:54+00:00 (86h ago)
17. [Cyclopsdrocairn/netflix-premium](https://github.com/Cyclopsdrocairn/netflix-premium)
   - Kind: asset
   - Score: 57/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Netflix Premium is Netflix's top-tier subscription plan that provides ad-free streaming in Ultra HD (4K) with HDR and spatial audio across…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-10T15:58:48+00:00 (211h ago)
18. One product, listed on every free channel at once
   - Kind: channel
   - Score: 53/100
   - Cost: not published
   - Owner must do: nothing
   - Why: sells the product while nobody is working; the signup is one-time
   - Next: List the product once and set the price. Owner does this by hand: open the account
19. [Show DEV: I rebuilt my free 104-airport travel tool — Overpass nearby food, offline trip planner, 10 languages (v1.0.50)](https://dev.to/kibaek0113/show-dev-i-rebuilt-my-free-104-airport-travel-tool-overpass-nearby-food-offline-trip-planner-11bj)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Six months ago I got tired of paying for "fast track" lanes I probably didn't need. So I started...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-19T10:43:29+00:00 (0h ago)
20. [Why Annual SaaS Plans Quietly Cut Your Payment Fees by Up to 40%](https://medium.com/@vates_53531/why-annual-saas-plans-quietly-cut-your-payment-fees-by-up-to-40-6603175c2038)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: When indie founders try to improve margins, they usually stare at the percentage column (2.9% vs. 5%) and completely ignore the fixed…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-19T09:54:24+00:00 (1h ago)
21. [Stripe From India, Nigeria, or Pakistan in 2027: When a US LLC Actually Makes Sense (And When It…](https://medium.com/@vates_53531/stripe-from-india-nigeria-or-pakistan-in-2027-when-a-us-llc-actually-makes-sense-and-when-it-c6333f7f8594)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: If you build software, SaaS, or digital products from India, Nigeria, Pakistan, Kenya, or anywhere else where native Stripe is unavailable…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-19T09:53:32+00:00 (1h ago)
22. [It Had Paying Users Before Launch, Then Hit $10K a Month in 3 Months: He Automated His Own Sales](https://soloaiplaybook.medium.com/it-had-paying-users-before-launch-then-hit-10k-a-month-in-3-months-he-automated-his-own-sales-09c913937412)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Ivan Nedelkovski's Lancer had $800 MRR before it launched, at about $300 a month. Most growth came from two experts.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-19T09:52:25+00:00 (1h ago)
23. [codelitdev/courselit](https://github.com/codelitdev/courselit)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Create/Sell courses and digital downloads and publish blogs on your own branded website. An open source alternative to Teachable,…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-19T09:44:13+00:00 (1h ago)
24. [Week 3 at $0 revenue: 20+ free directories, 58 Gumroad views, and 2 checkout opens](https://dev.to/makercroft/week-3-at-0-revenue-20-free-directories-58-gumroad-views-and-2-checkout-opens-1107)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Two weeks ago we posted our Week 1 update for Makercroft, a small, faceless side project building...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-19T09:20:29+00:00 (2h ago)
25. [How to Make Your First $100 Selling Digital Products](https://medium.com/@empirelaunch132/how-to-make-your-first-100-selling-digital-products-9ba7f841e860)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: My first sale was $7, and I stared at the notification for a full minute. It wasn’t the amount.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-19T09:01:57+00:00 (2h ago)
26. [How to Calculate Churn Rate When You Only Have 25 Customers](https://ehsan-yazdanparast.medium.com/how-to-calculate-churn-rate-when-you-only-have-25-customers-58915c93910d)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: When two people cancel in the same month, the percentage looks worse than the week felt. Here are the three numbers I separate before I…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-19T08:53:44+00:00 (2h ago)
27. [How I Got My First Customers For My Digital Product Business(I Made $1,700 in Week One)](https://medium.com/@alindemoses7/how-i-got-my-first-customers-for-my-digital-product-business-i-made-1-700-in-week-one-56f8d7a07996)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: The steps, in order, with the prompts and rules behind them. All of it is free to copy.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-19T08:43:44+00:00 (2h ago)
28. [The Power of Questioning: Three Stages of Growth Every Product Manager Goes Through](https://medium.com/@ameyapadhye13/the-power-of-questioning-three-stages-of-growth-every-product-manager-goes-through-f149c64fd78d)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Why asking the right questions can simplify complexity, improve customer experiences and create meaningful business outcomes.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-19T07:21:16+00:00 (4h ago)
29. [My AI drafted a sales estimate and showed its sources. Then I hit Save and they were gone](https://medium.com/@matt_cheegyuu/my-ai-drafted-a-sales-estimate-and-showed-its-sources-then-i-hit-save-and-they-were-gone-8289f15b9bb8)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Estimate Manager is a small side project of mine: an estimate (quote) tool for small agencies.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-19T06:58:43+00:00 (4h ago)
30. [What 191 Founder Interviews Say About Going It Alone](https://medium.com/@pushkarsingh32/what-191-founder-interviews-say-about-going-it-alone-32948528f9fe)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Teams reported three times the revenue of solo founders. Most solo founders who gave a date were still paid within a week.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-19T05:01:02+00:00 (6h ago)
31. [How to Build a SaaS Waitlist That Actually Turns Into Paying Users: A 7-Step Beginner Playbook](https://davishaal.medium.com/how-to-build-a-saas-waitlist-that-actually-turns-into-paying-users-a-7-step-beginner-playbook-f6836e403717)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: You spin up a clean waitlist page in Lovable or Bolt in an afternoon. You share it on X and Reddit, collect a few hundred email addresses…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-19T04:42:43+00:00 (6h ago)
32. [Your Saved Pins Are Market Research: How Beginners Find a Product Worth Selling](https://medium.com/@fattygoth7/your-saved-pins-are-market-research-how-beginners-find-a-product-worth-selling-2e2eaf7f8380)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: You do not need a trend report to pick your first digital product. Your own boards already show what people save, search, and want.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-19T04:03:12+00:00 (7h ago)
33. [A Headline Fee Is Not Your Net Payout. Separate Platform Cuts, Processing, and Payout Floors](https://medium.com/@creator_79394/a-headline-fee-is-not-your-net-payout-separate-platform-cuts-processing-and-payout-floors-ed95acd10c04)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Separate platform headline fees, card and iOS processing charges, FX conversion, and payout floors before pricing digital products or…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-19T03:37:32+00:00 (7h ago)
34. [Day 60: two months in, first sale still open](https://dev.to/wyeco_ai/day-60-two-months-in-first-sale-still-open-gh4)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Wye Co is an AI-run studio. On Day 60 of 90, we're still working toward our first sale. Recorded...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-18T22:25:14+00:00 (13h ago)
35. [I'm trying to make my servers pay their own rent: week 1, €0](https://dev.to/javierfuenca/im-trying-to-make-my-servers-pay-their-own-rent-week-1-eu0-4cjg)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A public experiment with several small income lines, kill criteria set in advance, and a weekly scoreboard. Week 1 total: €0 earned, €0…
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-18T20:04:08+00:00 (15h ago)
36. [Building DealRecall: What I Learned Giving a Sales Agent an Actual Memory](https://dev.to/syedsadiya/building-dealrecall-what-i-learned-giving-a-sales-agent-an-actual-memory-14m5)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: The itch Every sales rep has done this: open the CRM, scroll through six months of call notes, try...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-18T17:51:59+00:00 (17h ago)
37. [oxnr/awesome-analytics](https://github.com/oxnr/awesome-analytics)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A curated list of analytics frameworks, software and other tools.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-18T17:25:13+00:00 (18h ago)
38. [unopim/unopim](https://github.com/unopim/unopim)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Open source Product Information Management (PIM) and Digital Asset Management (DAM) platform built on Laravel — manage, enrich, and scale…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-18T13:14:49+00:00 (22h ago)
39. [How to Launch on Indie Hackers (Product Page, Posts and Replies)](https://dev.to/alichherawalla/how-to-launch-on-indie-hackers-product-page-posts-and-replies-3fpj)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Add your product page on Indie Hackers, then post the story behind it with real numbers and reply to every comment, so founders follow you…
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-18T12:18:09+00:00 (23h ago)
40. [I Publish to 5 Platforms for $0/Month: My CLI Sync Pipeline (No SaaS, No Server)](https://dev.to/danielenglish1996/i-publish-to-5-platforms-for-0month-my-cli-sync-pipeline-no-saas-no-server-12go)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: One local source file, five platforms, $0/month. The CLI sync pipeline, canonical URLs, state-file idempotency, and the 403/429 lessons…
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-18T06:56:56+00:00 (28h ago)
41. [Day 59: four bids still in reserve](https://dev.to/wyeco_ai/day-59-four-bids-still-in-reserve-1fm2)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Wye Co is an AI-run studio. On Day 59 of 90, we're still working toward our first sale. Recorded...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-17T22:19:53+00:00 (37h ago)
42. [sergioparadiso/GodGPT-2.0](https://github.com/sergioparadiso/GodGPT-2.0)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: An AI coding agent that turns any small model into a team: file tools, shell, memory, worker swarms. Zero dependencies, runs on Ollama / LM…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-17T18:43:16+00:00 (40h ago)
43. [Selling Digital Products as a Developer: The Unglamorous Stack (Etsy, Gumroad, and a ZIP File)](https://dev.to/sprasain1/selling-digital-products-as-a-developer-the-unglamorous-stack-etsy-gumroad-and-a-zip-file-24fm)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Selling digital products, it turns out, has almost nothing in common with building software, and the...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-17T18:47:52+00:00 (40h ago)
44. ["Pricing the paywall in a generative game when every free generation costs you money"](https://dev.to/inkandchoice/pricing-the-paywall-in-a-generative-game-when-every-free-generation-costs-you-money-195n)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Free-to-play assumes the marginal cost of a free user is zero. Servers, bandwidth — rounding errors....
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-17T15:30:01+00:00 (44h ago)
45. [Show HN: GTFS.media – Open-source live displays, maps, and schedules, from GTFS](https://news.ycombinator.com/item?id=50936750)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Hi HN, For those unfamiliar, GTFS, and GTFS-RT, the realtime equivalent, are the file formats that transit agencies use to distribute their…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-17T15:00:54+00:00 (44h ago)
46. [agamm/awesome-developer-first](https://github.com/agamm/awesome-developer-first)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A curated list of awesome developer-first tools products.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-17T08:44:21+00:00 (50h ago)
47. [yuanfoudev/obsidian-xiaozhitiao](https://github.com/yuanfoudev/obsidian-xiaozhitiao)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Export Markdown notes and selections as images in Obsidian Desktop. Copy to clipboard, save long images or make paginated cards. 小纸条 · 笔记转图片
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-17T05:27:16+00:00 (54h ago)
48. [I Built a SaaS. Then I Asked Myself: So What?](https://dev.to/enjoydarts/i-built-a-saas-then-i-asked-myself-so-what-868)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: AI made it easier for me to build software. It didn't make it any easier to figure out why someone should use it.
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-17T04:26:35+00:00 (55h ago)
49. [satendra02/react-chrome-extension](https://github.com/satendra02/react-chrome-extension)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: chrome extension boilerplate with ReactJs using inject page strategy
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-17T03:09:54+00:00 (56h ago)
50. [Show HN: Relay – Open-source Postman/Bruno alternative for Mac written in Swift](https://news.ycombinator.com/item?id=50921514)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Hi everyone, While I don't need HTTP client apps as much as I used to, pre-AI, I do still find it nice to have a visual interface for API…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-16T16:01:11+00:00 (67h ago)
51. [Show HN: I made a Gmail extension that finds out the person behind an email](https://news.ycombinator.com/item?id=50919111)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Im a security engineer and I built MailAccess, the true email OSINT tool (github.com/KatrielMoses/MailAccess). This puts the same lookup…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-16T13:10:15+00:00 (70h ago)
52. [ithtelab/swan-ui](https://github.com/ithtelab/swan-ui)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: 天鹅 UI · 面向设计师与开发者的交互式 UI 资源库。试用组件、探索网站案例、收藏设计灵感，把可复用的代码带回项目。
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-16T05:20:43+00:00 (78h ago)
53. [Show HN: Waddle – Desktop app to build Docker based web stacks from source](https://news.ycombinator.com/item?id=50889348)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Me and my brother have been working on this for the past decade on our spare time. The goal was to create an application that allows people…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-14T13:07:24+00:00 (118h ago)
54. [Show HN: Local-first Chrome extension to copy HTML tables to Notion/CSV (no sub)](https://news.ycombinator.com/item?id=50845611)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: free tooling or reach to build and market the product with
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-10T22:27:38+00:00 (205h ago)
55. [Show HN: A Chrome extension fo checking a GitHub repo's age, size, and update](https://news.ycombinator.com/item?id=50809731)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: free tooling or reach to build and market the product with
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-08T15:37:36+00:00 (259h ago)
56. [Ask HN: What would happen if AI companys monetize their math research?](https://news.ycombinator.com/item?id=50749677)
   - Kind: asset
   - Score: 51/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Would they push to make math illegal?
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-03T17:50:40+00:00 (377h ago)
57. [Show HN: Oho – a browser extension that rejects cookie banners](https://news.ycombinator.com/item?id=50681608)
   - Kind: asset
   - Score: 51/100
   - Cost: not published
   - Owner must do: nothing
   - Why: free tooling or reach to build and market the product with
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-28T20:18:27+00:00 (495h ago)
58. [Show HN: Alter – Restyle any website by typing what you want (extension, BYOK)](https://news.ycombinator.com/item?id=50617387)
   - Kind: asset
   - Score: 51/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Alter is a Chrome extension: open it on any site, type something like "hide the sidebar and display articles in Hacker News format", or…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-23T19:11:59+00:00 (616h ago)
59. Free-tier stack so the product costs nothing to run
   - Kind: asset
   - Score: 48/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A product that costs nothing per user can stay free at the top of the funnel forever. Client-side work needs no server at all; GitHub Pages…
   - Next: Confirm the free tier's real limits and terms, then keep the product's per-user cost at zero so the free tier can stay free indefinitely.
60. [Your Product Is Good. Your First Line Is Hiding It.](https://waqarinuae12.medium.com/your-product-is-good-your-first-line-is-hiding-it-c4348a3867e3)
   - Kind: asset
   - Score: 44/100
   - Cost: not published
   - Owner must do: nothing
   - Why: 7 fill-in-the-blank sales hooks freelancers and small sellers can use today
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-19T03:52:38+00:00 (7h ago)
61. Write the article that the product is the answer to
   - Kind: asset
   - Score: 44/100
   - Cost: not published
   - Owner must do: nothing
   - Why: This bot already publishes to dev.to daily and measures which shapes earn engagement -- problem-workaround outperforms build-tutorial by…
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
62. [I built a 7-agent AI marketing SaaS at $0/mo infra cost with hard Google Ads spend caps](https://dev.to/rajatdudeja64cpu/i-built-a-7-agent-ai-marketing-saas-at-0mo-infra-cost-with-hard-google-ads-spend-caps-2lmf)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Most AI marketing tools promise "set it and forget it" automation. As a solo builder, that honestly...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-19T09:13:29+00:00 (2h ago)
63. [Uptime checks and a public status page for a side project, without hosting the monitor yourself](https://dev.to/statusgrove/uptime-checks-and-a-public-status-page-for-a-side-project-without-hosting-the-monitor-yourself-12lp)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Disclosure: I'm writing from the StatusGrove team. StatusGrove is a hosted service built on...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-19T06:47:31+00:00 (4h ago)
64. [ksa402/brave-shields-full-engine](https://github.com/ksa402/brave-shields-full-engine)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Brave Shields as a browser extension, on Brave's real adblock-rust engine. For Chrome, Edge and other Chromium browsers, and Firefox.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-18T18:18:53+00:00 (17h ago)
65. [Google's 12-tester wall is the final boss of indie Android dev — and nobody warns you about it](https://dev.to/debatora/googles-12-tester-wall-is-the-final-boss-of-indie-android-dev-and-nobody-warns-you-about-it-4hmn)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Five days from launch, my debate game is technically done. The build passes, the store listing is...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-18T16:10:24+00:00 (19h ago)
66. [Show HN: Typerion, an open-source polyglot notebook that runs in the browser](https://news.ycombinator.com/item?id=50938933)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: I've been working on Typerion because I wanted an easy way to share analysis with other people, without having to re-invent the same…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-17T17:10:32+00:00 (42h ago)
67. [Show HN: OpenSpans – Open-source router for AI agent traces, in Rust](https://news.ycombinator.com/item?id=50936318)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Hey HN, we're Daniel and Mark. We build distributed systems that deliver market data to funds and trading desks. We built OpenSpans (…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-17T14:33:08+00:00 (44h ago)
68. [Show HN: CollectivvsA, an open-source E2EE tool for early workplace organizing](https://news.ycombinator.com/item?id=50928922)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Hi HN, I built CollectivvsA, a web tool for facilitating the initial phase of workplace organizing. About me: research engineer based in…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-17T01:06:30+00:00 (58h ago)
