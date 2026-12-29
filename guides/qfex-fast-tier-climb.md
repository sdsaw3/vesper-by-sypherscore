# QFEX Fast Tier Climb from Tier 5 to Tier 4 with SNDK

Check the maker rate on US500 before you start. If your account already shows 0% through Growth Mode, you can quote that market at the same maker rate as Tier 1. Spending money to reach Tier 4 for that particular benefit makes little sense.

For an account paying the base Tier 5 rate on US500, Vesper's December 28, 2026 estimate was about $1,030 to reach Tier 4 from scratch. On SNDK the estimate was $89-$104. Here's how to reproduce both figures and check whether your fills support them.

## Count the fills that earn credit

[QFEX's fee schedule](https://docs.qfex.com/qfex/fees) sets the Tier 4 threshold at $2M of effective volume over 30 UTC calendar dates. Add up the dollar value of actual fills on entry and exit. A paid taker fill earns full credit, a paid maker fill earns 20%, and a zero-fee fill earns none. Apply the product weight last.

```text
effective_volume = product_weight * (paid_taker_usd + 0.20 * paid_maker_usd)
raw_volume       = sum(abs(fill_quantity * fill_price))
cost_usd         = raw_volume / 1_000_000 * (execution_cpm + fee_cpm)
```

CPM means dollars per $1M of raw turnover. The [Fast Tier Climb calculator](https://sypherscore.com/qfex-tier-5-fast-track) uses the following assumptions for the two routes. All costs precede funding and rewards.

| Input or result | US500 Smart | SNDK More Taker |
| --- | ---: | ---: |
| Maker / taker fee in bps | 2 / 5 | 0 / 1.5 |
| Product weight | 2x | 5x |
| Taker share by value | 0% | 30% |
| Effective dollars per dollar filled | 0.40 | 1.50 |
| Raw turnover required | $5M | about $1.33M |
| Exchange fees per $1M | $200 | $45 |
| Execution per $1M | $6 | $22-$33 |
| Estimated total | $1,030 | $89-$104 |

On US500, each dollar of paid maker volume earns `2 * 0.20 = 0.40` effective dollars. That gives `$2M / 0.40 = $5M` of fills and `5 * ($200 + $6) = $1,030` in costs.

SNDK needs `$2M / 5 = $400,000` of paid taker fills. At a 30% taker share, total turnover is `$400,000 / 0.30`. The exchange charges `$400,000 * 1.5 / 10,000 = $60`. Execution adds `(0.4 / 0.30) * $22 = $29.33` or `(0.4 / 0.30) * $33 = $44`. Keep full precision until the last step.

## Audit a round trip

Use equal entry and exit notionals of $400,000 for arithmetic only. One basis point is 0.01%. On SNDK, a maker entry costs $0 and a taker exit costs $60. That's 1.5 bps on entry size, or 0.75 bps on $800,000 of turnover. If both fills are free maker fills, the fee and tier credit are both zero.

On Tier 5 US500, a maker entry and maker exit cost $80 each, or $160 in total. Crossing the book on exit changes the bill to $80 + $200 = $280. That's 7 bps on entry size, or 3.5 bps on turnover. The table assumes passive fills on both sides.

## Recalculate with your taker share

The shortcut `$5M / 5 = $1M` works when SNDK's paid taker share is 40%. At that mix, SNDK earns five times as much credit per dollar as the US500 maker baseline. The relative weight changes with your fills.

```python
def estimate(weight, cpm):
    raw_vol = 5_000_000 / weight
    return raw_vol, raw_vol / 1e6 * cpm

def sndk(share, execution):
    if not 0 < share <= 1:
        raise ValueError("Expected a positive taker share up to 1")
    weight = 5 * share / (2 * 0.20)
    return estimate(weight, execution + share * 1.5 * 1e6 / 10_000)

for label, (raw, cost) in [
    ("US500", estimate(1, 200 + 6)),
    ("SNDK 30% low", sndk(0.30, 22)),
    ("SNDK 30% high", sndk(0.30, 33)),
    ("SNDK 40%", sndk(0.40, 33)),
]:
    print(f"{label}: ${raw:,.2f} turnover, ${cost:,.2f} cost")
```

Divide paid taker dollars by all filled dollars for the same market and period. Counting orders gives a misleading share when small partial fills dominate. If you have existing credit, scale the result by the fraction of the $2M target still outstanding. Check which days will roll out before you finish.

## Trading stock perps over the weekend

QFEX trades US stock perpetuals including SNDK, AAPL, TSLA and NVDA around the clock, alongside US500, US100 and GOLD. When the US cash market closes, the perpetual order book keeps moving. Check depth at your exit size. A small best bid may cover only part of a long position.

1. Follow the [QFEX setup guide](https://sypherscore.com/vesper/guide/qfex) to authorize a trade-only API or session key. Vesper by SypherScore hosts execution for $0/month and has no affiliation with Vesper Finance. Funds stay on QFEX and Vesper has no withdrawal access.
2. Open [Fast Tier Climb](https://sypherscore.com/vesper/qfex?mode=climb). Verify SNDK-USD, More Taker, margin, leverage and the quoted fees. The 5x product weight applies independently of leverage.
3. Under **Trading schedule**, choose **All hours 24/7** or **Cheap hours only**. The latter skips selected periods with historically wider spreads. Use **Live tuning** to change the schedule during a session. Compare fills before and after the change separately.

The December 28 snapshot showed 24-hour execution CPM of about $6 on US500, $17 on US100 and $33 on SNDK. Seven-day US500 and US100 figures were closer to $20 and $45. Check the window and whether fees are already included before using a dashboard value.

The 30% discount through `qfex.com/@Vesper` applies only to manual orders in the QFEX web interface. API bot orders pay their applicable rates. Each Thursday the Weekly Reward Pool distributes 10% of Vesper's QFEX revenue across traders. Individual payouts vary.

## Keep venue totals separate

Vesper's December 28 report lists $1.37B+ in routed volume across venues, including $719M+ on QFEX, $95M+ on Imperial and $73M+ on PopDEX. These are platform totals. For tier progress, use only your own eligible QFEX fills.

If you also run Imperial V2 on Solana, keep its US500/SPY and XAU/PAXG hedges in a separate ledger. Its flat 1 bp fee and $25 starting margin at 20x apply there. PopDEX starts at 15 USDT and has separate prize pools for MegaPop ($320K in December campaign materials) and the Cup (up to $124K).

## Risk disclosure

Leveraged perpetuals can liquidate your position. Funding, slippage and price moves while you hold inventory can exceed the estimate. Confirm the new rate on QFEX before placing orders at the next tier.
