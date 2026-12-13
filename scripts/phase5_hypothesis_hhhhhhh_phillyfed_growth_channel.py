"""Phase 5 -- Hypothesis HHHHHHH: Philadelphia Fed Manufacturing Index
(General Activity diffusion index) -- growth channel on MNQ, a genuinely
new data source and predictor for this project. Implements EXACTLY the
frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_HHHHHHH_PREREGISTRATION.md`. Nothing here may
be adjusted based on the result (RESEARCH_RULES.md 0.20).

Mirrors Hypothesis MMMMM's (CFNAI) own exact methodology for direct
comparability (RESEARCH_RULES.md 0.11).
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
from scipy import stats

from engine.variant_budget import log_trial
from scripts.phase5_hypothesis_mmmmm_cfnai_growth_channel import build_monthly_closes
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

PHILLYFED_PATH = "data/external_macro/fred_phillyfed_manufacturing.csv"
DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
VALID_START = date(2024, 1, 1)
VALID_END = date(2024, 12, 31)
ALPHA = 0.05


def build_panel(phillyfed: pd.DataFrame, monthly_close: pd.Series) -> pd.DataFrame:
    """One row per calendar month m: Philly Fed index level for month m,
    MNQ log return realized during month m+1 -- Philly Fed's own reading
    for month m is released during month m itself (early-to-mid month),
    well before month m+1 begins, so no lookahead."""
    c = phillyfed.copy()
    c["month"] = pd.to_datetime(c["observation_date"]).dt.to_period("M")
    mc = monthly_close.copy()
    mc.index = mc.index.to_period("M")

    rows = []
    month_to_close = {m: v for m, v in mc.items()}
    for _, row in c.iterrows():
        m = row["month"]
        next_m = m + 1
        if m not in month_to_close or next_m not in month_to_close:
            continue
        fwd_ret = np.log(month_to_close[next_m]) - np.log(month_to_close[m])
        rows.append({"month": m, "phillyfed_level": row["GACDFSA066MSFRBPHI"], "fwd_ret": fwd_ret})
    return pd.DataFrame(rows)


def run_gate(panel: pd.DataFrame, label: str):
    print(f"\n{'='*70}\n{label}\n{'='*70}")
    print(f"  n = {len(panel)}")
    if len(panel) < 5:
        print("  Too few observations to test meaningfully.")
        return None
    r, p_two = stats.pearsonr(panel["phillyfed_level"], panel["fwd_ret"])
    p_one = p_two / 2 if r > 0 else 1 - p_two / 2
    print(f"  r={r:+.4f}  p(one-tailed, positive)={p_one:.4f}")
    gate_pass = r > 0 and p_one < ALPHA
    print(f"  Gate: {'PASS' if gate_pass else 'FAIL'}")
    return {"gate_pass": gate_pass, "r": r, "p": p_one, "n": len(panel), "series": panel["fwd_ret"].tolist()}


def _self_test():
    """Boundary-case check: (a) fwd_ret alignment uses month m's Philly
    Fed reading vs. month m+1's realized return, never the same month's
    own contemporaneous return; (b) a synthetic positively-correlated
    series is detected as significant."""
    rth = pd.DataFrame({
        "trading_date": [date(2023, 1, 3), date(2023, 1, 31), date(2023, 2, 1), date(2023, 2, 28)],
        "close": [100.0, 110.0, 111.0, 121.0],
    })
    mc = build_monthly_closes(rth)
    pf = pd.DataFrame({"observation_date": [date(2023, 1, 1)], "GACDFSA066MSFRBPHI": [15.0]})
    panel = build_panel(pf, mc)
    assert len(panel) == 1, panel
    expected = np.log(121.0) - np.log(110.0)
    assert abs(panel.iloc[0]["fwd_ret"] - expected) < 1e-9, panel

    rng = np.random.default_rng(0)
    x = rng.normal(size=200)
    y = 0.6 * x + rng.normal(scale=0.3, size=200)
    synth = pd.DataFrame({"phillyfed_level": x, "fwd_ret": y})
    res = run_gate(synth, "SELF-TEST: synthetic positive correlation")
    assert res is not None and res["gate_pass"], res
    print("\nSelf-tests passed.")


def main():
    _self_test()

    print(f"\nLoading MNQ 1-minute continuous front-month, {DEV_START} -> {VALID_END} (RTH-only)...")
    rth = build_rth_bars(DEV_START, VALID_END)
    monthly_close = build_monthly_closes(rth)

    phillyfed_raw = pd.read_csv(PHILLYFED_PATH, parse_dates=["observation_date"])
    phillyfed_raw["observation_date"] = phillyfed_raw["observation_date"].dt.date

    panel = build_panel(phillyfed_raw, monthly_close)
    panel["month_ts"] = panel["month"].dt.to_timestamp()

    dev_panel = panel[(panel["month_ts"] >= pd.Timestamp(DEV_START)) & (panel["month_ts"] <= pd.Timestamp(DEV_END))]
    valid_panel = panel[(panel["month_ts"] >= pd.Timestamp(VALID_START)) & (panel["month_ts"] <= pd.Timestamp(VALID_END))]

    dev_result = run_gate(dev_panel, "GATE 1 -- DEV BLOCK (2020-2023)")
    gate1_pass = dev_result is not None and dev_result["gate_pass"]
    print(f"\nGate 1 (dev, r>0 AND p<{ALPHA}): {'PASS' if gate1_pass else 'FAIL'}")

    valid_result = None
    gate2_pass = False
    if gate1_pass:
        valid_result = run_gate(valid_panel, "GATE 2 -- VALIDATION BLOCK (2024)")
        gate2_pass = valid_result is not None and valid_result["gate_pass"]
        print(f"\nGate 2 (validation, r>0 AND p<{ALPHA}): {'PASS' if gate2_pass else 'FAIL'}")
    else:
        print("\nGate 1 FAILED -- per pre-registration, validation block is not touched.")

    decision = "SUPPORTED" if (gate1_pass and gate2_pass) else "NOT SUPPORTED"
    print(f"\n{'='*70}\nDECISION: HHHHHHH {decision}\n{'='*70}")

    logged_series = (valid_result["series"] if valid_result else (dev_result["series"] if dev_result else [0.0, 0.0, 0.0]))
    n_bets = (dev_result["n"] if dev_result else 0) + (valid_result["n"] if valid_result else 0)

    log_trial(
        hypothesis_id="H_HHHHHHH_phillyfed_growth_channel_mnq",
        description="Philadelphia Fed Manufacturing Business Outlook Survey (General Activity diffusion "
                    "index), month m, vs. MNQ's own forward monthly log return, month m+1 -- growth/earnings "
                    "channel (predicted positive), mirrors Hypothesis MMMMM's (CFNAI) own methodology. A "
                    "genuinely new data source (freely-published regional Fed manufacturing survey, a "
                    "substitute for the paywalled/licensed national ISM Manufacturing PMI) and predictor for "
                    "this project.",
        parameters={"alpha": ALPHA},
        fold_or_split="dev_2020_2023_then_validation_2024",
        phase="5",
        n_bets=n_bets,
        sharpe_ratio=None,
        return_series=logged_series if logged_series else [0.0, 0.0, 0.0],
        return_series_horizon="monthly_return",
    )
    print("\nTrial logged to reports/variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
