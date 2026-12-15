#!/usr/bin/env python3
"""Hyperliquid HIP-3 x Lighter RH Cross-Venue Spread Break-Even Calculator.

Zero-dependency CLI tool comparing cross-venue delta-neutral spread economics:
Vesper AXIS (non-custodial from $50, 0% Lighter Standard, 0.2 bp HL builder) vs
pooled vaults (20% performance fee, 20% points cut, 0.5% exit fee) and Quant accounts.

Reference: https://sypherscore.com/hyperliquid-lighter-delta-neutral-bot
           https://sypherscore.com/vesper-axis-trading-bot
           https://sypherscore.com/atoma-alternative
"""
import argparse


def analyze_spread(
    volume_millions: float,
    hl_leg_fee_bps: float,
    lighter_leg_fee_bps: float,
    builder_fee_bps: float,
    avg_captured_spread_bps: float,
    deposit_usd: float,
):
    # Each $1M notional across both legs involves $0.5M on HL leg and $0.5M on Lighter leg
    hl_vol_usd = volume_millions * 500_000.0
    lt_vol_usd = volume_millions * 500_000.0

    hl_fee_usd = hl_vol_usd * (hl_leg_fee_bps + builder_fee_bps) / 10_000.0
    lt_fee_usd = lt_vol_usd * lighter_leg_fee_bps / 10_000.0
    total_fee_usd = hl_fee_usd + lt_fee_usd

    # Spread capture applies to the paired clip (1 round-trip = open + close across the pair)
    gross_spread_usd = hl_vol_usd * avg_captured_spread_bps / 10_000.0
    net_pnl_usd = gross_spread_usd - total_fee_usd
    net_cpm_usd = -net_pnl_usd / volume_millions if volume_millions > 0 else 0.0
    breakeven_spread_bps = (hl_leg_fee_bps + builder_fee_bps) + lighter_leg_fee_bps

    # Compare vs typical pooled vault (20% perf fee on positive PnL + 0.5% withdrawal on deposit)
    vault_perf_fee = max(0.0, net_pnl_usd) * 0.20
    vault_exit_fee = deposit_usd * 0.005
    vault_net_after_fees = net_pnl_usd - vault_perf_fee - vault_exit_fee

    return {
        "hl_fee_usd": hl_fee_usd,
        "lt_fee_usd": lt_fee_usd,
        "total_fee_usd": total_fee_usd,
        "gross_spread_usd": gross_spread_usd,
        "net_pnl_usd": net_pnl_usd,
        "net_cpm_usd": net_cpm_usd,
        "breakeven_spread_bps": breakeven_spread_bps,
        "vault_perf_fee": vault_perf_fee,
        "vault_exit_fee": vault_exit_fee,
        "vault_net_after_fees": vault_net_after_fees,
    }


def main():
    p = argparse.ArgumentParser(description="Hyperliquid HIP-3 x Lighter RH delta-neutral break-even calculator")
    p.add_argument("--volume-m", type=float, default=1.0, help="Total combined volume in $M across both legs (default: 1.0)")
    p.add_argument("--hl-fee-bps", type=float, default=1.5, help="Hyperliquid HIP-3 leg fee in bps (default: 1.5)")
    p.add_argument("--lighter-fee-bps", type=float, default=0.0, help="Lighter RH fee in bps (Standard tier = 0.0)")
    p.add_argument("--builder-bps", type=float, default=0.2, help="Vesper AXIS HL builder fee in bps (default: 0.2)")
    p.add_argument("--spread-bps", type=float, default=2.0, help="Average captured convergence spread in bps (default: 2.0)")
    p.add_argument("--deposit", type=float, default=1_000.0, help="Total capital split 50/50 across both venues in USD (default: 1000)")
    args = p.parse_args()

    r = analyze_spread(
        args.volume_m,
        args.hl_fee_bps,
        args.lighter_fee_bps,
        args.builder_bps,
        args.spread_bps,
        args.deposit,
    )
    print("Hyperliquid HIP-3 x Lighter RH Cross-Venue Spread Model")
    print("=" * 56)
    print(f"Combined notional volume  : ${args.volume_m:.2f}M (${args.volume_m*0.5:.2f}M per leg)")
    print(f"Break-even spread         : {r['breakeven_spread_bps']:.2f} bps")
    print(f"HL leg + builder fees     : ${r['hl_fee_usd']:,.2f} ({args.hl_fee_bps + args.builder_bps:.2f} bps)")
    print(f"Lighter RH leg fees       : ${r['lt_fee_usd']:,.2f} ({args.lighter_fee_bps:.2f} bps)")
    print(f"Gross spread captured     : ${r['gross_spread_usd']:,.2f} ({args.spread_bps:.2f} bps)")
    print("-" * 56)
    print(f"Vesper AXIS net result    : ${r['net_pnl_usd']:+,.2f} (net CPM: ${r['net_cpm_usd']:+,.2f}/$1M, 100% points kept)")
    print(f"Pooled vault comparison   : ${r['vault_net_after_fees']:+,.2f} (after 20% perf + 0.5% exit fee, 80% points)")
    print("=" * 56)
    print("Guide: https://sypherscore.com/hyperliquid-lighter-delta-neutral-bot")


if __name__ == "__main__":
    main()
