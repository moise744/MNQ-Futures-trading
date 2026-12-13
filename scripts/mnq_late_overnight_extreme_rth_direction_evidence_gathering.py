"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.217+)
-- continuing the fourth-independent-directional-edge search: a fresh
application of the "late extreme" idea (already tested at DAILY
resolution -- which of today's own RTH high/low came later, predicting
TOMORROW's direction, v22.51, NULL) to the OVERNIGHT-to-RTH transition
specifically: within the overnight (Globex) session immediately
preceding today's own RTH open, did the session's own high or its own
low occur LATER (i.e. closer to the RTH open)? Genuinely distinct window
and transition from v22.51 (that test never touched the overnight
session at all, comparing only two adjacent RTH days).

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: CONTINUATION account -- a late-forming overnight extreme
(set close to the RTH open) reflects genuine, still-building directional
pressure heading directly into the RTH open, favoring continuation of
that same direction through the RTH session. EXHAUSTION account --
a late-forming extreme in the illiquid overnight session reflects a
thin-liquidity, unsustainable push that reverses once RTH participation
and price discovery resume.

Construction: overnight window = today's RTH open (09:30 ET) back to
yesterday's own RTH close (16:00 ET), reusing the exact window
construction from the already-validated overnight-range magnitude
screen (`build_daily_overnight_range`, v22.184) but tracking WHEN the
extreme occurred, not merely its own range. direction = +1 if the
overnight high occurred later than the overnight low, -1 otherwise;
forward target = today's own full RTH-session return, signed onto that
direction.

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

RTH_START, RTH_END = "09:30", "16:00"
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_panel(full: pd.DataFrame, rth: pd.DataFrame) -> pd.DataFrame:
    idx_ny = full.index.tz_convert("America/New_York")
    full = full.copy()
    full.index = idx_ny
    full = full.sort_index()

    rth_local = rth.copy()
    rth_local.index = rth_local.index.tz_convert("America/New_York")
    rth_local["trade_date"] = rth_local.index.date
    daily_rth = rth_local.groupby("trade_date").agg(rth_open=("open", "first"), rth_close=("close", "last"))

    trading_dates = sorted(daily_rth.index)
    rows = []
    for i in range(1, len(trading_dates)):
        today = trading_dates[i]
        prior_day = trading_dates[i - 1]
        start_ts = pd.Timestamp.combine(prior_day, pd.Timestamp(RTH_END).time()).tz_localize("America/New_York")
        end_ts = pd.Timestamp.combine(today, pd.Timestamp(RTH_START).time()).tz_localize("America/New_York")
        window = full.loc[start_ts:end_ts]
        window = window[(window.index > start_ts) & (window.index < end_ts)]
        if window.empty:
            continue
        high_time = window["high"].idxmax()
        low_time = window["low"].idxmin()
        direction = 1.0 if high_time > low_time else (-1.0 if low_time > high_time else np.nan)
        rows.append({"trade_date": pd.Timestamp(today), "late_extreme_dir": direction,
                     "rth_open": daily_rth.loc[today, "rth_open"], "rth_close": daily_rth.loc[today, "rth_close"]})
    panel = pd.DataFrame(rows).set_index("trade_date").sort_index()
    panel["rth_ret"] = np.log(panel["rth_close"] / panel["rth_open"])
    return panel.dropna(subset=["late_extreme_dir", "rth_ret"])


def run_block(panel: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = panel[(panel.index >= pd.Timestamp(start)) & (panel.index <= pd.Timestamp(end))]
    print(f"  n trading days: {len(block):,}")
    signed = (block["rth_ret"] * block["late_extreme_dir"]).tolist()
    res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    lean = "CONTINUATION (RTH extends the late-extreme direction)" if res.point_estimate > 0 else "EXHAUSTION (RTH reverses)"
    print(f"  RTH return signed onto late-overnight-extreme direction: mean={res.point_estimate:+.6f}, "
          f"p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building late-overnight-extreme panel...")
    panel = build_panel(full, rth)
    print(f"Total usable trading days (2020-2025): {len(panel):,}")

    run_block(panel, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(panel, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Overnight-to-RTH transition version of the 'late extreme' idea -- genuinely distinct")
    print("window from the already-tested same-day-RTH-to-next-day version (v22.51, NULL).")


if __name__ == "__main__":
    main()
