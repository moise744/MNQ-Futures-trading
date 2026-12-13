"""Follow-up to mnq_streak_acceleration_deceleration_evidence_gathering.py
(RESEARCH_RULES.md v22.75+). That screen found BOTH accelerating AND decelerating
3+-bar same-direction streaks show a nearly identical, decisively
significant reversal effect in both blocks (all 12 cells p=0.0000) --
meaning body-SHAPE does not discriminate the outcome, but the pooled
"monotonic-body-progression" streak population (accelerating OR
decelerating, excluding "mixed") shows a much stronger two-gate-passing
reversal signal than the original unconditioned streak screen (v19.2,
MARGINAL). Per this program's own established diligence pattern for any
unusually strong two-gate pass (MNQ_CAA1's own v22.8/v22.9 precedent,
the Asian-range/London-breakout precedent v22.67-69): a year-by-year
sign-consistency check and a real-price-unit MAE/MFE trade-level
analysis (Part I Sec 15), BEFORE any classification stronger than a bare
two-gate pass is reported.

Reuses the identical frozen construction from the parent script
verbatim -- not a re-specification, no results have been seen yet for
these two new checks.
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
from mnq_streak_acceleration_deceleration_evidence_gathering import build_streak_events

HORIZON_MIN = 15  # the strongest, most decisive horizon from the parent screen
BLOCK_SIZE = 30


def pooled_events(marked: pd.DataFrame) -> pd.DataFrame:
    return marked[(marked["streak_dir"] != 0) & (marked["streak_shape"].isin(["accelerating", "decelerating"]))]


def year_by_year(rth: pd.DataFrame):
    print(f"\n{'=' * 78}\nPer-year replication check (pooled monotonic-body streaks, 15-minute horizon)\n{'=' * 78}")
    for year in range(2020, 2026):
        yr = rth[rth.index.year == year]
        marked = build_streak_events(yr)
        events = pooled_events(marked)
        log_close = np.log(marked["close"])
        fwd = log_close.shift(-HORIZON_MIN) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = (sub_fwd * e["streak_dir"]).tolist()
        if len(signed) < 20:
            print(f"  {year}: too few events ({len(signed)}), skipping")
            continue
        res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIG" if res.p_value < 0.05 else "n.s."
        lean = "REVERSAL" if res.point_estimate < 0 else "CONTINUATION"
        print(f"  {year}: n={len(signed):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}] ({lean})")


def mae_mfe(rth: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label} -- real-point MAE/MFE, fade (reversal) entry, {HORIZON_MIN}-bar horizon\n{'=' * 78}")
    block = rth[(rth.index >= pd.Timestamp(start, tz=rth.index.tz)) & (rth.index <= pd.Timestamp(end, tz=rth.index.tz))]
    marked = build_streak_events(block)
    events = pooled_events(marked).copy()

    high = block["high"].to_numpy()
    low = block["low"].to_numpy()
    close = block["close"].to_numpy()
    idx = block.index
    pos = {t: i for i, t in enumerate(idx)}

    maes, mfes, net_rets = [], [], []
    for ts, row in events.iterrows():
        i = pos[ts]
        if i + HORIZON_MIN >= len(idx):
            continue
        entry_price = close[i]
        fade_dir = -row["streak_dir"]  # reversal entry: opposite the streak's own direction
        window_hi = high[i + 1:i + 1 + HORIZON_MIN]
        window_lo = low[i + 1:i + 1 + HORIZON_MIN]
        exit_price = close[i + HORIZON_MIN]
        if fade_dir == 1:
            mfe = window_hi.max() - entry_price
            mae = entry_price - window_lo.min()
            net = exit_price - entry_price
        else:
            mfe = entry_price - window_lo.min()
            mae = window_hi.max() - entry_price
            net = entry_price - exit_price
        maes.append(mae)
        mfes.append(mfe)
        net_rets.append(net)

    maes, mfes, net_rets = np.array(maes), np.array(mfes), np.array(net_rets)
    ratio = mfes.mean() / maes.mean() if maes.mean() > 0 else float("nan")
    print(f"  n trades: {len(maes):,}")
    print(f"  mean MAE: {maes.mean():.3f} pts, mean MFE: {mfes.mean():.3f} pts, MFE/MAE ratio: {ratio:.3f}")
    print(f"  mean net return (reversal direction): {net_rets.mean():+.3f} pts")
    print(f"  win rate (net>0): {(net_rets > 0).mean():.1%}")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    year_by_year(rth)
    mae_mfe(rth, "2020-01-01", "2022-12-31", "DEVELOPMENT block (2020-01-01..2022-12-31)")
    mae_mfe(rth, "2023-01-01", "2025-12-31", "VALIDATION block (2023-01-01..2025-12-31)")


if __name__ == "__main__":
    main()
