"""XAU/USD track (RESEARCH_RULES.md v22.214+) -- cross-instrument test of the
open-vs-prior-VWAP idea just tested on MNQ (v22.214, NULL). Built and
parameterized independently on XAU/USD's own NY-session data, no
assumption the MNQ result transfers (Part I Sec 2/22).

Data-scope disclosure (Part I Sec 3): XAU/USD's own volume is broker
-specific (Dukascopy tick-derived) -- labeled OHLC+volume(broker
-specific) throughout.

Mechanism, named loser, identical framing to the MNQ screen: CONTINUATION
vs. REVERSION relative to yesterday's own NY-session VWAP.

Construction: NY-session-only. Yesterday's own NY-session VWAP
(volume-weighted typical price); today's gap-from-VWAP causally
normalized by a trailing 20-day average; full NY-session return signed
onto the gap's own direction.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC
ledger, 1/60 used). Split-sample discipline (Part I Sec 10): dev
2020-2022, validation 2023-2025.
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

ADR_WINDOW = 20
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily_panel(ny: pd.DataFrame) -> pd.DataFrame:
    ny = ny.copy()
    ny["typical_price"] = (ny["high"] + ny["low"] + ny["close"]) / 3.0
    ny["pv"] = ny["typical_price"] * ny["volume"]

    daily = ny.groupby("trade_date").agg(
        ny_open=("open", "first"), ny_close=("close", "last"),
        pv_sum=("pv", "sum"), vol_sum=("volume", "sum"),
    )
    daily.index = pd.to_datetime(daily.index)
    daily = daily.sort_index()
    # Drop degenerate thin/stub days (zero traded volume -- Sunday reopen prints,
    # holiday stubs) BEFORE computing VWAP/gaps: their vwap is NaN/inf and, left
    # in, poisons every 20-day rolling window that contains one (v20.15/v22.114
    # precedent).
    daily = daily[daily["vol_sum"] > 0].copy()
    daily["vwap"] = daily["pv_sum"] / daily["vol_sum"]
    daily["prior_vwap"] = daily["vwap"].shift(1)
    daily["gap_from_vwap"] = daily["ny_open"] - daily["prior_vwap"]
    daily["gap_dir"] = np.sign(daily["gap_from_vwap"])
    daily["full_ret"] = np.log(daily["ny_close"] / daily["ny_open"])

    trailing_avg_abs_gap = daily["gap_from_vwap"].abs().shift(1).rolling(ADR_WINDOW).mean()
    daily["gap_ratio"] = daily["gap_from_vwap"].abs() / trailing_avg_abs_gap
    return daily.dropna(subset=["full_ret", "gap_dir", "gap_ratio"])


def run_block(panel: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = panel[(panel.index >= pd.Timestamp(start)) & (panel.index <= pd.Timestamp(end))]
    block = block[block["gap_dir"] != 0]
    print(f"  n trading days: {len(block):,}")
    signed = (block["full_ret"] * block["gap_dir"]).tolist()
    res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    lean = "CONTINUATION (extends away from prior VWAP)" if res.point_estimate > 0 else "REVERSION (back toward prior VWAP)"
    print(f"  full-session return signed onto open-vs-prior-VWAP direction: mean={res.point_estimate:+.6f}, "
          f"p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    ny = build_ny_session(full)

    print("Building open-vs-prior-day-VWAP panel...")
    panel = build_daily_panel(ny)
    print(f"Total usable trading days (2020-2025): {len(panel):,}")

    run_block(panel, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(panel, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Cross-instrument test of MNQ's own v22.214 finding, built fresh, not assumed to transfer.")


if __name__ == "__main__":
    main()
