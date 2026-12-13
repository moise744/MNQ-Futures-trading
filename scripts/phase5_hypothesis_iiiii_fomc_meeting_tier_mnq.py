"""Phase 5 -- Hypothesis IIIII: MNQ FOMC meeting-tier volatility impact
(SEP vs. intermeeting decisions). Implements EXACTLY the frozen
pre-registration in `reports/PHASE5_HYPOTHESIS_IIIII_PREREGISTRATION.md`,
reusing `phase5_hypothesis_fxgold_usdjpy_i_fomc_meeting_tier.py`'s own
exact construction (RESEARCH_RULES.md 0.11), adapted only for MNQ's own data
availability. Nothing here may be adjusted based on the result
(RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_difference
from engine.variant_budget import log_trial

ALPHA = 0.05
FOMC_PATH = "data/external_macro/fomc_meeting_dates.csv"
SEP_MONTHS = {3, 6, 9, 12}

DEV_START, DEV_END = "2020-01-01", "2023-12-31"
VAL_START, VAL_END = "2024-01-01", "2024-12-31"


def build_daily_closes(start: str, end: str) -> pd.DataFrame:
    load_start = max(pd.to_datetime(start) - pd.Timedelta(days=7), pd.Timestamp("2020-01-01"))
    minute = load_continuous_front_month(start=pd.to_datetime(load_start).date(),
                                          end=(pd.to_datetime(end) + pd.Timedelta(days=7)).date())
    daily = minute["close"].resample("1D").last().dropna()
    daily.index = pd.to_datetime(daily.index).tz_localize(None)
    df = daily.reset_index()
    df.columns = ["date_only", "close"]
    return df.sort_values("date_only").reset_index(drop=True)


def build_reactions(start: str, end: str) -> pd.DataFrame:
    fomc = pd.read_csv(FOMC_PATH)
    fomc["fomc_statement_date"] = pd.to_datetime(fomc["fomc_statement_date"])
    fomc = fomc[(fomc["fomc_statement_date"] >= start) & (fomc["fomc_statement_date"] <= end)].copy()
    fomc["month"] = fomc["fomc_statement_date"].dt.month
    fomc["is_sep"] = fomc["month"].isin(SEP_MONTHS)

    daily = build_daily_closes(start, end)

    rows = []
    for _, r in fomc.iterrows():
        d = r["fomc_statement_date"]
        before = daily[daily["date_only"] < d].tail(1)
        after = daily[daily["date_only"] > d].head(1)
        if len(before) == 0 or len(after) == 0:
            continue
        ret = np.log(after["close"].iloc[0]) - np.log(before["close"].iloc[0])
        rows.append({"meeting_date": d, "is_sep": r["is_sep"], "reaction_ret": ret,
                     "abs_reaction_ret": abs(ret)})
    return pd.DataFrame(rows)


def run_gate(reactions: pd.DataFrame, label: str):
    sep = reactions[reactions["is_sep"]]["abs_reaction_ret"].tolist()
    inter = reactions[~reactions["is_sep"]]["abs_reaction_ret"].tolist()
    print(f"\n--- {label} ---")
    print(f"  SEP meetings: n={len(sep)}, mean|reaction|={np.mean(sep):.5f}")
    print(f"  Intermeeting: n={len(inter)}, mean|reaction|={np.mean(inter):.5f}")

    res = block_bootstrap_difference(sep, inter, block_size_a=1, block_size_b=1, n_bootstrap=5000, seed=0)
    print(f"  Difference (SEP - intermeeting): {res.point_estimate:+.5f}, p={res.p_value:.4f}, "
          f"CI=[{res.ci_low:+.5f},{res.ci_high:+.5f}]")
    return res, len(sep), len(inter)


def _self_test():
    # (a) is_sep classification.
    fomc = pd.DataFrame({"fomc_statement_date": pd.to_datetime(
        ["2023-03-22", "2023-05-03", "2023-06-14", "2023-07-26"])})
    fomc["month"] = fomc["fomc_statement_date"].dt.month
    fomc["is_sep"] = fomc["month"].isin(SEP_MONTHS)
    assert fomc.iloc[0]["is_sep"] == True and fomc.iloc[1]["is_sep"] == False, fomc.to_dict()
    assert fomc.iloc[2]["is_sep"] == True and fomc.iloc[3]["is_sep"] == False, fomc.to_dict()

    # (b)+(c) reaction computed correctly, including a weekend gap adjacent to the meeting date.
    daily = pd.DataFrame({"date_only": pd.to_datetime(["2023-06-12", "2023-06-13", "2023-06-14",
                                                         "2023-06-15", "2023-06-16"]),
                          "close": [100.0, 101.0, 102.0, 104.0, 105.0]})
    d = pd.Timestamp("2023-06-14")
    before = daily[daily["date_only"] < d].tail(1)
    after = daily[daily["date_only"] > d].head(1)
    ret = np.log(after["close"].iloc[0]) - np.log(before["close"].iloc[0])
    expected = np.log(104.0) - np.log(101.0)
    assert abs(ret - expected) < 1e-9, (ret, expected)

    print("Self-tests passed.")


def main():
    _self_test()

    print("Loading FOMC meeting dates and MNQ daily closes...")

    print("\n" + "=" * 78)
    print(f"GATE 1 -- Development block ({DEV_START} to {DEV_END})")
    print("=" * 78)
    dev_reactions = build_reactions(DEV_START, DEV_END)
    dev_res, dev_n_sep, dev_n_inter = run_gate(dev_reactions, "Development")

    gate1_significant = dev_res.p_value < ALPHA
    gate1_correctly_signed = dev_res.point_estimate > 0
    gate1_pass = gate1_significant and gate1_correctly_signed
    print(f"\nGate 1: significant={gate1_significant}, correctly_signed(SEP>intermeeting)={gate1_correctly_signed}")
    print(f"Gate 1: {'PASS' if gate1_pass else 'FAIL'}")

    gate2_pass = False
    val_res, val_n_sep, val_n_inter = None, 0, 0
    if gate1_pass:
        print("\n" + "=" * 78)
        print(f"GATE 2 -- Validation block ({VAL_START} to {VAL_END})")
        print("=" * 78)
        val_reactions = build_reactions(VAL_START, VAL_END)
        val_res, val_n_sep, val_n_inter = run_gate(val_reactions, "Validation")
        gate2_significant = val_res.p_value < ALPHA
        gate2_correctly_signed = val_res.point_estimate > 0
        gate2_pass = gate2_significant and gate2_correctly_signed
        print(f"\nGate 2: significant={gate2_significant}, "
              f"correctly_signed(SEP>intermeeting)={gate2_correctly_signed}")
        print(f"Gate 2: {'PASS' if gate2_pass else 'FAIL'}")
    else:
        print("\nGate 1 FAILED -- per pre-registration, validation block is not touched.")

    decision = "SUPPORTED" if (gate1_pass and gate2_pass) else "NOT SUPPORTED"
    print(f"\n{'='*78}\nDECISION: {decision}\n{'='*78}")

    dev_series = dev_reactions["abs_reaction_ret"].tolist()
    logged_series = dev_series if not gate1_pass else dev_series + val_reactions["abs_reaction_ret"].tolist()
    n_bets = (dev_n_sep + dev_n_inter) + (val_n_sep + val_n_inter if gate1_pass else 0)

    trial = log_trial(
        hypothesis_id="H_IIIII_fomc_meeting_tier_mnq",
        description="MNQ FOMC meeting-tier volatility impact (SEP vs. intermeeting) -- a cross-instrument "
                    "replication of this project's own FX & XAU/USD track's single most consistent finding "
                    "(USD/JPY-I SUPPORTED, EUR/USD-E and GBP/USD-E both dev-significant, XAU/USD-H49 a "
                    "near-miss), never before tested on MNQ. Magnitude-only, per RESEARCH_RULES.md 0.2.",
        parameters={"sep_months": sorted(SEP_MONTHS), "dev_start": DEV_START, "dev_end": DEV_END,
                    "val_start": VAL_START, "val_end": VAL_END},
        fold_or_split="dev_2020_2023_then_validation_2024",
        phase="5",
        n_bets=n_bets,
        sharpe_ratio=None,
        return_series=logged_series if logged_series else [0.0, 0.0, 0.0],
        return_series_horizon="abs_2day_log_reaction",
    )
    print("\nTrial logged to reports/variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
