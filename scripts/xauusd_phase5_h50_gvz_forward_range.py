"""XAU/USD Phase 5 -- Hypothesis H50: GVZ (CBOE Gold ETF Volatility Index,
"the gold VIX") level on day t predicts gold's own realized RANGE on day
t+1. Implements EXACTLY the frozen pre-registration in
`reports/XAUUSD_PHASE5_HYPOTHESIS_H50_PREREGISTRATION.md`. Nothing here may
be adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd

from engine.features.significance import block_bootstrap_correlation
from engine.xauusd_corpus import load_range, resample
from engine.xauusd_variant_budget import log_trial

GVZ_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "fred_gvzcls.csv"

DEV_GVZ_START = "2008-06-03"   # GVZ's own own earliest available date
DEV_END = "2018-12-31"          # track's own established dev-block end
VALID_START = "2019-01-01"
VALID_END = "2022-12-31"
BLOCK_SIZE = 20                 # ~1 trading month, matching this track's own established default


def build_daily_range(start: str, end: str) -> pd.DataFrame:
    """Daily high-low range from the canonical M1 corpus, resampled via
    the track's own already-established `resample` helper (H21/H37's own
    convention)."""
    m1 = load_range(start, end)
    daily = resample(m1, "1D")
    daily["range"] = daily["high"] - daily["low"]
    daily["date"] = pd.to_datetime(daily["timestamp"]).dt.tz_localize(None).dt.normalize()
    return daily[["date", "range"]]


def build_panel(gvz: pd.DataFrame, daily_range: pd.DataFrame) -> pd.DataFrame:
    """Pairs GVZ's OWN close on day t with gold's own realized range on
    day t+1 (never day t -- the whole point of this construction is a
    forward, not contemporaneous, relationship, per H19's own already-
    established lesson that a contemporaneous correlation must always be
    accompanied by its own lagged confirmatory check)."""
    g = gvz.dropna(subset=["GVZCLS"]).copy()
    g["date"] = pd.to_datetime(g["observation_date"]).dt.normalize()
    g["target_date"] = g["date"] + pd.Timedelta(days=1)

    r = daily_range.copy()
    r["date"] = pd.to_datetime(r["date"]).dt.normalize()
    r_lookup = r.set_index("date")["range"]

    rows = []
    for _, row in g.iterrows():
        # Skip weekends/holidays with no target-day range by walking forward
        # to the next AVAILABLE trading day's range (matching how every
        # other daily-cadence hypothesis on this track handles non-trading
        # days) -- but never further than a handful of days, and never
        # picking a date on or before GVZ's own date.
        target = row["target_date"]
        found = None
        for _ in range(5):
            if target in r_lookup.index:
                found = target
                break
            target += pd.Timedelta(days=1)
        if found is None:
            continue
        rows.append({"gvz_date": row["date"], "target_date": found,
                      "gvz": row["GVZCLS"], "range": r_lookup.loc[found]})
    return pd.DataFrame(rows)


def run_gate(gvz: pd.DataFrame, start: str, end: str, label: str):
    daily_range = build_daily_range(start, end)
    panel = build_panel(gvz, daily_range)
    print(f"\n{'='*70}\n{label}\n{'='*70}")
    print(f"  n = {len(panel)}")
    if len(panel) < 30:
        print("  Too few observations to test meaningfully.")
        return None, panel
    result = block_bootstrap_correlation(
        panel["gvz"].tolist(), panel["range"].tolist(), block_size=BLOCK_SIZE,
    )
    print(f"  r = {result.point_estimate:+.4f}  p = {result.p_value:.4f}  "
          f"CI=[{result.ci_low:+.4f},{result.ci_high:+.4f}]")
    gate_pass = result.point_estimate > 0 and result.p_value < 0.05
    print(f"  Gate (positive AND p<0.05): {'PASS' if gate_pass else 'FAIL'}")
    return {"gate_pass": gate_pass, "r": result.point_estimate, "p": result.p_value,
            "n": len(panel)}, panel


def _self_test():
    """Boundary-case check: GVZ_t must pair with range_{t+1}, never
    range_t, and the correlation must recover an exact synthetic
    relationship -- verified BEFORE any real data is touched."""
    gvz = pd.DataFrame({
        "observation_date": pd.to_datetime(["2020-01-06", "2020-01-07", "2020-01-08", "2020-01-09"]),
        "GVZCLS": [10.0, 20.0, 30.0, 40.0],
    })
    # range on 2020-01-06 = 999 (a decoy -- must NEVER be paired with GVZ's 2020-01-06 reading)
    daily_range = pd.DataFrame({
        "date": pd.to_datetime(["2020-01-06", "2020-01-07", "2020-01-08", "2020-01-09", "2020-01-10"]),
        "range": [999.0, 1.0, 2.0, 3.0, 4.0],
    })
    panel = build_panel(gvz, daily_range)
    assert len(panel) == 4, len(panel)
    # GVZ 2020-01-06 (10.0) must pair with range on 2020-01-07 (1.0), not the decoy 999.0 on 01-06 itself
    row0 = panel[panel["gvz_date"] == pd.Timestamp("2020-01-06")].iloc[0]
    assert row0["range"] == 1.0, row0["range"]
    assert row0["target_date"] == pd.Timestamp("2020-01-07")
    # GVZ 2020-01-09 (40.0) must pair with range on 2020-01-10 (4.0)
    row3 = panel[panel["gvz_date"] == pd.Timestamp("2020-01-09")].iloc[0]
    assert row3["range"] == 4.0, row3["range"]
    # exact positive relationship (gvz/10 == range's own day-t+1 value) -- correlation must be ~1.0
    result = block_bootstrap_correlation(panel["gvz"].tolist(), panel["range"].tolist(), block_size=2)
    assert result.point_estimate > 0.99, result.point_estimate
    print("Self-test passed: GVZ_t correctly paired with range_(t+1) only, never range_t; "
          "correlation recovers the exact synthetic relationship.")


def main():
    _self_test()

    print(f"\nLoading GVZ data from {GVZ_PATH} ...")
    gvz = pd.read_csv(GVZ_PATH)

    dev_result, dev_panel = run_gate(gvz, DEV_GVZ_START, DEV_END, "GATE 1 -- DEV BLOCK (2008-06-03 to 2018-12-31)")
    gate1_pass = dev_result is not None and dev_result["gate_pass"]
    print(f"\nGate 1 (dev): {'PASS' if gate1_pass else 'FAIL'}")

    valid_result, valid_panel = None, None
    gate2_pass = False
    if gate1_pass:
        print("\nGate 1 passed -- proceeding to Gate 2 (validation block, 2019-2022, genuinely blind)")
        valid_result, valid_panel = run_gate(gvz, VALID_START, VALID_END, "GATE 2 -- VALIDATION BLOCK")
        gate2_pass = valid_result is not None and valid_result["gate_pass"]
        print(f"\nGate 2 (validation): {'PASS' if gate2_pass else 'FAIL'}")
    else:
        print("\nGate 1 FAILED -- per pre-registration, validation block is not touched.")

    decision = "SUPPORTED" if (gate1_pass and gate2_pass) else "NOT SUPPORTED"
    print(f"\n{'='*70}\nDECISION: {decision}\n{'='*70}")

    dev_series = (dev_panel["range"] - dev_panel["range"].mean()).tolist() if dev_panel is not None and len(dev_panel) else [0.0, 0.0, 0.0]
    logged_series = dev_series
    n_bets = dev_result["n"] if dev_result else 0
    if gate1_pass and valid_result is not None:
        n_bets += valid_result["n"]

    log_trial(
        hypothesis_id="H50_gvz_forward_range_xauusd",
        description="GVZ (CBOE Gold ETF Volatility Index) level on day t predicts gold's own realized "
                    "range on day t+1 -- gold's own dedicated options-implied-volatility index as a forward "
                    "magnitude/range-forecasting predictor, the first hypothesis on this track to use "
                    "options-market information, directly answering H12/H30's own long-standing disclosed "
                    "limitation (no options data owned).",
        parameters={"dev_end": DEV_END, "gate1_passed": gate1_pass, "gate2_passed": gate2_pass,
                    "block_size": BLOCK_SIZE},
        fold_or_split="dev_2008_2018_then_validation_2019_2022_daily",
        phase="5",
        n_bets=n_bets,
        sharpe_ratio=None,
        return_series=logged_series,
        return_series_horizon="daily_range_demeaned",
    )
    print("\nTrial logged to reports/xauusd_variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
