"""FX & XAU/USD track, GBP/USD Phase 5 -- Hypothesis E: FOMC meeting-tier
volatility impact (SEP vs. intermeeting decisions), the third leg of a
cross-pair replication of USD/JPY Hypothesis I / EUR/USD Hypothesis E.

Executed EXACTLY as pre-registered in
`reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_E_PREREGISTRATION.md`. A magnitude/
impact comparison (block_bootstrap_difference), not a directional
correlation test.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_difference
from engine.fx_corpus import load_range, resample
from engine.fxgold_gbpusd_variant_budget import log_trial

ALPHA = 0.05
FOMC_PATH = "data/external_macro/fomc_meeting_dates.csv"
SYMBOL = "gbpusd"
SEP_MONTHS = {3, 6, 9, 12}

DEV_START, DEV_END = "2008-01-01", "2016-12-31"
VAL_START, VAL_END = "2017-01-01", "2020-12-31"


def build_reactions(start: str, end: str) -> pd.DataFrame:
    fomc = pd.read_csv(FOMC_PATH)
    fomc["fomc_statement_date"] = pd.to_datetime(fomc["fomc_statement_date"])
    fomc = fomc[(fomc["fomc_statement_date"] >= start) & (fomc["fomc_statement_date"] <= end)].copy()
    fomc["month"] = fomc["fomc_statement_date"].dt.month
    fomc["is_sep"] = fomc["month"].isin(SEP_MONTHS)

    load_start = max(pd.to_datetime(start) - pd.Timedelta(days=7), pd.Timestamp("2008-01-01"))
    minute = load_range(SYMBOL, str(load_start), str(pd.to_datetime(end) + pd.Timedelta(days=7)))
    daily = resample(minute, "1D")
    daily["date_only"] = pd.to_datetime(daily["timestamp"]).dt.tz_localize(None)
    daily = daily.sort_values("date_only").reset_index(drop=True)[["date_only", "close"]]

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


def main():
    print("Loading FOMC meeting dates (2008-2020) and GBP/USD daily closes...")

    print("\n" + "=" * 78)
    print(f"GATE 1 -- Development block ({DEV_START} to {DEV_END})")
    print("=" * 78)
    dev_reactions = build_reactions(DEV_START, DEV_END)
    dev_res, dev_n_sep, dev_n_inter = run_gate(dev_reactions, "Development")

    gate1_significant = dev_res.p_value < ALPHA
    gate1_correctly_signed = dev_res.point_estimate > 0  # SEP > intermeeting
    gate1_pass = gate1_significant and gate1_correctly_signed
    print(f"\nGate 1: significant={gate1_significant}, correctly_signed(SEP>intermeeting)={gate1_correctly_signed}")
    print(f"Gate 1: {'PASS' if gate1_pass else 'FAIL'}")

    print("\n" + "=" * 78)
    print(f"GATE 2 -- Validation block ({VAL_START} to {VAL_END}), reported for transparency")
    print("=" * 78)
    val_reactions = build_reactions(VAL_START, VAL_END)
    val_res, val_n_sep, val_n_inter = run_gate(val_reactions, "Validation")

    gate2_significant = val_res.p_value < ALPHA
    gate2_correctly_signed = val_res.point_estimate > 0
    gate2_pass = gate2_significant and gate2_correctly_signed
    print(f"\nGate 2: significant={gate2_significant}, correctly_signed(SEP>intermeeting)={gate2_correctly_signed}")
    print(f"Gate 2: {'PASS' if gate2_pass else 'FAIL'}")

    supported = gate1_pass and gate2_pass

    print("\n" + "=" * 78)
    print("HYPOTHESIS FXGOLD_GBPUSD_E RESULT: FOMC meeting-tier |reaction| magnitude comparison")
    print("=" * 78)
    print(f"Dev:  diff={dev_res.point_estimate:+.5f}, p={dev_res.p_value:.4f} (n_sep={dev_n_sep}, n_inter={dev_n_inter})")
    print(f"Val:  diff={val_res.point_estimate:+.5f}, p={val_res.p_value:.4f} (n_sep={val_n_sep}, n_inter={val_n_inter})")
    print(f"=== DECISION: FXGOLD_GBPUSD_E {'SUPPORTED' if supported else 'NOT SUPPORTED'} ===")

    trial = log_trial(
        hypothesis_id="FXGOLD_GBPUSD_E_fomc_meeting_tier_impact",
        description="FOMC meeting-tier volatility-impact comparison (SEP quarterly meetings vs intermeeting "
                    "decisions), |2-day reaction return| magnitude via block_bootstrap_difference -- third leg "
                    "of a cross-pair replication of USD/JPY Hypothesis I (SUPPORTED) and EUR/USD Hypothesis E, "
                    "raw-edge test",
        parameters={
            "alpha": ALPHA, "sep_months": sorted(SEP_MONTHS),
            "dev_block": f"{DEV_START}..{DEV_END}", "val_block": f"{VAL_START}..{VAL_END}",
            "gate1_pass": bool(gate1_pass), "gate2_pass": bool(gate2_pass),
            "dev_n_sep": dev_n_sep, "dev_n_inter": dev_n_inter,
        },
        fold_or_split=f"{DEV_START}..{DEV_END} development block",
        phase="5",
        n_bets=dev_n_sep + dev_n_inter,
        sharpe_ratio=None,
        return_series=dev_reactions["abs_reaction_ret"].tolist(),
        return_series_horizon="2d",
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
