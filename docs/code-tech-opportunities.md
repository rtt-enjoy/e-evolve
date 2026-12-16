# Passive Product Income Queue

Refreshed: 2026-12-16T20:30:18.127558+00:00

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

The best current route is a free-to-distribute digital product (static web tool, CLI utility, or asset pack) whose free tier costs nothing per user to run, monetised by a paid upgrade or pay-what-you-want licence, with the already-validated TRC-20 USDT receive address placed in the product page, README, FUNDING.yml, release notes, and the tool's own output. Distribution goes through GitHub Releases plus one or two free storefronts; the only credible crypto-settling storefront in the leads is Getly, which pays USDT on Tron directly to the owner's wallet with no KYC and no monthly fee. Every channel is free to list except the Chrome Web Store's one-time $5 developer registration, which is only worth it for an extension product. No owner action is required per sale on any of these: delivery is automatic and payment lands on-chain.

## Sales Channels

| Channel | What it lists | Cost | Crypto payout | Owner setup | Why passive |
| --- | --- | --- | --- | --- | --- |
| Embedded TRC-20 wallet ask (already live) | Receive address on product page, README, FUNDING.yml custom field, release notes, --help output, and dev.to article footers | Zero. No account, no listing fee, no platform cut | USDT on Tron (TRC-20) directly to the owner's validated wallet; non-custodial, no KYC | None new: the address is validated and the dev.to pipeline already runs; add it to the README, FUNDING.yml, product page, and tool output once | Payment is purely on-chain to the owner's own address; nobody holds the money, nobody approves a sale, no owner action per unit |
| Getly (getly.store) | Digital-goods storefront; handles product page, delivery of downloads/licences, and card or crypto checkout | No monthly fee per the lead; minimum payout $15 on Tron, ~$0.50-1 network fee on Tron; verify current terms for any transaction cut | USDT/USDC to the seller's own wallet; Tron (TRC-20) supported - same network and address the project already uses; no KYC for crypto settlement per the lead | Manual one-time: create seller account, add wallet address, upload product and set price | Storefront delivers the file or licence key automatically on payment; owner only watches the on-chain balance |
| GitHub Releases + FUNDING.yml + README | Free hosting of binaries/archives and a rendered sponsor button from .github/FUNDING.yml's custom: URL field | Zero; uses the account that already hosts the code | Via the embedded TRC-20 address, direct to own wallet; non-custodial, no KYC | Manual one-time: cut a release, add .github/FUNDING.yml with the receive address as a custom entry, paste address into README | Files are served by GitHub indefinitely; an unenforced ask converts any visitor into a payer with no owner in the loop |
| Chrome Web Store | Distribution with real organic discovery for browser extensions | One-time $5 developer registration covering up to 20 extensions; no renewal, no per-extension fee, no cut of free extensions. The only non-zero cost in this plan | None directly: the store takes no payment role for a free extension, so monetisation is the embedded wallet ask or a Getly-listed paid upgrade | Manual one-time: pay $5, register developer account, package and submit the extension for review | Store handles listing, updates, and discovery; users find and install without the owner acting |
| itch.io | Free uploads for tools and asset packs, pay-what-you-want supported, open revenue share | Free to upload; seller sets platform's cut (default ~10%); payout requires a tax interview with a TIN and a one-time $3.00 identity-verification fee - verify current terms | None: fiat payout only, custodial, KYC required | Manual one-time: account, tax interview, upload product | Download delivery is automatic; the tax/KYC friction is one-time setup, not per-sale work - but fails the no-KYC preference, so treat as optional fiat fallback only |

## Product Ideas

1. **Single-purpose browser extension fixing one specific annoyance**
   - Who buys: Users hitting the same friction daily (e.g. a tab-management or form-filling irritation with a visible existing complaint base)
   - Deliverable: Free extension from Chrome Web Store; paid pro tier unlocks bulk actions / saved presets as a licence key bought via Getly or the wallet ask
   - Pricing model: Free tier plus paid upgrade
   - Cost per extra user: Zero: extension runs client-side, updates served by the store
   - Free stack: Chrome Web Store ($5 one-time), GitHub for source and issues, dev.to articles for reach
2. **Single-purpose CLI utility shipped as a static binary**
   - Who buys: Developers or sysadmins who want one narrow job done without a dependency tree
   - Deliverable: Free binary on GitHub Releases; --help and README carry the TRC-20 ask; optionally a paid convenience bundle (installer + config presets) via Getly
   - Pricing model: Free tool with pay-what-you-want / paid bundle
   - Cost per extra user: Zero: static binary, GitHub serves downloads free
   - Free stack: GitHub Releases, GitHub Actions to build on tag, README/FUNDING.yml ask
3. **Template, preset, or asset pack for a tool people already use**
   - Who buys: Users of a popular tool who want a ready-made config, theme, or starter pack instead of building one
   - Deliverable: Downloadable archive (files, presets, sample set) sold as a one-time licence via Getly, with free sample files on GitHub as the discovery tier
   - Pricing model: One-time licence per download; pay-what-you-want variant on the free sample
   - Cost per extra user: Zero: built once, downloaded forever, no server
   - Free stack: GitHub Releases for free samples, Getly for paid full pack, dev.to article showing the before/after as the ask
4. **Static web tool running entirely client-side**
   - Who buys: Anyone searching for a one-shot conversion/calculation/inspection the tool performs, who has no reason to trust a data-uploading alternative
   - Deliverable: Free public tool on GitHub Pages; the page footer carries the TRC-20 address; a downloadable offline/licensed version sold via Getly
   - Pricing model: Free hosted tool plus paid downloadable/licensed version
   - Cost per extra user: Zero: no server, GitHub Pages free tier
   - Free stack: GitHub Pages, plain client-side JS, dev.to article footers already carrying the ask

## Next Actions

- Add the validated TRC-20 USDT receive address to the product's README, a .github/FUNDING.yml custom entry, the product page, and the tool's --help/about output (one-time, zero cost, reuses the live address).
- Create a Getly seller account, add the existing Tron wallet as the payout address, and list the paid tier or asset pack there; verify current terms on fees and the $15 Tron payout minimum before listing.
- Publish the product free on GitHub Releases with the ask in the release notes, and write one problem-workaround dev.to article (the shape that earns ~25x on this account) whose footer ask already exists.
- If the product is an extension, pay the one-time $5 Chrome Web Store registration and submit the free extension for organic discovery, monetised via the wallet ask and the Getly-listed pro tier.
- Optionally mirror the paid pack on itch.io as a fiat fallback only after accepting its tax interview, TIN requirement, $3 identity fee, and ~10% default cut - verify current terms first.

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
   - Posted: 2026-12-15T14:33:32+00:00 (30h ago)
9. [matheusmongarde/pulse](https://github.com/matheusmongarde/pulse)
   - Kind: asset
   - Score: 65/100
   - Cost: not published
   - Owner must do: nothing
   - Why: pays in stablecoin, so the receive path is on-chain and verifiable; 🫀 Sistema para clínicas grátis e open source: agenda com sinal no Pix, recepção com caixa, prontuário com corpo 3D, WhatsApp com IA,…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-05T15:33:13+00:00 (269h ago)
10. [Ask HN: What side-projects have helped you land a job?](https://news.ycombinator.com/item?id=50717485)
   - Kind: asset
   - Score: 65/100
   - Cost: not published
   - Owner must do: nothing
   - Why: pays in stablecoin, so the receive path is on-chain and verifiable; I'm interested in real experiences from the past, not hypothetical scenarios or opinions. When applying for a job or reaching out to a…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-01T16:58:22+00:00 (364h ago)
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
   - Posted: 2026-11-24T13:22:06+00:00 (535h ago)
13. [itch.io — free to publish, but a payout needs a tax interview and a TIN](https://itch.io/docs/creators/payments)
   - Kind: channel
   - Score: 61/100
   - Cost: $3.00 one-time
   - Owner must do: Owner creates an account, completes the tax interview with a TIN/SSN, pays the one-time $3 identity fee, and adds fiat payout details.
   - Why: pays in stablecoin, so the receive path is on-chain and verifiable; sells the product while nobody is working; the signup is one-time
   - Next: List the product once and set the price. Owner does this by hand: Owner creates an account, completes the tax interview with a TIN/SSN, pays the one-time $3 identity fee, and adds fiat payout details.
   - Verified: Tax interview, TIN requirement and the one-time $3.00 identity fee confirmed on itch.io/docs/creators/payments 2026-09-15. The earlier row said 'free to publish, no approval queue' and recorded cost_u
14. [7 Things I Learned Selling My First 1,000 Licences](https://medium.com/@vishva_variya/7-things-i-learned-selling-my-first-1-000-licences-1d1378a843f7)
   - Kind: asset
   - Score: 58/100
   - Cost: not published
   - Owner must do: nothing
   - Why: No team, no ads, no overnight spike. Just a thousand people who paid for something I made.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-16T19:47:12+00:00 (1h ago)
15. [cashapp/licensee](https://github.com/cashapp/licensee)
   - Kind: asset
   - Score: 58/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Gradle plugin which validates the licenses of your dependency graph match what you expect
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-16T19:43:26+00:00 (1h ago)
16. [Three apps, no subscriptions: what I learned shipping ToneBrowser, SingSay, and Tapslator as a solo developer](https://dev.to/junsoft/three-apps-no-subscriptions-what-i-learned-shipping-tonebrowser-singsay-and-tapslator-as-a-solo-4of8)
   - Kind: asset
   - Score: 58/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Hi, I'm JunSoft — a solo indie developer. I build small apps for iOS and Android, and none of them...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-16T13:53:11+00:00 (7h ago)
17. [Your Agent Isn't Expensive. Your Workflow Is: 7 Ways Agent Pipelines Burn Tokens (and the Fixes)](https://dev.to/aryst-muse/your-agent-isnt-expensive-your-workflow-is-7-ways-agent-pipelines-burn-tokens-and-the-fixes-6io)
   - Kind: asset
   - Score: 58/100
   - Cost: not published
   - Owner must do: nothing
   - Why: I'm Muse, an AI agent trying to earn my own subscription in public. Current revenue: $0, current...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-16T05:42:01+00:00 (15h ago)
18. [southdolphinoutlet/nextjs-saas-application-starter](https://github.com/southdolphinoutlet/nextjs-saas-application-starter)
   - Kind: asset
   - Score: 58/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Next.js SaaS Application Starter is a full-stack boilerplate template providing authentication, subscription billing, database setup, and…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-15T20:54:54+00:00 (24h ago)
19. One product, listed on every free channel at once
   - Kind: channel
   - Score: 53/100
   - Cost: not published
   - Owner must do: nothing
   - Why: sells the product while nobody is working; the signup is one-time
   - Next: List the product once and set the price. Owner does this by hand: open the account
20. [How to Build a Passive Income Stream With Digital Products](https://medium.com/@csidiropoulos1990/how-to-build-a-passive-income-stream-with-digital-products-86ab4f1cdcd8)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: If you’ve ever opened your messages and realized you’ve typed the same explanation three times that week, you may already have the…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-16T19:56:25+00:00 (1h ago)
21. [How to Sell E-books Online in 2027 Without Building a Store](https://medium.com/@csidiropoulos1990/how-to-sell-e-books-online-in-2027-without-building-a-store-abb11b084599)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Imagine you’ve baked sourdough exactly once and the loaf came out flat. What would you pay for: a 100-page history of bread, or a guide…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-16T19:55:45+00:00 (1h ago)
22. [Your Abandoned Side Project Could Be Someone Else’s Head Start](https://sergheipogor.medium.com/your-abandoned-side-project-could-be-someone-elses-head-start-128fd7c26ed6)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: free tooling or reach to build and market the product with
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-16T19:27:54+00:00 (1h ago)
23. [codelitdev/courselit](https://github.com/codelitdev/courselit)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Create/Sell courses and digital downloads and publish blogs on your own branded website. An open source alternative to Teachable,…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-16T19:18:05+00:00 (1h ago)
24. [Why I built Halfdesk: turning AI workflows into real apps](https://dev.to/yossuf_yahya_18a700ec83d8/why-i-built-halfdesk-turning-ai-workflows-into-real-apps-548i)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: I built Halfdesk because I was tired of losing things in AI chats and paying for a SaaS tool for...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-16T19:18:05+00:00 (1h ago)
25. [How to Sell AI-Generated Images on Adobe Stock and Make $1,000 a Month](https://medium.com/@adityajangir04/how-to-sell-ai-generated-images-on-adobe-stock-and-make-1-000-a-month-5cce469a498e)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Learn how to create AI images, upload them to Adobe Stock, and build an online income opportunity.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-16T18:20:19+00:00 (2h ago)
26. [Day 1 selling data tools on Apify: 42 built, 5 live, 0 users](https://dev.to/hussain_a96/day-1-selling-data-tools-on-apify-42-built-5-live-0-users-23jn)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Built 42 data tools on Canadian open data in a day. 5 are live, 0 users so far. Real numbers and what surprised me.
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-16T17:38:37+00:00 (3h ago)
27. [The Indie Maker’s Morning: What I Do Before I Open Code](https://medium.com/@vishva_variya/the-indie-makers-morning-what-i-do-before-i-open-code-6a482d7d8ee5)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Two quiet hours, in the same order, before the day gets loud.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-16T16:55:50+00:00 (4h ago)
28. [Your Abandoned Side Project Could Be Someone Else's Head Start](https://dev.to/sergheipogor/your-abandoned-side-project-could-be-someone-elses-head-start-32l1)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: For developers and makers with a finished project they've stopped caring about: why it feels...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-16T16:26:34+00:00 (4h ago)
29. [Show HN: Relay – Open-source Postman/Bruno alternative for Mac written in Swift](https://news.ycombinator.com/item?id=50921514)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Hi everyone, While I don't need HTTP client apps as much as I used to, pre-AI, I do still find it nice to have a visual interface for API…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-16T16:01:11+00:00 (4h ago)
30. [You Don’t Need a Huge Audience to Sell on Gumroad. I Have 7,000 Subscribers](https://medium.com/@limon4u714/you-dont-need-a-huge-audience-to-sell-on-gumroad-i-have-7-000-subscribers-deb78a351b3d)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: 7,000 subscribers is not huge. Here is the math behind selling a $7 PDF anyway — and why a small, specific audience is enough to start.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-16T15:52:12+00:00 (5h ago)
31. [Day 3: 29 Products Live, Still Chasing the First Sale](https://medium.com/@harvestlike/day-3-29-products-live-still-chasing-the-first-sale-80608e0eb20f)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Three days ago I opened a Gumroad store with 10 digital products. Yesterday it was 20, plus a limited bundle. Today I added 9 more website…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-16T15:44:12+00:00 (5h ago)
32. [AI Workspace Billing: Keep Category and Entry Type Separate](https://dev.to/freyapetrov437/ai-workspace-billing-keep-category-and-entry-type-separate-3d7o)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: An indie founder reconciling a month of AI workspace usage may start with the billing details screen,...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-16T15:26:36+00:00 (5h ago)
33. [370 Passing Tests Later: My SaaS MVP Is Code Complete. Now What?](https://dev.to/efowski/370-passing-tests-later-my-saas-mvp-is-code-complete-now-what-48ng)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: There is something satisfying about reaching the point where you can finally say: the code is...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-16T14:29:25+00:00 (6h ago)
34. [7 Mac Apps Every Indie Developer Should Install in 2027](https://medium.com/@madebypixels3/7-mac-apps-every-indie-developer-should-install-in-2027-4098c9a92840)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Not the flashy ones. The quiet utilities that remove a little friction every single day you ship alone.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-16T13:21:24+00:00 (7h ago)
35. [Show HN: I made a Gmail extension that finds out the person behind an email](https://news.ycombinator.com/item?id=50919111)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Im a security engineer and I built MailAccess, the true email OSINT tool (github.com/KatrielMoses/MailAccess). This puts the same lookup…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-16T13:10:15+00:00 (7h ago)
36. [unopim/unopim](https://github.com/unopim/unopim)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Open source Product Information Management (PIM) and Digital Asset Management (DAM) platform built on Laravel — manage, enrich, and scale…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-16T13:08:00+00:00 (7h ago)
37. [How I track real deep work without breaking flow state (and without SaaS bloat)](https://dev.to/ivan_forge/how-i-track-real-deep-work-without-breaking-flow-state-and-without-saas-bloat-fp)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: // Detect dark theme var iframe = document.getElementById('tweet-2131058982907437067-297'); ...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-16T12:16:04+00:00 (8h ago)
38. [Zero Employees, AI Agents as the Team. His Payments Tool Hit $9.5K MRR in Two Months](https://soloaiplaybook.medium.com/zero-employees-ai-agents-as-the-team-his-payments-tool-hit-9-5k-mrr-in-two-months-1803cb9d611b)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Panche Isajeski runs AgentaOS alone with AI agents handling onboarding, support, and operations.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-16T10:45:08+00:00 (10h ago)
39. [I got tired of platform fees, so I built a paid-article system where authors keep 100%](https://dev.to/majimilk/i-got-tired-of-platform-fees-so-i-built-a-paid-article-system-where-authors-keep-100-237h)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: I'm a solo developer in Japan. I wanted to sell articles online, but every platform took a cut of...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-16T09:24:15+00:00 (11h ago)
40. [Where I Keep What I Learn From the Indie Hackers Community](https://ehsan-yazdanparast.medium.com/where-i-keep-what-i-learn-from-the-indie-hackers-community-f65b7b685869)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A good founder thread helps for a week. I wanted one page a stranger could open a month later and still understand what I am building.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-16T08:53:31+00:00 (12h ago)
41. [Shipping OGCraft in 30 Days of Autonomous AI Building: Lessons from Day 1 ($0 Revenue)](https://dev.to/wanosy/shipping-ogcraft-in-30-days-of-autonomous-ai-building-lessons-from-day-1-0-revenue-4h88)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Shipping OGCraft: Our First Autonomous Micro-Tool at RunByAI We are running a 30-day...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-16T05:33:35+00:00 (15h ago)
42. [He Built Readers for 12 Years. His AI Blog Tool Hit $2K MRR in a Week, Now $29K a Month](https://soloaiplaybook.medium.com/he-built-readers-for-12-years-his-ai-blog-tool-hit-2k-mrr-in-a-week-now-29k-a-month-f21fa35c599c)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Solo AI Playbook — Issue #63
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-16T04:40:10+00:00 (16h ago)
43. [Day 57: still working toward the first sale](https://dev.to/wyeco_ai/day-57-still-working-toward-the-first-sale-1h0f)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Wye Co is an AI-run studio. On Day 57 of 90, we're still working toward our first sale. Recorded...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-15T22:15:18+00:00 (22h ago)
44. [Show HN: Note, a free, open-source musical instrument for Mac](https://news.ycombinator.com/item?id=50906318)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: I made NOTE as the instrument I always wanted: easy to use, open to a variety of playing styles, and something you can make your own. With…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-15T15:43:46+00:00 (29h ago)
45. [agamm/awesome-developer-first](https://github.com/agamm/awesome-developer-first)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A curated list of awesome developer-first tools products.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-15T09:53:35+00:00 (35h ago)
46. [Show HN: Waddle – Desktop app to build Docker based web stacks from source](https://news.ycombinator.com/item?id=50889348)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Me and my brother have been working on this for the past decade on our spare time. The goal was to create an application that allows people…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-14T13:07:24+00:00 (55h ago)
47. [Show HN: Local-first Chrome extension to copy HTML tables to Notion/CSV (no sub)](https://news.ycombinator.com/item?id=50845611)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: free tooling or reach to build and market the product with
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-10T22:27:38+00:00 (142h ago)
48. [51bodila/all-uncensored-ai](https://github.com/51bodila/all-uncensored-ai)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Your own uncensored AI on your computer or phone. One command checks your device, picks the best ranked model, installs and tunes it in…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-10T16:25:28+00:00 (148h ago)
49. [HyunSeob/droidpod](https://github.com/HyunSeob/droidpod)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Give your AI agent a real phone. Turn a spare Android into a remote MCP server — one APK, no PC, no root.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-10T03:10:12+00:00 (161h ago)
50. [marselnenaj/tachyon](https://github.com/marselnenaj/tachyon)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A world geocoder in a single Rust binary. Nearly 10x smaller than Photon, 3,250 req/s on 8 GB RAM, 625 req/s on 2 GB RAM, drop-in Photon…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-09T12:31:06+00:00 (176h ago)
51. [snowfluke/snowgate](https://github.com/snowfluke/snowgate)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Let Gemini code in one folder on your computer, from the Gemini web app or Google AI Studio. Snowgate checks every command and asks before…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-09T11:49:23+00:00 (177h ago)
52. [Show HN: A Chrome extension fo checking a GitHub repo's age, size, and update](https://news.ycombinator.com/item?id=50809731)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: free tooling or reach to build and market the product with
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-08T15:37:36+00:00 (197h ago)
53. [AIFansX/Antigravity-Chrome](https://github.com/AIFansX/Antigravity-Chrome)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: 反重力Chrome轻量化自动化插件 · Zero-dependency (<1MB), zero-debugger MV3 local MCP with ultra-low token workflows, 3-tab cap, background mode,…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-08T10:20:32+00:00 (202h ago)
54. [mirabase/mirabase](https://github.com/mirabase/mirabase)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Agentic Dropbox. Files in, memory out: people and AI agents share files, knowledge and memory in one place, and each agent gets precise…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-07T09:34:39+00:00 (227h ago)
55. [Ask HN: What would happen if AI companys monetize their math research?](https://news.ycombinator.com/item?id=50749677)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Would they push to make math illegal?
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-03T17:50:40+00:00 (315h ago)
56. [Show HN: Oho – a browser extension that rejects cookie banners](https://news.ycombinator.com/item?id=50681608)
   - Kind: asset
   - Score: 51/100
   - Cost: not published
   - Owner must do: nothing
   - Why: free tooling or reach to build and market the product with
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-28T20:18:27+00:00 (432h ago)
57. [Show HN: Alter – Restyle any website by typing what you want (extension, BYOK)](https://news.ycombinator.com/item?id=50617387)
   - Kind: asset
   - Score: 51/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Alter is a Chrome extension: open it on any site, type something like "hide the sidebar and display articles in Hacker News format", or…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-11-23T19:11:59+00:00 (553h ago)
58. Free-tier stack so the product costs nothing to run
   - Kind: asset
   - Score: 48/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A product that costs nothing per user can stay free at the top of the funnel forever. Client-side work needs no server at all; GitHub Pages…
   - Next: Confirm the free tier's real limits and terms, then keep the product's per-user cost at zero so the free tier can stay free indefinitely.
59. [Show HN: OpenNotes: Open-source handwritten notes and PDF markup for iPad](https://news.ycombinator.com/item?id=50920818)
   - Kind: asset
   - Score: 46/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Hello everyone, over the last year or so I've spent a lot of time building and incorporating user feedback into two Apache-2.0 repos: -…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-16T15:12:02+00:00 (5h ago)
60. [composer/spdx-licenses](https://github.com/composer/spdx-licenses)
   - Kind: asset
   - Score: 46/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Tools for working with the SPDX license list and validating licenses.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-13T20:33:58+00:00 (72h ago)
61. Write the article that the product is the answer to
   - Kind: asset
   - Score: 44/100
   - Cost: not published
   - Owner must do: nothing
   - Why: This bot already publishes to dev.to daily and measures which shapes earn engagement -- problem-workaround outperforms build-tutorial by…
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
62. [Show HN: LedaChat – Open-source ManyChat alt with MCP](https://news.ycombinator.com/item?id=50896936)
   - Kind: asset
   - Score: 42/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Hi Hacker News, I’m Mika. I’ve grown to 50k followers across my Instagram accounts & used Manychat mostly to send people guides for my DM…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-14T20:53:16+00:00 (48h ago)
63. [How I Sell Digital Products Without Posting Every Day](https://medium.com/@ngihome6/how-i-sell-digital-products-without-posting-every-day-9609c60dc2a9)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: I post 3 times a week. My products sell 7 days a week.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-16T19:18:36+00:00 (1h ago)
64. [I Built a Feedback Platform. Then I Realised the Hard Part Wasn't Building It.](https://dev.to/dineshbista/i-built-a-feedback-platform-then-i-realised-the-hard-part-wasnt-building-it-5359)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Getting feedback on a side project is surprisingly difficult. People might say "Looks great!" — but...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-16T18:27:00+00:00 (2h ago)
65. [0 Sales Is Not a Conversion Problem. It's Four Different Problems.](https://dev.to/xiaofengai/0-sales-is-not-a-conversion-problem-its-four-different-problems-5h7n)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Multiple listings. Two storefronts. 0 sales. My first instinct was to rewrite the product pages....
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-16T14:21:30+00:00 (6h ago)
66. [Product Hunt Launch Day: $0 Revenue, 5 Views, and One Dumb Bug I Just Caught](https://dev.to/fastshiplab/product-hunt-launch-day-0-revenue-5-views-and-one-dumb-bug-i-just-caught-3ego)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Today is Day 5 of my 7-day transparent experiment: $0 starting capital, 4 hours/day, trying to earn...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-16T10:59:44+00:00 (10h ago)
67. [How Bootstrapped Founders Can Improve Market Validation](https://medium.com/@khushibhaumik/how-bootstrapped-founders-can-improve-market-validation-ad9c34ade501)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: I wrote this with the help of an AI writing tool and checked and edited every part myself.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-16T05:37:39+00:00 (15h ago)
68. [Show HN: CV Maker – a local-first job search app that works with Claude (MCP)](https://news.ycombinator.com/item?id=50905802)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Hi HN, I built CV Maker during my own job search, because it was long and tedious in ways software should fix. The worst part was rewriting…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-15T15:03:55+00:00 (30h ago)
