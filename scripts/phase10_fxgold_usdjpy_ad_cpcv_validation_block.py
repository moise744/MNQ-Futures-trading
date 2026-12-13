"""FX & XAU/USD track, USD/JPY Phase 10 -- CPCV path-stability diagnostic
on the VALIDATION BLOCK (2022-2024) correlations found by Hypotheses A
(DGS10 yield) and D (WTI oil), both of which showed a significant,
correctly-signed effect there despite failing (A) or nearly failing (D,
wrong sign) on the development block.

Diagnostic, NOT logged against the variant budget -- matches the
established MNQ-track precedent (Hypothesis XXX's own CPCV robustness
check, `scripts/phase10_hypothesis_xxx_cpcv.py`-equivalent pattern) and
this project's own general practice of running budget-free Stage 2/Phase 10
robustness diagnostics on an already-computed result rather than spending a
fresh trial. Purpose: check whether the validation-block "signal" is
genuinely stable across sub-periods, or concentrated in a narrow slice --
directly testing the "shared 2022-2024 dollar-uptrend confound" concern
raised in `reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_D_RESULTS.md`.
"""
from __future__ import annotations

from itertools import combinations

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_correlation
from engine.fx_corpus import load_range, resample

VAL_START, VAL_END = "2022-01-01", "2024-12-31"
N_GROUPS = 8
SYMBOL = "usdjpy"


def build_panel(predictor_path: str, predictor_col: str) -> pd.DataFrame:
    pred = pd.read_csv(predictor_path)
    pred["date_only"] = pd.to_datetime(pred["observation_date"]).dt.date
    pred = pred.sort_values("date_only")
    pred[predictor_col] = pd.to_numeric(pred[predictor_col], errors="coerce")
    pred["predictor_change"] = pred[predictor_col].diff()

    minute = load_range(SYMBOL, VAL_START, VAL_END)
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
    print(f"  Median r: {res_df['r'].median():+.4f}")
    print(f"  Std dev:  {res_df['r'].std():.4f}")
    print(f"  Min/Max:  {res_df['r'].min():+.4f} / {res_df['r'].max():+.4f}")
    print(f"  Paths same sign as pooled: {same_sign_as_pooled.sum()}/{len(res_df)} "
          f"({100*same_sign_as_pooled.mean():.1f}%)")
    print(f"  Paths p<0.05 AND same sign as pooled: {sig_and_same_sign.sum()}/{len(res_df)} "
          f"({100*sig_and_same_sign.mean():.1f}%)")

    # Which sub-periods (approx date ranges) drive the significant paths?
    sig_paths = res_df[sig_and_same_sign]
    if len(sig_paths) > 0:
        date_ranges = []
        for _, row in sig_paths.iterrows():
            g = row["groups"]
            g0start = panel.iloc[group_ids[g[0]][0]]["date_only"]
            g_last = max(g)
            g_end = panel.iloc[group_ids[g_last][-1]]["date_only"]
            date_ranges.append((g0start, g_end))
        earliest = min(d[0] for d in date_ranges)
        latest = max(d[1] for d in date_ranges)
        print(f"  Significant, correctly-signed paths span approx {earliest} to {latest} "
              f"(full validation block: {VAL_START} to {VAL_END})")
    return res_df


def main():
    a_panel = build_panel("data/external_macro/fred_dgs10.csv", "DGS10")
    a_res = run_cpcv(a_panel, "Hypothesis A (DGS10 10yr yield) -- validation block CPCV")

    d_panel = build_panel("data/external_macro/fred_dcoilwtico.csv", "DCOILWTICO")
    d_res = run_cpcv(d_panel, "Hypothesis D (WTI oil) -- validation block CPCV")

    print(f"\n{'=' * 78}\nSUMMARY\n{'=' * 78}")
    print(f"Hypothesis A: {(a_res['r'] > 0).mean()*100:.0f}% of paths positive-signed "
          f"(pooled was positive), {((a_res['p']<0.05)&(a_res['r']>0)).mean()*100:.0f}% sig+correct-sign")
    print(f"Hypothesis D: {(d_res['r'] > 0).mean()*100:.0f}% of paths positive-signed "
          f"(pooled was positive), {((d_res['p']<0.05)&(d_res['r']>0)).mean()*100:.0f}% sig+correct-sign")


if __name__ == "__main__":
    main()
