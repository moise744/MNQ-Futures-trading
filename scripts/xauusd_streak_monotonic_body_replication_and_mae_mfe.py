"""Follow-up to xauusd_streak_monotonic_body_reversal_evidence_gathering.py
(RESEARCH_RULES.md v22.77+) -- the cross-instrument replication cleared a
decisive two-gate pass (all 6 cells p=0.0000). Per this program's own
established diligence pattern for any strong two-gate pass: year-by-year
replication and real-price-unit MAE/MFE, plus a net-of-real-cost check
using the corpus's own actual bid/ask spread column (Part II Sec II.3's
own XAU/USD cost-realism standard, matching the treatment already given
to the Asian-range/London-breakout candidate, v22.67).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range
from xauusd_continuation_after_absorption_evidence_gathering import build_ny_session
from xauusd_streak_monotonic_body_reversal_evidence_gathering import build_streak_events

HORIZON_MIN = 15
BLOCK_SIZE = 30


def pooled_events(marked: pd.DataFrame) -> pd.DataFrame:
    return marked[(marked["streak_dir"] != 0) & (marked["streak_shape"].isin(["accelerating", "decelerating"]))]


def year_by_year(ny: pd.DataFrame):
    print(f"\n{'=' * 78}\nPer-year replication check (15-minute horizon)\n{'=' * 78}")
    for year in range(2020, 2026):
        yr = ny[ny.index.year == year]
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


def mae_mfe_and_cost(ny: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label} -- real-price MAE/MFE + net-of-real-spread-cost, fade entry, {HORIZON_MIN}-bar horizon\n{'=' * 78}")
    block = ny[(ny.index >= pd.Timestamp(start, tz=ny.index.tz)) & (ny.index <= pd.Timestamp(end, tz=ny.index.tz))]
    marked = build_streak_events(block)
    events = pooled_events(marked).copy()

    high = block["high"].to_numpy()
    low = block["low"].to_numpy()
    close = block["close"].to_numpy()
    spread = block["spread"].to_numpy()
    idx = block.index
    pos = {t: i for i, t in enumerate(idx)}

    maes, mfes, net_rets, net_rets_cost = [], [], [], []
    for ts, row in events.iterrows():
        i = pos[ts]
        if i + HORIZON_MIN >= len(idx):
            continue
        entry_price = close[i]
        entry_spread = spread[i]
        fade_dir = -row["streak_dir"]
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
        net_rets_cost.append(net - entry_spread)

    maes, mfes, net_rets = np.array(maes), np.array(mfes), np.array(net_rets)
    net_rets_cost = np.array(net_rets_cost)
    ratio = mfes.mean() / maes.mean() if maes.mean() > 0 else float("nan")
    print(f"  n trades: {len(maes):,}")
    print(f"  mean MAE: {maes.mean():.4f}, mean MFE: {mfes.mean():.4f}, MFE/MAE ratio: {ratio:.3f}")
    print(f"  mean gross net return (reversal direction): {net_rets.mean():+.4f}")
    print(f"  win rate (gross net>0): {(net_rets > 0).mean():.1%}")
    res = block_bootstrap_mean(net_rets_cost.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    print(f"  NET-OF-COST (real spread): mean={res.point_estimate:+.4f}, p={res.p_value:.4f} [{sig}]")
    print(f"  NET-OF-COST win rate: {(net_rets_cost > 0).mean():.1%}")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    ny = build_ny_session(full)

    year_by_year(ny)
    mae_mfe_and_cost(ny, "2020-01-01", "2022-12-31", "DEVELOPMENT block (2020-01-01..2022-12-31)")
    mae_mfe_and_cost(ny, "2023-01-01", "2025-12-31", "VALIDATION block (2023-01-01..2025-12-31)")


if __name__ == "__main__":
    main()
