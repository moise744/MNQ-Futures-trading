"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.287+) --
Track B, OHLC-native price-structure search (owner redirect 2026-09-10:
"Find new mechanisms ... using OHLC. why are you using macro?").

A genuinely fresh construction: which side of the OVERNIGHT session's own
range MIDPOINT does the RTH open sit on, and does that bias predict the
REST of the session -- the direct overnight-range analogue of the
already-tested Initial-Balance-bias screen (v22.52, NULL), which used
the first-RTH-hour's own range instead. Genuinely distinct reference
range (overnight Globex session vs. first 60 RTH minutes), and distinct
from every other overnight-level construction (sweep-failure-reclaim,
v21.6; level generalization, v22.23; the drought/range-conditioning
screens) -- none of which used the overnight range's own MIDPOINT as a
bias reference at the open specifically.

Mechanism, named loser (Part II Sec II.6), both tested equally: TREND
-DAY account (the classical Market Profile reading -- an open positioned
on one side of the overnight range's own midpoint reflects a genuine,
still-unfolding directional bias that persists through the RTH session)
vs. REVERSAL account (the overnight session is thinner-liquidity and
prone to overshoot; the RTH session's own deeper liquidity tends to
correct back through the midpoint).

Construction: reuses `compute_overnight_levels` from v21.6 verbatim for
the overnight high/low; midpoint = (high+low)/2; bias = sign(RTH open -
midpoint); target = the remainder of the RTH session (open to close),
signed onto bias.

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
from mnq_overnight_level_sweep_failure_reclaim_evidence_gathering import compute_overnight_levels, to_rth

BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_panel(rth: pd.DataFrame, overnight_hi: dict, overnight_lo: dict) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    daily = rth.groupby("trade_date").agg(rth_open=("open", "first"), rth_close=("close", "last"))
    daily.index = pd.to_datetime(daily.index)

    hi = daily.index.map(lambda d: overnight_hi.get(d.date(), np.nan))
    lo = daily.index.map(lambda d: overnight_lo.get(d.date(), np.nan))
    daily["overnight_high"] = hi
    daily["overnight_low"] = lo
    daily = daily.dropna(subset=["overnight_high", "overnight_low"])
    daily["midpoint"] = (daily["overnight_high"] + daily["overnight_low"]) / 2.0
    daily["bias"] = np.sign(daily["rth_open"] - daily["midpoint"])
    daily["session_ret"] = np.log(daily["rth_close"]) - np.log(daily["rth_open"])
    return daily[daily["bias"] != 0]


def run_block(panel: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = panel[(panel.index >= pd.Timestamp(start)) & (panel.index <= pd.Timestamp(end))]
    signed = block["session_ret"] * block["bias"]
    print(f"  n days: {len(block):,}")
    res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    lean = "TREND-DAY (bias persists)" if res.point_estimate > 0 else "REVERSAL (corrects back through midpoint)"
    print(f"    mean_signed_ret={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (full session, cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    overnight_hi, overnight_lo = compute_overnight_levels(full)
    rth = to_rth(full)
    panel = build_panel(rth, overnight_hi, overnight_lo)
    print(f"Total qualifying days: {len(panel):,}")

    run_block(panel, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(panel, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests overnight-range midpoint bias at the RTH open -- the overnight-range analogue of the")
    print("already-tested Initial-Balance-bias screen (v22.52, NULL).")


if __name__ == "__main__":
    main()
