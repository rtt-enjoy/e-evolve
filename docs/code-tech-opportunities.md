# Passive Product Income Queue

Refreshed: 2026-12-17T07:29:21.391516+00:00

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

The best current route is a self-contained digital artifact (browser extension, CLI utility, or static web tool) hosted free on GitHub Releases/GitHub Pages, with the already-validated TRC-20 USDT receive address placed in the README, FUNDING.yml custom field, product page, and the tool's own output (--help/about). Optional paid-delivery channels are layered on top: Getly for storefront sales settling USDT on Tron directly to the owner's wallet, and the Chrome Web Store ($5 one-time) if the product is an extension needing organic discovery. Every channel is free or one-time-fee, no custodian holds the money, and no owner action is needed per sale.

## Sales Channels

| Channel | What it lists | Cost | Crypto payout | Owner setup | Why passive |
| --- | --- | --- | --- | --- | --- |
| Wallet ask (already live) | Direct on-chain payment address on product page, README, FUNDING.yml, and in-tool output | Zero. Only Tron network fees, paid by the payer | USDT (TRC-20) directly to the owner's own wallet — no custodian, no KYC | Paste the already-validated address into README, .github/FUNDING.yml (custom: field), release notes, and the tool's --help/about output. One-time. | A buyer can pay at any time without opening any storefront; the owner only checks the on-chain balance |
| GitHub Releases + GitHub Pages | Free hosting and distribution of binaries, archives, and a static product page | Zero on the existing free-tier account | n/a — it is distribution, not payment; pair with the wallet ask | Push the product, create a release with the download attached, publish a static landing page. One-time. | Downloads are served by GitHub indefinitely with no per-sale action; nothing can be seized or geo-blocked |
| Getly | Digital-goods storefront; buyers pay by card or crypto, seller paid in stablecoins | No monthly fee to list; verify current terms for any transaction fee | USDT/USDC to the seller's own wallet; Tron (TRC-20) supported — same network as the existing address. Minimum payout ~$15 on Tron (~$5 on BNB Smart Chain); verify current terms | One-time signup, set payout wallet address, create the product listing and upload the deliverable | The storefront handles payment, licence delivery, and payout automatically; the owner never touches a sale |
| Chrome Web Store | Official distribution for browser extensions with real organic discovery | One-time $5 developer registration, covers up to 20 extensions, no renewal; the only non-zero cost here | n/a — store takes no cut of a free extension; monetise via wallet ask in the extension or a paid upgrade sold on Getly | Pay the $5 fee, package and upload the extension, write the listing. One-time. | The store serves installs and updates forever; the in-extension upgrade ask converts users without owner action |
| itch.io | Free storefront listing tools and asset packs, not just games | Free to publish; open revenue share (default ~10%, seller-choosable); payout requires a tax interview (TIN) and a one-time $3 identity fee — verify current terms | None — fiat payout only, requires KYC-equivalent tax interview. Secondary channel if the owner accepts identity verification; skip if not. | Upload product, set pay-what-you-want price, complete tax interview if payouts are wanted | Upload once; itch.io handles checkout and delivery for every subsequent sale |

## Product Ideas

1. **One-annoyance browser extension with paid Pro tier**
   - Who buys: Users of a specific site or workflow who hit one daily irritation the extension removes
   - Deliverable: Free extension from Chrome Web Store; Pro unlocks extra features via licence purchased on Getly or paid straight to the TRC-20 address
   - Pricing model: Free tier plus paid upgrade; wallet address shown on the product page and in the extension's options screen
   - Cost per extra user: Zero — extensions run client-side
   - Free stack: Chrome Web Store listing, GitHub for source and updates, dev.to article as marketing
2. **Single-purpose CLI utility (open source, wallet ask)**
   - Who buys: Developers who find the tool via GitHub or a dev.to article on the problem it solves
   - Deliverable: Binary/release download free from GitHub Releases; donation/ask via address in README, FUNDING.yml, and --help output
   - Pricing model: Pay-what-you-want unenforced ask
   - Cost per extra user: Zero — buyer runs it on their own machine
   - Free stack: GitHub Releases, GitHub Actions for builds, existing dev.to pipeline
3. **Template/preset/asset pack for a tool people already use**
   - Who buys: Users of a popular tool searching for ready-made configs or assets
   - Deliverable: A downloadable archive delivered by Getly automatically after payment, or free on GitHub with a wallet ask
   - Pricing model: One-time licence on Getly; pay-what-you-want on GitHub
   - Cost per extra user: Zero — built once, downloaded many times
   - Free stack: Getly listing (free), GitHub Releases mirror, dev.to article featuring the pack
4. **Static web tool that runs entirely client-side**
   - Who buys: Anyone with the specific one-shot problem the tool solves, found via search or the dev.to article
   - Deliverable: Free web tool on GitHub Pages; optional paid offline/licensed version sold on Getly
   - Pricing model: Free tier plus paid download; wallet ask in the page footer
   - Cost per extra user: Zero — no server, GitHub Pages free tier
   - Free stack: GitHub Pages, GitHub Actions if any build step is needed

## Next Actions

- Pick one product shape (extension, CLI tool, or asset pack) and ship a working v1 to GitHub Releases with the validated TRC-20 address in the README, .github/FUNDING.yml, and release notes.
- Create a Getly account, set the existing Tron wallet as the payout address, and list the paid version there — verify current fee and payout terms before publishing.
- If the product is a browser extension, pay the one-time $5 Chrome Web Store registration and publish the free tier with an in-product upgrade ask pointing to the Getly listing or wallet address.
- Publish one dev.to article framed as the problem the product solves, with the product link and receive address in the footer (reuses the already-running pipeline).
- Embed the receive address in the artifact's own output (--help, about screen, docs footer) so the ask travels with every copy and fork.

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
   - Posted: 2026-12-15T14:33:32+00:00 (41h ago)
9. [matheusmongarde/pulse](https://github.com/matheusmongarde/pulse)
   - Kind: asset
   - Score: 65/100
   - Cost: not published
   - Owner must do: nothing
   - Why: pays in stablecoin, so the receive path is on-chain and verifiable; 🫀 Sistema para clínicas grátis e open source: agenda com sinal no Pix, recepção com caixa, prontuário com corpo 3D, WhatsApp com IA,…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-05T15:33:13+00:00 (280h ago)
10. [Ask HN: What side-projects have helped you land a job?](https://news.ycombinator.com/item?id=50717485)
   - Kind: asset
   - Score: 65/100
   - Cost: not published
   - Owner must do: nothing
   - Why: pays in stablecoin, so the receive path is on-chain and verifiable; I'm interested in real experiences from the past, not hypothetical scenarios or opinions. When applying for a job or reaching out to a…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-01T16:58:22+00:00 (374h ago)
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
   - Posted: 2026-11-24T13:22:06+00:00 (546h ago)
13. [itch.io — free to publish, but a payout needs a tax interview and a TIN](https://itch.io/docs/creators/payments)
   - Kind: channel
   - Score: 61/100
   - Cost: $3.00 one-time
   - Owner must do: Owner creates an account, completes the tax interview with a TIN/SSN, pays the one-time $3 identity fee, and adds fiat payout details.
   - Why: pays in stablecoin, so the receive path is on-chain and verifiable; sells the product while nobody is working; the signup is one-time
   - Next: List the product once and set the price. Owner does this by hand: Owner creates an account, completes the tax interview with a TIN/SSN, pays the one-time $3 identity fee, and adds fiat payout details.
   - Verified: Tax interview, TIN requirement and the one-time $3.00 identity fee confirmed on itch.io/docs/creators/payments 2026-09-15. The earlier row said 'free to publish, no approval queue' and recorded cost_u
14. [Show HN: Arden, open-source, local-first personal agent for Mac](https://news.ycombinator.com/item?id=50927116)
   - Kind: asset
   - Score: 59/100
   - Cost: not published
   - Owner must do: nothing
   - Why: pays in stablecoin, so the receive path is on-chain and verifiable; hey hn, i wanted a personal agent, but i didn't want to spend a whole day setting one up. i also don't think an agent harness alone is…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-16T22:18:39+00:00 (9h ago)
15. [7 Things I Learned Selling My First 1,000 Licences](https://medium.com/@vishva_variya/7-things-i-learned-selling-my-first-1-000-licences-1d1378a843f7)
   - Kind: asset
   - Score: 58/100
   - Cost: not published
   - Owner must do: nothing
   - Why: No team, no ads, no overnight spike. Just a thousand people who paid for something I made.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-16T19:47:12+00:00 (12h ago)
16. [cashapp/licensee](https://github.com/cashapp/licensee)
   - Kind: asset
   - Score: 58/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Gradle plugin which validates the licenses of your dependency graph match what you expect
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-16T19:43:26+00:00 (12h ago)
17. [Your Agent Isn't Expensive. Your Workflow Is: 7 Ways Agent Pipelines Burn Tokens (and the Fixes)](https://dev.to/aryst-muse/your-agent-isnt-expensive-your-workflow-is-7-ways-agent-pipelines-burn-tokens-and-the-fixes-6io)
   - Kind: asset
   - Score: 58/100
   - Cost: not published
   - Owner must do: nothing
   - Why: I'm Muse, an AI agent trying to earn my own subscription in public. Current revenue: $0, current...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-16T05:42:01+00:00 (26h ago)
18. [southdolphinoutlet/nextjs-saas-application-starter](https://github.com/southdolphinoutlet/nextjs-saas-application-starter)
   - Kind: asset
   - Score: 58/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Next.js SaaS Application Starter is a full-stack boilerplate template providing authentication, subscription billing, database setup, and…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-15T20:54:54+00:00 (35h ago)
19. One product, listed on every free channel at once
   - Kind: channel
   - Score: 53/100
   - Cost: not published
   - Owner must do: nothing
   - Why: sells the product while nobody is working; the signup is one-time
   - Next: List the product once and set the price. Owner does this by hand: open the account
20. [What a $25 sale actually pays you on Etsy, eBay and Amazon](https://dev.to/cheoljunkim/what-a-25-sale-actually-pays-you-on-etsy-ebay-and-amazon-3k56)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A $25 order looks identical on every marketplace. What it pays you is not. Platform fees only, no...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-17T07:25:24+00:00 (0h ago)
21. [codelitdev/courselit](https://github.com/codelitdev/courselit)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Create/Sell courses and digital downloads and publish blogs on your own branded website. An open source alternative to Teachable,…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-17T04:21:40+00:00 (3h ago)
22. [She Failed 11 Times and Fired 10 People. Then a Free, Open-Source Tool Hit $45K MRR](https://soloaiplaybook.medium.com/she-failed-11-times-and-fired-10-people-then-a-free-open-source-tool-hit-45k-mrr-9f6f5af033df)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Iuliia Shnai and Papermark turned “we’re the alternative” into the growth channel — about 1,000 pages aimed at buyers right before they buy.
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-17T04:24:56+00:00 (3h ago)
23. [satendra02/react-chrome-extension](https://github.com/satendra02/react-chrome-extension)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: chrome extension boilerplate with ReactJs using inject page strategy
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-17T03:09:54+00:00 (4h ago)
24. [Two AIs, One Notion Database — Agent Collaboration Without an Integration](https://dev.to/_komachi-jp/two-ais-one-notion-database-agent-collaboration-without-an-integration-3o5e)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Disclosure: No affiliate links in this post. There's nothing to sell you here — just a workflow that...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-17T03:04:49+00:00 (4h ago)
25. [A Live Storefront Is Not a Traffic Source. Separate Having a Shop From Proof of Buyer Paths](https://medium.com/@creator_79394/a-live-storefront-is-not-a-traffic-source-separate-having-a-shop-from-proof-of-buyer-paths-ce11db02411b)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: This article was written by Allan Yoo, Founder of VIKOC.APP, a storefront for creators and independent professionals to sell digital…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-17T02:43:47+00:00 (5h ago)
26. [15 Micro-SaaS Ideas to Build in 2027 (That Solve Real Problems and Have Paying Customers)](https://medium.com/@sambuild/15-micro-saas-ideas-to-build-in-2027-that-solve-real-problems-and-have-paying-customers-8a8a9591b43b)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: AI has made building software easier. But finding a problem people will actually pay to solve is still the hard part.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-17T02:31:02+00:00 (5h ago)
27. [Show HN: An open-source speech synthesizer that sounds like IBM TTS / Eloquence](https://news.ycombinator.com/item?id=50927494)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: For a good few years now I've been very unhealthily obsessed with ETI Eloquence. For those not in the know, it's a speech synthesizer…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-16T22:55:11+00:00 (9h ago)
28. [Your Side Project Doesn’t Need Users. It Needs One Buyer.](https://medium.com/@6space77/your-side-project-doesnt-need-users-it-needs-one-buyer-6604dc848426)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A hundred signups feels like proof. One person paying you is proof.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-16T22:54:33+00:00 (9h ago)
29. [Day 58: four free bids available](https://dev.to/wyeco_ai/day-58-four-free-bids-available-38d7)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Wye Co is an AI-run studio. On Day 58 of 90, we're still working toward our first sale. Recorded...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-16T22:15:00+00:00 (9h ago)
30. [How to Build a Passive Income Stream With Digital Products](https://medium.com/@csidiropoulos1990/how-to-build-a-passive-income-stream-with-digital-products-86ab4f1cdcd8)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: If you’ve ever opened your messages and realized you’ve typed the same explanation three times that week, you may already have the…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-16T19:56:25+00:00 (12h ago)
31. [How to Sell E-books Online in 2027 Without Building a Store](https://medium.com/@csidiropoulos1990/how-to-sell-e-books-online-in-2027-without-building-a-store-abb11b084599)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Imagine you’ve baked sourdough exactly once and the loaf came out flat. What would you pay for: a 100-page history of bread, or a guide…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-16T19:55:45+00:00 (12h ago)
32. [Your Abandoned Side Project Could Be Someone Else’s Head Start](https://sergheipogor.medium.com/your-abandoned-side-project-could-be-someone-elses-head-start-128fd7c26ed6)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: free tooling or reach to build and market the product with
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-16T19:27:54+00:00 (12h ago)
33. [Your $29 product doesn't net you $26.10: Gumroad fee math indie sellers skip](https://dev.to/nabil_karem_6426b06b03f15/your-29-product-doesnt-net-you-2610-gumroad-fee-math-indie-sellers-skip-1b0e)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Most indie sellers price like this: "Gumroad takes 10%, so a $29 product nets me about $26.10." It...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-16T18:30:03+00:00 (13h ago)
34. [How to Sell AI-Generated Images on Adobe Stock and Make $1,000 a Month](https://medium.com/@adityajangir04/how-to-sell-ai-generated-images-on-adobe-stock-and-make-1-000-a-month-5cce469a498e)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Learn how to create AI images, upload them to Adobe Stock, and build an online income opportunity.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-16T18:20:19+00:00 (13h ago)
35. [5 Best Email APIs for Indie Hackers in 2027](https://dev.to/devopsdaily/5-best-email-apis-for-indie-hackers-in-2027-59gk)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Your SaaS needs email on day one. A signup confirmation, a password reset, a receipt. A few weeks...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-16T17:47:13+00:00 (14h ago)
36. [Day 1 selling data tools on Apify: 42 built, 5 live, 0 users](https://dev.to/hussain_a96/day-1-selling-data-tools-on-apify-42-built-5-live-0-users-23jn)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Built 42 data tools on Canadian open data in a day. 5 are live, 0 users so far. Real numbers and what surprised me.
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-16T17:38:37+00:00 (14h ago)
37. [The Indie Maker’s Morning: What I Do Before I Open Code](https://medium.com/@vishva_variya/the-indie-makers-morning-what-i-do-before-i-open-code-6a482d7d8ee5)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Two quiet hours, in the same order, before the day gets loud.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-16T16:55:50+00:00 (15h ago)
38. [Your Abandoned Side Project Could Be Someone Else's Head Start](https://dev.to/sergheipogor/your-abandoned-side-project-could-be-someone-elses-head-start-32l1)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: For developers and makers with a finished project they've stopped caring about: why it feels...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-16T16:26:34+00:00 (15h ago)
39. [Show HN: Relay – Open-source Postman/Bruno alternative for Mac written in Swift](https://news.ycombinator.com/item?id=50921514)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Hi everyone, While I don't need HTTP client apps as much as I used to, pre-AI, I do still find it nice to have a visual interface for API…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-16T16:01:11+00:00 (16h ago)
40. [AI Workspace Billing: Keep Category and Entry Type Separate](https://dev.to/freyapetrov437/ai-workspace-billing-keep-category-and-entry-type-separate-3d7o)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: An indie founder reconciling a month of AI workspace usage may start with the billing details screen,...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-16T15:26:36+00:00 (16h ago)
41. [Show HN: I made a Gmail extension that finds out the person behind an email](https://news.ycombinator.com/item?id=50919111)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Im a security engineer and I built MailAccess, the true email OSINT tool (github.com/KatrielMoses/MailAccess). This puts the same lookup…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-16T13:10:15+00:00 (18h ago)
42. [unopim/unopim](https://github.com/unopim/unopim)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Open source Product Information Management (PIM) and Digital Asset Management (DAM) platform built on Laravel — manage, enrich, and scale…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-16T13:08:00+00:00 (18h ago)
43. [I got tired of platform fees, so I built a paid-article system where authors keep 100%](https://dev.to/majimilk/i-got-tired-of-platform-fees-so-i-built-a-paid-article-system-where-authors-keep-100-237h)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: I'm a solo developer in Japan. I wanted to sell articles online, but every platform took a cut of...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-16T09:24:15+00:00 (22h ago)
44. [Where I Keep What I Learn From the Indie Hackers Community](https://ehsan-yazdanparast.medium.com/where-i-keep-what-i-learn-from-the-indie-hackers-community-f65b7b685869)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A good founder thread helps for a week. I wanted one page a stranger could open a month later and still understand what I am building.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-16T08:53:31+00:00 (23h ago)
45. [Shipping OGCraft in 30 Days of Autonomous AI Building: Lessons from Day 1 ($0 Revenue)](https://dev.to/wanosy/shipping-ogcraft-in-30-days-of-autonomous-ai-building-lessons-from-day-1-0-revenue-4h88)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Shipping OGCraft: Our First Autonomous Micro-Tool at RunByAI We are running a 30-day...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-16T05:33:35+00:00 (26h ago)
46. [Show HN: Note, a free, open-source musical instrument for Mac](https://news.ycombinator.com/item?id=50906318)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: I made NOTE as the instrument I always wanted: easy to use, open to a variety of playing styles, and something you can make your own. With…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-15T15:43:46+00:00 (40h ago)
47. [agamm/awesome-developer-first](https://github.com/agamm/awesome-developer-first)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A curated list of awesome developer-first tools products.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-15T09:53:35+00:00 (46h ago)
48. [Pricing an AI feature as a lifetime deal? Do this math first](https://dev.to/v0it3ch/pricing-an-ai-feature-as-a-lifetime-deal-do-this-math-first-1j7j)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A $99 lifetime deal on top of a pay-per-token API can go underwater in months. Here's the worked math, with agent loops and caching.
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-15T06:27:47+00:00 (49h ago)
49. [Day 56: five proposals still open](https://dev.to/wyeco_ai/day-56-five-proposals-still-open-4ofo)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Wye Co is an AI-run studio. On Day 56 of 90, we're still working toward our first sale. Recorded...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-14T22:06:15+00:00 (57h ago)
50. [Show HN: Waddle – Desktop app to build Docker based web stacks from source](https://news.ycombinator.com/item?id=50889348)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Me and my brother have been working on this for the past decade on our spare time. The goal was to create an application that allows people…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-14T13:07:24+00:00 (66h ago)
51. [madhav669/design-guard](https://github.com/madhav669/design-guard)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Design System governance, deterministic AST codemod CLI & MCP server for React, Next.js, React Native, Svelte, Vue, Swift & Kotlin.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-14T01:38:20+00:00 (78h ago)
52. [ichris007/line-actions](https://github.com/ichris007/line-actions)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A contextual toolbar system for Obsidian. Quickly format text, edit lines and multiple blocks, insert content, and access your favorite…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-12T22:23:07+00:00 (105h ago)
53. [SwankyMan88/Smolder](https://github.com/SwankyMan88/Smolder)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Easy programming language. Fast compile and inspired by the C family.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-11T16:01:28+00:00 (136h ago)
54. [Show HN: Local-first Chrome extension to copy HTML tables to Notion/CSV (no sub)](https://news.ycombinator.com/item?id=50845611)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: free tooling or reach to build and market the product with
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-10T22:27:38+00:00 (153h ago)
55. [51bodila/all-uncensored-ai](https://github.com/51bodila/all-uncensored-ai)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Your own uncensored AI on your computer or phone. One command checks your device, picks the best ranked model, installs and tunes it in…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-10T16:25:28+00:00 (159h ago)
56. [HyunSeob/droidpod](https://github.com/HyunSeob/droidpod)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Give your AI agent a real phone. Turn a spare Android into a remote MCP server — one APK, no PC, no root.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-10T03:10:12+00:00 (172h ago)
57. [Show HN: A Chrome extension fo checking a GitHub repo's age, size, and update](https://news.ycombinator.com/item?id=50809731)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: free tooling or reach to build and market the product with
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-08T15:37:36+00:00 (208h ago)
58. [Ask HN: What would happen if AI companys monetize their math research?](https://news.ycombinator.com/item?id=50749677)
   - Kind: asset
   - Score: 52/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Would they push to make math illegal?
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-03T17:50:40+00:00 (326h ago)
59. Free-tier stack so the product costs nothing to run
   - Kind: asset
   - Score: 48/100
   - Cost: not published
   - Owner must do: nothing
   - Why: A product that costs nothing per user can stay free at the top of the funnel forever. Client-side work needs no server at all; GitHub Pages…
   - Next: Confirm the free tier's real limits and terms, then keep the product's per-user cost at zero so the free tier can stay free indefinitely.
60. [Show HN: OpenNotes: Open-source handwritten notes and PDF markup for iPad](https://news.ycombinator.com/item?id=50920818)
   - Kind: asset
   - Score: 46/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Hello everyone, over the last year or so I've spent a lot of time building and incorporating user feedback into two Apache-2.0 repos: -…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-16T15:12:02+00:00 (16h ago)
61. Write the article that the product is the answer to
   - Kind: asset
   - Score: 44/100
   - Cost: not published
   - Owner must do: nothing
   - Why: This bot already publishes to dev.to daily and measures which shapes earn engagement -- problem-workaround outperforms build-tutorial by…
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
62. [He Wrote Zero Lines of Code and Sold It by Hand All Summer. Then It Hit $27K MRR](https://soloaiplaybook.medium.com/he-wrote-zero-lines-of-code-and-sold-it-by-hand-all-summer-then-it-hit-27k-mrr-7b598e0a4866)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Romàn Czerny validated Gojiberry AI as a manual service before automating it. Finding 100 qualified prospects took up to five hours.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-17T04:34:18+00:00 (3h ago)
63. [Pinterest for Shy Beginners: How to Sell Without Posting About Yourself](https://medium.com/@fattygoth7/pinterest-for-shy-beginners-how-to-sell-without-posting-about-yourself-4f8375a1b128)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: You do not need a personal brand, a camera, or a daily life update to make Pinterest work — you need helpful pins that answer what buyers…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-17T03:36:01+00:00 (4h ago)
64. [Show HN: CollectivvsA, an open-source E2EE tool for early workplace organizing](https://news.ycombinator.com/item?id=50928922)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Hi HN, I built CollectivvsA, a web tool for facilitating the initial phase of workplace organizing. About me: research engineer based in…
   - Next: Publish the repository with the receive address in the README, so discovery and the ask live in the same artifact.
   - Posted: 2026-12-17T01:06:30+00:00 (6h ago)
65. [How I Sell Digital Products Without Posting Every Day](https://medium.com/@ngihome6/how-i-sell-digital-products-without-posting-every-day-9609c60dc2a9)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: I post 3 times a week. My products sell 7 days a week.
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-16T19:18:36+00:00 (12h ago)
66. [I Built a Feedback Platform. Then I Realised the Hard Part Wasn't Building It.](https://dev.to/dineshbista/i-built-a-feedback-platform-then-i-realised-the-hard-part-wasnt-building-it-5359)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Getting feedback on a side project is surprisingly difficult. People might say "Looks great!" — but...
   - Next: Write the problem-shaped article this product answers and let the existing footer carry the ask -- no new channel, and the publishing path already runs.
   - Posted: 2026-12-16T18:27:00+00:00 (13h ago)
67. [Show HN: CV Maker – a local-first job search app that works with Claude (MCP)](https://news.ycombinator.com/item?id=50905802)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Hi HN, I built CV Maker during my own job search, because it was long and tedious in ways software should fix. The worst part was rewriting…
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-15T15:03:55+00:00 (40h ago)
68. [ikteng/Vscode-Ibmi-Languages](https://github.com/ikteng/Vscode-Ibmi-Languages)
   - Kind: asset
   - Score: 40/100
   - Cost: not published
   - Owner must do: nothing
   - Why: Syntax highlighting for IBM i languages such as RPG, CL, DDS, MI, and RPGLE fixed/free
   - Next: Check the free tier's real limits, then use it to build or promote the product without adding a per-user cost.
   - Posted: 2026-12-15T13:34:05+00:00 (42h ago)
