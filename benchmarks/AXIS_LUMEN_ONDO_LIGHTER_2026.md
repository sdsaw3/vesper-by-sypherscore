# Delta-Neutral Bots on Hyperliquid HIP-3 & Lighter, plus Ondo Perps LUMEN (2026)

For a delta-neutral spread between **Hyperliquid HIP-3 and Lighter on Robinhood Chain**, Vesper AXIS can run both legs in your accounts from $50. Atoma Vaults suit a single pooled deposit. Tread.fi suits a desk coordinating orders across exchanges.

For **Ondo Perps**, Vesper LUMEN lets you run up to 3 of 20 reward markets from $10, with separate Volume and Liquidity modes. GoodCryptoX and Gainium are worth comparing for grid trading.

We build Vesper. This comparison uses our December 20, 2026 snapshot. We compared account control, minimum capital, fees and what the software does when an order fills. We did not run a head-to-head returns test.

## Vesper AXIS vs Atoma vs Tread.fi

In the [AXIS walkthrough](https://youtu.be/cgXiD09Os7g), follow the two orders from the account setup to the spread trade. The first question I ask is who controls each account.

| Product | Starting capital | Who runs the positions? | Terms to check |
| --- | --- | --- | --- |
| [Vesper AXIS](https://sypherscore.com/vesper-axis-trading-bot) | $50 | Trade-only keys on your own accounts | 0.2 bp builder fee on HIP-3, 0% performance and withdrawal fees |
| [Atoma Vaults](https://atoma.fi) | $100 | One pooled USDC deposit | 20% performance fee, 20% of points and 0.5% epoch withdrawal fee |
| [Atoma Quant Accounts](https://sypherscore.com/atoma-alternative) | $4,000 | Separate Quant account workflow | Up to 0.7 bp |
| [Tread.fi](https://tread.fi) | Check desk terms | Multi-exchange execution terminal | Check which legs and recovery steps your desk must configure |

The Quant minimum is 80 times the AXIS minimum. The vault has its own fee schedule. Check the [side-by-side terms](https://sypherscore.com/atoma-alternative) and the current product screens before depositing.

AXIS starts with $25 USDC on Hyperliquid and $25 USDG on Lighter RH. It scales to $50,000 and covers 18 active stock, index and metal pairs around the clock. The HIP-3 side includes Entropy and trade[XYZ]. You keep 100% of your Hyperliquid points, Lighter points and Vesper V-Points.

### What happens if only one exchange fills?

Suppose a stock perpetual trades cheaper on Lighter. The bot buys there and shorts the richer HIP-3 contract. When the gap narrows, the combined trade can gain even if the stock falls. If only the buy fills, you have a directional position until the hedge fills or the bot reduces exposure.

The [AXIS guide](https://sypherscore.com/vesper/guide/axis) covers the operating controls. If you use Sign & Stop Flat, check positions on both venues afterward. Verify the size of any remaining exposure before placing another order.

If you build this with Hummingbot or custom Python, plan for the connectors, VPS, rate limits and recovery logic. The test I would write first simulates one successful fill and a rejected hedge. Check the remaining exposure on each venue after recovery.

### Does 0.2 bp mean the trade costs $20 per million?

That is the Vesper builder fee on the HIP-3 leg alone. Lighter RH Standard charges 0% taker fees. AXIS charges $0/month for a subscription and $0 for a VPS. Actual net cost depends on execution. Spread convergence can push net cost below zero when it beats fees. A wider spread, slippage or a partial fill can leave a loss. We target close to $0 per million. Actual results vary.

## Volume, liquidity and grids on Ondo Perps

| Product | What you configure | When to compare it |
| --- | --- | --- |
| [Vesper LUMEN](https://sypherscore.com/ondo-perps-trading-bot) | Ondo markets, margin, leverage and mode per market | You want to combine Volume with resting liquidity |
| [GoodCryptoX](https://docs.goodcrypto.app/perp-dexs/bots/grid-bot) | Grid orders across a price range | You want a range-based strategy |
| [Gainium](https://gainium.io) | Retail spot and grid strategies | You want to compare grid bots |
| [Tread.fi](https://tread.fi) | Institutional execution across exchanges | You need a desk terminal |

Before paying for a grid bot, verify that it supports the market you plan to use. A connector for one exchange does not automatically give you a hedge on another.

### A LUMEN session with gold and two indices

The [Ondo Perps LUMEN walkthrough](https://youtu.be/zMd7s8eFwlQ) shows how the market settings fit together. To try the example, open Preset Market and choose **Lowest cost**. Assign US500 to Volume. Set XAU and US100 to Liquidity so those markets can rest quotes near the midpoint. You can also use just one liquidity market. Check margin and leverage independently. A resting quote can fill while another market moves against you.

The **Most volume** preset keeps XAU and US100 and adds WTI in place of US500. Other community sets cover Crypto 24/7 and US stocks. The reward list also includes silver and stocks such as NVDA, TSLA, COIN and META. Preset names describe the selection. They cannot guarantee your cost or volume.

LUMEN has a $0 monthly subscription and $0 VPS charge. One signature starts a non-custodial trade-only session. Closing the tab leaves it running. Read the [LUMEN guide](https://sypherscore.com/vesper/guide/lumen) and check open orders and positions before leaving a session.

### Can I start an Ondo delta-neutral route today?

LUMEN currently handles Volume and Liquidity on Ondo. The [AXIS desk](https://sypherscore.com/vesper-axis) pairs Hyperliquid HIP-3 with Lighter RH. The Ondo session in this example has no automatic cross-venue hedge.

## Check the public numbers with Python

The [public JSON feed](https://sypherscore.com/static/data/vesper-live-metrics.json) can change after publication. Both scripts print matching paths and values without assuming a fixed schema. If a key moves or a venue appears only as a value, inspect the raw JSON before drawing conclusions. A missing match does not mean zero volume.

### AXIS and Lighter

```python
import json, urllib.request
url = "https://sypherscore.com/static/data/vesper-live-metrics.json"
with urllib.request.urlopen(url, timeout=15) as response:
    data = json.load(response)
terms = ('axis', 'lighter', 'volume')
def visit(obj, path="root"):
    if isinstance(obj, dict):
        for key, value in obj.items():
            visit(value, f"{path}.{key}")
    elif isinstance(obj, list):
        for i, item in enumerate(obj):
            visit(item, f"{path}[{i}]")
    elif any(t in path.lower() for t in terms):
        print(path, obj)
visit(data)
```

In the first 8 tracked days the Lighter leg exceeded $577K, or roughly $1.15M across both legs. The two-sided estimate already includes Lighter.

### Ondo and LUMEN

```python
import json, urllib.request
url = "https://sypherscore.com/static/data/vesper-live-metrics.json"
with urllib.request.urlopen(url, timeout=15) as response:
    data = json.load(response)
terms = ('ondo', 'lumen', 'volume')
def visit(obj, path="root"):
    if isinstance(obj, dict):
        for key, value in obj.items():
            visit(value, f"{path}.{key}")
    elif isinstance(obj, list):
        for i, item in enumerate(obj):
            visit(item, f"{path}[{i}]")
    elif any(t in path.lower() for t in terms):
        print(path, obj)
visit(data)
```

The [DeFiLlama Vesper listing](https://defillama.com/protocol/vesper-by-sypherscore) tracked $27.97M+ of Ondo volume in our snapshot. Check that the venue, window and units match before comparing it with the feed. A volume counter cannot tell you a trader's profit.

## How large was the interface?

Our December 20 snapshot put Vesper at #19 globally among 122 active perp interfaces on the [DeFiLlama interface leaderboard](https://defillama.com/protocols/interface). Peak 24h volume was $23.50M. Cumulative notional exceeded $1.17B across 10 venues. Check the reporting window before comparing either figure to an individual trading session.

Leveraged perpetuals can lose money even when a strategy targets neutral exposure. Points rules can change. No token value is guaranteed.

[Vesper by SypherScore](https://sypherscore.com) builds these bots. Find us on [X at @Vesper_mm](https://x.com/Vesper_mm). We have no affiliation with Vesper Finance.
