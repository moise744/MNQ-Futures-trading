"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.401+)
-- Track B, a genuinely fresh Phase F-style combination (Part I Sec 25):
conditioning the already-established opening-bar-direction continuation
candidate (v22.256, MARGINAL -- development significant CONTINUATION,
p=0.0047; validation fades to a smaller, non-significant point estimate
but stays correctly signed) on the RTH session's own preceding DAILY
TREND CONTEXT -- a conditioning variable never tried on this candidate
before, and distinct from every prior daily-trend-context construction
in this program (which have all used it as a standalone predictor, e.g.
mnq_trend_day_next_day_persistence_evidence_gathering.py's own
Efficiency-Ratio trend-day classification, v22.216, NULL -- never
combined with the opening-bar signal specifically).

Mechanism, both tested with equal seriousness -- a classical "buy the
dip in an uptrend" swing-trading account, operationalized at the
opening-bar timescale: TREND-ALIGNED (the opening bar's own direction
matches the prevailing multi-day trend -- a genuine continuation of an
already-unfolding move, should show a STRONGER remainder-of-session
continuation) vs. COUNTER-TREND (the opening bar's own direction
opposes the prevailing trend -- a likely overreaction/noise against the
larger context, should show a WEAKER or even reversed continuation).

Construction: reuses `build_daily_panel()` from
mnq_opening_bar_direction_evidence_gathering.py verbatim (the already-
verified opening-bar-direction/remainder-of-session-return construction)
-- daily trend context = sign(yesterday's own RTH close minus a causal
trailing 10-day SMA of daily RTH closes, shifted so today's own close
never contaminates the average it is compared against). TREND-ALIGNED
= opening-bar direction matches yesterday's own trend sign; COUNTER-
TREND = opposes it. Standard dev 2020-2022/validation 2023-2025 split.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Does NOT alter v22.256's own pooled MARGINAL classification
regardless of outcome. MNQ_CAA1/MNQ_SMBR1/MNQ_MDEHV1/XAUUSD_ARLB1
entirely untouched.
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
from mnq_opening_bar_direction_evidence_gathering import build_daily_panel

SMA_WINDOW_DAYS = 10
BLOCK_SIZE = 15
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def add_trend_context(daily: pd.DataFrame) -> pd.DataFrame:
    daily = daily.copy()
    daily.index = pd.to_datetime(list(daily.index))
    daily = daily.sort_index()
    daily["sma10"] = daily["session_close"].rolling(SMA_WINDOW_DAYS, min_periods=SMA_WINDOW_DAYS).mean().shift(1)
    daily["prior_close"] = daily["session_close"].shift(1)
    daily["trend_sign"] = np.sign(daily["prior_close"] - daily["sma10"])
    daily["aligned"] = (daily["direction"] == daily["trend_sign"])
    return daily.dropna(subset=["trend_sign"])


def run_group(sub: pd.DataFrame, label: str):
    events = sub[sub["direction"] != 0]
    n = len(events)
    if n < 30:
        print(f"    {label}: too few observations ({n}), skipping")
        return None
    signed = (events["remainder_ret"] * events["direction"]).tolist()
    res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL"
    print(f"    {label}: n={n:,}, mean_signed_ret={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}] ({lean}-leaning)")
    return res


def run_block(daily: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = daily[(daily.index.date >= pd.Timestamp(start).date()) & (daily.index.date <= pd.Timestamp(end).date())]
    aligned = block[block["aligned"]]
    counter = block[~block["aligned"]]
    print("  TREND-ALIGNED opens:")
    run_group(aligned, "aligned")
    print("  COUNTER-TREND opens:")
    run_group(counter, "counter")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building opening-bar panel (reusing verified build_daily_panel()) with daily trend context...")
    daily = build_daily_panel(rth)
    daily = add_trend_context(daily)
    print(f"Total usable days: {len(daily):,}")

    run_block(daily, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(daily, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Daily-trend conditioning of the opening-bar-direction continuation candidate (v22.256, MARGINAL) --")
    print("does trend alignment discriminate a stronger effect than counter-trend opens?")


if __name__ == "__main__":
    main()
