"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.193+)
-- the MNQ analogue of the XAU/USD prior-day-breakout spread-
conditioning screen (v22.192-193, MARGINAL for the wide-spread
subgroup): does MNQ's own prior-day-level breakout (Phase A screen 5,
v19.5, a clean but low-power NULL) behave differently when accompanied
by elevated volume vs. ordinary volume? MNQ has no real bid/ask spread
data, but its own genuinely exchange-reported volume (Part I Sec 3 --
MNQ volume may be used freely, unlike XAU/USD's broker-specific series)
is the natural analogous "conviction/uncertainty" proxy: a breakout
accompanied by heavy volume plausibly reflects the same kind of genuine,
still-unfolding informational event the spread-widening account
proposed for XAU/USD.

Not a rescue of v19.5's own already-closed pooled result (Part I Sec
12) -- volume conditioning of this exact breakout has never been tested
before (the closest related work, v22.26's round-number-level volume
variant, used a different level definition entirely).

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: HIGH-VOLUME/GENUINE-MOVE account -- a breakout accompanied
by elevated volume reflects genuine, still-unfolding participation
consuming real resting liquidity, favoring CONTINUATION (mirroring the
XAU/USD wide-spread account's own reasoning). LOW-VOLUME/THIN-BREAKOUT
account (equally plausible) -- a breakout on low volume could reflect a
level simply drifting through on thin resting orders, more prone to a
quick reversal once real participation returns.

Construction: reuses the identical prior-day-level breakout event
definition from v19.5 verbatim (`build_signal`). Breakout events split
into within-block volume-ratio terciles (the breakout bar's own volume
vs. a trailing 20-day average, causal); forward return signed onto
break direction, tested separately per tercile.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Split-sample discipline (Part I Sec 10) applied from the
first run: dev 2020-2022, validation 2023-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_phaseA_prior_day_level_breakout_evidence_gathering import (
    FORWARD_HORIZONS,
    build_signal,
    to_rth,
)

VOL_WINDOW_DAYS = 20
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def add_volume_ratio(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    daily_vol = df.groupby("trade_date")["volume"].sum()
    daily_avg20 = daily_vol.shift(1).rolling(VOL_WINDOW_DAYS).mean()
    # causal bar-level ratio: this bar's own volume vs. a typical bar's volume that trailing-day average implies
    bars_per_day = df.groupby("trade_date").size()
    typical_bar_vol = (daily_avg20 / bars_per_day).reindex(df["trade_date"]).to_numpy()
    df["vol_ratio"] = df["volume"].to_numpy() / typical_bar_vol
    return df


def run_group(events: pd.DataFrame, group_name: str):
    print(f"\n  {group_name}: n={len(events):,}")
    if len(events) < 30:
        print("    too few events, skipping")
        return
    for h in FORWARD_HORIZONS:
        col = f"fwd_ret_signed_{h}m"
        sub = events.dropna(subset=[col])
        if len(sub) < 30:
            print(f"    horizon={h}m: too few obs, skipping")
            continue
        res = block_bootstrap_mean(sub[col].tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL/FADE"
        print(f"    horizon={h}m: n={len(sub):,}, mean_signed_ret={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean}-leaning)")


def run_block(df: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = df[(df.index.date >= pd.Timestamp(start).date()) & (df.index.date <= pd.Timestamp(end).date())]
    events = block[(block["break_dir"] != 0) & block["vol_ratio"].notna()].copy()

    threshold_lo = events["vol_ratio"].quantile(1 / 3)
    threshold_hi = events["vol_ratio"].quantile(2 / 3)
    low_vol = events[events["vol_ratio"] <= threshold_lo]
    high_vol = events[events["vol_ratio"] >= threshold_hi]
    run_group(high_vol, "HIGH volume at breakout")
    run_group(low_vol, "LOW volume at breakout")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building prior-day-level breakout signal + volume-ratio conditioning...")
    signal = build_signal(rth)
    signal = add_volume_ratio(signal)

    run_block(signal, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(signal, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Volume-level conditioning of the already-tested prior-day-level breakout (v19.5, NULL) --")
    print("the MNQ analogue of the XAU/USD spread-conditioning screen (v22.192-193).")


if __name__ == "__main__":
    main()
