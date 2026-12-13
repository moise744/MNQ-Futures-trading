"""Phase 5 -- Hypothesis HHHHH: intraday gold-shock -> MNQ same-session
lead-lag (5-minute). Implements EXACTLY the frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_HHHHH_PREREGISTRATION.md`. Nothing here may be
adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from datetime import date, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

import engine.xauusd_corpus as xau
from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
VALID_START = date(2024, 1, 1)
VALID_END = date(2024, 12, 31)
RTH_START = time(9, 30)
RTH_END = time(16, 0)
ABNORMAL_PCTL = 10.0  # top/bottom 10% by |return|


def build_rth_5min_returns(closes_1m: pd.Series, tz: str = "America/New_York") -> pd.Series:
    """Given a 1-minute close-price series (UTC-indexed), resample to
    5-minute RTH-only bars and return the log-return series, indexed by
    each 5-minute window's own start timestamp (UTC)."""
    df = closes_1m.to_frame("close").reset_index().rename(columns={closes_1m.index.name or "index": "timestamp"})
    if df.columns[0] != "timestamp":
        df = df.rename(columns={df.columns[0]: "timestamp"})
    idx = pd.DatetimeIndex(df["timestamp"])
    if idx.tz is None:
        idx = idx.tz_localize("UTC")
    df["timestamp"] = idx
    ny = idx.tz_convert(tz)
    rth_mask = (ny.time >= RTH_START) & (ny.time < RTH_END)
    df = df[rth_mask].set_index("timestamp").sort_index()
    bars = df["close"].resample("5min", label="left", closed="left").agg(["first", "last"]).dropna()
    ret = np.log(bars["last"] / bars["first"])
    return ret


def build_panel(gold_ret: pd.Series, mnq_ret: pd.Series) -> pd.DataFrame:
    """Aligns gold window t with MNQ window t+1, restricted to CONSECUTIVE
    5-minute windows on the SAME trading day (no overnight/day-boundary
    carry-over -- a genuinely same-session lead-lag test only)."""
    common_index = gold_ret.index.union(mnq_ret.index).sort_values()
    gold_aligned = gold_ret.reindex(common_index)
    mnq_aligned = mnq_ret.reindex(common_index)

    rows = []
    idx_list = list(common_index)
    for i in range(len(idx_list) - 1):
        t0, t1 = idx_list[i], idx_list[i + 1]
        if pd.isna(gold_aligned.loc[t0]) or pd.isna(mnq_aligned.loc[t1]):
            continue
        if (t1 - t0) != pd.Timedelta(minutes=5):
            continue  # not consecutive 5-min windows (day boundary or a gap) -- excluded by design
        rows.append({"t0": t0, "t1": t1, "gold_ret_t0": gold_aligned.loc[t0], "mnq_ret_t1": mnq_aligned.loc[t1]})
    return pd.DataFrame(rows)


def run_test(panel: pd.DataFrame, threshold: float, label: str):
    print(f"\n{'='*70}\n{label}\n{'='*70}")
    qualifying = panel[panel["gold_ret_t0"].abs() >= threshold]
    print(f"  Qualifying (abnormal gold) windows: n={len(qualifying)} of {len(panel)} total")
    if len(qualifying) < 30:
        print("  Too few qualifying windows to test meaningfully.")
        return None
    xs = qualifying["gold_ret_t0"].tolist()
    ys = qualifying["mnq_ret_t1"].tolist()
    res = block_bootstrap_correlation(xs, ys, block_size=1, n_bootstrap=3000, seed=0)
    print(f"  Correlation: {res.point_estimate:+.4f}   p={res.p_value:.4f}   "
          f"95% CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}]   n={len(qualifying)}")
    gate_pass = res.point_estimate > 0 and res.p_value < 0.05
    print(f"  Gate (correlation positive AND p<0.05): {'PASS' if gate_pass else 'FAIL'}")
    return {"gate_pass": gate_pass, "corr": res.point_estimate, "p": res.p_value, "n": len(qualifying),
            "series": ys}


def _self_test():
    # (a) resampling: 10 synthetic 1-minute bars -> 2 five-minute RTH windows.
    idx = pd.date_range("2023-01-03 09:30", periods=10, freq="1min", tz="America/New_York").tz_convert("UTC")
    closes = pd.Series([100, 101, 102, 103, 104, 105, 106, 107, 108, 109], index=idx, dtype=float)
    ret = build_rth_5min_returns(closes)
    assert len(ret) == 2, ret
    expected0 = np.log(104 / 100)  # window 1: 09:30-09:34, open=100 (first), close=104 (last of the 5)
    assert abs(ret.iloc[0] - expected0) < 1e-9, (ret.iloc[0], expected0)

    # (b) abnormality threshold: top/bottom 10% of a known distribution.
    synth = pd.Series(np.concatenate([np.full(90, 0.001), np.full(5, 0.05), np.full(5, -0.05)]))
    threshold = np.percentile(synth.abs(), 100 - ABNORMAL_PCTL)
    assert threshold > 0.001, threshold  # the 90% "normal" mass must NOT qualify

    # (c)+(d) t->t+1 alignment: only genuinely consecutive (5-min-apart) windows are paired; a day-boundary
    # gap must be excluded, not bridged.
    g_idx = pd.DatetimeIndex(["2023-01-03 14:30", "2023-01-03 14:35", "2023-01-04 14:30"], tz="UTC")
    gold_ret = pd.Series([0.01, 0.02, 0.03], index=g_idx)
    mnq_ret = pd.Series([0.10, 0.20, 0.30], index=g_idx)
    panel = build_panel(gold_ret, mnq_ret)
    # Only the 14:30->14:35 pair (same day, 5 min apart) should survive; the day-boundary jump is excluded.
    assert len(panel) == 1, panel
    assert panel.iloc[0]["gold_ret_t0"] == 0.01 and panel.iloc[0]["mnq_ret_t1"] == 0.20, panel.iloc[0].to_dict()

    print("Self-tests passed.")


def main():
    _self_test()

    print(f"\nLoading gold (XAU/USD) 1-minute data, {DEV_START} -> {VALID_END}...")
    gold_1m = xau.load_range(str(DEV_START), str(VALID_END))
    gold_1m = gold_1m.set_index("timestamp")["close"]
    gold_ret = build_rth_5min_returns(gold_1m)

    print(f"Loading MNQ 1-minute data, {DEV_START} -> {VALID_END}...")
    mnq_1m = load_continuous_front_month(start=DEV_START, end=VALID_END)
    mnq_ret = build_rth_5min_returns(mnq_1m["close"])

    print("Building aligned panel (gold window t -> MNQ window t+1, same-day only)...")
    panel = build_panel(gold_ret, mnq_ret)
    print(f"  Total paired windows: {len(panel)}")

    dev_panel = panel[panel["t0"] <= pd.Timestamp(DEV_END, tz="UTC")]
    valid_panel = panel[panel["t0"] >= pd.Timestamp(VALID_START, tz="UTC")]

    # Threshold frozen from DEV-BLOCK data only.
    threshold = dev_panel["gold_ret_t0"].abs().quantile(1 - ABNORMAL_PCTL / 100)
    print(f"  Dev-block abnormality threshold (top/bottom {ABNORMAL_PCTL}% |gold 5-min return|): "
          f"{threshold:.6f}")

    dev_result = run_test(dev_panel, threshold, "GATE 1 -- DEV BLOCK (2020-2023)")
    gate1_pass = dev_result is not None and dev_result["gate_pass"]
    print(f"\nGate 1 (dev, correlation positive AND p<0.05): {'PASS' if gate1_pass else 'FAIL'}")

    valid_result = None
    gate2_pass = False
    if gate1_pass:
        print("\nGate 1 passed -- proceeding to Gate 2 (validation block, 2024)")
        valid_result = run_test(valid_panel, threshold, "GATE 2 -- VALIDATION BLOCK (2024)")
        gate2_pass = valid_result is not None and valid_result["gate_pass"]
        print(f"\nGate 2 (validation, correlation positive AND p<0.05): {'PASS' if gate2_pass else 'FAIL'}")
    else:
        print("\nGate 1 FAILED -- per pre-registration, validation block is not touched.")

    decision = "SUPPORTED" if (gate1_pass and gate2_pass) else "NOT SUPPORTED"
    print(f"\n{'='*70}\nDECISION: {decision}\n{'='*70}")

    from engine.variant_budget import log_trial
    logged_series = (valid_result["series"] if valid_result is not None
                      else (dev_result["series"] if dev_result is not None else [0.0, 0.0, 0.0]))
    n_bets = (dev_result["n"] if dev_result else 0) + (valid_result["n"] if valid_result else 0)

    trial = log_trial(
        hypothesis_id="H_HHHHH_gold_leadlag_5min_mnq",
        description="Intraday gold-shock -> MNQ same-session lead-lag: does an abnormal (top/bottom 10%) "
                    "5-minute gold return predict MNQ's own immediately-following 5-minute return, same "
                    "direction? Genuinely distinct from the daily-resolution H_KKK (next-day return, wrong-"
                    "signed) and CCCCC/DDDDD (range, not return) -- a fast, same-session cross-asset "
                    "lead-lag raw-edge test, per RESEARCH_RULES.md 0.2's own sequencing.",
        parameters={"abnormal_pctl": ABNORMAL_PCTL, "window_minutes": 5, "threshold": float(threshold)},
        fold_or_split="dev_2020_2023_then_validation_2024",
        phase="5",
        n_bets=n_bets,
        sharpe_ratio=None,
        return_series=logged_series if logged_series else [0.0, 0.0, 0.0],
        return_series_horizon="mnq_5min_return_t_plus_1",
    )
    print("\nTrial logged to reports/variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
