"""Phase 5 -- Hypothesis MMMMM: Chicago Fed National Activity Index (CFNAI)
-- growth/earnings channel on MNQ, a genuinely new predictor for this
instrument (already owned, built for the FX & XAU/USD track, never tested
against MNQ). Implements EXACTLY the frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_MMMMM_PREREGISTRATION.md`. Nothing here may be
adjusted based on the result (RESEARCH_RULES.md 0.20).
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
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

CFNAI_PATH = "data/external_macro/fred_cfnai.csv"
DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
VALID_START = date(2024, 1, 1)
VALID_END = date(2024, 12, 31)
ALPHA = 0.05


def build_monthly_closes(rth: pd.DataFrame) -> pd.Series:
    """One close per calendar month: the RTH close of the last trading day
    in that month, built from actual trading days present in rth (so
    weekends/holidays are never a concern -- there simply is no row for
    them)."""
    daily_close = rth.groupby("trading_date")["close"].last()
    daily_close.index = pd.to_datetime(daily_close.index)
    monthly = daily_close.resample("MS").last()
    # resample("MS") labels each month by its OWN start; relabel to reflect
    # the calendar month whose LAST trading day the value actually is
    # (equivalent info, just a clearer index for the join below).
    return monthly


def build_panel(cfnai: pd.DataFrame, monthly_close: pd.Series) -> pd.DataFrame:
    """One row per calendar month m: CFNAI level for month m, MNQ log return
    realized during month m+1 (the next calendar month with an available
    close) -- CFNAI[m] is known well before month m+1 begins (3-4 week
    release lag), so no lookahead."""
    c = cfnai.copy()
    c["month"] = pd.to_datetime(c["observation_date"]).dt.to_period("M")
    mc = monthly_close.copy()
    mc.index = mc.index.to_period("M")

    rows = []
    months_sorted = sorted(mc.index)
    month_to_close = {m: v for m, v in mc.items()}
    for _, row in c.iterrows():
        m = row["month"]
        next_m = m + 1
        if m not in month_to_close or next_m not in month_to_close:
            continue
        fwd_ret = np.log(month_to_close[next_m]) - np.log(month_to_close[m])
        rows.append({"month": m, "cfnai_level": row["CFNAI"], "fwd_ret": fwd_ret})
    return pd.DataFrame(rows)


def run_gate(panel: pd.DataFrame, label: str):
    print(f"\n{'='*70}\n{label}\n{'='*70}")
    print(f"  n = {len(panel)}")
    if len(panel) < 5:
        print("  Too few observations to test meaningfully.")
        return None
    r, p_two = stats.pearsonr(panel["cfnai_level"], panel["fwd_ret"])
    p_one = p_two / 2 if r > 0 else 1 - p_two / 2
    print(f"  r={r:+.4f}  p(one-tailed, positive)={p_one:.4f}")
    gate_pass = r > 0 and p_one < ALPHA
    print(f"  Gate: {'PASS' if gate_pass else 'FAIL'}")
    return {"gate_pass": gate_pass, "r": r, "p": p_one, "n": len(panel),
            "series": panel["fwd_ret"].tolist()}


def _self_test():
    # (a) monthly close correctly picks the LAST trading day's close per
    # calendar month, and (b) fwd_ret alignment uses month m's CFNAI vs
    # month m+1's realized return, not m's own contemporaneous return.
    rth = pd.DataFrame({
        "trading_date": [date(2023, 1, 3), date(2023, 1, 31),
                          date(2023, 2, 1), date(2023, 2, 28)],
        "close": [100.0, 110.0, 111.0, 121.0],
    })
    mc = build_monthly_closes(rth)
    assert abs(mc.iloc[0] - 110.0) < 1e-9, mc  # Jan's own last close
    assert abs(mc.iloc[1] - 121.0) < 1e-9, mc  # Feb's own last close

    cfnai = pd.DataFrame({
        "observation_date": [date(2023, 1, 1)],
        "CFNAI": [0.5],
    })
    panel = build_panel(cfnai, mc)
    assert len(panel) == 1, panel
    expected = np.log(121.0) - np.log(110.0)  # Feb return, following Jan's CFNAI
    assert abs(panel.iloc[0]["fwd_ret"] - expected) < 1e-9, panel

    # (c) a synthetic positively-correlated series is detected as significant.
    rng = np.random.default_rng(0)
    x = rng.normal(size=200)
    y = 0.6 * x + rng.normal(scale=0.3, size=200)
    synth = pd.DataFrame({"cfnai_level": x, "fwd_ret": y})
    res = run_gate(synth, "SELF-TEST: synthetic positive correlation")
    assert res is not None and res["gate_pass"], res

    print("\nSelf-tests passed.")


def main():
    _self_test()

    print(f"\nLoading MNQ 1-minute continuous front-month, {DEV_START} -> {VALID_END} (RTH-only)...")
    rth = build_rth_bars(DEV_START, VALID_END)
    monthly_close = build_monthly_closes(rth)

    cfnai_raw = pd.read_csv(CFNAI_PATH, parse_dates=["observation_date"])
    cfnai_raw["observation_date"] = cfnai_raw["observation_date"].dt.date

    panel = build_panel(cfnai_raw, monthly_close)
    panel["month_ts"] = panel["month"].dt.to_timestamp()

    dev_panel = panel[(panel["month_ts"] >= pd.Timestamp(DEV_START)) &
                       (panel["month_ts"] <= pd.Timestamp(DEV_END))]
    valid_panel = panel[(panel["month_ts"] >= pd.Timestamp(VALID_START)) &
                         (panel["month_ts"] <= pd.Timestamp(VALID_END))]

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
    print(f"\n{'='*70}\nDECISION: {decision}\n{'='*70}")

    logged_series = (valid_result["series"] if valid_result else
                      (dev_result["series"] if dev_result else [0.0, 0.0, 0.0]))
    n_bets = (dev_result["n"] if dev_result else 0) + (valid_result["n"] if valid_result else 0)

    log_trial(
        hypothesis_id="H_MMMMM_cfnai_growth_channel_mnq",
        description="CFNAI (Chicago Fed National Activity Index) level, month m, vs. MNQ's own forward "
                    "monthly log return, month m+1 -- testing the GROWTH/EARNINGS channel (predicted "
                    "positive), explicitly distinguished from the discount-rate channel already tested and "
                    "closed on MNQ (FFF/GGG/HHH/OOO/PPP family). Data reused from the FX & XAU/USD track "
                    "(RESEARCH_RULES.md 0.11), never previously tested against MNQ.",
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
