"""FX & XAU/USD track, GBP/USD Phase 5 -- Hypothesis F: FOMC meeting-tier
volatility impact, single-gate out-of-sample confirmation on this track's
own standard 2022-2024 validation window -- the third and final leg of
this specific replication (USD/JPY Hypothesis J, EUR/USD Hypothesis F).

Executed EXACTLY as pre-registered in
`reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_F_PREREGISTRATION.md`.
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

GATE_START, GATE_END = "2022-01-01", "2024-12-31"


def build_reactions(start: str, end: str) -> pd.DataFrame:
    fomc = pd.read_csv(FOMC_PATH)
    fomc["fomc_statement_date"] = pd.to_datetime(fomc["fomc_statement_date"])
    fomc = fomc[(fomc["fomc_statement_date"] >= start) & (fomc["fomc_statement_date"] <= end)].copy()
    fomc["month"] = fomc["fomc_statement_date"].dt.month
    fomc["is_sep"] = fomc["month"].isin(SEP_MONTHS)

    minute = load_range(SYMBOL, str(pd.to_datetime(start) - pd.Timedelta(days=7)),
                         str(pd.to_datetime(end) + pd.Timedelta(days=7)))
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


def main():
    print("Loading FOMC meeting dates (2008-2026) and GBP/USD daily closes...")
    print(f"\nGATE (single, decisive) -- {GATE_START} to {GATE_END} (this track's own standard validation window)")

    reactions = build_reactions(GATE_START, GATE_END)
    sep = reactions[reactions["is_sep"]]["abs_reaction_ret"].tolist()
    inter = reactions[~reactions["is_sep"]]["abs_reaction_ret"].tolist()
    print(f"  SEP meetings: n={len(sep)}, mean|reaction|={np.mean(sep):.5f}")
    print(f"  Intermeeting: n={len(inter)}, mean|reaction|={np.mean(inter):.5f}")

    res = block_bootstrap_difference(sep, inter, block_size_a=1, block_size_b=1, n_bootstrap=5000, seed=0)
    print(f"  Difference (SEP - intermeeting): {res.point_estimate:+.5f}, p={res.p_value:.4f}, "
          f"CI=[{res.ci_low:+.5f},{res.ci_high:+.5f}]")

    gate_significant = res.p_value < ALPHA
    gate_correctly_signed = res.point_estimate > 0
    gate_pass = gate_significant and gate_correctly_signed
    print(f"\nGate: significant={gate_significant}, correctly_signed(SEP>intermeeting)={gate_correctly_signed}")
    print(f"Gate: {'PASS' if gate_pass else 'FAIL'}")

    print("\n" + "=" * 78)
    print("HYPOTHESIS FXGOLD_GBPUSD_F RESULT: FOMC meeting-tier confirmation, 2022-2024 standard window")
    print("=" * 78)
    print(f"n_sep={len(sep)}, n_inter={len(inter)}, diff={res.point_estimate:+.5f}, p={res.p_value:.4f}")
    print(f"=== DECISION: FXGOLD_GBPUSD_F {'CONFIRMED' if gate_pass else 'NOT CONFIRMED'} "
          f"(Hypothesis E's own NOT SUPPORTED disposition is unaffected either way) ===")

    trial = log_trial(
        hypothesis_id="FXGOLD_GBPUSD_F_fomc_meeting_tier_standard_window_confirmation",
        description="FOMC meeting-tier volatility-impact construction (identical to Hypothesis E), single-gate "
                    "out-of-sample confirmation test on this track's own standard 2022-2024 validation window "
                    "-- third and final leg of this replication (USD/JPY Hypothesis J, EUR/USD Hypothesis F), "
                    "raw-edge test",
        parameters={
            "alpha": ALPHA, "sep_months": sorted(SEP_MONTHS),
            "gate_block": f"{GATE_START}..{GATE_END}",
            "gate_pass": bool(gate_pass), "n_sep": len(sep), "n_inter": len(inter),
        },
        fold_or_split=f"{GATE_START}..{GATE_END} (this track's standard validation window)",
        phase="5",
        n_bets=len(sep) + len(inter),
        sharpe_ratio=None,
        return_series=reactions["abs_reaction_ret"].tolist(),
        return_series_horizon="2d",
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
