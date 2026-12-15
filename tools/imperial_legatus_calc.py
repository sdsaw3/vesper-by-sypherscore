#!/usr/bin/env python3
"""Imperial (imperial.trade) Solana Legatus Held-Volume & Fee Calculator.

Zero-dependency CLI tool for estimating daily held notional volume under Imperial's
Legatus formula: held_volume = min(daily_volume, avg_open_position * 35.7).

Reference: https://sypherscore.com/vesper/guide/imperial-legatus
           https://sypherscore.com/imperial-fees
           https://sypherscore.com/imperial-airdrop
"""
import argparse

IMPERIAL_FEE_BPS = 1.0  # 1 bps (0.01%) per side on opens and closes
HOLD_MULTIPLIER = 35.7  # Imperial held-volume cap factor per UTC day

LEGATUS_TIERS = [
    ("Level I", 250_000, "+0.25x"),
    ("Level II", 500_000, "+0.5x"),
    ("Level III", 1_000_000, "+1.0x"),
    ("Level IV", 2_000_000, "+2.0x"),
    ("Level V", 3_000_000, "+3.0x"),
    ("Level VI", 5_000_000, "+5.0x"),
    ("Level VII", 7_500_000, "+7.5x"),
    ("Level VIII", 10_000_000, "+10.0x"),
]


def compute_legatus(daily_volume_usd: float, avg_position_usd: float, round_trips_per_day: float = 2.0):
    position_cap = avg_position_usd * HOLD_MULTIPLIER
    held_volume = min(daily_volume_usd, position_cap)
    # 1 bps per side (open + close = 2 bps per full round-trip)
    est_fee_usd = (daily_volume_usd * IMPERIAL_FEE_BPS) / 10_000.0
    reached = None
    for name, threshold, boost in LEGATUS_TIERS:
        if held_volume >= threshold:
            reached = (name, threshold, boost)
    next_tier = None
    for name, threshold, boost in LEGATUS_TIERS:
        if held_volume < threshold:
            next_tier = (name, threshold, boost)
            break
    return {
        "daily_volume_usd": daily_volume_usd,
        "avg_position_usd": avg_position_usd,
        "position_cap_usd": position_cap,
        "held_volume_usd": held_volume,
        "est_fee_usd": est_fee_usd,
        "reached": reached,
        "next_tier": next_tier,
        "min_pos_level_1": 250_000 / HOLD_MULTIPLIER,
        "recommended_pos_level_1": 8_900.0,
    }


def main():
    p = argparse.ArgumentParser(description="Imperial Solana Legatus held-volume & 1 bps fee calculator")
    p.add_argument("--volume", type=float, default=300_000.0, help="Daily traded notional volume in USD (default: 300000)")
    p.add_argument("--position", type=float, default=8_900.0, help="Average open hedged position size in USD (default: 8900)")
    args = p.parse_args()

    res = compute_legatus(args.volume, args.position)
    print("Imperial (imperial.trade) Legatus Daily Calculator")
    print("=" * 52)
    print(f"Daily traded volume       : ${res['daily_volume_usd']:,.2f}")
    print(f"Average open position     : ${res['avg_position_usd']:,.2f}")
    print(f"Position hold cap (x35.7) : ${res['position_cap_usd']:,.2f}")
    print(f"Counted held volume       : ${res['held_volume_usd']:,.2f}")
    print(f"Raw venue fee (1 bps)     : ${res['est_fee_usd']:,.2f}")
    print("-" * 52)
    if res["reached"]:
        name, thr, boost = res["reached"]
        print(f"Current Legatus tier      : {name} ({boost} next-day boost, >= ${thr:,.0f})")
    else:
        short = 250_000 - res["held_volume_usd"]
        print(f"Current Legatus tier      : Below Level I (short by ${short:,.2f})")
    if res["next_tier"]:
        name, thr, boost = res["next_tier"]
        need_pos = thr / HOLD_MULTIPLIER
        print(f"Next tier                 : {name} ({boost}) needs >= ${thr:,.0f} held (>= ${need_pos:,.0f} avg pos)")
    print("-" * 52)
    print(f"Level I minimum avg pos   : ${res['min_pos_level_1']:,.0f} (Vesper buffer: ${res['recommended_pos_level_1']:,.0f})")
    print("Docs: https://sypherscore.com/imperial-trading-bot")


if __name__ == "__main__":
    main()
