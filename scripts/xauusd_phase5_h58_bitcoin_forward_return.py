"""XAU/USD Phase 5 -- Hypothesis H58: Bitcoin's own daily return on day t
vs. gold's own return on day t+1 -- a genuinely two-sided test (sign not
presupposed) between a "digital gold" substitution mechanism and a
complementary macro-co-movement mechanism, the first use of cryptocurrency
data on this track. Implements EXACTLY the frozen pre-registration in
`reports/XAUUSD_PHASE5_HYPOTHESIS_H58_PREREGISTRATION.md`. Nothing here
may be adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd

from engine.features.significance import block_bootstrap_correlation
from engine.xauusd_corpus import load_range, resample
from engine.xauusd_variant_budget import log_trial

BTC_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "btc_usd_daily_full_history.csv"

DEV_START = "2014-09-17"
DEV_END = "2018-12-31"
VALID_START = "2019-01-01"
VALID_END = "2022-12-31"
BLOCK_SIZE = 5


def build_gold_daily_returns(start: str, end: str) -> pd.DataFrame:
    m1 = load_range(start, end)
    daily = resample(m1, "1D")
    daily["date"] = pd.to_datetime(daily["timestamp"]).dt.tz_localize(None).dt.normalize()
    daily = daily.sort_values("date").reset_index(drop=True)
    daily["gold_return"] = daily["close"].diff()
    return daily[["date", "gold_return"]].dropna().reset_index(drop=True)


def build_btc_returns(btc: pd.DataFrame) -> pd.DataFrame:
    b = btc.copy()
    b["date"] = pd.to_datetime(b["date"]).dt.normalize()
    b = b.sort_values("date").reset_index(drop=True)
    b["btc_return"] = b["btc_close"].pct_change()
    return b[["date", "btc_return"]].dropna().reset_index(drop=True)


def build_panel(btc_returns: pd.DataFrame, gold_returns: pd.DataFrame) -> pd.DataFrame:
    """Pairs Bitcoin's own return on day t with gold's own return on the
    NEXT trading day found in the gold daily-return series, never the
    same day's own contemporaneous gold return (this project's own H19
    lesson: a lagged construction must be the PRIMARY test, not an
    afterthought)."""
    g_lookup = gold_returns.set_index("date")["gold_return"]
    g_dates = gold_returns["date"].sort_values().to_numpy()

    rows = []
    for _, row in btc_returns.iterrows():
        btc_date = row["date"]
        # find the first gold trading date strictly AFTER btc_date
        later = g_dates[g_dates > btc_date.to_datetime64()]
        if len(later) == 0:
            continue
        target_date = pd.Timestamp(later[0])
        rows.append({"btc_date": btc_date, "target_date": target_date,
                      "btc_return": row["btc_return"], "gold_return": g_lookup.loc[target_date]})
    return pd.DataFrame(rows)


def run_gate(btc_returns: pd.DataFrame, start: str, end: str, label: str, required_sign: float | None = None):
    gold_returns = build_gold_daily_returns(start, end)
    b = btc_returns[(btc_returns["date"] >= pd.Timestamp(start)) & (btc_returns["date"] <= pd.Timestamp(end))]
    panel = build_panel(b, gold_returns)
    print(f"\n{'='*70}\n{label}\n{'='*70}")
    print(f"  n = {len(panel)}")
    if len(panel) < 30:
        print("  Too few observations to test meaningfully.")
        return None, panel
    result = block_bootstrap_correlation(
        panel["btc_return"].tolist(), panel["gold_return"].tolist(), block_size=BLOCK_SIZE,
    )
    print(f"  r = {result.point_estimate:+.4f}  p = {result.p_value:.4f}  "
          f"CI=[{result.ci_low:+.4f},{result.ci_high:+.4f}]")
    if required_sign is None:
        gate_pass = result.significant_at_05
        print(f"  Gate (two-sided, |r| significant, p<0.05): {'PASS' if gate_pass else 'FAIL'}")
    else:
        gate_pass = result.significant_at_05 and (result.point_estimate * required_sign > 0)
        print(f"  Gate (same sign as dev AND p<0.05): {'PASS' if gate_pass else 'FAIL'}")
    return {"gate_pass": gate_pass, "r": result.point_estimate, "p": result.p_value, "n": len(panel)}, panel


def _self_test():
    """Boundary-case check: BTC's own return on day t must pair ONLY with
    gold's own return on the NEXT gold-trading day, never a contemporaneous
    or same-day value -- verified BEFORE any real data is touched."""
    btc_returns = pd.DataFrame({
        "date": pd.to_datetime(["2020-01-06", "2020-01-07", "2020-01-08"]),
        "btc_return": [0.10, -0.10, 0.20],
    })
    gold_returns = pd.DataFrame({
        "date": pd.to_datetime(["2020-01-06", "2020-01-07", "2020-01-09"]),
        "gold_return": [999.0, 5.0, 8.0],  # 999 on 01-06 is a decoy: must NEVER pair with btc's own 01-06 return
    })
    panel = build_panel(btc_returns, gold_returns)
    # btc 01-06 (0.10) -> next gold date after 01-06 is 01-07 (5.0), NOT the decoy 999.0 on 01-06 itself
    row0 = panel[panel["btc_date"] == pd.Timestamp("2020-01-06")].iloc[0]
    assert row0["gold_return"] == 5.0, row0["gold_return"]
    # btc 01-07 (-0.10) -> next gold date after 01-07 is 01-09 (8.0) (01-07 has already passed)
    row1 = panel[panel["btc_date"] == pd.Timestamp("2020-01-07")].iloc[0]
    assert row1["gold_return"] == 8.0, row1["gold_return"]
    # btc 01-08 (0.20) -> next gold date after 01-08 is also 01-09 (8.0)
    row2 = panel[panel["btc_date"] == pd.Timestamp("2020-01-08")].iloc[0]
    assert row2["gold_return"] == 8.0, row2["gold_return"]
    print("Self-test passed: BTC's own return on day t correctly paired ONLY with gold's own NEXT trading "
          "day's return, never a contemporaneous or decoy value.")


def main():
    _self_test()

    print(f"\nLoading BTC-USD data from {BTC_PATH} ...")
    btc = pd.read_csv(BTC_PATH)
    btc_returns = build_btc_returns(btc)

    dev_result, dev_panel = run_gate(btc_returns, DEV_START, DEV_END, f"GATE 1 -- DEV BLOCK ({DEV_START} to {DEV_END})")
    gate1_pass = dev_result is not None and dev_result["gate_pass"]
    print(f"\nGate 1 (dev, two-sided): {'PASS' if gate1_pass else 'FAIL'}")

    valid_result, valid_panel = None, None
    gate2_pass = False
    if gate1_pass:
        dev_sign = 1.0 if dev_result["r"] > 0 else -1.0
        print(f"\nGate 1 passed (observed sign: {'positive' if dev_sign > 0 else 'negative'}) -- "
              f"proceeding to Gate 2 (validation block, genuinely blind)")
        valid_result, valid_panel = run_gate(btc_returns, VALID_START, VALID_END, "GATE 2 -- VALIDATION BLOCK",
                                              required_sign=dev_sign)
        gate2_pass = valid_result is not None and valid_result["gate_pass"]
        print(f"\nGate 2 (validation): {'PASS' if gate2_pass else 'FAIL'}")
    else:
        print("\nGate 1 FAILED -- per pre-registration, validation block is not touched.")

    decision = "SUPPORTED" if (gate1_pass and gate2_pass) else "NOT SUPPORTED"
    print(f"\n{'='*70}\nDECISION: {decision}\n{'='*70}")

    dev_series = (dev_panel["gold_return"] - dev_panel["gold_return"].mean()).tolist() if dev_panel is not None and len(dev_panel) else [0.0, 0.0, 0.0]
    n_bets = dev_result["n"] if dev_result else 0
    if gate1_pass and valid_result is not None:
        n_bets += valid_result["n"]

    log_trial(
        hypothesis_id="H58_bitcoin_forward_return_xauusd",
        description="Bitcoin's own daily return on day t vs. gold's own return on day t+1 -- a genuinely "
                    "two-sided test between a 'digital gold' substitution mechanism (negative) and a "
                    "complementary macro-co-movement mechanism (positive), the first use of cryptocurrency "
                    "data on this track.",
        parameters={"dev_end": DEV_END, "gate1_passed": gate1_pass, "gate2_passed": gate2_pass,
                    "block_size": BLOCK_SIZE},
        fold_or_split="dev_2014_2018_then_validation_2019_2022_daily",
        phase="5",
        n_bets=n_bets,
        sharpe_ratio=None,
        return_series=dev_series,
        return_series_horizon="daily_demeaned_gold_return",
    )
    print("\nTrial logged to reports/xauusd_variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
