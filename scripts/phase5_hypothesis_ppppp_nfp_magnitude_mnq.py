"""Phase 5 -- Hypothesis PPPPP: NFP release-day volatility impact on MNQ
-- does an NFP release day carry a larger |2-day reaction| than an ordinary
(non-event) trading day? Genuinely distinct from Hypothesis W (a narrow
pre/post-release intraday-volatility-spike test) and Hypothesis IIIII (an
FOMC-meeting-tier comparison). Implements EXACTLY the frozen
pre-registration in `reports/PHASE5_HYPOTHESIS_PPPPP_PREREGISTRATION.md`.
Nothing here may be adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_difference
from engine.variant_budget import log_trial
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

NFP_PATH = "data/external_macro/nfp_release_dates.csv"
DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
VALID_START = date(2024, 1, 1)
VALID_END = date(2024, 12, 31)
ALPHA = 0.05


def build_daily_open_close(rth: pd.DataFrame) -> pd.DataFrame:
    g = rth.groupby("trading_date")
    daily = pd.DataFrame({"rth_open": g["open"].first(), "rth_close": g["close"].last()})
    daily.index = pd.to_datetime(daily.index)
    return daily.sort_index()


def build_reactions(daily: pd.DataFrame, nfp_dates: set) -> pd.DataFrame:
    """For every trading day d present in daily, compute |ln(close[d+2]) -
    ln(open[d])| where d+2 is the SECOND trading day strictly after d in
    the daily index (genuinely sequential, correctly skips weekends/
    holidays). Tags each row as NFP (Group A) or ordinary (Group B)."""
    dates = daily.index
    rows = []
    for i, d in enumerate(dates):
        if i + 2 >= len(dates):
            continue
        d_plus_2 = dates[i + 2]
        reaction = abs(np.log(daily.loc[d_plus_2, "rth_close"]) - np.log(daily.loc[d, "rth_open"]))
        rows.append({"date": d, "abs_reaction": reaction, "is_nfp": d.date() in nfp_dates})
    return pd.DataFrame(rows)


def run_gate(reactions: pd.DataFrame, label: str):
    a = reactions[reactions["is_nfp"]]["abs_reaction"].tolist()
    b = reactions[~reactions["is_nfp"]]["abs_reaction"].tolist()
    print(f"\n{'='*70}\n{label}\n{'='*70}")
    print(f"  NFP days: n={len(a)}, mean|reaction|={np.mean(a) if a else float('nan'):.5f}")
    print(f"  Ordinary days: n={len(b)}, mean|reaction|={np.mean(b) if b else float('nan'):.5f}")
    if len(a) < 5 or len(b) < 5:
        print("  Too few observations to test meaningfully.")
        return None
    res = block_bootstrap_difference(a, b, block_size_a=5, block_size_b=5, n_bootstrap=5000, seed=0)
    print(f"  Difference (NFP - ordinary): {res.point_estimate:+.5f}  p={res.p_value:.4f}  "
          f"CI=[{res.ci_low:+.5f},{res.ci_high:+.5f}]")
    gate_pass = res.point_estimate > 0 and res.p_value < ALPHA
    print(f"  Gate: {'PASS' if gate_pass else 'FAIL'}")
    return {"gate_pass": gate_pass, "diff": res.point_estimate, "p": res.p_value,
            "n_nfp": len(a), "n_ordinary": len(b), "series": a + b}


def _self_test():
    # (a) reaction correctly computed from open[d] to close[d+2], skipping a
    # weekend gap (Fri->following Mon counted as 2 trading days, not 4
    # calendar days); (b) Group A/B tagging.
    daily = pd.DataFrame({
        "rth_open": [100.0, 101.0, 99.0, 103.0, 104.0],
        "rth_close": [101.0, 99.0, 103.0, 104.0, 106.0],
    }, index=pd.to_datetime(["2023-01-02", "2023-01-03", "2023-01-04", "2023-01-05", "2023-01-06"]))
    nfp_dates = {date(2023, 1, 3)}
    reactions = build_reactions(daily, nfp_dates)
    # row for 2023-01-03: open[01-03]=101.0, close[01-05]=104.0 (2 trading days later)
    row = reactions[reactions["date"] == pd.Timestamp("2023-01-03")]
    assert len(row) == 1, reactions
    expected = abs(np.log(104.0) - np.log(101.0))
    assert abs(row.iloc[0]["abs_reaction"] - expected) < 1e-9, (row, expected)
    assert row.iloc[0]["is_nfp"] == True, row
    other = reactions[reactions["date"] == pd.Timestamp("2023-01-02")]
    assert other.iloc[0]["is_nfp"] == False, other

    # (c) a synthetic larger-magnitude Group A produces a significant, positive difference.
    rng = np.random.default_rng(0)
    synth = pd.DataFrame({
        "abs_reaction": np.concatenate([rng.normal(0.03, 0.005, 60), rng.normal(0.01, 0.005, 300)]),
        "is_nfp": [True] * 60 + [False] * 300,
    })
    res = run_gate(synth, "SELF-TEST: synthetic larger-magnitude NFP group")
    assert res is not None and res["gate_pass"], res

    print("\nSelf-tests passed.")


def main():
    _self_test()

    print(f"\nLoading MNQ 1-minute continuous front-month, {DEV_START} -> {VALID_END} (RTH-only)...")
    rth = build_rth_bars(DEV_START, VALID_END)
    daily = build_daily_open_close(rth)

    nfp_raw = pd.read_csv(NFP_PATH, parse_dates=["release_date"])
    nfp_dates = set(nfp_raw["release_date"].dt.date)

    reactions = build_reactions(daily, nfp_dates)

    dev_reactions = reactions[(reactions["date"] >= pd.Timestamp(DEV_START)) &
                               (reactions["date"] <= pd.Timestamp(DEV_END))]
    valid_reactions = reactions[(reactions["date"] >= pd.Timestamp(VALID_START)) &
                                 (reactions["date"] <= pd.Timestamp(VALID_END))]

    dev_result = run_gate(dev_reactions, "GATE 1 -- DEV BLOCK (2020-2023)")
    gate1_pass = dev_result is not None and dev_result["gate_pass"]
    print(f"\nGate 1 (dev, NFP>ordinary AND p<{ALPHA}): {'PASS' if gate1_pass else 'FAIL'}")

    valid_result = None
    gate2_pass = False
    if gate1_pass:
        valid_result = run_gate(valid_reactions, "GATE 2 -- VALIDATION BLOCK (2024)")
        gate2_pass = valid_result is not None and valid_result["gate_pass"]
        print(f"\nGate 2 (validation, NFP>ordinary AND p<{ALPHA}): {'PASS' if gate2_pass else 'FAIL'}")
    else:
        print("\nGate 1 FAILED -- per pre-registration, validation block is not touched.")

    decision = "SUPPORTED" if (gate1_pass and gate2_pass) else "NOT SUPPORTED"
    print(f"\n{'='*70}\nDECISION: {decision}\n{'='*70}")

    logged_series = (valid_result["series"] if valid_result else
                      (dev_result["series"] if dev_result else [0.0, 0.0, 0.0]))
    n_bets = (dev_result["n_nfp"] + dev_result["n_ordinary"] if dev_result else 0) + \
             (valid_result["n_nfp"] + valid_result["n_ordinary"] if valid_result else 0)

    log_trial(
        hypothesis_id="H_PPPPP_nfp_magnitude_mnq",
        description="NFP release-day |2-day reaction| magnitude vs. ordinary (non-NFP) days on MNQ -- "
                    "genuinely distinct from Hypothesis W (a narrow pre/post-release intraday volatility "
                    "spike) and Hypothesis IIIII (an FOMC-meeting-tier comparison). Mirrors the FX & XAU/USD "
                    "track's own already-tested NFP-magnitude family (predicted positive: NFP days carry a "
                    "larger reaction than ordinary days).",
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
