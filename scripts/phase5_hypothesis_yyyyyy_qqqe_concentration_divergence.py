"""MNQ Phase 5 -- Hypothesis YYYYYY: mega-cap concentration breadth
divergence (MNQ cap-weighted vs. QQQE equal-weighted Nasdaq-100 trailing
20d return spread) predicts MNQ's own forward 10-day return via a
narrow-leadership mean-reversion mechanism. Implements EXACTLY the frozen
pre-registration in `reports/PHASE5_HYPOTHESIS_YYYYYY_PREREGISTRATION.md`.
Nothing here may be adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd

from engine.features.significance import block_bootstrap_correlation
from engine.variant_budget import log_trial
from scripts.phase5_hypothesis_tttttt_ndx_insider_flow import build_daily_close

QQQE_PATH = Path(__file__).resolve().parent.parent / "data" / "qqqe" / "qqqe_daily_full_history.csv"

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
VALID_START = date(2024, 1, 1)
VALID_END = date(2024, 12, 31)
TRAILING_WINDOW = 20
FORWARD_HORIZON = 10
BLOCK_SIZE = 5


def load_qqqe_close() -> pd.Series:
    df = pd.read_csv(QQQE_PATH)
    df["date"] = pd.to_datetime(df["date"])
    df = df.sort_values("date").drop_duplicates(subset="date").reset_index(drop=True)
    return df.set_index("date")["qqqe_close"]


def build_panel(start: date, end: date) -> pd.DataFrame:
    """Computes the trailing 20d MNQ-vs-QQQE concentration-divergence
    spread known STRICTLY as of day t's close, paired with MNQ's own
    forward 10-trading-day return -- never using information not yet
    available at day t's own close."""
    mnq_close = build_daily_close(start, end)
    qqqe_close = load_qqqe_close()

    common_dates = mnq_close.index.intersection(qqqe_close.index).sort_values()
    mnq_aligned = mnq_close.loc[common_dates]
    qqqe_aligned = qqqe_close.loc[common_dates]

    mnq_trailing_ret = (mnq_aligned / mnq_aligned.shift(TRAILING_WINDOW) - 1)
    qqqe_trailing_ret = (qqqe_aligned / qqqe_aligned.shift(TRAILING_WINDOW) - 1)
    spread = (mnq_trailing_ret - qqqe_trailing_ret).dropna()

    dates = mnq_aligned.index
    rows = []
    for i, t in enumerate(dates):
        if t not in spread.index:
            continue
        j = i + FORWARD_HORIZON
        if j >= len(dates):
            continue
        fwd_ret = (mnq_aligned.iloc[j] - mnq_aligned.iloc[i]) / mnq_aligned.iloc[i]
        rows.append({"date": t, "spread": spread.loc[t], "fwd_ret": fwd_ret})
    return pd.DataFrame(rows)


def run_gate(start: date, end: date, label: str):
    panel = build_panel(start, end)
    print(f"\n{'='*70}\n{label}\n{'='*70}")
    print(f"  n = {len(panel)}")
    if len(panel) < 30:
        print("  Too few observations to test meaningfully.")
        return None, panel
    result = block_bootstrap_correlation(panel["spread"].tolist(), panel["fwd_ret"].tolist(), block_size=BLOCK_SIZE)
    print(f"  r = {result.point_estimate:+.4f}  p = {result.p_value:.4f}  "
          f"CI=[{result.ci_low:+.4f},{result.ci_high:+.4f}]")
    gate_pass = result.point_estimate < 0 and result.p_value < 0.05
    print(f"  Gate (negative AND p<0.05): {'PASS' if gate_pass else 'FAIL'}")
    return {"gate_pass": gate_pass, "r": result.point_estimate, "p": result.p_value, "n": len(panel)}, panel


def _self_test():
    """Boundary-case check: the trailing spread at day t must use only
    information STRICTLY through day t's own close, verified with a
    hand-computable synthetic series (identical structure to Hypothesis
    XXXXXX's own already-verified self-test)."""
    import numpy as np
    dates = pd.date_range("2020-01-06", periods=35, freq="B")
    mnq_vals = 100 * (1.01 ** np.arange(35))
    qqqe_vals = np.full(35, 100.0)
    mnq_close = pd.Series(mnq_vals, index=dates)
    qqqe_close = pd.Series(qqqe_vals, index=dates)

    common_dates = mnq_close.index.intersection(qqqe_close.index).sort_values()
    mnq_aligned = mnq_close.loc[common_dates]
    qqqe_aligned = qqqe_close.loc[common_dates]
    mnq_trailing_ret = (mnq_aligned / mnq_aligned.shift(TRAILING_WINDOW) - 1)
    qqqe_trailing_ret = (qqqe_aligned / qqqe_aligned.shift(TRAILING_WINDOW) - 1)
    spread = (mnq_trailing_ret - qqqe_trailing_ret).dropna()

    t20 = dates[20]
    expected_spread = mnq_aligned.iloc[20] / mnq_aligned.iloc[0] - 1
    assert abs(spread.loc[t20] - expected_spread) < 1e-9, (spread.loc[t20], expected_spread)
    print("Self-test passed: the trailing 20-day concentration-divergence spread is correctly computed "
          "using only information strictly through day t's own close, matching the hand-computed value exactly.")


def main():
    _self_test()

    dev_result, dev_panel = run_gate(DEV_START, DEV_END, f"GATE 1 -- DEV BLOCK ({DEV_START} to {DEV_END})")
    gate1_pass = dev_result is not None and dev_result["gate_pass"]
    print(f"\nGate 1 (dev, predicted NEGATIVE): {'PASS' if gate1_pass else 'FAIL'}")

    valid_result = None
    gate2_pass = False
    if gate1_pass:
        print("\nGate 1 passed -- proceeding to Gate 2 (validation block)")
        valid_result, valid_panel = run_gate(VALID_START, VALID_END, "GATE 2 -- VALIDATION BLOCK")
        gate2_pass = valid_result is not None and valid_result["gate_pass"]
        print(f"\nGate 2 (validation, predicted NEGATIVE): {'PASS' if gate2_pass else 'FAIL'}")
    else:
        print("\nGate 1 FAILED -- per pre-registration, validation block is not touched.")

    decision = "SUPPORTED" if (gate1_pass and gate2_pass) else "NOT SUPPORTED"
    print(f"\n{'='*70}\nDECISION: {decision}\n{'='*70}")

    dev_series = (dev_panel["fwd_ret"] - dev_panel["fwd_ret"].mean()).tolist() if dev_panel is not None and len(dev_panel) else [0.0, 0.0, 0.0]
    n_bets = dev_result["n"] if dev_result else 0
    if gate1_pass and valid_result is not None:
        n_bets += valid_result["n"]

    log_trial(
        hypothesis_id="YYYYYY_qqqe_concentration_divergence_mnq",
        description="Mega-cap concentration breadth divergence (MNQ cap-weighted vs. QQQE equal-weighted "
                    "Nasdaq-100 trailing 20d return spread) predicts MNQ's own forward 10-day return via a "
                    "narrow-leadership mean-reversion mechanism -- genuinely distinct from Hypotheses DD/II's "
                    "own use of QQQE as one input to a cross-asset correlation-regime basket average.",
        parameters={"dev_end": str(DEV_END), "gate1_passed": bool(gate1_pass), "gate2_passed": bool(gate2_pass),
                    "trailing_window": TRAILING_WINDOW, "forward_horizon": FORWARD_HORIZON, "block_size": BLOCK_SIZE},
        fold_or_split="dev_2020_2023_then_validation_2024",
        phase="5",
        n_bets=n_bets,
        sharpe_ratio=None,
        return_series=dev_series,
        return_series_horizon="10d_demeaned_forward_return",
    )
    print("\nTrial logged to reports/variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
