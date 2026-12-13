"""XAU/USD track (RESEARCH_RULES.md v22.113+) -- intraday VWAP deviation, the
same construction already tested twice on MNQ (v22.25, NULL for
extreme-decile deviation; v22.49/50, MARGINAL for the overnight-to-RTH-
open version) but never before tested on XAU/USD -- no VWAP-based
construction of any kind has been tried on this track yet. Built fresh,
not assumed to transfer, per Part I Sec 2/22's own cross-asset-
independence requirement.

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: REVERSION account -- VWAP-benchmarked execution flow
(algorithms slicing large orders toward the day's own VWAP) leans
against extreme deviations, pulling price back; CONTINUATION account --
a large deviation instead reflects a genuine, still-unfolding
imbalance.

Construction: NY-session-only. Causal, within-session cumulative VWAP
(resets each trading day, uses only bars up to and including the
current one); bar-level deviation z-scored against a causal trailing
20-day average of daily deviation-std (shifted one day so a day's own
still-forming distribution never normalizes its own bars); extreme-
decile deviation defines the event; forward 5/10/15-minute return
signed onto the deviation's own direction.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC
ledger, 1/60 used). Split-sample discipline (Part I Sec 10) applied
from the first run: dev 2020-2022, validation 2023-2025.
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

EXTREME_DECILE = 0.10
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
ZSCORE_TRAILING_DAYS = 20
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def compute_causal_vwap(ny: pd.DataFrame) -> pd.DataFrame:
    ny = ny.copy()
    typical_price = (ny["high"] + ny["low"] + ny["close"]) / 3.0
    pv = typical_price * ny["volume"]
    cum_pv = pv.groupby(ny["trade_date"]).cumsum()
    cum_vol = ny["volume"].groupby(ny["trade_date"]).cumsum()
    ny["vwap"] = cum_pv / cum_vol.replace(0, np.nan)
    ny["dev_points"] = ny["close"] - ny["vwap"]
    return ny


def add_zscore(ny: pd.DataFrame) -> pd.DataFrame:
    """A thin, single-print Sunday 17:00 ET reopen tick (std of one value = NaN, recurring
    weekly) poisons any 20-day rolling window that requires zero NaNs -- drop those degenerate
    days from the trailing-std computation BEFORE rolling, so the window reflects 20 genuine
    trading days, not 20 calendar slots some of which are Sunday stubs."""
    ny = ny.copy()
    daily_std = ny.groupby("trade_date")["dev_points"].std().dropna()
    trailing_std = daily_std.rolling(ZSCORE_TRAILING_DAYS, min_periods=ZSCORE_TRAILING_DAYS).mean().shift(1)
    ny["trailing_std"] = ny["trade_date"].map(trailing_std)
    ny["dev_z"] = ny["dev_points"] / ny["trailing_std"]
    return ny


def run_block(ny_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = ny_full[(ny_full["trade_date"] >= pd.Timestamp(start).date()) &
                     (ny_full["trade_date"] <= pd.Timestamp(end).date())]
    valid = block.dropna(subset=["dev_z"])
    if len(valid) < 100:
        print("  too few observations, skipping")
        return

    lo_thresh = valid["dev_z"].quantile(EXTREME_DECILE)
    hi_thresh = valid["dev_z"].quantile(1 - EXTREME_DECILE)
    events = valid[(valid["dev_z"] <= lo_thresh) | (valid["dev_z"] >= hi_thresh)].copy()
    events["direction"] = np.where(events["dev_z"] >= hi_thresh, 1, -1)
    n_above = (events["direction"] == 1).sum()
    n_below = (events["direction"] == -1).sum()
    print(f"  n extreme-VWAP-deviation events: {len(events):,} ({n_above:,} above-VWAP, {n_below:,} below-VWAP)")

    log_close = np.log(ny_full["close"])
    for h in FORWARD_HORIZONS_MIN:
        fwd = log_close.shift(-h) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = sub_fwd * e["direction"]
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "REVERSION" if res.point_estimate < 0 else "CONTINUATION"
        print(f"    horizon={h}m: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean}-leaning)")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    ny = build_ny_session(full)
    ny = compute_causal_vwap(ny)
    ny = add_zscore(ny)

    run_block(ny, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(ny, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests intraday VWAP-deviation reversion/continuation on XAU/USD for the first time -- no")
    print("VWAP-based construction of any kind has been tried on this track before.")


if __name__ == "__main__":
    main()
