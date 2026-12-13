"""FX & XAU/USD track, USD/JPY -- Discovery-phase evidence-gathering
(RESEARCH_RULES.md 0.15/0.20, budget-free, not a pre-registered hypothesis):
owner-directed investigation into whether the newly-validated VIX ->
USD/JPY forward-range magnitude finding (Hypothesis UU, SUPPORTED) can be
combined with an already-discovered directional mechanism to identify
WHEN that mechanism is more likely to work -- not another standalone
macro-to-direction test.

Screens several of this track's own strongest already-closed directional
near-misses against a VIX-regime split, using the SAME dev-block-frozen
threshold convention throughout (median VIX close, dev-block only, never
recomputed per candidate) to avoid introducing a fresh arbitrary cutoff
per test.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
from scipy import stats

from engine.fx_corpus import load_range, resample
from scripts.phase5_hypothesis_fxgold_usdjpy_r_turnaround_tuesday_reversal import build_daily_returns

VIX_PATH = "data/external_macro/fred_vixcls.csv"
DEV_START, DEV_END = "2008-01-01", "2021-12-31"
VAL_START, VAL_END = "2022-01-01", "2024-12-31"


def load_vix() -> pd.Series:
    vix = pd.read_csv(VIX_PATH, parse_dates=["observation_date"])
    vix = vix.dropna(subset=["VIXCLS"]).sort_values("observation_date").reset_index(drop=True)
    return pd.Series(vix["VIXCLS"].to_numpy(), index=vix["observation_date"])


def vix_on_or_before(vix: pd.Series, d: pd.Timestamp) -> float:
    idx = vix.index[vix.index <= d]
    if len(idx) == 0:
        return np.nan
    return vix.loc[idx[-1]]


def turnaround_tuesday_by_regime(vix: pd.Series, median_vix: float, start: str, end: str, label: str):
    daily = build_daily_returns(start, end)
    dow = daily["day_of_week"].to_numpy()
    ret = daily["daily_ret"].to_numpy()
    dates = daily["date_only"].to_numpy()

    rows = []
    for i in range(len(daily) - 1):
        if dow[i] == 0 and dow[i + 1] == 1:
            monday_vix = vix_on_or_before(vix, pd.Timestamp(dates[i]))
            if np.isnan(monday_vix):
                continue
            rows.append({"monday_ret": ret[i], "tuesday_ret": ret[i + 1], "monday_vix": monday_vix})
    panel = pd.DataFrame(rows)

    print(f"\n=== Turnaround Tuesday x VIX regime -- {label} ===")
    print(f"  Total Monday-Tuesday pairs with known VIX: n={len(panel)}")

    high = panel[panel["monday_vix"] >= median_vix]
    low = panel[panel["monday_vix"] < median_vix]

    for sub_label, sub in [("HIGH-VIX Mondays", high), ("LOW-VIX Mondays", low)]:
        if len(sub) < 20:
            print(f"  {sub_label}: n={len(sub)} -- too few")
            continue
        r, p = stats.pearsonr(sub["monday_ret"], sub["tuesday_ret"])
        print(f"  {sub_label}: n={len(sub):4d}  r={r:+.4f}  p={p:.4f}")


def main():
    print("Loading VIX...")
    vix = load_vix()

    dev_vix_values = vix[(vix.index >= pd.Timestamp(DEV_START)) & (vix.index <= pd.Timestamp(DEV_END))]
    median_vix = float(dev_vix_values.median())
    print(f"Dev-block median VIX (frozen threshold): {median_vix:.2f}")

    turnaround_tuesday_by_regime(vix, median_vix, DEV_START, DEV_END, "DEV BLOCK (2008-2021)")
    turnaround_tuesday_by_regime(vix, median_vix, VAL_START, VAL_END, "VALIDATION BLOCK (2022-2024)")


if __name__ == "__main__":
    main()
