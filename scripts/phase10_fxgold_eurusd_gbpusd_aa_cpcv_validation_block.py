"""FX & XAU/USD track, EUR/USD + GBP/USD Phase 10 -- CPCV path-stability
diagnostic on the VALIDATION BLOCK (2022-2024) correlations found by
Hypothesis AA (DFII10 10-year real yield) on both pairs, completing the
3-pair robustness picture for the real-yield family alongside the
already-run USD/JPY-CC CPCV check
(`phase10_fxgold_usdjpy_cc_cpcv_validation_block.py`, which found only
0.0% of combinatorial sub-samples both significant and correctly signed --
even less robust than the nominal-yield family's own already-fragile
10.7%). Reuses the identical methodology (8 groups, C(8,2)=28 paths,
block_bootstrap_correlation) for direct comparability across all three
pairs now.

Diagnostic, NOT logged against the variant budget.
"""
from __future__ import annotations

from itertools import combinations

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_correlation
from engine.fx_corpus import load_range, resample

VAL_START, VAL_END = "2022-01-01", "2024-12-31"
N_GROUPS = 8
DFII10_PATH = "data/external_macro/fred_dfii10.csv"


def build_panel(symbol: str) -> pd.DataFrame:
    pred = pd.read_csv(DFII10_PATH)
    pred["date_only"] = pd.to_datetime(pred["observation_date"]).dt.date
    pred = pred.sort_values("date_only")
    pred["DFII10"] = pd.to_numeric(pred["DFII10"], errors="coerce")
    pred["predictor_change"] = pred["DFII10"].diff()

    minute = load_range(symbol, VAL_START, VAL_END)
    daily = resample(minute, "1D")
    daily["date_only"] = pd.to_datetime(daily["timestamp"]).dt.date

    panel = daily[["date_only", "close"]].merge(
        pred[["date_only", "predictor_change"]], on="date_only", how="inner"
    )
    panel = panel.sort_values("date_only").reset_index(drop=True)
    panel = panel.dropna(subset=["predictor_change", "close"])

    close_arr = panel["close"].to_numpy()
    log_close = np.log(close_arr)
    panel["fwd_ret_1d"] = np.r_[log_close[1:] - log_close[:-1], [np.nan]]
    return panel.dropna(subset=["fwd_ret_1d", "predictor_change"]).reset_index(drop=True)


def run_cpcv(panel: pd.DataFrame, label: str):
    pooled = block_bootstrap_correlation(
        panel["predictor_change"].tolist(), panel["fwd_ret_1d"].tolist(),
        block_size=1, n_bootstrap=2000, seed=0,
    )
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    print(f"Reference (pooled validation block): n={pooled.n_observations}  "
          f"r={pooled.point_estimate:+.4f}  p={pooled.p_value:.4f}")

    group_ids = np.array_split(np.arange(len(panel)), N_GROUPS)
    paths = list(combinations(range(N_GROUPS), 2))
    print(f"C({N_GROUPS},2) = {len(paths)} combinatorial test paths\n")

    results = []
    for path_groups in paths:
        idx = np.concatenate([group_ids[g] for g in path_groups])
        path_data = panel.iloc[idx]
        if len(path_data) < 10:
            continue
        res = block_bootstrap_correlation(
            path_data["predictor_change"].tolist(), path_data["fwd_ret_1d"].tolist(),
            block_size=1, n_bootstrap=500, seed=0,
        )
        results.append({"groups": path_groups, "n": len(path_data), "r": res.point_estimate, "p": res.p_value})

    res_df = pd.DataFrame(results)
    same_sign_as_pooled = res_df["r"] > 0 if pooled.point_estimate > 0 else res_df["r"] < 0
    sig_and_same_sign = (res_df["p"] < 0.05) & same_sign_as_pooled
    print("PATH-LEVEL DISTRIBUTION")
    print(f"  Mean r:   {res_df['r'].mean():+.4f}")
    print(f"  Std dev:  {res_df['r'].std():.4f}")
    print(f"  Min/Max:  {res_df['r'].min():+.4f} / {res_df['r'].max():+.4f}")
    print(f"  Paths same sign as pooled: {same_sign_as_pooled.sum()}/{len(res_df)} "
          f"({100*same_sign_as_pooled.mean():.1f}%)")
    print(f"  Paths p<0.05 AND same sign as pooled: {sig_and_same_sign.sum()}/{len(res_df)} "
          f"({100*sig_and_same_sign.mean():.1f}%)")
    return res_df, pooled


def main():
    eur_panel = build_panel("eurusd")
    eur_res, eur_pooled = run_cpcv(eur_panel, "Hypothesis EURUSD-AA (DFII10) -- validation block CPCV")

    gbp_panel = build_panel("gbpusd")
    gbp_res, gbp_pooled = run_cpcv(gbp_panel, "Hypothesis GBPUSD-AA (DFII10) -- validation block CPCV")

    print(f"\n{'=' * 78}\nSUMMARY -- 3-PAIR REAL-YIELD (DFII10) CPCV COMPARISON\n{'=' * 78}")
    print(f"USD/JPY-CC:  0.0% sig+correct-sign (already reported)")
    eur_same = eur_res["r"] < 0 if eur_pooled.point_estimate < 0 else eur_res["r"] > 0
    eur_sig = (eur_res["p"] < 0.05) & eur_same
    print(f"EUR/USD-AA:  {100*eur_same.mean():.1f}% same-signed, {100*eur_sig.mean():.1f}% sig+correct-sign")
    gbp_same = gbp_res["r"] < 0 if gbp_pooled.point_estimate < 0 else gbp_res["r"] > 0
    gbp_sig = (gbp_res["p"] < 0.05) & gbp_same
    print(f"GBP/USD-AA:  {100*gbp_same.mean():.1f}% same-signed, {100*gbp_sig.mean():.1f}% sig+correct-sign")


if __name__ == "__main__":
    main()
