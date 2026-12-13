"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.295+) --
Track B, OHLC-native price-structure search (owner redirect 2026-09-10:
"Find new mechanisms ... using OHLC. why are you using macro?").

A genuinely fresh combination of two already-established constructions:
the overnight RTH-to-RTH gap-fill screen (v22.26/43, MARGINAL -- real,
sign-consistent, non-two-gate-passing reversion tendency) conditioned on
a NEW measure -- the OVERNIGHT SESSION's own Roll-implied illiquidity
(the same estimator just decisively validated intraday, v22.290-291,
now applied as a single aggregate value over the full overnight Globex
window rather than a rolling intraday series). Distinct from every prior
gap conditioning attempt (gap magnitude, v22.123, NULL; gap efficiency,
v22.187/200, NULL/MARGINAL) -- none used a genuine liquidity-quality
measure of the overnight session itself.

Mechanism, named loser (Part II Sec II.6), both tested equally: HIGH
-illiquidity account -- an overnight move that unfolds in a genuinely
thin, wide-implied-spread market is more likely a stale artifact of that
thin liquidity, not a genuine repricing, and should be MORE likely to
fill once the deeper RTH liquidity pool opens. LOW-illiquidity account --
an overnight move occurring in a comparatively liquid, tight-implied
-spread market more plausibly reflects genuine, efficiently-incorporated
information, and should be LESS likely to fill (or even extend).

Construction: reuses `build_daily_gaps` from v22.26 verbatim for the
gap/direction definition. Overnight Roll-spread = a SINGLE aggregate
estimate per overnight session (prior RTH close 16:00 ET through today's
RTH open 09:30 ET), computed from the negative serial covariance of that
window's own consecutive 1-minute price changes (the same formula as
v22.290, applied once per night rather than as a rolling intraday
series). Gap days split into within-block overnight-Roll-spread
terciles; forward return from the RTH open, signed onto gap direction.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Split-sample discipline (Part I Sec 10): dev 2020-2022,
validation 2023-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth
from mnq_overnight_gap_fill_evidence_gathering import build_daily_gaps

RTH_START, RTH_END = "09:30", "16:00"
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_overnight_roll_spread(full: pd.DataFrame, rth_dates: list) -> dict:
    idx_ny = full.index.tz_convert("America/New_York")
    full = full.copy()
    full.index = idx_ny
    full = full.sort_index()

    result = {}
    for i in range(1, len(rth_dates)):
        today = rth_dates[i]
        prior_day = rth_dates[i - 1]
        start_ts = pd.Timestamp.combine(prior_day, pd.Timestamp(RTH_END).time()).tz_localize("America/New_York")
        end_ts = pd.Timestamp.combine(today, pd.Timestamp(RTH_START).time()).tz_localize("America/New_York")
        window = full.loc[start_ts:end_ts]
        window = window[(window.index > start_ts) & (window.index < end_ts)]
        if len(window) < 30:
            continue
        dP = window["close"].diff().dropna()
        if len(dP) < 20:
            continue
        cov = np.cov(dP.iloc[1:], dP.iloc[:-1].values)[0, 1]
        result[today] = 2 * np.sqrt(max(0, -cov))
    return result


def run_block(daily: pd.DataFrame, rth_full: pd.DataFrame, overnight_roll: dict, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = daily[(daily.index >= pd.Timestamp(start).date()) & (daily.index <= pd.Timestamp(end).date())].copy()
    block = block[block["gap_direction"] != 0]
    block["overnight_roll"] = block.index.map(lambda d: overnight_roll.get(d))
    block = block.dropna(subset=["overnight_roll"])
    lo = block["overnight_roll"].quantile(1 / 3)
    hi = block["overnight_roll"].quantile(2 / 3)
    print(f"  n gap days: {len(block):,}")

    log_price = np.log(rth_full["close"])
    for name, sub in [("HIGH-illiquidity", block[block["overnight_roll"] >= hi]),
                       ("LOW-illiquidity", block[block["overnight_roll"] <= lo])]:
        print(f"\n  -- {name}: n={len(sub):,} --")
        if len(sub) < 30:
            print("    too few events, skipping")
            continue
        for h in FORWARD_HORIZONS_MIN:
            fwd_rets = []
            for d, row in sub.iterrows():
                open_ts = row["open_ts"]
                target_ts = open_ts + pd.Timedelta(minutes=h)
                future_slice = log_price.loc[log_price.index.date == d]
                future_slice = future_slice[future_slice.index >= target_ts]
                if future_slice.empty:
                    continue
                fwd_ret = future_slice.iloc[0] - np.log(row["rth_open"])
                fwd_rets.append(fwd_ret * row["gap_direction"])
            if len(fwd_rets) < 30:
                print(f"    horizon={h}m: too few observations, skipping")
                continue
            res = block_bootstrap_mean(fwd_rets, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            lean = "GAP-FILL/REVERSION" if res.point_estimate < 0 else "GAP-AND-GO/CONTINUATION"
            print(f"    horizon={h}m: n={len(fwd_rets):,}, mean_signed_ret={res.point_estimate:+.6f}, "
                  f"p={res.p_value:.4f} [{sig}] ({lean}-leaning)")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (full session, cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    daily = build_daily_gaps(rth)

    # full trading-date list including the very first (no-prior) day for indexing consistency
    all_dates = sorted(set(rth.index.date))
    overnight_roll = build_overnight_roll_spread(full, all_dates)
    print(f"Overnight Roll-spread computed for {len(overnight_roll):,} nights")

    run_block(daily, rth, overnight_roll, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(daily, rth, overnight_roll, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests whether overnight Roll-implied illiquidity discriminates the gap-fill tendency (v22.26).")


if __name__ == "__main__":
    main()
