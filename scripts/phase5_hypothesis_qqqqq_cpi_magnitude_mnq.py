"""Phase 5 -- Hypothesis QQQQQ: CPI release-day volatility impact on MNQ
-- does a CPI release day carry a larger |2-day reaction| than an ordinary
(non-event) trading day? Reuses Hypothesis PPPPP's own exact machinery
(RESEARCH_RULES.md 0.11), only the input date set differs (CPI instead of NFP).
Implements EXACTLY the frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_QQQQQ_PREREGISTRATION.md`. Nothing here may be
adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd

from engine.variant_budget import log_trial
from scripts.phase5_hypothesis_ppppp_nfp_magnitude_mnq import (
    build_daily_open_close, build_reactions, run_gate,
)
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

CPI_PATH = "data/external_macro/cpi_release_dates.csv"
DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
VALID_START = date(2024, 1, 1)
VALID_END = date(2024, 12, 31)
ALPHA = 0.05


def _self_test():
    # Lightweight confirmation that the CPI-date-set substitution correctly
    # tags Group A/B -- the underlying reaction/gate machinery itself is
    # already verified by PPPPP's own self-test, not re-derived here.
    daily = pd.DataFrame({
        "rth_open": [100.0, 101.0, 99.0, 103.0, 104.0],
        "rth_close": [101.0, 99.0, 103.0, 104.0, 106.0],
    }, index=pd.to_datetime(["2023-01-02", "2023-01-03", "2023-01-04", "2023-01-05", "2023-01-06"]))
    cpi_dates = {date(2023, 1, 4)}
    reactions = build_reactions(daily, cpi_dates)
    cpi_row = reactions[reactions["date"] == pd.Timestamp("2023-01-04")]
    assert len(cpi_row) == 1 and cpi_row.iloc[0]["is_nfp"] == True, reactions
    other_row = reactions[reactions["date"] == pd.Timestamp("2023-01-02")]
    assert other_row.iloc[0]["is_nfp"] == False, reactions

    print("Self-tests passed (CPI date-set substitution confirmed; reaction/gate machinery reused from "
          "PPPPP's own already-verified self-test).")


def main():
    _self_test()

    print(f"\nLoading MNQ 1-minute continuous front-month, {DEV_START} -> {VALID_END} (RTH-only)...")
    rth = build_rth_bars(DEV_START, VALID_END)
    daily = build_daily_open_close(rth)

    cpi_raw = pd.read_csv(CPI_PATH, parse_dates=["release_date"])
    cpi_dates = set(cpi_raw["release_date"].dt.date)

    reactions = build_reactions(daily, cpi_dates)

    dev_reactions = reactions[(reactions["date"] >= pd.Timestamp(DEV_START)) &
                               (reactions["date"] <= pd.Timestamp(DEV_END))]
    valid_reactions = reactions[(reactions["date"] >= pd.Timestamp(VALID_START)) &
                                 (reactions["date"] <= pd.Timestamp(VALID_END))]

    dev_result = run_gate(dev_reactions, "GATE 1 -- DEV BLOCK (2020-2023)")
    gate1_pass = dev_result is not None and dev_result["gate_pass"]
    print(f"\nGate 1 (dev, CPI>ordinary AND p<{ALPHA}): {'PASS' if gate1_pass else 'FAIL'}")

    valid_result = None
    gate2_pass = False
    if gate1_pass:
        valid_result = run_gate(valid_reactions, "GATE 2 -- VALIDATION BLOCK (2024)")
        gate2_pass = valid_result is not None and valid_result["gate_pass"]
        print(f"\nGate 2 (validation, CPI>ordinary AND p<{ALPHA}): {'PASS' if gate2_pass else 'FAIL'}")
    else:
        print("\nGate 1 FAILED -- per pre-registration, validation block is not touched.")

    decision = "SUPPORTED" if (gate1_pass and gate2_pass) else "NOT SUPPORTED"
    print(f"\n{'='*70}\nDECISION: {decision}\n{'='*70}")

    logged_series = (valid_result["series"] if valid_result else
                      (dev_result["series"] if dev_result else [0.0, 0.0, 0.0]))
    n_bets = (dev_result["n_nfp"] + dev_result["n_ordinary"] if dev_result else 0) + \
             (valid_result["n_nfp"] + valid_result["n_ordinary"] if valid_result else 0)

    log_trial(
        hypothesis_id="H_QQQQQ_cpi_magnitude_mnq",
        description="CPI release-day |2-day reaction| magnitude vs. ordinary (non-CPI) days on MNQ -- the "
                    "third and final leg of this session's own scheduled-macro-event-magnitude family (after "
                    "IIIII/FOMC and PPPPP/NFP, both NOT SUPPORTED). Reuses PPPPP's own exact machinery "
                    "(RESEARCH_RULES.md 0.11), only the date set differs. Genuinely distinct from Hypothesis Z (a "
                    "narrow pre/post-CPI intraday volatility-spike test). Particularly motivated by the FX & "
                    "XAU/USD track's own strongest-ever pooled result using this identical construction on CPI.",
        parameters={"alpha": ALPHA, "block_size": 5},
        fold_or_split="dev_2020_2023_then_validation_2024",
        phase="5",
        n_bets=n_bets,
        sharpe_ratio=None,
        return_series=logged_series if logged_series else [0.0, 0.0, 0.0],
        return_series_horizon="abs_2day_reaction",
    )
    print("\nTrial logged to reports/variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
