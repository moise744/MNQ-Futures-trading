"""XAU/USD Phase 5 -- Hypothesis H62: S&P 500's own daily return on day t
predicts gold's own return on day t+1 (forward-lagged flight-to-safety
channel, distinct from H16's own contemporaneous VIX-based test).
Implements EXACTLY the frozen pre-registration in
`reports/XAUUSD_PHASE5_HYPOTHESIS_H62_PREREGISTRATION.md`. Nothing here
may be adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd

from engine.features.significance import block_bootstrap_correlation
from engine.xauusd_corpus import load_range, resample

SP500_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "sp500_daily_full_history.csv"

DEV_START = "2003-05-05"
DEV_END = "2018-12-31"
VALID_START = "2019-01-01"
VALID_END = "2022-12-31"
BLOCK_SIZE = 5


def build_sp500_returns(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path, parse_dates=["date"])
    df = df.sort_values("date").reset_index(drop=True)
    df["sp500_return"] = df["close"].pct_change()
    return df.dropna(subset=["sp500_return"])[["date", "sp500_return"]].reset_index(drop=True)


def build_daily_gold_returns(start: str, end: str) -> pd.Series:
    m1 = load_range(start, end)
    daily = resample(m1, "1D")
    daily["date"] = pd.to_datetime(daily["timestamp"]).dt.tz_localize(None).dt.normalize()
    daily = daily.sort_values("date").reset_index(drop=True)
    close = daily.set_index("date")["close"]
    ret = close.pct_change().dropna()
    return ret


def build_panel(sp500: pd.DataFrame, gold_returns: pd.Series) -> pd.DataFrame:
    """Pairs S&P 500's own return on day t with gold's own return on the
    NEXT available gold trading day strictly after day t -- never the
    same day, correctly skipping weekends/holidays on either side."""
    gold_dates = gold_returns.index.sort_values()
    rows = []
    for _, row in sp500.iterrows():
        t = row["date"]
        next_days = gold_dates[gold_dates > t]
        if len(next_days) == 0:
            continue
        next_date = next_days[0]
        rows.append({"sp500_date": t, "gold_date": next_date,
                      "sp500_return": row["sp500_return"], "gold_return": gold_returns.loc[next_date]})
    return pd.DataFrame(rows)


def run_gate(sp500: pd.DataFrame, start: str, end: str, label: str):
    gold_returns = build_daily_gold_returns(start, end)
    s = sp500[(sp500["date"] >= pd.Timestamp(start)) & (sp500["date"] <= pd.Timestamp(end))]
    panel = build_panel(s, gold_returns)
    print(f"\n{'='*70}\n{label}\n{'='*70}")
    print(f"  n = {len(panel)}")
    if len(panel) < 20:
        print("  Too few observations to test meaningfully.")
        return None, panel
    result = block_bootstrap_correlation(panel["sp500_return"].tolist(), panel["gold_return"].tolist(), block_size=BLOCK_SIZE)
    print(f"  r = {result.point_estimate:+.4f}  p = {result.p_value:.4f}  "
          f"CI=[{result.ci_low:+.4f},{result.ci_high:+.4f}]")
    gate_pass = result.point_estimate < 0 and result.p_value < 0.05
    print(f"  Gate (negative AND p<0.05): {'PASS' if gate_pass else 'FAIL'}")
    return {"gate_pass": gate_pass, "r": result.point_estimate, "p": result.p_value, "n": len(panel)}, panel


def _self_test():
    """Boundary-case check: S&P 500's own return on day t must pair ONLY
    with gold's own return on the NEXT trading day after t -- correctly
    skipping a weekend -- never the same-day return."""
    sp500 = pd.DataFrame({
        "date": pd.to_datetime(["2020-01-08", "2020-01-10"]),  # Wed, Fri
        "sp500_return": [-0.05, -0.03],
    })
    gold_returns = pd.Series({
        pd.Timestamp("2020-01-08"): 0.999,   # decoy, must never pair with S&P's own Jan-8 reading
        pd.Timestamp("2020-01-09"): 0.02,    # the TRUE pair for Jan-8's own S&P return
        pd.Timestamp("2020-01-10"): 0.777,   # decoy, must never pair with S&P's own Jan-10 reading
        pd.Timestamp("2020-01-13"): 0.03,    # Monday after the Friday reading -- weekend correctly skipped
    })
    panel = build_panel(sp500, gold_returns)
    assert len(panel) == 2, len(panel)
    row0 = panel[panel["sp500_date"] == pd.Timestamp("2020-01-08")].iloc[0]
    assert abs(row0["gold_return"] - 0.02) < 1e-9, row0["gold_return"]
    row1 = panel[panel["sp500_date"] == pd.Timestamp("2020-01-10")].iloc[0]
    assert abs(row1["gold_return"] - 0.03) < 1e-9, row1["gold_return"]
    print("Self-test passed: each S&P 500 return correctly paired ONLY with gold's own NEXT trading day "
          "return, correctly skipping a weekend, never a same-day decoy.")


def main():
    _self_test()

    print(f"\nLoading S&P 500 data from {SP500_PATH} ...")
    sp500 = build_sp500_returns(SP500_PATH)

    dev_result, dev_panel = run_gate(sp500, DEV_START, DEV_END, f"GATE 1 -- DEV BLOCK ({DEV_START} to {DEV_END})")
    gate1_pass = dev_result is not None and dev_result["gate_pass"]
    print(f"\nGate 1 (dev, predicted NEGATIVE): {'PASS' if gate1_pass else 'FAIL'}")

    valid_result = None
    gate2_pass = False
    if gate1_pass:
        print("\nGate 1 passed -- proceeding to Gate 2 (validation block, genuinely blind)")
        valid_result, valid_panel = run_gate(sp500, VALID_START, VALID_END, "GATE 2 -- VALIDATION BLOCK")
        gate2_pass = valid_result is not None and valid_result["gate_pass"]
        print(f"\nGate 2 (validation, predicted NEGATIVE): {'PASS' if gate2_pass else 'FAIL'}")
    else:
        print("\nGate 1 FAILED -- per pre-registration, validation block is not touched.")

    decision = "SUPPORTED" if (gate1_pass and gate2_pass) else "NOT SUPPORTED"
    print(f"\n{'='*70}\nDECISION: {decision}\n{'='*70}")

    dev_series = (dev_panel["gold_return"] - dev_panel["gold_return"].mean()).tolist() if dev_panel is not None and len(dev_panel) else [0.0, 0.0, 0.0]
    n_bets = dev_result["n"] if dev_result else 0
    if gate1_pass and valid_result is not None:
        n_bets += valid_result["n"]

    from engine.xauusd_variant_budget import log_trial
    log_trial(
        hypothesis_id="H62_sp500_selloff_forward_gold_xauusd",
        description="S&P 500's own daily return on day t predicts gold's own return on day t+1 -- a "
                    "forward-lagged flight-to-safety channel using a direct equity-index return, "
                    "genuinely distinct from H16's own contemporaneous VIX-based safe-haven test "
                    "(explicitly named there as a legitimate future variant).",
        parameters={"dev_end": DEV_END, "gate1_passed": gate1_pass, "gate2_passed": gate2_pass,
                    "block_size": BLOCK_SIZE},
        fold_or_split="dev_2003_2018_then_validation_2019_2022_daily",
        phase="5",
        n_bets=n_bets,
        sharpe_ratio=None,
        return_series=dev_series,
        return_series_horizon="daily_demeaned_gold_return",
    )
    print("\nTrial logged to reports/xauusd_variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
