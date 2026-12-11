# Passive Product Income Queue

Refreshed: 2026-12-11T13:32:03.951668+00:00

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

The best route is to build a single-purpose digital product that costs nothing per user to run, ship it free for discovery, and monetize via a one-time paid upgrade or pay-what-you-want ask settled in TRC-20 USDT directly to the receive address already validated in this project. Host the code and downloads on GitHub Releases (free, no approval, no identity check), put the address in the README, FUNDING.yml, releases, docs footer, and the tool's own --help/about output so every copy carries its own payment path. For wider reach, list on Getly, a digital-goods storefront with native USDT payouts to your own wallet and no KYC or monthly fee, and publish a dev.to article about the problem the product solves, reusing the publishing pipeline already running. Total cash cost is zero unless distributing a browser extension through the Chrome Web Store, which needs a one-time $5 developer registr

## Sales Channels

| Channel | What it lists | Cost | Crypto payout | Owner setup | Why passive |
| --- | --- | --- | --- | --- | --- |
| Wallet ask on the product page and README (already live) | Direct TRC-20 USDT payment with no platform at all, using the address already appended to every dev.to article | $0 listing, $0 revenue cut; only Tron network fees paid by the payer | TRC-20 USDT directly to the owner's own wallet, no custodian, no KYC | Paste the validated address into the product page, README, .github/FUNDING.yml (custom field), each GitHub Release body, and the tool's --help/about output; one-time manual step | Payment happens entirely peer-to-peer; the owner only watches the on-chain balance |
| GitHub Releases | Free hosting of downloadable binaries, archives, and source with no approval queue | $0; no listing fee, no revenue cut, no identity check | N/A as a processor -- it distributes the product while the wallet ask (channel above) collects payment | Create the release, upload the artifact, write the release notes containing the ask; one-time manual step per release | Files download indefinitely with no owner action; nothing can be seized or geo-blocked |
| Getly (getly.store) | Digital-goods storefront with card and crypto checkout and direct stablecoin payouts | No monthly fee; minimum payout $15 on Tron ($5 on BNB Smart Chain), network fee roughly $0.50-1 on Tron -- verify current terms | USDT/USDC to the seller's own wallet address, no KYC for crypto settlement -- verify current terms | One manual signup, product listing with price and wallet address, one-time | The storefront handles checkout, license delivery, and payout automatically; no owner action per sale |
| dev.to article (pipeline already running) | Organic discovery: an article about the problem the product solves, with the product as the fix and the receive address in the footer | $0; uses the existing publishing bot | Same TRC-20 address already appended to every article | One article draft per product, reusing the existing publish workflow | The back catalogue keeps surfacing the article and the ask long after publication |
| Chrome Web Store (only if the product is a browser extension) | The distribution channel with real organic discovery for extensions | One-time $5 developer registration per account, covers up to 20 extensions; this is the only non-zero cost on this list -- the store takes no cut of a free extension | N/A -- free listing only; monetization is the wallet ask or a paid upgrade sold through Getly | One-time $5 registration and extension submission/review; free tier costs nothing per user to run | Listed extensions are discovered and installed with no owner action; payment flows through the wallet ask channels |

## Product Ideas

1. **One-annoyance browser extension with paid power tier**
   - Who buys: A user irritated by one specific behavior on one specific site (e.g., a site's nagging overlay, broken pagination, forced dark pattern)
   - Deliverable: Free extension on the Chrome Web Store; paid tier (extra rules, sync, customization) delivered as a license/upgrade via Getly
   - Pricing model: Free tier plus paid upgrade
   - Cost per extra user: $0 per user -- extension logic runs client-side
   - Free stack: Chrome Web Store listing ($5 one-time) + GitHub Releases for updates + wallet ask in the extension's about/options page
2. **Single-purpose CLI utility**
   - Who buys: A developer with one narrow recurring chore (format conversion, log cleanup, batch rename, API response shaping)
   - Deliverable: Free open-source binary/script on GitHub Releases; pay-what-you-want TRC-20 address in the README, FUNDING.yml, --help output, and each release body
   - Pricing model: Pay-what-you-want / honest ask
   - Cost per extra user: $0 per user -- runs on the buyer's own machine
   - Free stack: GitHub repo + Releases + README/FUNDING.yml wallet ask, no server at all
3. **Client-side static web tool**
   - Who buys: Someone needing a one-off conversion or calculation (e.g., a niche file-format converter, cron expression explainer, JWT decoder with extras)
   - Deliverable: Free web tool hosted on GitHub Pages; paid variant is a template/preset pack or pro mode sold as a one-time download on Getly
   - Pricing model: Free tier plus paid upgrade, or one-time licence for the pro pack
   - Cost per extra user: $0 per user -- everything runs in the browser, no backend
   - Free stack: GitHub Pages hosting + Getly for paid tier + wallet ask on the page footer
4. **Template / preset / asset pack**
   - Who buys: A user of an established tool (editor config, Obsidian/Obsidian-like vault templates, design presets, regex library, dotfiles) who wants a head start
   - Deliverable: A zip/archive of templates or presets delivered automatically by Getly on purchase, or free on GitHub Releases with the wallet ask
   - Pricing model: One-time licence (Getly) with a free sample tier on GitHub
   - Cost per extra user: $0 per buyer -- built once, downloaded many times
   - Free stack: GitHub Releases for the sample + Getly listing for the paid pack + dev.to article about the workflow it speeds up
5. **Self-hostable script or developer plugin**
   - Who buys: A self-hoster or developer in an existing ecosystem who wants a ready-made integration or automation
   - Deliverable: Script/plugin downloaded from GitHub Releases; donation/ask address in README, docs footer, and the plugin's own settings output
   - Pricing model: Pay-what-you-want (free core, honored ask)
   - Cost per extra user: $0 per user -- the buyer runs it on their own machine
   - Free stack: GitHub repo + Releases + FUNDING.yml custom wallet URL + docs page on GitHub Pages

## Next Actions

- Pick one product shape (a one-annoyance extension, CLI utility, or asset pack) and build it to run entirely client-side or on the buyer's machine, so marginal cost per user is zero.
- Embed the validated TRC-20 receive address in every surface of the product: README, .github/FUNDING.yml (custom field), each GitHub Release body, docs footer, and the tool's --help/about output; publish the artifact on GitHub Releases.
- Sign up once on Getly, list the paid tier or asset pack as a one-time licence, and set payout to the same Tron wallet; confirm minimum payout ($15 Tron / $5 BSC) and fees via verify current terms before relying on them.
- Write one dev.to article about the problem the product solves, with the product as the fix, reusing the existing publish pipeline so the article footer carries the ask.
- Only if the product is a browser extension, pay the one-time $5 Chrome Web Store registration and submit the free tier for organic discovery; keep the wallet ask and Getly listing as the monetization layer.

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
   - Posted: 2026-12-01T19:40:17+00:00 (234h ago)
9. [matheusmongarde/pulse](https://github.com/matheusmongarde/pulse)
   - Kind: asset
   - Score: 65/100
   - Cost: not published
   - Owner must do: nothing
   - Why: pays in stablecoin, so the receive path is on-chain and verifiable; 🫀 Sistema para clínicas grátis e open source: agenda com sinal no Pix, recepção com caixa, prontuário com corpo 3D, WhatsApp com IA,…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-05T15:33:13+00:00 (142h ago)
10. [Ask HN: What side-projects have helped you land a job?](https://news.ycombinator.com/item?id=50717485)
   - Kind: asset
   - Score: 65/100
   - Cost: not published
   - Owner must do: nothing
   - Why: pays in stablecoin, so the receive path is on-chain and verifiable; I'm interested in real experiences from the past, not hypothetical scenarios or opinions. When applying for a job or reaching out to a…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-01T16:58:22+00:00 (237h ago)
11. [cryptoapi/Bitcoin-Wordpress-Plugin](https://github.com/cryptoapi/Bitcoin-Wordpress-Plugin)
   - Kind: asset
   - Score: 65/100
   - Cost: not published
   - Owner must do: nothing
   - Why: GoUrl Official Bitcoin Payment Gateway for Wordpress 3.5+ (or higher). Sell Products, Files, Digital Downloads, Membership on your website.…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-24T13:22:06+00:00 (408h ago)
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
14. [What Is MRR? How to Calculate Monthly Recurring Revenue (With Examples)](https://medium.com/@sohamnayak04/what-is-mrr-how-to-calculate-monthly-recurring-revenue-with-examples-c333cbcec199)
   - Kind: asset
   - Score: 58/100
   - Cost: not published
   - Owner must do: nothing
   - Why: The one number every SaaS founder gets asked about, explained simply: the formula, the 5 types, MRR vs ARR, and what “good” growth looks…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-11T13:11:58+00:00 (0h ago)
15. [Sold Something Today? Here’s How to Work Out What You Actually Keep](https://medium.com/@curtsdigital/sold-something-today-heres-how-to-work-out-what-you-actually-keep-f28a1dec9c3e)
   - Kind: asset
   - Score: 58/100
   - Cost: not published
   - Owner must do: nothing
   - Why: #ad — my own product. This article mentions two spreadsheets I sell on Gumroad: the Creator Profit Tracker and the Subscription Tracker.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-11T10:06:01+00:00 (4h ago)
16. [Apps that sell both a subscription and a one-time option make money most often: 70% vs 59% vs 32%](https://dev.to/panchei/apps-that-sell-both-a-subscription-and-a-one-time-option-make-money-most-often-70-vs-59-vs-32-3lhk)
   - Kind: asset
   - Score: 58/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Lifetime deals or monthly plans? It is one of the most argued pricing questions for a small app. We...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-11T06:50:42+00:00 (7h ago)
17. [cashapp/licensee](https://github.com/cashapp/licensee)
   - Kind: asset
   - Score: 58/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Gradle plugin which validates the licenses of your dependency graph match what you expect
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-11T03:24:31+00:00 (10h ago)
18. One product, listed on every free channel at once
   - Kind: channel
   - Score: 53/100
   - Cost: not published
   - Owner must do: nothing
   - Why: sells the product while nobody is working; the signup is one-time
   - Next: List the product once and set the price. Owner does this by hand: open the account
19. [codelitdev/courselit](https://github.com/codelitdev/courselit)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Create/Sell courses and digital downloads and publish blogs on your own branded website. An open source alternative to Teachable,…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-11T13:12:50+00:00 (0h ago)
20. [I got tired of 24-hour launches, so I built a weekly one](https://buildwithkar.medium.com/i-got-tired-of-24-hour-launches-so-i-built-a-weekly-one-187ccb98ec82)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: IndieTide is a small, free launch board for indie makers. Every launch gets a whole week. Here’s why, and how it works.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-11T13:14:25+00:00 (0h ago)
21. [unopim/unopim](https://github.com/unopim/unopim)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Open source Product Information Management (PIM) and Digital Asset Management (DAM) platform built on Laravel — manage, enrich, and scale…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-11T13:01:21+00:00 (0h ago)
22. [How I Make Money Selling Digital Products With AI (Even Without a Big Audience)](https://medium.com/@livirusik/how-i-make-money-selling-digital-products-with-ai-even-without-a-big-audience-e1ca4da8adcc)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: The simple business model that lets you create something once, sell it repeatedly, and build an income stream without inventory, shipping…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-11T13:03:58+00:00 (0h ago)
23. [Is a digital product still worth selling now that anyone can make one?](https://medium.com/@refineco/is-a-digital-product-still-worth-selling-now-that-anyone-can-make-one-e80d7d53374f)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: I went and counted before building one. The number that decided it was not the one I expected.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-11T13:01:04+00:00 (0h ago)
24. [# I'm 14, I live in Zimbabwe, and I built an AI SaaS to fund my Formula 1 dream. Here's what shipping it taught me.](https://dev.to/pact_labs_0534e2ecaa1c112/-im-14-i-live-in-zimbabwe-and-i-built-an-ai-saas-to-fund-my-formula-1-dream-heres-what-1aam)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Hi DEV community. I'm Lulamile Ndlovu, a 14-year-old developer from Zimbabwe. I have two goals that...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-11T10:53:26+00:00 (3h ago)
25. [Selling digital downloads from a Cloudflare Worker — protected delivery with Stripe sessions](https://dev.to/christophe_daf2f32d81937f/selling-digital-downloads-from-a-cloudflare-worker-protected-delivery-with-stripe-sessions-6oj)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: I sell a $49 source-code zip straight from a Cloudflare Worker — no Gumroad, no marketplace cut. The...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-11T10:02:31+00:00 (4h ago)
26. [The Best Digital Product to Sell in 2027 (It Makes People Rich)](https://medium.com/@mwapingaelia6/the-best-digital-product-to-sell-now-it-makes-people-rich-270c9ff85246)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Forget ebooks and online courses. There’s one digital product people are willing to pay for every single month, and you can build it with…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-11T09:57:40+00:00 (4h ago)
27. [The Price of a Token Is Now a Product Decision](https://medium.com/@lghaske/the-price-of-a-token-is-now-a-product-decision-452413ec4e21)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Real per-million prices from December’s model wave — and the arithmetic an indie builder should run before shipping a free tier.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-11T05:53:24+00:00 (8h ago)
28. [How to Get Your First Digital Product Sales Without Paying for Ads](https://medium.com/@jamesbrown456133/how-to-get-your-first-digital-product-sales-without-paying-for-ads-0b83ce999c3c)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: You made a product and listed it. Now what? With no audience and no ad budget, the answer is free traffic and consistency.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-11T05:35:46+00:00 (8h ago)
29. [How to Sell Digital Products Online From United States](https://medium.com/@henrylewis5689/how-to-sell-digital-products-online-from-united-states-30171a521125)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: If you live in a country where PayPal and Stripe are limited, selling digital products online can feel impossible. It isn’t, but you need…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-11T05:33:49+00:00 (8h ago)
30. [Where to Launch and Promote Your Indie App for Free in Korea and Asia (2026 Guide)](https://dev.to/cpcai_studio/where-to-launch-and-promote-your-indie-app-for-free-in-korea-and-asia-2026-guide-3fhg)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Most launch lists are written for English-speaking products. If the people you want are in Korea, or...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-11T01:17:10+00:00 (12h ago)
31. [Show HN: Local-first Chrome extension to copy HTML tables to Notion/CSV (no sub)](https://news.ycombinator.com/item?id=50845611)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: free tooling or reach to build and market the product with
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-10T22:27:38+00:00 (15h ago)
32. [51bodila/all-uncensored-ai](https://github.com/51bodila/all-uncensored-ai)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Your own uncensored AI on your computer or phone. One command checks your device, picks the best ranked model, installs and tunes it in…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-10T16:25:28+00:00 (21h ago)
33. [Micro SaaS ideas for 2026: 30 ideas a solo founder can build and launch](https://dev.to/tombakerbuilds/micro-saas-ideas-for-2026-30-ideas-a-solo-founder-can-build-and-launch-202h)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: 30 micro SaaS ideas for 2026 that one person can build, sell and support, plus how to pick one, validate it in a week, price it and launch…
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-10T15:48:40+00:00 (22h ago)
34. [AppSumo alternatives for SaaS founders (2026)](https://dev.to/tombakerbuilds/appsumo-alternatives-for-saas-founders-2026-401)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Where to sell or launch your SaaS if AppSumo says no: revenue splits, payout timing and what each lifetime deal marketplace asks of you.…
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-10T15:25:38+00:00 (22h ago)
35. [186 URLs, 17 Real Clicks: Shipping a Data Site Solo](https://pubsignal.medium.com/186-urls-17-real-clicks-shipping-a-data-site-solo-a2ced73f7d75)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Sixty-nine days, zero funding, zero external referrers, and a live pricing page. What building PubSignal alone looks like in numbers.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-10T13:31:01+00:00 (24h ago)
36. [I Failed +2 Computer Application, Retook the Exam to Pass, and Built a B2B Lead-Gen SaaS in 48 Hours on One Android Phone](https://dev.to/nonagon_gtm/i-failed-2-computer-application-retook-the-exam-to-pass-and-built-a-b2b-lead-gen-saas-in-48-5ck5)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: **** A few months ago, I failed my +2 Computer Application exam. On paper, it looked like I wasn't...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-10T12:59:00+00:00 (25h ago)
37. [Indie Hacker Remote Autonomy Workflow vs Corporate RTO](https://medium.com/@solospace.net/indie-hacker-remote-autonomy-workflow-vs-corporate-rto-b8e2b69d3744)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: According to attention research led by Gloria Mark at the University of California, Irvine, a single workplace interruption costs a…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-10T12:01:13+00:00 (26h ago)
38. [Dataford: $0 ads, 86K interview guides, 41x monthly revenue in 5 months](https://medium.com/@los8won/dataford-0-ads-86k-interview-guides-41x-monthly-revenue-in-5-months-ef1c254dbe89)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: TrustMRR Teardown · Dec 2026 · Small site, high yield
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-10T11:16:00+00:00 (26h ago)
39. [I Built and Published My First Windows App With Python in 3 Weeks](https://medium.com/@mehediofficial349/i-built-and-published-my-first-windows-app-with-python-in-3-weeks-300e8b1a3f9f)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Three weeks ago I had never written a line of code. Today I have a Windows app for sale on Gumroad. I wanted to build something people…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-10T10:43:04+00:00 (27h ago)
40. [App Store vs Google Play vs Web Checkout (Stripe & Paddle) in 2026: The Real Developer Payout Math](https://dev.to/toolspraktis/app-store-vs-google-play-vs-web-checkout-stripe-paddle-in-2026-the-real-developer-payout-math-3ao5)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: If you ship an indie SaaS, mobile app, or creator membership in 2026, choosing between native In-App...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-10T03:18:00+00:00 (34h ago)
41. [Show HN: A modeling kernel for architecture based on paper surfaces, built solo](https://news.ycombinator.com/item?id=50822260)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Hi HN, My name is John, and I made a new geometry kernel specifically for architectural designers. I built it on my own over the last year,…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-09T13:21:22+00:00 (48h ago)
42. [marselnenaj/tachyon](https://github.com/marselnenaj/tachyon)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A world geocoder in a single Rust binary. Nearly 10x smaller than Photon, 3,250 req/s on 8 GB RAM, 625 req/s on 2 GB RAM, drop-in Photon…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-09T12:31:06+00:00 (49h ago)
43. [Pricing a 30 ml Resin Print in JavaScript, Without Asking for the STL](https://dev.to/yifei_huang_794b1b50a844d/pricing-a-30-ml-resin-print-in-javascript-without-asking-for-the-stl-mgo)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A buyer sees about $2 of plastic and wants to know where the rest of the quote came from. A shop can...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-09T02:02:53+00:00 (60h ago)
44. [Show HN: A Chrome extension fo checking a GitHub repo's age, size, and update](https://news.ycombinator.com/item?id=50809731)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: free tooling or reach to build and market the product with
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-08T15:37:36+00:00 (70h ago)
45. [How to use a custom domain email with free Gmail (without Google Workspace)](https://dev.to/n3rd/how-to-use-a-custom-domain-email-with-free-gmail-without-google-workspace-2mbk)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Every time I register a new domain for a side project, I run into the same annoying math. Google...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-08T11:23:52+00:00 (74h ago)
46. [AIFansX/Antigravity-Chrome](https://github.com/AIFansX/Antigravity-Chrome)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: 反重力Chrome轻量化自动化插件 · Zero-dependency (<1MB), zero-debugger MV3 local MCP with ultra-low token workflows, 3-tab cap, background mode,…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-08T10:20:32+00:00 (75h ago)
47. [agamm/awesome-developer-first](https://github.com/agamm/awesome-developer-first)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A curated list of awesome developer-first tools products.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-08T09:14:31+00:00 (76h ago)
48. [How to Estimate Telegram Mini App Ad Revenue from DAU, Paid Impressions, and eCPM](https://dev.to/__6909c1f/how-to-estimate-telegram-mini-app-ad-revenue-from-dau-paid-impressions-and-ecpm-7o7)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A practical publisher formula for modeling daily and 30-day Telegram Mini App ad earnings without confusing raw requests with paid…
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-08T09:02:58+00:00 (76h ago)
49. [I analyzed 1,384 Apify Store Actors to see how 2026 indie creators reach 5,000+ monthly users (real API data)](https://dev.to/yeongjunyoo/i-analyzed-1384-apify-store-actors-to-see-how-2026-indie-creators-reach-5000-monthly-users-real-3iln)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Primary-data API audit of 1,384 Apify Store Actors across 479 creators: Pay-Per-Event dominance, 2025-2026 newcomers, the memo23 natural…
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-07T22:26:32+00:00 (87h ago)
50. [ancker1/agentcop](https://github.com/ancker1/agentcop)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Lint your AI agent instructions. Finds broken skills, frontmatter typos, stale paths and scripts, contradictions and context bloat in…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-07T20:44:03+00:00 (89h ago)
51. [What indie builders shipped in November 2026](https://dev.to/theavgdev_cd728e501377f9f/what-indie-builders-shipped-in-november-2026-2dkd)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: 644 indie projects with a Project Note first published in November 2026: categories, pricing, stages and the products they compare with,…
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-07T16:57:34+00:00 (93h ago)
52. [k68452633/ChartPilot-AI](https://github.com/k68452633/ChartPilot-AI)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: TradingView AI 繁體中文側邊欄 Copilot（Manifest V3 Chrome 擴充功能，支援自備 API Key、K 線量化分析、批次畫線與 Pine Script v6 工作室）
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-07T09:28:11+00:00 (100h ago)
53. [Ask HN: What would happen if AI companys monetize their math research?](https://news.ycombinator.com/item?id=50749677)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Would they push to make math illegal?
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-03T17:50:40+00:00 (188h ago)
54. [Show HN: Oho – a browser extension that rejects cookie banners](https://news.ycombinator.com/item?id=50681608)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: free tooling or reach to build and market the product with
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-28T20:18:27+00:00 (305h ago)
55. [Show HN: Alter – Restyle any website by typing what you want (extension, BYOK)](https://news.ycombinator.com/item?id=50617387)
   - Kind: asset
   - Score: 51/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Alter is a Chrome extension: open it on any site, type something like "hide the sidebar and display articles in Hacker News format", or…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-23T19:11:59+00:00 (426h ago)
56. [Show HN: Mastra Factory, the open-source software factory we use to build Mastra](https://news.ycombinator.com/item?id=50548660)
   - Kind: asset
   - Score: 51/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Hi HN, we're Shane, Sam, and Abhi. Almost two years ago, we shared Mastra, our open-source TypeScript agent framework, on Show HN:…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-11-18T16:53:42+00:00 (549h ago)
57. Free-tier stack so the product costs nothing to run
   - Kind: asset
   - Score: 48/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A product that costs nothing per user can stay free at the top of the funnel forever. Client-side work needs no server at all; GitHub Pages…
   - Next: Confirm the free tier's real limits and terms, then keep the product's per-user cost at zero so the free tier can stay free indefinitely.
58. [Show HN: A tiny macOS app that turns off the MacBook display [free license]](https://news.ycombinator.com/item?id=50507722)
   - Kind: asset
   - Score: 44/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Hi, I made a tiny app that lets you turn off the MacBook screen when you work on external monitors. It does NOT just dim the brightness to…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-15T15:37:52+00:00 (622h ago)
59. Write the article that the product is the answer to
   - Kind: asset
   - Score: 44/100
   - Cost: not published
   - Owner must do: nothing
   - Why: This bot already publishes to dev.to daily and measures which shapes earn engagement -- problem-workaround outperforms build-tutorial by…
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
60. [7 Digital Product Ideas You Can Sell on Etsy and Gumroad Using Claude](https://medium.com/the-money-guide/7-digital-product-ideas-you-can-sell-on-etsy-and-gumroad-using-claude-72ba57bd0e1c)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: I have built and sold digital products on Gumroad, and I have watched the same question come up in every comment section: what should I……
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-11T11:07:01+00:00 (2h ago)
61. [burrowbrawlerpour/ahk-v2-tool](https://github.com/burrowbrawlerpour/ahk-v2-tool)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: AutoHotkey v2 is an open-source, object-oriented scripting language and runtime engine for Windows that automates GUI workflows, custom…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-10T17:01:52+00:00 (20h ago)
62. [Show HN: ThatSum – Chrome extension to summarize videos in many supported sites](https://news.ycombinator.com/item?id=50840728)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Hi HN, I built ThatSum, a browser extension that summarizes videos into PDF. Optionally, you can add PDF/PPTX files like presentations for…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-10T16:54:43+00:00 (21h ago)
63. [fghoxn/AI-Completion-Switcher](https://github.com/fghoxn/AI-Completion-Switcher)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: 让 Continue 补全跑在本地——三态切换、自动扫描&推荐本地模型、补全/对话模型热切换；内置本地推理服务启停、健康检查与遗留进程接管；支持实时可视化内存占用、Continue 配置自动同步、上下文长度自定义。Run Continue completions locally…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-10T14:52:50+00:00 (23h ago)
64. [199 indie projects on my $0 directory — 1 spot away from 200! Drop what you're building 👇](https://dev.to/astro_discover_7/199-indie-projects-on-my-0-directory-1-spot-away-from-200-drop-what-youre-building-3k4i)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Not too long ago I was staring at 99 listings on my side-project directory, honestly wondering if it...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-10T13:05:01+00:00 (24h ago)
65. [Ask HN: Am I doing this right (SaaS)?](https://news.ycombinator.com/item?id=50822734)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Early last year, I fell into an opportunity that let me get into building a workflow/crm/field service SaaS product in a blue collar…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-09T14:06:39+00:00 (47h ago)
66. [Show HN: RayClay – an open source C app framework for desktop, mobile, and web](https://news.ycombinator.com/item?id=50791935)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: RayClay aims to be the most developer-friendly framework for creating native desktop and mobile applications. It handles all the DIY…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-07T06:42:48+00:00 (103h ago)
67. [Show HN: VisualCI – Open-source visual review for screenshots and PDFs](https://news.ycombinator.com/item?id=50781361)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Hi HN, I'm the founder of DocSpring (a PDF generation API), and I've built a tool that I've wanted for a long time: A visual regression…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-06T05:53:03+00:00 (128h ago)
