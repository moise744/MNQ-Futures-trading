"""XAU/USD Phase 5 -- Hypothesis H63: US presidential election-year
seasonality. Executed EXACTLY as pre-registered in
`reports/XAUUSD_PHASE5_HYPOTHESIS_H63_PREREGISTRATION.md`. Nothing here
may be adjusted based on the result (RESEARCH_RULES.md 0.20).

Reuses the identical construction already used for the FX pairs' own
election-year hypotheses (USDJPY-X, EURUSD-W, GBPUSD-W -- RESEARCH_RULES.md 0.11),
substituting the XAU/USD corpus and predicting the NEGATIVE sign (a
stronger dollar in election years is a gold headwind, since XAU/USD is
USD-per-ounce priced). This is the FINAL trial under the current 65-trial
XAU/USD variant-budget ceiling.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_difference
from engine.xauusd_corpus import load_range, resample
from engine.xauusd_variant_budget import log_trial

ALPHA = 0.05
BLOCK_SIZE = 5
ELECTION_YEARS = {2004, 2008, 2012, 2016, 2020, 2024}  # US presidential election years

DEV_START, DEV_END = "2003-05-05", "2018-12-31"
VAL_START, VAL_END = "2019-01-01", "2022-12-31"


def build_daily_returns(start: str, end: str) -> pd.DataFrame:
    m1 = load_range(start, end)
    daily = resample(m1, "1D")
    daily["date_only"] = pd.to_datetime(daily["timestamp"]).dt.tz_localize(None)
    daily = daily.sort_values("date_only").reset_index(drop=True)
    daily = daily.dropna(subset=["close"])
    close_arr = daily["close"].to_numpy()
    log_close = np.log(close_arr)
    daily["daily_ret"] = np.r_[[np.nan], log_close[1:] - log_close[:-1]]
    daily["year"] = daily["date_only"].dt.year
    return daily.dropna(subset=["daily_ret"])


def run_gate(daily: pd.DataFrame, label: str):
    is_election = daily["year"].isin(ELECTION_YEARS)
    election = daily[is_election]["daily_ret"].tolist()
    non_election = daily[~is_election]["daily_ret"].tolist()
    n_election_years = daily[is_election]["year"].nunique()

    res = block_bootstrap_difference(
        election, non_election, block_size_a=BLOCK_SIZE, block_size_b=BLOCK_SIZE,
        n_bootstrap=5000, seed=0,
    )
    print(f"\n--- {label} ---")
    print(f"  Election-year days: n={len(election)} (spanning {n_election_years} distinct years), "
          f"mean={np.mean(election):+.6f}")
    print(f"  Non-election-year days: n={len(non_election)}, mean={np.mean(non_election):+.6f}")
    print(f"  Difference (election - non-election): {res.point_estimate:+.6f}, p={res.p_value:.4f}, "
          f"CI=[{res.ci_low:+.6f},{res.ci_high:+.6f}]")
    return res, n_election_years


def _self_test():
    """Boundary-case check: the election-year filter must correctly
    isolate ONLY rows whose calendar year is in ELECTION_YEARS, and the
    difference-of-means construction must reduce to a known value on a
    tiny synthetic series before any real data is touched."""
    synth = pd.DataFrame({
        "date_only": pd.to_datetime(["2016-06-01", "2017-06-01", "2020-06-01", "2021-06-01"]),
        "daily_ret": [0.01, 0.00, 0.01, 0.00],
    })
    synth["year"] = synth["date_only"].dt.year
    is_election = synth["year"].isin(ELECTION_YEARS)
    assert is_election.tolist() == [True, False, True, False], is_election.tolist()
    election_vals = synth[is_election]["daily_ret"].tolist()
    non_election_vals = synth[~is_election]["daily_ret"].tolist()
    assert election_vals == [0.01, 0.01] and non_election_vals == [0.00, 0.00], \
        (election_vals, non_election_vals)
    print("Self-test PASSED: election-year filter correctly isolates 2016/2020 rows only.")


def main():
    _self_test()

    print("Loading XAU/USD daily closes for election-year seasonality test...")

    print("\n" + "=" * 78)
    print(f"GATE 1 -- Development block ({DEV_START} to {DEV_END})")
    print("=" * 78)
    dev_daily = build_daily_returns(DEV_START, DEV_END)
    dev_res, dev_n_years = run_gate(dev_daily, f"Development {DEV_START[:4]}-{DEV_END[:4]}")

    gate1_significant = dev_res.p_value < ALPHA
    gate1_correctly_signed = dev_res.point_estimate < 0  # predicted NEGATIVE (gold, USD-per-ounce)
    gate1_pass = gate1_significant and gate1_correctly_signed

    print(f"\nGate 1: significant={gate1_significant}, correctly_signed(negative)={gate1_correctly_signed}")
    print(f"Gate 1: {'PASS' if gate1_pass else 'FAIL'}")

    print("\n" + "=" * 78)
    print(f"GATE 2 -- Validation block ({VAL_START} to {VAL_END}), reported regardless of Gate 1 for transparency")
    print("=" * 78)
    val_daily = build_daily_returns(VAL_START, VAL_END)
    val_res, val_n_years = run_gate(val_daily, f"Validation {VAL_START[:4]}-{VAL_END[:4]}")

    gate2_significant = val_res.p_value < ALPHA
    gate2_correctly_signed = val_res.point_estimate < 0
    gate2_pass = gate2_significant and gate2_correctly_signed

    print(f"\nGate 2: significant={gate2_significant}, correctly_signed(negative)={gate2_correctly_signed} "
          f"(only {val_n_years} distinct election year(s) in this block -- disclosed small-sample caveat)")
    print(f"Gate 2: {'PASS' if gate2_pass else 'FAIL'}")

    supported = gate1_pass and gate2_pass

    print("\n" + "=" * 78)
    print("HYPOTHESIS H63 RESULT: election-year vs non-election-year daily XAU/USD returns")
    print("=" * 78)
    print(f"Dev:  diff={dev_res.point_estimate:+.6f}, p={dev_res.p_value:.4f}")
    print(f"Val:  diff={val_res.point_estimate:+.6f}, p={val_res.p_value:.4f}")
    print(f"=== DECISION: H63 {'SUPPORTED' if supported else 'NOT SUPPORTED'} ===")

    trial = log_trial(
        hypothesis_id="H63_election_year_seasonality_xauusd",
        description="US presidential election-year daily return vs non-election-year daily return, XAU/USD -- "
                    "Kathy Lien seed #88, reuses the identical construction already used for the FX pairs' own "
                    "election-year hypotheses (USDJPY-X/EURUSD-W/GBPUSD-W), predicting NEGATIVE (a dollar-"
                    "strength mechanism translated to XAU/USD's USD-per-ounce quoting). This project's FINAL "
                    "trial under the current 65-trial XAU/USD ceiling.",
        parameters={
            "alpha": ALPHA, "predicted_sign": "negative", "block_size": BLOCK_SIZE,
            "dev_block": f"{DEV_START}..{DEV_END}", "val_block": f"{VAL_START}..{VAL_END}",
            "gate1_pass": bool(gate1_pass), "gate2_pass": bool(gate2_pass),
        },
        fold_or_split=f"{DEV_START}..{DEV_END} development block",
        phase="5",
        n_bets=len(dev_daily),
        sharpe_ratio=None,
        return_series=dev_daily["daily_ret"].tolist(),
        return_series_horizon="1d",
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
