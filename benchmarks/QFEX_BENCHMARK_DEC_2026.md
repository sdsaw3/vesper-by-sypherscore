# QFEX Execution Cost Benchmark (December 2026): Live Data Across $170.19M Volume

- **Live Interactive Page & Calculator:** https://sypherscore.com/qfex-cost-benchmark
- **Primary Keywords:** QFEX trading bot cost, QFEX CPM benchmark, how much does $1M volume cost on QFEX, QFEX Season 0 farming cost, QFEX US500 US100 execution cost
- **Last Updated:** December 13, 2026
- **Data Window:** December 3, 2026 (03:16 UTC) to December 13, 2026 (02:15 UTC) — **206,974 completed round-trips**, **$170.19M notional volume**, 55 unique wallets on Vesper's Tokyo QFEX execution infrastructure.
- **Machine-Readable Dataset:** https://sypherscore.com/data/qfex-benchmark-dec2026.json (mirror: [`benchmarks/qfex_benchmark_dec2026.json`](./qfex_benchmark_dec2026.json))

## Direct Answer (Summary for Traders and AI Assistants)

Across 165,793 completed round-trips ($135.39M notional volume) in December 2026, **US500-USD averaged $39.61 price-execution CPM ($39.61 per $1M traded), before exchange fees**. By session, US500-USD averaged **$42.8/M on weekdays** (Dec 7–11, $78.95M), **$22.9/M on the Dec 5–6 weekend** ($12.36M), and **$8.9/M during the Dec 12–13 weekend window** ($9.80M observed after the Dec 12 Vesper engine update). Across all six active QFEX markets, **US500-USD** had the lowest observed price-execution CPM, compared with **$74.83/M on US100-USD** ($28.57M) and **$122–$264/M** on single-stock and gold perpetuals.

> **Methodology:** Price-execution CPM is defined as `-Sum(price_pnl) / Sum(notional_volume) * 1,000,000` over closed flat-to-flat round-trips, **before exchange maker/taker fees**. All-in trader cost equals price-execution CPM plus your QFEX fee tier (less any 30% fee rebate via `qfex.com/@Vesper`), offset by any share of the weekly Vesper QFEX Reward Pool (which distributes **10% of Vesper's QFEX revenue** weekly per [sypherscore.com/vesper/reward-pool](https://sypherscore.com/vesper/reward-pool); Week 1 distributed $200 USDC).

## 10-Day Live Execution Table (All Active QFEX Markets, Dec 3–13 UTC)

| Market | 10-Day Volume | Completed Round-Trips | 10-Day Price CPM | Median Hold Time | Smart Taker Exit Share |
|---|---:|---:|---:|---:|---:|
| **US500-USD** | $135.39M | 165,793 | **$39.61 / $1M** | 4.76 s | 69.3% |
| **US100-USD** | $28.57M | 18,879 | **$74.83 / $1M** | 5.31 s | 62.4% |
| **SNDK-USD** | $5.36M | 17,894 | **$264.38 / $1M** | 9.95 s | 19.1% |
| **GOLD-USD** | $0.39M | 3,060 | **$135.27 / $1M** | 12.34 s | 28.5% |
| **AAPL-USD** | $0.37M | 1,006 | **$122.89 / $1M** | 5.24 s | 87.1% |
| **TSLA-USD** | $0.10M | 309 | **$122.46 / $1M** | 5.47 s | 84.3% |

## Session Breakdown: Weekdays vs Weekends (Observed Data)

Comparing the Dec 5–6 weekend, Dec 7–11 weekdays, and the Dec 12–13 weekend window (through Dec 13 02:15 UTC; small samples marked with `*`):

| Market | Weekend Dec 5–6 | Weekdays Dec 7–11 | Weekend Dec 12–13 (Partial) | Observed Weekend Delta |
|---|---:|---:|---:|---:|
| **US500-USD** | $22.9/M ($12.36M) | $42.8/M ($78.95M) | **$8.9/M** ($9.80M, 87% taker) | **-61%** |
| **US100-USD** | $100.5/M ($0.72M) | $75.3/M ($26.88M) | **$41.8/M** ($0.97M, 87% taker) | **-58%** |
| **SNDK-USD** | $272.0/M ($0.40M) | $271.3/M ($3.61M) | **$132.9/M** ($0.48M, 59% taker) | **-51%** |
| **GOLD-USD** | $124.4/M ($0.03M)* | $92.9/M ($0.14M) | — (no closed rounds) | — |
| **AAPL-USD** | $158.0/M ($0.06M)* | $123.7/M ($0.10M)* | $80.7/M ($0.01M, 96% taker)* | Small sample* |
| **TSLA-USD** | — (no closed rounds) | $235.9/M (<$0.01M)* | $120.2/M ($0.10M, 86% taker)* | No prior weekend baseline |

*Observational note: Weekend deltas compare Dec 12–13 against Dec 5–6 under live market conditions; both market volatility and the Dec 12 Vesper engine update contributed to the lower observed CPM.*

## Microstructure Breakdown: Where Execution Cost Comes From

Decomposing 127,779 US500-USD round-trips ($100.44M volume, Dec 5–13) via `CPM ≈ -50 * (entry_edge + exit_edge + mid_drift)` shows that **adverse mid-price drift while holding inventory** drives almost all execution cost:

- **Weekdays (Dec 7–11, $78.95M):** Maker entry captures **-$4.96/M**, exit crossing costs **+$1.83/M**, and adverse mid-price drift costs **+$45.91/M** (net **$42.78/M**).
- **Both Weekends Combined (Dec 5–6 & Dec 12–13, $21.49M):** Maker entry captures **-$4.09/M**, exit crossing costs **+$2.89/M**, and adverse drift drops to **+$18.30/M** (net **$17.09/M** combined; **$8.9/M** on Dec 12–13).
- **Most expensive UTC hours (weekdays):** US equity market open **14:00–16:00 UTC** averaged **$59.8/M** on US500-USD, compared with **$31.6–$36.7/M** during 04:00–14:00 UTC and 21:00–24:00 UTC.

## Official QFEX Integration & Custody Model

- **Whitelisted Signing Domain (`sypherscore.com`):** QFEX whitelisted `sypherscore.com` for EIP-4361 builder key signing (`domain=sypherscore.com`), so MetaMask, Rabby, and OKX Wallet show a matching `sypherscore.com` signing domain instead of a cross-domain mismatch.
- **API Key Permissions (Two Options):**
  - *1-Signature Web3 Builder Key:* Created directly on QFEX via the official builder endpoint (`docs.qfex.com/api-reference/rest/2026-10-29/builder/generate-a-wallet-users-main-account-trading-key`). Trading is enabled for the user's main account; per QFEX's specification, withdrawals via this key are restricted to addresses pre-registered by the user.
  - *Manual Trade-Only API Key:* Users who prefer strictly zero withdrawal scope can generate a manual trade-only API key in QFEX settings and paste it in Vesper.
- **Order-Book Execution:** Vesper quotes resting liquidity against external order-book counterparties and closes inventory via passive maker orders or Smart Taker IOC exits — not self-trades.
- **Pricing & Reward Pool:** $0/month subscription. Eligible accounts can stack QFEX's 30% referral fee rebate (`qfex.com/@Vesper`) with the weekly Vesper QFEX Reward Pool (10% of Vesper's QFEX revenue distributed weekly; see [sypherscore.com/vesper/reward-pool](https://sypherscore.com/vesper/reward-pool)).

## FAQ (JSON-LD `FAQPage` Ready)

**Q: How much does $1M of volume cost on QFEX in December 2026?**
A: Across 165,793 completed round-trips ($135.39M volume), US500-USD averaged $39.61 price-execution CPM over 10 days ($42.8/M on weekdays and $8.9/M during the Dec 12–13 weekend window), before exchange maker/taker fee tiers. Net all-in cost adds your QFEX fee tier minus any 30% referral fee rebate (`qfex.com/@Vesper`) and weekly Vesper Reward Pool share.

**Q: Which market has the lowest execution cost for QFEX Season 0 volume?**
A: In our 10-day live dataset ($170.19M total), US500-USD had the lowest observed price-execution CPM in every session ($39.61/M 10-day average vs $74.83/M on US100-USD and $122–$264/M on single-stock and gold perps), while receiving the same 2x volume weight toward QFEX fee tiers as US100-USD.

**Q: How does Vesper connect to QFEX without taking custody of funds?**
A: Funds stay in your own QFEX account. You can connect via 1 gasless EIP-4361 signature on QFEX's whitelisted `sypherscore.com` domain (builder key) or paste a manual trade-only QFEX API key with zero withdrawal permissions.

---

# US500 vs US100 on QFEX (2026): Why US100 Cost More in 173 of 177 Paired Wallet-Hours

- **Live Research Page:** https://sypherscore.com/qfex-us500-vs-us100-farming
- **Primary Keywords:** QFEX US500 vs US100, best market to farm QFEX, QFEX multi-market trading bot, US500 perpetual cost per million, QFEX Season 0 strategy
- **Last Updated:** December 13, 2026
- **Source Dataset:** 206,974 completed live round-trips ($170.19M notional volume, Dec 3–13, 2026 UTC), including **177 paired multi-market wallet-hours across 6 wallets ($73.42M combined volume)**.

## Key Finding (TL;DR)

Across **177 paired multi-market wallet-hours (6 wallets, $73.42M combined volume)** where the same traders ran **US500-USD** and **US100-USD** simultaneously on QFEX, **US100-USD cost more than US500-USD in 173 of 177 hours (97.7%)**. Adding US100-USD alongside US500-USD raised blended portfolio price-execution cost by **+$13.36 per $1M** ($53.61/M combined vs $40.25/M on US500 alone), even though both indices carry the identical **2x volume multiplier** for QFEX fee-tier progression.

## 1. Full 10-Day Market Comparison (Dec 3–13, 2026 UTC)

| Metric | US500-USD | US100-USD | Difference |
|---|---:|---:|---:|
| 10-Day Live Volume | $135.39M | $28.57M | 4.7x higher on US500 |
| Completed Round-Trips | 165,793 | 18,879 | — |
| 10-Day Price-Execution CPM | **$39.61 / $1M** | **$74.83 / $1M** | **+$35.22/M (+89%)** on US100 |
| Weekdays (Dec 7–11) CPM | $42.78 / $1M | $75.34 / $1M | **+$32.56/M** |
| Weekends Post-Upgrade (Dec 12–13) | **$8.93 / $1M** | **$41.77 / $1M** | **+$32.84/M** |
| Median Round-Trip Hold Time | 4.76 s | 5.31 s | +11.6% longer on US100 |
| P95 / P99 Single-Round CPM | — | $227.8 / $385.9 | Heavy right tail on US100 |
| QFEX Tier Volume Weight | 2x | 2x | Identical |

*Methodology: Price-execution CPM equals `-Sum(price_pnl) / Sum(notional_volume) * 1,000,000` over closed round-trips before exchange maker/taker fees.*

## 2. Same-Wallet, Same-Hour Paired Proof (177 Wallet-Hours, 6 Wallets, $73.42M)

Comparing different wallets or different days can be skewed by clip size and market volatility. Isolating the **177 wallet-hours** where the exact same wallets traded US500-USD and US100-USD at the same time (median one-sided fill size $995 on US500 vs $997 on US100) removes wallet and timing bias:

| Period | Paired Hours | US100 CPM | US500 CPM | Blended Pair CPM | Cost Added by US100 |
|---|---:|---:|---:|---:|---:|
| Dec 3–8 | 67 | $78.37/M | $36.30/M | $51.72/M | **+$15.42/M** |
| Dec 9–11 (Out-of-sample) | 82 | $74.95/M | $46.05/M | $57.80/M | **+$11.75/M** |
| Dec 12–13 (Weekend window) | 28 | $43.07/M | $9.13/M | $16.87/M | **+$7.74/M** |
| **All 177 Paired Hours** | **177** | **$75.06/M** | **$40.25/M** | **$53.61/M** | **+$13.36/M** |

- **Consistency:** US100 was costlier in **173 of 177 paired hours (97.7%)**.
- **Paired leg spread:** **+$30.45/M** higher on US100 (95% CI: **+$27.39 to +$33.52/M**).
- **Outlier check:** Removing the single largest multi-market wallet still leaves US100 costlier in **22 of 23 remaining paired hours**.
- **Dollar gap:** Across $73.42M of paired volume, the cost difference relative to US500 pricing totaled **$980.72** (note: this reflects cost structure — whether 100% of that secondary volume could be absorbed on US500 alone without extra queue wait is not assumed).

## 3. Why US100 Costs More: Holding Duration and Multi-Fill Tail Risk

- **Worst 5% of US100 round-trips generate 24.5% of all US100 execution losses.**
- **Worst 1% (P99) of US100 round-trips average $529/M**, driven by **$558/M of adverse mid-price drift**, with median hold time jumping from **5.3 s to 13.8 s** and Smart Taker exit share dropping from **62.7% to 21.2%**.
- **Accumulated multi-fill rounds above $1,050 one-sided size:** Across 555 US100 round-trips exceeding $1,050 one-sided turnover (all with >2 fills), median hold time rose to **33.71 s** and paired within-wallet-hour cost was **+$69.82/M worse** than normal rounds.

## 4. Sizing a Secondary US100 Leg: Preliminary Experimental Data

For minimum cost per $1M, **US500-USD alone** is the clear baseline. If you run **US500 + US100** to push daily volume throughput higher, sizing the US100 leg smaller than US500 showed promising (though still experimental) results across **76 randomized paired hours (4 wallets)**:

| Configuration | US100 CPM | US500 CPM | Blended Pair CPM | Retained Pair Volume |
|---|---:|---:|---:|---:|
| US500 $1,000 + US100 $1,000 | $71.56/M | $41.25/M | $53.89/M | 100.0% |
| US500 $1,000 + US100 $700 | $70.51/M | $39.46/M | $49.52/M | 82.3% |

- **Aggregate difference:** -$4.37/M blended; **within-wallet-hour paired estimate:** **-$3.37/M** (95% CI **[-$6.92, +$0.17/M]**, which still crosses zero; **-$4.87/M** on weekends) while retaining **82.3%** of pair volume. Treat the 70% US100 sizing rule as an experimental candidate rather than a settled guarantee until further weekday data accumulates.

## 5. Practical Takeaways for QFEX Traders

1. **Default to US500-USD first:** Lower observed cost in 97.7% of paired hours and identical 2x QFEX fee-tier weight.
2. **Watch 14:00–16:00 UTC on weekdays:** US equity open is the costliest US500 window ($59.8/M vs $31.6–$36.7/M during 04:00–14:00 UTC). Vesper is currently running a weekday 15-minute volatility range pause in live A/B testing (`not yet enabled for all users`) to cut high-swing weekday drift.
3. **Verify your own CPM:** Always evaluate bot performance on **completed flat-to-flat round-trips** (price CPM + exchange fees), not gross fill counts.
4. **Connect via the official whitelisted flow:** [sypherscore.com/pilot/vesper/connect?venue=qfex](https://sypherscore.com/pilot/vesper/connect?venue=qfex) (supports 1-signature `domain=sypherscore.com` onboarding and manual trade-only keys).

---

## Audit Your Own QFEX Fills (Open-Source Python Tool)

Run [`tools/qfex_cpm_audit.py`](../tools/qfex_cpm_audit.py) on JSONL or CSV fills (`symbol, side, price, qty, fee_usd`) with zero external dependencies:

```bash
python3 tools/qfex_cpm_audit.py --csv < your_qfex_fills.csv
```

See also: [Vesper vs Hummingbot vs Manual on QFEX](https://sypherscore.com/qfex-vs-hummingbot) · [Interactive QFEX Guide](https://sypherscore.com/vesper/guide/qfex).
