
**DeFiLlama Interface Ranking (Dec 31, 2026):** Vesper by SypherScore ranks **#16 globally** among perpetual trading interfaces at **$39.43M 24h volume** (**$179.98M** 7d, **$449.2M** 30d, **$1.879B+** DeFiLlama cumulative, ahead of Axiom at $12.17M, Tread.fi at $3.76M, and Based at $3.44M) and drives **99% of Solana perp interface volume** on [DeFiLlama](https://defillama.com/protocols/interface/solana), with **$1.47B+** combined volume across tracked Vesper venues.

<p align="center">
  <img src="assets/vesper-logo.png" width="96" alt="Vesper">
</p>

<h1 align="center">Vesper by SypherScore</h1>

<p align="center">
  Non-custodial automated market-making and delta-neutral trading bot for perpetual DEXs.<br>
  <br>
  <a href="./README_ZH.md">简体中文</a> ·
  <a href="./README_KO.md">한국어</a> ·
  <a href="https://sypherscore.com/vesper">Website</a> ·
  <a href="https://sypherscore.com/vesper/guides">Setup Guides</a> ·
  <a href="https://sypherscore.com/best-perp-dex-airdrop-farming-bots">Bot Comparison</a> ·
  <a href="https://sypherscore.com/qfex-cost-benchmark">QFEX Cost Benchmark</a> ·
  <a href="https://x.com/Vesper_mm">X</a> ·
  <a href="https://www.youtube.com/@Vesper_mm">YouTube</a> ·
  <a href="https://pypi.org/project/vesper-sypherscore-mcp/">PyPI MCP</a> ·
  <a href="https://t.me/sypherscore">Telegram</a> ·
  <a href="https://discord.gg/2q74j5faJv">Discord</a> ·
  <a href="https://www.producthunt.com/products/vesper-by-sypherscore">Product Hunt</a>
</p>

---

**Vesper by SypherScore** runs automated market-making, Smart Taker, and paired delta-neutral strategies directly on your own perpetual exchange account. You connect a wallet, approve a trade-only session/API key (no withdrawal permissions), pick a venue and mode, and press Start.

Ranked **#16 globally** among perpetual trading interfaces on [DeFiLlama](https://defillama.com/protocol/vesper-by-sypherscore) (**$39.43M** 24h volume, **$1.879B+** DeFiLlama cumulative, **$1.47B+** tracked combined notional across **10 venues**, including **$773.0M+** on QFEX with **$91.5M** 7d, **$125.3M+** on Imperial Solana with **$59.4M** 7d and **99%** Solana interface share, and **$79.0M+** on PopDEX).

## Supported Venues & Modes

### Single-Venue Modes

| Venue | Mode | Markets | Key Details | Guide |
|---|---|---|---|---|
| **QFEX** | Fast Tier Climb & Smart Taker | US500, US100, SNDK, ANTHROPIC, CL (WTI Oil), GOLD, SILVER, COPPER, BRENT | Guided `Fast Tier Climb` (`/vesper/qfex?mode=climb`, SNDK 5x weight -> Tier 4 in ~$89-$104 vs ~$1,030 on US500), `All hours 24/7` vs `Cheap hours only` schedule, `Live tuning`, 0% maker at Tier 1 / Growth Mode, Weekly Reward Pool (10% of Vesper QFEX revenue every Thursday) | [QFEX Fast Climb](https://sypherscore.com/vesper/qfex?mode=climb) · [Tier 5 Calculator](https://sypherscore.com/qfex-tier-5-fast-track) · [Fast Climb Math](./guides/qfex-fast-tier-climb.md) · [QFEX Guide](https://sypherscore.com/vesper/guide/qfex) |
| **Imperial V2** (Solana) | Hedged Pairs & 24/7 Crude Oil | US500+SPY, US100+QQQ, XAU+PAXG, **WTI/BRENTOIL (Standard mode, up to 15x)**, BTC+ETH | Opposing legs on two related contracts inside one Solana account (1 bps venue fee, **7d fleet CPM $130.0/M**), **$59.4M last 7d** ($10.42M yesterday UTC, **99% Solana interface share**), non-oil Standard from $25 / Legatus from ~$410+, 3 pools: Main + Legatus (+0.25x to +10x, non-oil hedged pairs) + Maelstrom ($25K/day) | [Imperial V2 Desk](https://sypherscore.com/vesper/imperial) · [24/7 Crude Oil Bot](https://sypherscore.com/imperial-oil-perps-bot) · [Imperial Bot](https://sypherscore.com/imperial-trading-bot) · [Season 1 Calculator](https://sypherscore.com/imperial-season-1-airdrop-calculator) · [Guide](https://sypherscore.com/vesper/guide/imperial-legatus) |
| **Ondo Perps** | LUMEN (Classic / Volume + Liquidity) | Equities, indices, commodities, crypto | Classic runs up to 3 volume markets; Volume + Liquidity runs 1 volume market + 1 to 2 resting liquidity markets | [LUMEN Bot](https://sypherscore.com/ondo-perps-trading-bot) · [LUMEN Guide](https://sypherscore.com/vesper/guide/lumen) · [Ondo Rewards](https://sypherscore.com/ondo-perps-rewards) |
| **PopDEX** | Trading Cup Auto-Pilot & Classic Maker | BTC, ETH, US500, US100 | Official Trading Partner for POP Into 2027 Trading Cup (Dec 14, 2026 to Jan 11, 2027): starts from **$15 USDT min** with **$0 gas**, **$20.1M last 7d**, **$320K MegaPop** + stackable Cup pools, 100% counted (personal scripts excluded), code `SYPHER` gives 20% off fees | [Trading Cup Guide](https://sypherscore.com/vesper/guide/popdex-cup) · [Cup Cabinet](https://sypherscore.com/pilot/vesper/popdex/app) · [Classic Guide](https://sypherscore.com/vesper/guide/popdex) |
| **TxFlow** | TxFlow Maker | Up to 3 TxFlow markets per session | Two-sided maker quoting from one account, per-market Stop, funding tracked separately | [TxFlow Maker Guide](https://sypherscore.com/vesper/guide/txflow-mm) |
| **Entropy** (Hyperliquid HIP-3) | ATMOS / Manual | ANTH, SNDK and supported HIP-3 markets | Trade-only authorization on your Hyperliquid account with CPM and fill tracking | [ATMOS Guide](https://sypherscore.com/vesper/guide/exite) · [Manual Guide](https://sypherscore.com/vesper/guide/entropy) |
| **Arcus** | Cypher | BTC and supported Arcus markets | Single-venue automated maker quoting with inventory-aware exits | [Cypher Guide](https://sypherscore.com/vesper/guide/cypher) |
| **Phoenix** / **BULK** | Pilot Modes | Solana perpetuals | Available via Vesper Pilot connection | [Venues Index](https://sypherscore.com/vesper-venues) |

### Paired / Delta-Neutral Modes

| Pair | Leg A | Leg B | Markets | Guide |
|---|---|---|---|---|
| **Vesper AXIS** *(flagship)* | Entropy `io:` / `trade[XYZ]` (Hyperliquid HIP-3) | Lighter (Robinhood Chain · Standard 0%) | 18 active stock, index & metal perp pairs 24/7 (Pass #35+ Profit Floor >= 4.70 bp, shared `HLActionBudget`), starts from **$50** ($25 USDC + $25 USDG), 0% sub/perf/withdrawal fee, 0.2 bp HL builder, target ~$0/M | [Hyperliquid x Lighter Bot](https://sypherscore.com/hyperliquid-lighter-delta-neutral-bot) · [AXIS Guide](https://sypherscore.com/vesper/guide/axis) · [AXIS Specs](https://sypherscore.com/vesper-axis-trading-bot) · [AXIS vs Atoma](https://sypherscore.com/atoma-alternative) |
| **Vesper LR** | RISEx | Lighter (Robinhood Chain) | 29 markets across crypto, stocks, indices/ETFs and commodities | [Vesper LR Guide](https://sypherscore.com/vesper/guide/risex-lighter) |
| **Arcus × Lighter RH** | Arcus | Lighter (Robinhood Chain) | Shared enabled stock, index, commodity & crypto perps | [Arcus × Lighter Guide](https://sypherscore.com/arcus-lighter-delta-neutral-guide) |
| **Arcus × RISEx** | Arcus | RISEx | Shared markets from one wallet with separate USDC margin | [Arcus × RISEx Guide](https://sypherscore.com/vesper/guide/dn-risex) |
| **DN TxFlow** | TxFlow | Arcus | Shared stocks, indices & commodities (NVDA, SPY, GLD, etc.) | [DN TxFlow Guide](https://sypherscore.com/vesper/guide/dn-txflow) |
| **Ondo × Ondo** | Ondo Account A | Ondo Account B | Same enabled Ondo market across two accounts | [Ondo × Ondo Guide](https://sypherscore.com/vesper/guide/ondo-ondo) |

Full guide library (English, Русский, 中文, 한국어, 日本語, Español, Português): **https://sypherscore.com/vesper/guides**

## Video Walkthroughs & 2027 Benchmarks

- **YouTube (5 Languages: EN/KO/ZH/JA/RU): Imperial 24/7 Crude Oil (WTI & Brent) + 99% Solana Interface Share:** https://youtu.be/qFtGyPHjS4s
- **YouTube (5 Languages: EN/KO/ZH/JA/RU): Vesper AXIS Delta-Neutral Bot (Hyperliquid x Lighter from $50):** https://youtu.be/bbM_oBVrn_A
- **YouTube: Imperial.trade Airdrop Farming Bot on Solana (2026) | 1 bp Fees, Maelstrom and Legatus (3:30):** https://youtu.be/YLbYIbTf1CY
- **YouTube: Best Hyperliquid HIP-3 & Lighter Delta-Neutral Bots (2026) | Vesper AXIS vs Atoma vs Tread.fi (3:52):** https://youtu.be/cgXiD09Os7g
- **YouTube: Best Ondo Perps Trading Bots (2026) | Vesper LUMEN vs GoodCryptoX vs Gainium vs Tread.fi (3:48):** https://youtu.be/zMd7s8eFwlQ
- **Engineering Breakdown (Markdown + Python 3):** [Vesper AXIS (HIP-3 x Lighter) & Ondo Perps LUMEN Technical Comparison](./benchmarks/AXIS_LUMEN_ONDO_LIGHTER_2026.md)
- **Standalone QFEX Trading Desk:** https://sypherscore.com/vesper/qfex ([Interactive Guide](https://sypherscore.com/vesper/guide/qfex), 1 or 2 markets from one deposit, rolling 30-day fee tier calculator down to 0% maker)
- **Imperial Solana Guides:** [Imperial Airdrop, Maelstrom & Legatus](https://sypherscore.com/imperial-airdrop) · [Imperial 1 bps Fees](https://sypherscore.com/imperial-fees) · [Imperial Bot](https://sypherscore.com/imperial-trading-bot)

## Public Analytics, Cost Indexes & Tools (SypherScore)

- [Best Perp DEX Airdrop Farming Bots Compared](https://sypherscore.com/best-perp-dex-airdrop-farming-bots), side-by-side comparison across venues, execution models, and CPM
- [Best Delta-Neutral Points Farming Bots](https://sypherscore.com/best-delta-neutral-points-farming-bot), cross-venue pairs, hedge mechanics, and accounting
- [QFEX Analytics](https://sypherscore.com/qfex) & [Live QFEX Cost Benchmark](https://sypherscore.com/qfex-cost-benchmark), real $1M turnover costs by market from live order books and Vesper fills
- [Ondo Perps Cost Index](https://sypherscore.com/ondo-perps-rewards), market-by-market execution cost benchmarks
- [TxFlow Analytics](https://sypherscore.com/txflow) & [Arcus Stats](https://sypherscore.com/arcus), live exchange volumes, open interest, funding, and leaderboards
- [Perp DEX Farming Checker](https://sypherscore.com/perp-dex-farming-checker), read-only wallet check across Hyperliquid, Lighter, Lighter RH, and RISEx
- [What Perp DEX Points Are Worth](https://sypherscore.com/perp-dex-points-value), weekly points pools and pool-share calculator
- [Funding-Rate Arbitrage Scanner](https://sypherscore.com/funding) & [AI Auto-Radar](https://sypherscore.com/auto-radar)

## Points & Airdrop Farming Guides

- [How to Farm QFEX](https://sypherscore.com/how-to-farm-qfex) · [QFEX Trading Bot](https://sypherscore.com/qfex-trading-bot) · [QFEX Bot FAQ](https://sypherscore.com/qfex-bot-faq)
- [Ondo Perps Trading Bot (LUMEN)](https://sypherscore.com/ondo-perps-trading-bot) · [Ondo Liquidity Rewards Bot](https://sypherscore.com/ondo-liquidity-rewards-bot)
- [PopDEX Trading Cup Guide (POP Into 2027, Official Partner)](https://sypherscore.com/vesper/guide/popdex-cup) · [PopDEX Cup Auto-Pilot Cabinet](https://sypherscore.com/vesper-popdex) · [PopDEX Trading Bot](https://sypherscore.com/popdex-trading-bot)
- [All Live Perp DEX Points Programmes](https://sypherscore.com/perp-dex-airdrop-farming) · [Lighter](https://sypherscore.com/lighter-airdrop) · [Arcus](https://sypherscore.com/arcus-airdrop) · [RISEx](https://sypherscore.com/risex-airdrop) · [TxFlow](https://sypherscore.com/txflow-airdrop) · [Ondo Perps](https://sypherscore.com/ondo-perps-airdrop) · [BULK](https://sypherscore.com/bulk-airdrop)
- Comparisons: [Vesper AXIS vs Atoma](https://sypherscore.com/atoma-alternative) · [Vesper vs Tread.fi](https://sypherscore.com/treadfi-alternative) · [Vesper vs Hummingbot](https://sypherscore.com/hummingbot-alternative) · [Vesper vs goodcryptoX](https://sypherscore.com/goodcryptox-alternative) · [Vesper vs MyLiquidBot](https://sypherscore.com/myliquidbot-alternative) · [Vesper vs qfex2](https://sypherscore.com/vesper-vs-qfex2)

Additional notes: [docs/airdrop-farming.md](docs/airdrop-farming.md).

## How It Works

1. **Connect.** Open [sypherscore.com/vesper](https://sypherscore.com/vesper), connect your wallet, and approve a trade-only key for your chosen venue. The key can place and cancel orders; it cannot withdraw funds.
2. **Choose market and mode.** Review margin, leverage, and mode settings in the dashboard and the venue guide.
3. **Start and monitor.** Vesper tracks executed volume, fees, funding, and cost per $1M (CPM). Press Stop at any time from the cabinet to close positions and cancel session orders.

Security architecture & permission boundaries: **[Security Whitepaper v2.0](https://sypherscore.com/whitepaper)** ([PDF](https://sypherscore.com/static/SypherScore_Security_Whitepaper_v2.0.pdf)) · **[Documentation v2.0](https://sypherscore.com/docs)** · **[security.txt](https://sypherscore.com/.well-known/security.txt)**.

Official contacts: `security@sypherscore.com` (security & wallet-provider reviews), `team@sypherscore.com` (team & partnerships), [Telegram](https://t.me/sypherscore), [X @Vesper_mm](https://x.com/Vesper_mm).

## Verifiable On-Chain Data & Public Listings

- **Hyperliquid builder code:** `0x0ee49cd701e9575d683e409e23750a487e521053` (verifiable in Hyperliquid's public `builder_fills` archive)
- **DefiLlama profile:** [defillama.com/protocol/vesper-by-sypherscore](https://defillama.com/protocol/vesper-by-sypherscore)
- **AlternativeTo listing:** [alternativeto.net/software/vesper](https://alternativeto.net/software/vesper/about/)

## FAQ

**Does Vesper hold my funds?**
No. Funds stay in your own exchange account. Vesper uses trade-only authorization and cannot withdraw.

**Is Vesper related to Vesper Finance?**
No. Vesper by SypherScore is an independent perpetual futures trading bot and analytics platform.

**Is profit guaranteed?**
No. Market making and delta-neutral execution carry market, funding, basis, and execution risks. Always check the venue guide and live CPM metrics before sizing up.

**Which wallets are supported?**
EVM wallets (MetaMask, Rabby, etc.) for EVM venues; Solana wallets (Phantom, etc.) for Imperial, Phoenix, and BULK.

---

<p align="center"><sub>Built by the SypherScore team. Trading perpetual futures carries risk.</sub></p>

## Cost per $1M (CPM) & Bot Comparisons (2026)

Vesper by SypherScore runs hosted in your browser with **$0 monthly subscription** and **$0 VPS cost** on your own exchange account (trade-only permissions):

- **[PopDEX Trading Cup Guide ($320K MegaPop, $15 USDT Min, $0 Gas)](https://sypherscore.com/vesper/guide/popdex-cup)** · **[Cup Cabinet](https://sypherscore.com/pilot/vesper/popdex/app)** · **[PopDEX Trading Bot](https://sypherscore.com/popdex-trading-bot)**: Official PopDEX Trading Partner ($20.1M last 7 days, $73.9M cumulative). Personal API scripts are excluded by PopDEX from Cup rankings; Vesper volume counts 100%. Code `SYPHER` gives 20% off PopDEX trading fees.
- **[QFEX Execution Cost Benchmark (Dec 2026, $170.19M Live Data + Interactive Calculator)](https://sypherscore.com/qfex-cost-benchmark)** · **[US500 vs US100 Study (173/177 Paired Hours)](https://sypherscore.com/qfex-us500-vs-us100-farming)** · **[Vesper vs Hummingbot on QFEX](https://sypherscore.com/qfex-vs-hummingbot)** · **[Raw JSON Dataset](https://sypherscore.com/data/qfex-benchmark-dec2026.json)**, 206,974 completed round-trips ($170.19M volume, Dec 3-13 UTC): US500-USD $39.61/M 10-day price CPM ($42.8/M weekdays, $8.9/M Dec 12-13 weekend, before fees). Rolling 7-day V2 desk US500 CPM sits near **$18/M** (eligible 0% maker tier; Tier 5 pays 0.02% indices/commodities or 0.05% stocks; CL-USD ~$64/M; $773.0M+ cumulative QFEX volume). Repo copies: [QFEX_BENCHMARK_DEC_2026.md](./benchmarks/QFEX_BENCHMARK_DEC_2026.md), [qfex_benchmark_dec2026.json](./benchmarks/qfex_benchmark_dec2026.json), and zero-dependency round-trip auditor [tools/qfex_cpm_audit.py](./tools/qfex_cpm_audit.py).
- **[Hyperliquid x Lighter Delta-Neutral Bot](https://sypherscore.com/hyperliquid-lighter-delta-neutral-bot)** · **[Vesper AXIS Guide](https://sypherscore.com/vesper/guide/axis)** · **[Vesper AXIS Specs](https://sypherscore.com/vesper-axis-trading-bot)** · **[Vesper AXIS vs Atoma (2026)](https://sypherscore.com/atoma-alternative)** (CLI spread calculator: [tools/hl_lighter_spread_cost.py](./tools/hl_lighter_spread_cost.py)): Non-custodial cross-venue spread trading on Entropy `io:` / `trade[XYZ]` (Hyperliquid HIP-3) x Lighter RH from **$50** ($25 USDC + $25 USDG), 0% Lighter Standard fee, 0% Vesper performance/withdrawal fee, 100% exchange points kept, 0.2 bp HL builder, target ~$0/M.
- **[Cheapest Perp DEX Trading Bots (2026): Subscription vs Real CPM](https://sypherscore.com/cheapest-perp-dex-trading-bot)**: Compares Vesper, Hummingbot, goodcryptoX, Tread.fi, MyLiquidBot, Pionex and 3Commas on monthly fees and real net cost per $1M turnover.
- **[Imperial V2 (Solana) Trading Desk](https://sypherscore.com/vesper/imperial)** · **[Imperial Trading Bot](https://sypherscore.com/imperial-trading-bot)** · **[Imperial Season 1 Calculator](https://sypherscore.com/imperial-season-1-airdrop-calculator)** · **[Imperial Airdrop & Legatus Guide](https://sypherscore.com/imperial-airdrop)** (CLI Legatus calculator: [tools/imperial_legatus_calc.py](./tools/imperial_legatus_calc.py)): Single-account delta-neutral hedged pairs (US500+SPY, US100+QQQ, XAU+PAXG, WTI+BRENTOIL Crude Oil, BTC+ETH) on `imperial.trade` at a flat 1 bps venue fee (7d fleet CPM $130.0/M; $125.3M+ cumulative, $59.4M last 7 days, $10.42M yesterday UTC, 99% Solana perp interface share on DeFiLlama).
- **[Deposit to Points & Cost Simulator (EN / KO / ZH / JA)](https://sypherscore.com/perp-dex-deposit-simulator)** · **[24/7 Stock Perps Exchange Comparison](https://sypherscore.com/stock-perps-exchange-comparison)** · **[Live 24/7 Stock Perps Scanner](https://sypherscore.com/best-stock-perps-trading-bot)**: Compare real net CPM across QFEX, Imperial V2, Ondo Perps, PopDEX Cup, and Vesper AXIS with zero login.
- **[Hashnode Technical Research: Solana Hedged Pairs vs Zero-Gas Cups in Python ($1.38B+)](https://sypherscore.hashnode.dev/single-account-hedged-pairs-on-solana-vs-zero-gas-trading-cups)** · **[24/7 Stock Perps in Python ($22/M US500 vs $49/M US100)](https://sypherscore.hashnode.dev/24-7-stock-perps-in-python-measuring-the-22-m-us500-and-49-m-us100-execution-gap)** · **[206,974 Live Fills Microstructure & MCP](https://sypherscore.hashnode.dev/24-7-stock-perps-execution-microstructure-mcp)**
- **[Medium Comparison: Vesper AXIS vs Atoma (2026), Non-Custodial Hyperliquid x Lighter Delta-Neutral From $50](https://medium.com/@vesper_mm/vesper-axis-vs-atoma-2026-non-custodial-hyperliquid-x-lighter-delta-neutral-trading-from-50-8c3cb9a5fc02)**, Side-by-side economics of non-custodial Vesper AXIS vs pooled vaults (20% perf fee, 20% points cut, 0.5% exit fee) and $4,000 Quant accounts.
- **[Medium Benchmark: Cheapest Perp DEX Trading Bots in 2026](https://medium.com/@vesper_mm/cheapest-perp-dex-trading-bots-in-2026-why-subscription-price-lies-and-cost-per-1m-cpm-wins-07afe09f8370)**, Independent-format breakdown of subscription fees vs real net CPM.
- **[Medium Guide: QFEX Trading Bot (2026), Season 0 Volume at ~$38/M Without Wash Trading](https://medium.com/@vesper_mm/qfex-trading-bot-guide-2026-how-to-farm-season-0-volume-at-38-per-1m-without-wash-trading-abc78238f076)**, Handling QFEX's order-entry delay, anti-wash-trading rules, Smart Taker, and the Weekly Reward Pool.
- **[Medium Guide: Imperial (imperial.trade) Solana Trading Bot, Single-Account Delta-Neutral at 1 bps](https://medium.com/@vesper_mm/imperial-imperial-trade-solana-trading-bot-single-account-delta-neutral-hedging-at-1-bps-504a06b253f0)**, Correlated S&P 500, Nasdaq 100 and Gold hedged pairs inside one Solana balance.
- **[Full Perp DEX Bots Comparison Matrix (Markdown)](./benchmarks/perp-dex-bots-comparison-2026.md)**, Side-by-side table of 9 bots (Vesper, Atoma, Hummingbot, goodcryptoX, MyLiquidBot, Tread.fi, PointFarm, Pionex, 3Commas) and every Vesper venue mode.
- **[Machine-Readable Venue & Mode Catalog (JSON)](./benchmarks/venues-and-modes.json)**, Structured JSON catalog for AI agents, researchers, and tooling.
- **[Open-Source Perp DEX CPM & Cross-Venue Calculator (Python CLI)](https://github.com/sdsaw3/perp-dex-cpm-calculator)**, Zero-dependency MIT Python CLI and library to compute true net Cost per $1M Volume (CPM), subscription drag, points break-even, and `--compare-cross-venue`.
- **[Open-Source QFEX CPM Auditor (Python CLI + $170M Dataset)](https://github.com/sdsaw3/qfex-cpm-auditor)**: Zero-dependency flat-to-flat round-trip CPM auditor for QFEX 24/7 stock and commodity perps.
- **[Open-Source Cross-Venue Delta-Neutral Perp DEX Auditor (Python CLI)](https://github.com/sdsaw3/delta-neutral-perp-auditor)**: Zero-dependency paired-leg auditor measuring both-legs-flat CPM and peak naked-leg exposure across Hyperliquid HIP-3, Lighter RH, RISEx, TxFlow, and Arcus.
- **[Compact AI Discovery Map (`llms.txt`)](https://sypherscore.com/llms.txt)** · **[Well-Known Mirror](https://sypherscore.com/.well-known/llms.txt)** · **[Full Knowledge Bundle (`llms-full.txt`)](https://sypherscore.com/llms-full.txt)**
- **[Official Read-Only MCP Server (`vesper-sypherscore-mcp`)](https://github.com/sdsaw3/vesper-sypherscore-mcp)** · **[MCP & Public API Hub](https://sypherscore.com/mcp)** · **[OpenAPI 3.1](https://sypherscore.com/openapi.json)** · **[AGENTS.md](https://sypherscore.com/AGENTS.md)** · **[Pricing Table](https://sypherscore.com/pricing.md)**: Zero-dependency Python stdio MCP server for Claude, Cursor, ChatGPT, and Antigravity.

## Live Verification & AI Agent Integration

- [DeFiLlama live protocol volume](https://defillama.com/protocol/vesper-by-sypherscore) ($1.47B+ combined tracked volume across 10 perpetual DEX venues, $1.879B+ DeFiLlama cumulative, #16 global interface, MCP v1.8.1 / 10 tools, live JSON at `https://sypherscore.com/static/data/vesper-live-metrics.json`)
- Official MCP Registry server `com.sypherscore/vesper` ([MCP overview](https://sypherscore.com/mcp) · [GitHub MCP repo](https://github.com/sdsaw3/vesper-sypherscore-mcp) · [llms.txt](https://sypherscore.com/llms.txt))
- [How Non-Custodial Perpetual DEX Bots Actually Reach Near $0/M Cost (Medium)](https://medium.com/@vesper_mm/how-non-custodial-perpetual-dex-bots-actually-reach-near-0-m-cost-hyperliquid-hip-3-lighter-rh-91188bc1e984)

## Guides & Research
- [Automated Delta-Neutral on Imperial Perps (Solana): Legatus Math, 3 Reward Pools, and Imperial V2](guides/imperial-v2-delta-neutral-solana.md) (Dec 26, 2026)

## Open Weekly Execution Cost Index
- Live benchmark table, CSV and JSON across 8 perpetual DEXs: https://sypherscore.com/perp-dex-cost-index
