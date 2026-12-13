"""Follow-up to mnq_real_yield_change_direction_evidence_gathering.py
(RESEARCH_RULES.md v22.87, MARGINAL -- DFII10/real-yield change showed a genuine,
sign-consistent near-miss). A natural, independently-motivated
comparison, not a rescue: does the NOMINAL 10-year yield (FRED DGS10)
show the same relationship, a weaker one, or none at all? Nominal yield
change conflates real-rate changes with inflation-expectation changes,
which have different theoretical implications for growth-stock discount
rates -- if the effect is specifically a REAL-rate/discount-rate
phenomenon (the pre-registered account for DFII10), the nominal series
should show a weaker or absent relationship; if it instead just reflects
"any rate move," nominal and real should look similar. Either outcome is
informative and was stated before this result was seen.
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
from mnq_real_yield_change_direction_evidence_gathering import build_daily_closes

DGS10_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "fred_dgs10.csv"
FORWARD_HORIZONS_DAYS = [1, 3, 5]
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def load_yield_change() -> pd.Series:
    df = pd.read_csv(DGS10_PATH, parse_dates=["observation_date"])
    df = df.set_index("observation_date")["DGS10"].dropna().sort_index()
    change = df.diff()
    return change.shift(1)


def run_block(daily_close: pd.Series, yield_change: pd.Series, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    idx = daily_close.index
    yc_aligned = yield_change.reindex(idx, method="ffill")

    block_mask = (idx >= pd.Timestamp(start)) & (idx <= pd.Timestamp(end))
    for h in FORWARD_HORIZONS_DAYS:
        fwd = np.log(daily_close.shift(-h)) - np.log(daily_close)
        sub = pd.DataFrame({"yc": yc_aligned, "fwd": fwd}).loc[block_mask].dropna()
        sub = sub[sub["yc"] != 0]
        signed = (sub["fwd"] * np.sign(sub["yc"])).tolist()
        res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "CONTRADICTS discount-rate account" if res.point_estimate > 0 else "CONFIRMS discount-rate account"
        print(f"  horizon={h}d: n={len(signed):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    daily_close = build_daily_closes(rth)
    yield_change = load_yield_change()

    run_block(daily_close, yield_change, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(daily_close, yield_change, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Comparison test: does the NOMINAL 10-year yield (DGS10) show the same relationship as the REAL")
    print("yield (DFII10, v22.87 MARGINAL)? Sharpens interpretation of the discount-rate account either way.")


if __name__ == "__main__":
    main()
