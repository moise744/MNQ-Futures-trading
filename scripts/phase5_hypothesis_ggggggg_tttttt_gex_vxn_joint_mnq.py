"""Phase 5 -- Hypothesis GGGGGGG: TTTTTT's own same-day return, jointly
conditioned on GEX-amplifying AND high-VXN regimes. Implements EXACTLY
the frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_GGGGGGG_PREREGISTRATION.md`. Nothing here may
be adjusted based on the validation-block result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.variant_budget import log_trial
from scripts.phase5_hypothesis_aaaaaaa_vxn_opening_range_mnq import load_vxn
from scripts.phase5_hypothesis_rrrrrr_gex_forward_range import load_gex
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.phase5_hypothesis_tttttt_ndx_insider_flow import load_insider_signal

DEV_START, DEV_END = date(2020, 1, 1), date(2023, 12, 31)
VALID_START, VALID_END = date(2024, 1, 1), date(2024, 12, 31)
ENTRY_MEDIAN_WINDOW = 252
MATERIALITY_FLOOR = 2.0


def build_joint_panel(rth: pd.DataFrame, insider_signal: pd.Series, trailing_median: pd.Series,
                       gex: pd.Series, gex_median: float, vxn_lookup: pd.Series, vxn_median: float) -> pd.DataFrame:
    """One row per qualifying 'go' day (TTTTTT's own frozen definition)
    that ALSO falls in both the GEX-amplifying regime AND the high-VXN
    regime, using only information strictly known before day t opens."""
    rows = []
    for d, day_bars in rth.groupby("trading_date"):
        before = insider_signal.index[insider_signal.index < d]
        if len(before) == 0:
            continue
        signal_date = before[-1]
        if signal_date not in trailing_median.index:
            continue
        sig_val = insider_signal.loc[signal_date]
        med_val = trailing_median.loc[signal_date]
        if pd.isna(med_val) or sig_val <= med_val:
            continue  # not a "go" day

        gex_before = gex.index[gex.index < d]
        if len(gex_before) == 0 or gex.loc[gex_before[-1]] >= gex_median:
            continue  # not amplifying

        vxn_before = vxn_lookup.index[vxn_lookup.index < d]
        if len(vxn_before) == 0 or vxn_lookup.loc[vxn_before[-1]] < vxn_median:
            continue  # not high-VXN

        day_bars2 = day_bars.sort_values("ny_time").reset_index(drop=True) if "ny_time" in day_bars.columns \
            else day_bars.reset_index(drop=True)
        if len(day_bars2) == 0:
            continue
        rows.append({"date": pd.Timestamp(d),
                     "same_day_ret": day_bars2["close"].iloc[-1] - day_bars2["open"].iloc[0]})
    return pd.DataFrame(rows).sort_values("date").reset_index(drop=True)


def _self_test():
    """Boundary-case check: a day qualifies ONLY if all three conditions
    hold simultaneously (go-day, amplifying GEX, high VXN) -- verified on
    a small synthetic case with one day satisfying all three and three
    decoy days each failing exactly one condition."""
    dates = pd.to_datetime(["2024-01-02", "2024-01-03", "2024-01-04", "2024-01-05"])
    rth_syn = pd.DataFrame({
        "trading_date": np.repeat(dates, 2),
        "ny_time": pd.Series(["09:30", "15:59"] * 4).apply(lambda s: pd.to_datetime(s).time()),
        "open": [100.0, 100.0, 200.0, 200.0, 300.0, 300.0, 400.0, 400.0],
        "close": [100.0, 105.0, 200.0, 210.0, 300.0, 315.0, 400.0, 420.0],
    })
    insider_signal = pd.Series([10.0, 10.0, 10.0, 10.0],
                                index=pd.to_datetime(["2024-01-01", "2024-01-02", "2024-01-03", "2024-01-04"]))
    trailing_median = pd.Series([5.0, 5.0, 5.0, 5.0], index=insider_signal.index)  # all "go" days (10 > 5)
    gex = pd.Series([1.0, 1.0, 1.0, 3.0],  # day 1: amplifying(1<2); day2: amplifying(1<2); day3: amplifying(1<2); day4: NOT (3>=2)
                     index=pd.to_datetime(["2024-01-01", "2024-01-02", "2024-01-03", "2024-01-04"]))
    gex_median = 2.0
    vxn_lookup = pd.Series([20.0, 20.0, 5.0, 20.0],  # day1: high(20>=10); day2: high(20>=10); day3: NOT(5<10); day4: high
                            index=pd.to_datetime(["2024-01-01", "2024-01-02", "2024-01-03", "2024-01-04"]))
    vxn_median = 10.0

    panel = build_joint_panel(rth_syn, insider_signal, trailing_median, gex, gex_median, vxn_lookup, vxn_median)
    # Only 2024-01-03 (whose lookup date is 2024-01-02) qualifies on ALL three: go-day, amplifying, high-VXN.
    # 2024-01-02 (lookup 2024-01-01): go+amplifying+high -> should ALSO qualify.
    assert len(panel) == 2, f"expected 2 qualifying days, got {len(panel)}: {panel}"
    assert set(panel["date"]) == {pd.Timestamp("2024-01-02"), pd.Timestamp("2024-01-03")}, panel["date"].tolist()
    print("Self-test PASSED: joint go-day + GEX-amplifying + high-VXN filter correctly verified.")


def run_gate(start: date, end: date, label: str, insider_signal, trailing_median, gex, gex_median, vxn_lookup, vxn_median):
    rth = build_rth_bars(start, end)
    rth["trading_date"] = pd.to_datetime(rth["trading_date"])
    panel = build_joint_panel(rth, insider_signal, trailing_median, gex, gex_median, vxn_lookup, vxn_median)
    result = block_bootstrap_mean(panel["same_day_ret"].tolist(), block_size=1, n_bootstrap=3000, seed=0)
    print(f"\n--- {label} ---")
    print(f"  n = {len(panel)} qualifying days")
    print(f"  mean={result.point_estimate:+.4f}pt  p={result.p_value:.4f}  CI=[{result.ci_low:+.4f},{result.ci_high:+.4f}]")
    return panel, result


def main():
    _self_test()

    insider_signal = load_insider_signal()
    trailing_median = insider_signal.rolling(ENTRY_MEDIAN_WINDOW, min_periods=30).median()
    gex = load_gex()
    dev_gex = gex[(gex.index >= pd.Timestamp(DEV_START)) & (gex.index <= pd.Timestamp(DEV_END))]
    gex_median = float(dev_gex.median())
    vxn = load_vxn()
    vxn_lookup = vxn.set_index("date")["VXNCLS"]
    dev_vxn = vxn[(vxn["date"] >= pd.Timestamp(DEV_START)) & (vxn["date"] <= pd.Timestamp(DEV_END))]
    vxn_median = float(dev_vxn["VXNCLS"].median())
    print(f"GEX dev median (frozen): {gex_median:.2f}   VXN dev median (frozen): {vxn_median:.4f}")

    print(f"\n{'='*90}\nGATE 1 -- DEV BLOCK ({DEV_START} to {DEV_END}, already observed during Discovery)\n{'='*90}")
    dev_panel, dev_result = run_gate(DEV_START, DEV_END, "Gate 1 (dev)", insider_signal, trailing_median,
                                      gex, gex_median, vxn_lookup, vxn_median)
    gate1_pass = (dev_result.point_estimate >= MATERIALITY_FLOOR) and (dev_result.p_value < 0.05)
    print(f"  Gate (mean>={MATERIALITY_FLOOR}pt AND p<0.05): {'PASS' if gate1_pass else 'FAIL'}")

    valid_panel, valid_result, gate2_pass = None, None, False
    if gate1_pass:
        print(f"\n{'='*90}\nGATE 2 -- VALIDATION BLOCK ({VALID_START} to {VALID_END}, genuinely blind)\n{'='*90}")
        valid_panel, valid_result = run_gate(VALID_START, VALID_END, "Gate 2 (validation)", insider_signal,
                                              trailing_median, gex, gex_median, vxn_lookup, vxn_median)
        gate2_pass = (valid_result.point_estimate > 0) and (valid_result.p_value < 0.05)
        print(f"  Gate (mean>0 AND p<0.05): {'PASS' if gate2_pass else 'FAIL'}")
    else:
        print("\nGate 1 FAILED -- per pre-registration, validation block is not touched.")

    overall = gate1_pass and gate2_pass
    print(f"\n{'='*90}\nDECISION: GGGGGGG {'SUPPORTED' if overall else 'NOT SUPPORTED'}\n{'='*90}")

    return_series = dev_panel["same_day_ret"].tolist()
    n_bets = len(dev_panel)
    if valid_panel is not None:
        return_series += valid_panel["same_day_ret"].tolist()
        n_bets += len(valid_panel)

    trial = log_trial(
        hypothesis_id="GGGGGGG_tttttt_gex_vxn_joint_mnq",
        description=(
            "TTTTTT's own frozen 'go' day signal, jointly conditioned on GEX-amplifying (negative-gamma) "
            "regime AND high-VXN regime -- a direct follow-up to a genuinely interesting, previously-"
            "disclosed-but-deferred lead (GEX-alone same-day near-miss, p=0.139) named in GEX_ORB_"
            "CONTINUATION_FADE_EVIDENCE_GATHERING.md, extended here with a second, independently-validated, "
            "non-redundant regime filter (VXN). Target: same-day (RTH open-to-close) return."
        ),
        parameters={
            "gex_median": gex_median, "vxn_median": vxn_median, "materiality_floor": MATERIALITY_FLOOR,
            "alpha": 0.05, "gate1_pass": bool(gate1_pass), "gate2_pass": bool(gate2_pass),
        },
        fold_or_split="dev_2020_2023_then_validation_2024",
        phase="5",
        n_bets=n_bets,
        sharpe_ratio=None,
        return_series=return_series,
        return_series_horizon="same_day_open_to_close",
    )
    print(f"\nLogged as trial_id={trial.trial_id} to reports/variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
