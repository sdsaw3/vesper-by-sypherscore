
**DeFiLlama Interface Ranking (Dec 23, 2026):** Vesper by SypherScore ranks **#16 globally among active perp trading interfaces** at **$23.50M peak 24h perp volume** (ahead of Coinbase Wallet Perps at $17.80M, Bitget Wallet Perps at $14.37M, Axiom Perps at $14.03M, ATOMA Perps at $13.53M, and Tread.fi Perps at $10.07M) on [DeFiLlama Interface Rankings](https://defillama.com/protocols/interface), with **$1.26B+** cumulative volume across verified daily feeds.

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
  <a href="https://t.me/sypherscore">Telegram</a> ·
  <a href="https://discord.gg/2q74j5faJv">Discord</a> ·
  <a href="https://www.producthunt.com/products/vesper-by-sypherscore">Product Hunt</a>
</p>

---

**Vesper by SypherScore** runs automated market-making, Smart Taker, and paired delta-neutral strategies directly on your own perpetual exchange account. You connect a wallet, approve a trade-only session/API key (no withdrawal permissions), pick a venue and mode, and press Start.

Ranked **#16 globally** among perpetual trading interfaces on [DeFiLlama](https://defillama.com/protocol/vesper-by-sypherscore) (**$23.50M** peak 24h volume, **$1.26B+** tracked cumulative notional across **10 venues**, and over **$2B** traded since launch, including **$611M+** on QFEX and **$41.6M+** 30-day volume on Imperial Solana).

## Supported Venues & Modes

### Single-Venue Modes

| Venue | Mode | Markets | Key Details | Guide |
|---|---|---|---|---|
| **QFEX** | Smart Taker | US500, US100, GOLD, SILVER, COPPER, BRENT, SNDK | Smart / More / Max levels, `Cheap hours only` filter, rolling 30-day fee tier down to 0% maker, Weekly Reward Pool (10% of Vesper QFEX fee revenue: 60% Top 5, 40% cashback to all other participants) | [QFEX Trading Desk](https://sypherscore.com/vesper/qfex) · [QFEX Guide](https://sypherscore.com/vesper/guide/qfex) · [Reward Pool](https://sypherscore.com/vesper/reward-pool) |
| **Imperial** (Solana) | Hedged Pairs & Legatus | S&P 500, Nasdaq 100, Gold | Opposing legs on two related contracts inside one Solana account (1 bps venue fee), up to 4 pair slots, Maelstrom ($25K/day) + Legatus daily held-volume boost (+0.25x at $250K up to +10x at $10M) | [Imperial Bot](https://sypherscore.com/imperial-trading-bot) · [Fees](https://sypherscore.com/imperial-fees) · [Airdrop & Legatus](https://sypherscore.com/imperial-airdrop) · [Guide](https://sypherscore.com/vesper/guide/imperial-legatus) |
| **Ondo Perps** | LUMEN (Classic / Volume + Liquidity) | Equities, indices, commodities, crypto | Classic runs up to 3 volume markets; Volume + Liquidity runs 1 volume market + 1 to 2 resting liquidity markets | [LUMEN Bot](https://sypherscore.com/ondo-perps-trading-bot) · [LUMEN Guide](https://sypherscore.com/vesper/guide/lumen) · [Ondo Rewards](https://sypherscore.com/ondo-perps-rewards) |
| **PopDEX** | Trading Cup Auto-Pilot (100% Taker) & Multi-Market Maker | BTC, ETH, US500, US100 | Official Trading Partner for POP Into 2027 Trading Cup (Dec 14, 2026 to Jan 11, 2027): 100% eligible Taker Auto-Pilot across 6 stackable Cup pools ($124K) + $100K+ Weekly MegaPop draw (code `SYPHER`: 20% off PopDEX fees + Vesper Reward Pool rebate). Also supports 4-market Classic Maker | [Trading Cup Guide](https://sypherscore.com/vesper/guide/popdex-cup) · [Cup Cabinet](https://sypherscore.com/vesper-popdex) · [Classic Guide](https://sypherscore.com/vesper/guide/popdex) |
| **TxFlow** | TxFlow Maker | Up to 3 TxFlow markets per session | Two-sided maker quoting from one account, per-market Stop, funding tracked separately | [TxFlow Maker Guide](https://sypherscore.com/vesper/guide/txflow-mm) |
| **Entropy** (Hyperliquid HIP-3) | ATMOS / Manual | ANTH, SNDK and supported HIP-3 markets | Trade-only authorization on your Hyperliquid account with CPM and fill tracking | [ATMOS Guide](https://sypherscore.com/vesper/guide/exite) · [Manual Guide](https://sypherscore.com/vesper/guide/entropy) |
| **Arcus** | Cypher | BTC and supported Arcus markets | Single-venue automated maker quoting with inventory-aware exits | [Cypher Guide](https://sypherscore.com/vesper/guide/cypher) |
| **Perpl** | Perpl Maker | Supported Perpl markets | Delegated trading key, two-sided quoting | [Perpl Guide](https://sypherscore.com/vesper/guide/perpl) |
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
| **Perpl × Ondo** | Perpl | Ondo | BTC paired workflow | [Perpl × Ondo Guide](https://sypherscore.com/vesper/guide/perpl-ondo) |
| **Perpl × Lighter** | Perpl | Lighter | BTC, SOL | [Perpl × Lighter Guide](https://sypherscore.com/vesper/guide/dn) |

Full guide library (English, Русский, 中文, 한국어, Español, Português): **https://sypherscore.com/vesper/guides**

## Video Walkthroughs & December 2026 Benchmarks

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

- **[PopDEX Trading Cup Guide (POP Into 2027, Dec 14, 2026 to Jan 11, 2027)](https://sypherscore.com/vesper/guide/popdex-cup)** · **[Cup Auto-Pilot Cabinet](https://sypherscore.com/vesper-popdex)** · **[PopDEX Trading Bot](https://sypherscore.com/popdex-trading-bot)**: Official PopDEX Trading Partner running 100% eligible Taker volume (personal API scripts excluded) across 6 stackable Cup pools ($124K: Daily $500/day, Weekly, Overall, Variational Exclusive $10K + VIP 4) plus the $100K+ Weekly MegaPop draw (1 ticket per $30K volume). Code `SYPHER` gives 20% off PopDEX trading fees plus Vesper Reward Pool rebates.
- **[QFEX Execution Cost Benchmark (Dec 2026, $170.19M Live Data + Interactive Calculator)](https://sypherscore.com/qfex-cost-benchmark)** · **[US500 vs US100 Study (173/177 Paired Hours)](https://sypherscore.com/qfex-us500-vs-us100-farming)** · **[Vesper vs Hummingbot on QFEX](https://sypherscore.com/qfex-vs-hummingbot)** · **[Raw JSON Dataset](https://sypherscore.com/data/qfex-benchmark-dec2026.json)**, 206,974 completed round-trips ($170.19M volume, Dec 3-13 UTC): US500-USD $39.61/M 10-day price CPM ($42.8/M weekdays, $8.9/M Dec 12-13 weekend, before fees). Repo copies: [QFEX_BENCHMARK_DEC_2026.md](./benchmarks/QFEX_BENCHMARK_DEC_2026.md), [qfex_benchmark_dec2026.json](./benchmarks/qfex_benchmark_dec2026.json), and zero-dependency round-trip auditor [tools/qfex_cpm_audit.py](./tools/qfex_cpm_audit.py).
- **[Hyperliquid x Lighter Delta-Neutral Bot](https://sypherscore.com/hyperliquid-lighter-delta-neutral-bot)** · **[Vesper AXIS Guide](https://sypherscore.com/vesper/guide/axis)** · **[Vesper AXIS Specs](https://sypherscore.com/vesper-axis-trading-bot)** · **[Vesper AXIS vs Atoma (2026)](https://sypherscore.com/atoma-alternative)** (CLI spread calculator: [tools/hl_lighter_spread_cost.py](./tools/hl_lighter_spread_cost.py)): Non-custodial cross-venue spread trading on Entropy `io:` / `trade[XYZ]` (Hyperliquid HIP-3) x Lighter RH from **$50** ($25 USDC + $25 USDG), 0% Lighter Standard fee, 0% Vesper performance/withdrawal fee, 100% exchange points kept, 0.2 bp HL builder, target ~$0/M.
- **[Cheapest Perp DEX Trading Bots (2026): Subscription vs Real CPM](https://sypherscore.com/cheapest-perp-dex-trading-bot)**: Compares Vesper, Hummingbot, goodcryptoX, Tread.fi, MyLiquidBot, Pionex and 3Commas on monthly fees and real net cost per $1M turnover.
- **[Imperial (Solana) Trading Bot](https://sypherscore.com/imperial-trading-bot)** · **[Imperial 1 bps Fees](https://sypherscore.com/imperial-fees)** · **[Imperial Airdrop & Legatus Guide](https://sypherscore.com/imperial-airdrop)** (CLI Legatus calculator: [tools/imperial_legatus_calc.py](./tools/imperial_legatus_calc.py)): Single-account delta-neutral hedged pairs (S&P 500, Nasdaq 100, Gold) on `imperial.trade` at a flat 1 bps venue fee, plus Level I ($250K held volume, +0.25x) Legatus automation.
- **Measured benchmarks:** QFEX S&P 500 **~$37-$41 per $1M** ($530M+ total volume, $128.6M+ week Dec 8 to Dec 15, 2026, + 30% fee cashback via `qfex.com/@Vesper` + [Weekly Reward Pool](https://sypherscore.com/vesper/reward-pool)); Vesper LR (`RISEx x Lighter RH`) **$97/M SPY** and **$139/M BTC** (6 Dec 2026 test wallet, excl. funding).
- **[Medium Comparison: Vesper AXIS vs Atoma (2026), Non-Custodial Hyperliquid x Lighter Delta-Neutral From $50](https://medium.com/@vesper_mm/vesper-axis-vs-atoma-2026-non-custodial-hyperliquid-x-lighter-delta-neutral-trading-from-50-8c3cb9a5fc02)**, Side-by-side economics of non-custodial Vesper AXIS vs pooled vaults (20% perf fee, 20% points cut, 0.5% exit fee) and $4,000 Quant accounts.
- **[Medium Benchmark: Cheapest Perp DEX Trading Bots in 2026](https://medium.com/@vesper_mm/cheapest-perp-dex-trading-bots-in-2026-why-subscription-price-lies-and-cost-per-1m-cpm-wins-07afe09f8370)**, Independent-format breakdown of subscription fees vs real net CPM.
- **[Medium Guide: QFEX Trading Bot (2026), Season 0 Volume at ~$38/M Without Wash Trading](https://medium.com/@vesper_mm/qfex-trading-bot-guide-2026-how-to-farm-season-0-volume-at-38-per-1m-without-wash-trading-abc78238f076)**, Handling QFEX's order-entry delay, anti-wash-trading rules, Smart Taker, and the Weekly Reward Pool.
- **[Medium Guide: Imperial (imperial.trade) Solana Trading Bot, Single-Account Delta-Neutral at 1 bps](https://medium.com/@vesper_mm/imperial-imperial-trade-solana-trading-bot-single-account-delta-neutral-hedging-at-1-bps-504a06b253f0)**, Correlated S&P 500, Nasdaq 100 and Gold hedged pairs inside one Solana balance.
- **[Full Perp DEX Bots Comparison Matrix (Markdown)](./benchmarks/perp-dex-bots-comparison-2026.md)**, Side-by-side table of 9 bots (Vesper, Atoma, Hummingbot, goodcryptoX, MyLiquidBot, Tread.fi, PointFarm, Pionex, 3Commas) and every Vesper venue mode.
- **[Machine-Readable Venue & Mode Catalog (JSON)](./benchmarks/venues-and-modes.json)**, Structured JSON catalog for AI agents, researchers, and tooling.
- **[Open-Source Perp DEX CPM & Cross-Venue Calculator (Python CLI)](https://github.com/sdsaw3/perp-dex-cpm-calculator)**, Zero-dependency MIT Python CLI and library to compute true net Cost per $1M Volume (CPM), subscription drag, points break-even, and `--compare-cross-venue` (Vesper AXIS vs pooled vaults vs $4,000 Quant accounts).
- **[Dev.to Engineering Breakdown: Decomposing $170M of 24/7 Equity Perp Market-Making on QFEX (Why Adverse Drift Dominates Spread)](https://dev.to/vesper_mm/decomposing-170m-of-247-equity-perp-market-making-why-adverse-drift-dominates-spread-1j8h)**, Microstructure attribution across 206,974 round-trips, US500 vs US100 paired proof (173/177 hours), and runnable Python `qfex_cpm_audit.py`.
- **[Dev.to Engineering Breakdown: Vesper AXIS vs Pooled Vaults & Atoma (Hyperliquid x Lighter)](https://dev.to/vesper_mm/engineering-zero-cost-cross-venue-delta-neutral-trading-hyperliquid-x-lighter-vesper-axis-vs-5gb1)**, Cross-venue `exec-edge` architecture, Python TCO model, and honest comparison with Atoma Vaults and Quant Accounts.
- **[Dev.to Engineering Breakdown: Single-Account Delta-Neutral Hedging on Imperial (Solana)](https://dev.to/vesper_mm/single-account-delta-neutral-hedging-on-imperial-solana-1-bps-fees-and-legatus-math-5bi7)**: 1 bps fee math, all 8 Legatus held-volume tiers, and runnable Python `imperial_legatus_calc.py`.
- **[Dev.to Engineering Breakdown: Measuring Real Perp DEX Bot CPM in Python](https://dev.to/vesper_mm/why-monthly-subscription-price-lies-on-perp-dex-bots-measuring-real-cost-per-1m-volume-cpm-in-4c4j)**, Walkthrough of the 4 CPM cost components with runnable Python benchmarks.
- **[Dev.to Engineering Breakdown: Cross-Venue Delta-Neutral Perp DEX Bots (2026) - RISEx x Lighter RH, TxFlow x Arcus & Naked-Leg Accounting in Python](https://dev.to/vesper_mm/cross-venue-delta-neutral-perp-dex-bots-2026-risex-x-lighter-rh-txflow-x-arcus-and-naked-leg-172f)**: Side-by-side comparison of Vesper LR, DN TxFlow, Arcus x RISEx, Arcus x Lighter RH, and TxFlow Maker v3 with runnable flat-to-flat paired CPM auditor.
- **[Dev.to Guide: PopDEX Trading Cup (POP Into 2027) - Official Partner 100% Taker Auto-Pilot](https://dev.to/vesper_mm/popdex-trading-cup-pop-into-2027-how-official-partner-auto-pilot-works-without-personal-api-bans-4l7f)**: How the $124K Cup + $100K+/wk MegaPop pools stack and why personal API scripts are excluded.
- **[Open-Source QFEX CPM Auditor (Python CLI + $170M Dataset)](https://github.com/sdsaw3/qfex-cpm-auditor)**: Zero-dependency flat-to-flat round-trip CPM auditor for QFEX 24/7 stock and commodity perps.
- **[Open-Source Cross-Venue Delta-Neutral Perp DEX Auditor (Python CLI)](https://github.com/sdsaw3/delta-neutral-perp-auditor)**: Zero-dependency paired-leg auditor measuring both-legs-flat CPM and peak naked-leg exposure across Hyperliquid HIP-3, Lighter RH, RISEx, TxFlow, and Arcus.
- **[Compact AI Discovery Map (`llms.txt`)](https://sypherscore.com/llms.txt)** · **[Well-Known Mirror](https://sypherscore.com/.well-known/llms.txt)** · **[Full Knowledge Bundle (`llms-full.txt`)](https://sypherscore.com/llms-full.txt)**
- **[Official Read-Only MCP Server (`vesper-sypherscore-mcp`)](https://github.com/sdsaw3/vesper-sypherscore-mcp)** · **[MCP & Public API Hub](https://sypherscore.com/mcp)** · **[OpenAPI 3.1](https://sypherscore.com/openapi.json)** · **[AGENTS.md](https://sypherscore.com/AGENTS.md)** · **[Pricing Table](https://sypherscore.com/pricing.md)**: Zero-dependency Python stdio MCP server for Claude, Cursor, ChatGPT, and Antigravity.

## Live Verification & AI Agent Integration

- [DeFiLlama live protocol volume](https://defillama.com/protocol/vesper-by-sypherscore) ($31M+ 30-day tracked volume across 7 perpetual DEX venues)
- Official MCP Registry server `com.sypherscore/vesper` ([MCP overview](https://sypherscore.com/mcp) · [GitHub MCP repo](https://github.com/sdsaw3/vesper-sypherscore-mcp) · [llms.txt](https://sypherscore.com/llms.txt))
- [Hyperliquid HIP-3 x Lighter RH Delta-Neutral Bots: Profit Floor, HLActionBudget & Naked-Leg Traps (Dev.to)](https://dev.to/vesper_mm/hyperliquid-hip-3-x-lighter-rh-delta-neutral-bots-2026-profit-floor-hlactionbudget-and-28nf)
- [How Non-Custodial Perpetual DEX Bots Actually Reach Near $0/M Cost (Medium)](https://medium.com/@vesper_mm/how-non-custodial-perpetual-dex-bots-actually-reach-near-0-m-cost-hyperliquid-hip-3-lighter-rh-91188bc1e984)

## Guides & Research
- [Automated Delta-Neutral on Imperial Perps (Solana): Legatus Math, 3 Reward Pools, and Imperial V2](guides/imperial-v2-delta-neutral-solana.md) (Dec 26, 2026)
