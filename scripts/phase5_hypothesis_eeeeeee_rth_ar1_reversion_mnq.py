"""Phase 5 -- Hypothesis EEEEEEE: RTH-only day-to-day return
autocorrelation (mean reversion). Implements EXACTLY the frozen
pre-registration in
`reports/PHASE5_HYPOTHESIS_EEEEEEE_PREREGISTRATION.md`. Nothing here may
be adjusted based on the validation-block result (RESEARCH_RULES.md 0.20).

Reuses `build_rth_bars` and `build_daily_close_vs_vwap` verbatim
(RESEARCH_RULES.md 0.11) -- the latter already computes `rth_move` per day as
part of its own construction.
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd

from engine.features.significance import block_bootstrap_correlation
from engine.variant_budget import log_trial
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.prior_day_vwap_close_direction_evidence_gathering import build_daily_close_vs_vwap

DEV_START, DEV_END = date(2020, 1, 1), date(2023, 12, 31)
VALID_START, VALID_END = date(2024, 1, 1), date(2024, 12, 31)
BLOCK_SIZE = 5


def build_ar1_panel(daily: pd.DataFrame) -> pd.DataFrame:
    """Lag rth_move by exactly one trading day -- predictor known well
    before today's own RTH open, target is today's own rth_move."""
    daily = daily.sort_values("date").reset_index(drop=True)
    daily["prior_rth_move"] = daily["rth_move"].shift(1)
    panel = daily.dropna(subset=["prior_rth_move"]).reset_index(drop=True)
    return panel[["date", "prior_rth_move", "rth_move"]]


def _self_test():
    """Boundary-case check: the lag must pair yesterday's own rth_move
    with today's own rth_move, never a same-day or two-day-lagged value,
    verified on a small synthetic series before any real data is touched."""
    synth = pd.DataFrame({
        "date": [date(2023, 1, 2), date(2023, 1, 3), date(2023, 1, 4)],
        "rth_move": [5.0, -3.0, 2.0],
    })
    panel = build_ar1_panel(synth)
    assert len(panel) == 2, panel  # first day has no prior lag, correctly dropped
    row0 = panel.iloc[0]
    assert row0["date"] == date(2023, 1, 3) and row0["prior_rth_move"] == 5.0 and row0["rth_move"] == -3.0, row0
    row1 = panel.iloc[1]
    assert row1["date"] == date(2023, 1, 4) and row1["prior_rth_move"] == -3.0 and row1["rth_move"] == 2.0, row1
    print("Self-test PASSED: one-day lag correctly pairs yesterday's own rth_move with today's own rth_move.")


def run_gate(start: date, end: date, label: str):
    rth = build_rth_bars(start, end)
    daily = build_daily_close_vs_vwap(rth)
    panel = build_ar1_panel(daily)
    result = block_bootstrap_correlation(
        panel["prior_rth_move"].tolist(), panel["rth_move"].tolist(), block_size=BLOCK_SIZE,
    )
    passed = (result.point_estimate < 0) and (result.p_value < 0.05)
    print(f"\n--- {label} ---")
    print(f"  n = {len(panel)}")
    print(f"  r={result.point_estimate:+.4f}  p={result.p_value:.4f}  CI=[{result.ci_low:+.4f},{result.ci_high:+.4f}]")
    print(f"  Gate (r<0 AND p<0.05): {'PASS' if passed else 'FAIL'}")
    return panel, result, passed


def main():
    _self_test()

    print(f"\n{'='*90}\nGATE 1 -- DEV BLOCK ({DEV_START} to {DEV_END}, already observed during Discovery "
          f"per WWWWW's own pre-registration -- RESEARCH_RULES.md 0.20)\n{'='*90}")
    dev_panel, dev_result, gate1_pass = run_gate(DEV_START, DEV_END, "Gate 1 (dev)")

    valid_panel, valid_result, gate2_pass = None, None, False
    if gate1_pass:
        print(f"\n{'='*90}\nGATE 2 -- VALIDATION BLOCK ({VALID_START} to {VALID_END}, genuinely blind)\n{'='*90}")
        valid_panel, valid_result, gate2_pass = run_gate(VALID_START, VALID_END, "Gate 2 (validation)")
    else:
        print("\nGate 1 FAILED -- per pre-registration, validation block is not touched.")

    overall = gate1_pass and gate2_pass
    print(f"\n{'='*90}\nDECISION: EEEEEEE {'SUPPORTED' if overall else 'NOT SUPPORTED'}\n{'='*90}")

    return_series = dev_panel["rth_move"].tolist()
    n_bets = len(dev_panel)
    if valid_panel is not None:
        return_series += valid_panel["rth_move"].tolist()
        n_bets += len(valid_panel)

    trial = log_trial(
        hypothesis_id="EEEEEEE_rth_ar1_reversion_mnq",
        description=(
            "RTH-only day-to-day return autocorrelation (yesterday's own RTH close-open move predicts "
            "today's own RTH close-open move, mean reversion) -- sourced from academic overnight/intraday "
            "return-decomposition literature (Lou, Polk & Skouras 2019), and from an already-disclosed "
            "Discovery-phase observation in Hypothesis WWWWW's own pre-registration (r=-0.0645, p=0.0387 dev, "
            "via plain Pearson correlation) that this exact construction had never itself been formally "
            "pre-registered as its own hypothesis. Genuinely distinct from WWWWW (VWAP-relative predictor, "
            "shown to dominate this simpler AR1 pattern in a joint regression but itself NOT SUPPORTED on "
            "validation), H_NN (raw close-to-close gap, includes overnight), and the already-closed "
            "overnight-return-to-intraday-return reversal check (a different predictor pairing entirely)."
        ),
        parameters={
            "block_size": BLOCK_SIZE, "predicted_sign": "negative",
            "gate1_pass": bool(gate1_pass), "gate2_pass": bool(gate2_pass),
        },
        fold_or_split="dev_2020_2023_then_validation_2024",
        phase="5",
        n_bets=n_bets,
        sharpe_ratio=None,
        return_series=return_series,
        return_series_horizon="1d_rth_only",
    )
    print(f"\nLogged as trial_id={trial.trial_id} to reports/variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
