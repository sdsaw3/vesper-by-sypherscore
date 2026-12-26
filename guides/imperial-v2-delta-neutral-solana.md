# Automated Delta-Neutral on Imperial Perps (Solana): Legatus Math, 3 Reward Pools, and What Changed in V2

Imperial Perps recently confirmed that Season 1 of its points program ends in May, with 16% of total token supply allocated to Season 1 across 1,000,000 guaranteed points (675,000 minted at the time of the announcement, leaving 325,000 points for the final stretch).

Over the past week (Dec 19 to Dec 26), Vesper users ran $51.1M in verified volume across 65 active Solana wallets on Imperial, more than double the $24.1M recorded the week before. Alongside that weekly record, we shipped Imperial V2. Here is a practical breakdown of the underlying mechanics, the Legatus multiplier math, and what we rebuilt under the hood.

## 1. The Season 1 Math at a Glance

At 16% of supply distributed across 1,000,000 Season 1 points, the raw implied value per point is `0.16 * FDV / 1,000,000`. At a $100M FDV scenario, that equals $16 per point; at $250M FDV, $40 per point. Real outcomes depend on launch valuation and total fleet competition, so no return is guaranteed.

You can plug in your own FDV, margin, and duration assumptions with the interactive Season 1 calculator:
https://sypherscore.com/imperial-season-1-airdrop-calculator

## 2. Why Traders Use Automated Hedged Pairs on Imperial

Generating steady volume through directional trades exposes your margin to random price spikes that quickly wipe out fee efficiency. Automated delta-neutral pairs solve that by opening matched long and short legs on correlated markets (indices, gold, and crypto) 24/7 on Solana.

Instead of betting on price direction, one paired setup runs across three reward pools at the same time:

1. Imperial Points (Season 1)
2. Maelstrom reward pool
3. Vesper V-Points (100,000 weekly pool across Vesper venues)

## 3. Why Legatus Held-OI Matters More Than Raw Churn

On Imperial, raw turnover is only half the equation. The Legatus tier system measures your average held open interest across each UTC day and applies a multiplier to the next day's trading volume:

- Level 1: +0.25x
- Level 2: +0.50x
- Level 3: +1.00x
- Level 4: +2.00x
- Level 5: +3.00x

Historically, the biggest operational bottleneck for users was scaling up. If you wanted to change pair size or step up from Level 2 to Level 4 or Level 5, you had to stop the running bot, reconfigure, and restart. Stopping meant risking your daily streak and interrupting held OI.

## 4. What Changed in Imperial V2

Imperial V2 (released Dec 26) addresses that exact workflow friction along with onboarding speed:

- Live Hot-Switch: adjust position size or scale Legatus levels up to L5 (+3.00x) while the strategy stays active, with zero restarts and no broken streak.
- Open entry from $25 USDC so new users can test execution with small capital before scaling.
- 8 Solana wallet adapters supported out of the box.
- Interactive pre-connect guide and 3-pool calculator so anyone can model margins, leverage, and Legatus thresholds before connecting a wallet.
- Non-custodial architecture: funds stay in your own exchange margin account, and Vesper operates strictly through trade-only delegated permissions with zero withdrawal access.

## Useful Links

- Imperial V2 interactive guide and 3-pool calculator: https://sypherscore.com/vesper/guide/imperial
- Imperial V2 live desk: https://sypherscore.com/vesper/imperial
- Imperial Season 1 airdrop calculator: https://sypherscore.com/imperial-season-1-airdrop-calculator
- Imperial Solana trading bot overview: https://sypherscore.com/imperial-trading-bot

*Disclaimer: This post is an educational overview of protocol mechanics and observed execution metrics. It is not financial advice, and no airdrop or points value is guaranteed.*
