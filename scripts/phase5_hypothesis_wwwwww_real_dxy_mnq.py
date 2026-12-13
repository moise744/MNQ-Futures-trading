"""MNQ Phase 5 -- Hypothesis WWWWWW: the real, tradable ICE US Dollar
Index (DXY) same-day effect on MNQ -- a third construction-sensitivity
check on Hypothesis JJJ's own already-validated broad-dollar (DTWEXBGS)
finding, after Hypothesis RRRRR's own G10-only Fed sub-index (DTWEXAFEGS)
check. Reuses JJJ's/RRRRR's own exact machinery (RESEARCH_RULES.md 0.11) verbatim,
only the data source changes. Implements EXACTLY the frozen
pre-registration in `reports/PHASE5_HYPOTHESIS_WWWWWW_PREREGISTRATION.md`.
Nothing here may be adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.deflated_sharpe import sharpe_ratio
from engine.features.significance import block_bootstrap_correlation, block_bootstrap_mean
from engine.variant_budget import log_trial

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
VALID_START = date(2024, 1, 1)
VALID_END = date(2024, 12, 31)
MATERIALITY_FLOOR = 2.0
DXY_PATH = Path(__file__).resolve().parent.parent / "data" / "dxy" / "dxy_daily_full_history.csv"


def load_dollar() -> pd.Series:
    d = pd.read_csv(DXY_PATH, parse_dates=["date"])
    d = d.dropna(subset=["dxy_close"]).sort_values("date").drop_duplicates(subset="date")
    s = d.set_index("date")["dxy_close"]
    s.index = pd.to_datetime(s.index, utc=True).normalize()
    return s


def build_dataset(start: date, end: date) -> pd.DataFrame:
    minute = load_continuous_front_month(start=start, end=end, roll_adjust=True)
    daily = minute.resample("1D").agg({"close": "last"}).dropna().reset_index()
    daily.columns = ["date", "close"]
    if daily["date"].dt.tz is None:
        daily["date"] = daily["date"].dt.tz_localize("UTC")
    daily["date"] = daily["date"].dt.normalize()

    dollar = load_dollar()
    d_df = dollar.to_frame(name="dollar")
    d_df.index.name = None
    d_df["date"] = d_df.index

    merged = pd.merge(daily, d_df[["date", "dollar"]], on="date", how="inner").sort_values("date").reset_index(drop=True)
    merged["dollar_change"] = merged["dollar"].diff()
    merged["mnq_return"] = merged["close"].diff()
    return merged.dropna(subset=["dollar_change", "mnq_return"]).reset_index(drop=True)


def test_block(data: pd.DataFrame, label: str):
    print(f"\n{'='*70}\n{label} (n={len(data)})\n{'='*70}")
    corr = block_bootstrap_correlation(data["dollar_change"].tolist(), data["mnq_return"].tolist(),
                                        block_size=1, n_bootstrap=2000, seed=0)
    print(f"  r={corr.point_estimate:+.4f}  CI=[{corr.ci_low:+.4f},{corr.ci_high:+.4f}]  p={corr.p_value:.4f}")
    trade_side = -np.sign(data["dollar_change"])
    signed = trade_side * data["mnq_return"]
    gate2 = block_bootstrap_mean(signed.tolist(), block_size=1, n_bootstrap=2000, seed=0)
    sr = sharpe_ratio(signed.tolist())
    print(f"  mean edge (-sign(dollar_change) direction)={gate2.point_estimate:+.4f} pts  p={gate2.p_value:.4f}  "
          f"Sharpe={sr:+.4f}  vs floor {MATERIALITY_FLOOR}: {'CLEARS' if gate2.point_estimate > MATERIALITY_FLOOR else 'short'}")
    return corr, gate2, signed


def _self_test():
    """Confirm the real-DXY CSV loads correctly (not accidentally loading
    a wildly different-scaled series, e.g. the Fed's own DTWEXBGS/
    DTWEXAFEGS, whose own index level is on a different base-year scale)."""
    s = load_dollar()
    assert len(s) > 1000, f"unexpectedly short DXY series: {len(s)}"
    assert s.index.tz is not None, "expected tz-aware index"
    # The real ICE DXY has traded roughly in the 70-115 range across its own full history --
    # a value outside this bounds the wrong data source being loaded.
    assert 60 < s.iloc[0] < 130, f"implausible DXY value: {s.iloc[0]}"
    print(f"Self-test passed: loaded {len(s)} real DXY observations, first value={s.iloc[0]:.4f} "
          f"(plausible ICE DXY range, not a Fed academic index on a different scale).")


def main():
    _self_test()

    print(f"DEV BLOCK: {DEV_START} -> {DEV_END}")
    dev = build_dataset(DEV_START, DEV_END)
    dev_corr, dev_gate2, dev_signed = test_block(dev, "GATE 1/2 -- DEV BLOCK")

    gate1_pass = dev_corr.significant_at_05 and dev_corr.point_estimate < 0
    gate2_pass = dev_gate2.point_estimate > MATERIALITY_FLOOR
    print(f"\nGate 1 (dev correlation, predicted NEGATIVE): {'PASS' if gate1_pass else 'FAIL'}")
    print(f"Gate 2 (dev cost floor): {'PASS' if gate2_pass else 'FAIL'}")

    valid_signed = None
    gate3_pass = False
    if gate1_pass and gate2_pass:
        print("\nDev gates passed -- proceeding to Gate 3 (validation block)")
        validation = build_dataset(VALID_START, VALID_END)
        valid_corr, valid_gate2, valid_signed = test_block(validation, "GATE 3 -- VALIDATION BLOCK (2024, untouched)")
        gate3_pass = valid_corr.significant_at_05 and valid_corr.point_estimate < 0
        print(f"\nGate 3 (validation correlation, predicted NEGATIVE): {'PASS' if gate3_pass else 'FAIL'}")
    else:
        print("\nDev gates FAILED -- per pre-registration, validation block is not touched.")

    decision = "SUPPORTED" if (gate1_pass and gate2_pass and gate3_pass) else "NOT SUPPORTED"
    print(f"\n{'='*70}\nDECISION: {decision}\n{'='*70}")

    logged_series = valid_signed.tolist() if valid_signed is not None else dev_signed.tolist()
    log_trial(
        hypothesis_id="WWWWWW_real_dxy_mnq",
        description="Real, tradable ICE US Dollar Index (DXY) same-day effect on MNQ -- a third "
                    "construction-sensitivity check on Hypothesis JJJ's own already-validated broad "
                    "DTWEXBGS finding (after Hypothesis RRRRR's own DTWEXAFEGS check), using the actual "
                    "market-traded index. Predicted NEGATIVE correlation, identical mechanism to JJJ/RRRRR.",
        parameters={"dev_start": str(DEV_START), "dev_end": str(DEV_END), "valid_start": str(VALID_START),
                    "valid_end": str(VALID_END), "gate1_passed": bool(gate1_pass), "gate2_passed": bool(gate2_pass),
                    "gate3_passed": bool(gate3_pass)},
        fold_or_split="dev_2020_2023_then_validation_2024",
        phase="5",
        n_bets=len(dev) if valid_signed is None else len(dev) + len(valid_signed),
        sharpe_ratio=None,
        return_series=logged_series,
        return_series_horizon="1_day",
    )
    print("\nTrial logged to reports/variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
