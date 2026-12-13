"""Evidence-gathering (Discovery phase, RESEARCH_RULES.md 0.15/0.20, budget-free,
not a pre-registered hypothesis): a RESEARCH_RULES.md 0.14 portfolio/redundancy
check on this project's own SUPPORTED magnitude-forecasting family --
does GEX (Hypothesis RRRRRR) carry genuinely independent information from
VXN (Hypotheses AAAAAAA/BBBBBBB), or are these three findings largely one
underlying signal wearing three hats?

Two distinct questions, both checked:
1. How correlated are GEX and VXN THEMSELVES (the raw predictors, before
   any target)? A high correlation would suggest the three SUPPORTED
   findings (RRRRRR, AAAAAAA, BBBBBBB) may not be as independent as their
   own separate pre-registrations imply.
2. Does a joint GEX+VXN model, for RRRRRR's own target (forward RTH
   range), show BOTH terms remaining independently significant -- the
   same joint-model diagnostic already used this session for Hypotheses
   QQQQQQ (VIX+overnight) and SSSSSS (GEX+VIX+own-range), but never yet
   run for GEX+VXN specifically (VXN is the Nasdaq-100-specific implied-
   volatility index, distinct from the broad-market VIX used in both of
   those already-closed joint models).

This is portfolio-construction/redundancy characterization work (RESEARCH_RULES.md
0.14), not a raw-edge hypothesis test -- directly analogous to the
already-established H_S/Monday-RTH correlation analysis
(`PORTFOLIO_H_S_MONDAY_RTH_CORRELATION_ANALYSIS.md`), applied here to
this session's own magnitude-forecasting family for the first time.
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats

from scripts.ml3_gex_vxn_momentum_direction_evidence_gathering import load_gex, load_vxn
from scripts.phase5_hypothesis_rrrrrr_gex_forward_range import DEV_END, DEV_START
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.phase5_hypothesis_vvvv_cot_concentration_rth_range import build_daily_rth_range


def build_panel(gex: pd.Series, vxn: pd.Series, start: date, end: date) -> pd.DataFrame:
    """Pairs GEX's own most recent published reading, and VXN's own most
    recent close, each STRICTLY BEFORE the given MNQ trading day, with
    that day's own forward RTH range -- matching RRRRRR's own already-
    verified lookup convention exactly (RESEARCH_RULES.md 0.11)."""
    rth = build_rth_bars(start, end)
    daily_range = build_daily_rth_range(rth)
    daily_range.index = pd.to_datetime(daily_range.index)

    rows = []
    for t in daily_range.index.sort_values():
        gex_before = gex.index[gex.index < t]
        vxn_before = vxn.index[vxn.index < t]
        if len(gex_before) == 0 or len(vxn_before) == 0:
            continue
        rows.append({
            "date": t,
            "gex": gex.loc[gex_before[-1]],
            "vxn": vxn.loc[vxn_before[-1]],
            "mnq_range": daily_range.loc[t],
        })
    return pd.DataFrame(rows)


def _self_test() -> None:
    """Boundary check: a strictly-before lookup on a tiny synthetic panel
    must never pick a same-day or later reading."""
    gex = pd.Series([1.0, 2.0, 3.0], index=pd.to_datetime(["2024-01-02", "2024-01-03", "2024-01-04"]))
    vxn = pd.Series([10.0, 20.0], index=pd.to_datetime(["2024-01-02", "2024-01-04"]))
    rth = pd.DataFrame({
        "trading_date": pd.to_datetime(["2024-01-03", "2024-01-04", "2024-01-05"]),
        "open": [100.0, 100.0, 100.0], "high": [105.0, 106.0, 107.0],
        "low": [95.0, 94.0, 93.0], "close": [102.0, 103.0, 104.0],
    }, index=pd.date_range("2024-01-03", periods=3, freq="D"))
    # Directly exercise the strictly-before lookup logic in isolation (build_panel needs a full RTH
    # corpus, not worth mocking here) -- verify the lookup arithmetic itself.
    t = pd.Timestamp("2024-01-04")
    gex_before = gex.index[gex.index < t]
    assert gex.loc[gex_before[-1]] == 2.0, "expected the Jan-3 GEX reading, not Jan-4's own same-day value"
    vxn_before = vxn.index[vxn.index < t]
    assert vxn.loc[vxn_before[-1]] == 10.0, "expected the Jan-2 VXN reading, the most recent strictly before Jan-4"
    print("Self-test passed.")


def main() -> None:
    _self_test()

    print("Loading GEX and VXN...")
    gex, vxn = load_gex(), load_vxn()

    print(f"\nLoading MNQ RTH bars, dev block {DEV_START} -> {DEV_END}...")
    panel = build_panel(gex, vxn, DEV_START, DEV_END)
    print(f"  n={len(panel)} paired dev-block days")

    print(f"\n{'='*70}\n1. RAW PREDICTOR CORRELATION -- GEX vs. VXN themselves\n{'='*70}")
    r_pred, p_pred = stats.pearsonr(panel["gex"], panel["vxn"])
    print(f"  Pearson r(gex, vxn) = {r_pred:+.4f}  p={p_pred:.4f}  n={len(panel)}")
    print(f"  {'HIGHLY correlated -- limited independent information' if abs(r_pred) > 0.6 else 'Not highly correlated -- plausibly independent information sources'}")

    print(f"\n{'='*70}\n2. JOINT MODEL -- GEX_z + VXN_z -> forward RTH range (dev block)\n{'='*70}")
    panel["gex_z"] = (panel["gex"] - panel["gex"].mean()) / panel["gex"].std()
    panel["vxn_z"] = (panel["vxn"] - panel["vxn"].mean()) / panel["vxn"].std()
    X = sm.add_constant(panel[["gex_z", "vxn_z"]])
    y = panel["mnq_range"]
    model = sm.OLS(y, X).fit()
    print(model.summary().tables[1])
    print(f"\n  R^2 = {model.rsquared:.4f}")
    print(f"  For comparison -- GEX alone: R^2={sm.OLS(y, sm.add_constant(panel[['gex_z']])).fit().rsquared:.4f}")
    print(f"  For comparison -- VXN alone: R^2={sm.OLS(y, sm.add_constant(panel[['vxn_z']])).fit().rsquared:.4f}")


if __name__ == "__main__":
    main()
