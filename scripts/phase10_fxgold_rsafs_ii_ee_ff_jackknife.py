"""FX & XAU/USD track, cross-pair Phase 10 -- leave-one-month-out
(jackknife) robustness diagnostic on the RSAFS family's own validation-
block correlations (Hypotheses USDJPY-II, EURUSD-EE, GBPUSD-FF, pooled as
Cross-Pair Hypothesis JJ, Gate 2 p=0.0004 -- this track's own third-
strongest pooled result).

Diagnostic, NOT logged against the variant budget. Extends the same
leave-one-out jackknife method just used for the CFNAI family
(`phase10_fxgold_cfnai_jj_kk_mm_jackknife.py`) to RSAFS's own pooled
validation-block finding, checking whether it is similarly robust or
driven by a handful of outlier months. RSAFS's own three individual
results showed more cross-pair heterogeneity than CFNAI's did (one
significant, one near-miss, one wrong-signed near-miss on the same block),
making this a genuinely different test of robustness, not a re-run of the
same question.
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from scipy import stats

from engine.fx_corpus import load_range, resample

RSAFS_PATH = "data/external_macro/fred_rsafs.csv"
VAL_START, VAL_END = "2022-01-01", "2024-12-31"

PAIRS = {
    "usdjpy": {"label": "USD/JPY-II", "predicted_sign": "positive"},
    "eurusd": {"label": "EUR/USD-EE", "predicted_sign": "negative"},
    "gbpusd": {"label": "GBP/USD-FF", "predicted_sign": "negative"},
}


def load_rsafs() -> pd.DataFrame:
    df = pd.read_csv(RSAFS_PATH)
    df["month"] = pd.to_datetime(df["observation_date"]).dt.to_period("M").dt.to_timestamp()
    df["RSAFS"] = pd.to_numeric(df["RSAFS"], errors="coerce")
    df = df.dropna(subset=["RSAFS"]).sort_values("month").reset_index(drop=True)
    log_rsafs = np.log(df["RSAFS"].to_numpy())
    df["rsafs_growth"] = np.r_[[np.nan], log_rsafs[1:] - log_rsafs[:-1]]
    return df.dropna(subset=["rsafs_growth"])[["month", "rsafs_growth"]]


def build_dataset(symbol: str, start: str, end: str) -> pd.DataFrame:
    minute = load_range(symbol, start, end)
    monthly = resample(minute, "MS")
    monthly = monthly.sort_values("timestamp").reset_index(drop=True)
    monthly = monthly.dropna(subset=["close"])
    monthly["month"] = pd.to_datetime(monthly["timestamp"]).dt.tz_localize(None).dt.to_period("M").dt.to_timestamp()

    rsafs = load_rsafs()
    merged = monthly[["month", "close"]].merge(rsafs, on="month", how="inner").sort_values("month").reset_index(drop=True)
    log_close = np.log(merged["close"].to_numpy())
    merged["fwd_ret"] = np.r_[log_close[1:] - log_close[:-1], [np.nan]]
    merged = merged[(merged["month"] >= pd.Timestamp(start)) & (merged["month"] <= pd.Timestamp(end))]
    return merged.dropna(subset=["rsafs_growth", "fwd_ret"]).reset_index(drop=True)


def jackknife(df: pd.DataFrame, predicted_sign: str):
    x = df["rsafs_growth"].to_numpy()
    y = df["fwd_ret"].to_numpy()
    n = len(x)
    full_r, full_p = stats.pearsonr(x, y)

    loo_r = []
    for i in range(n):
        mask = np.ones(n, dtype=bool)
        mask[i] = False
        r_i, _ = stats.pearsonr(x[mask], y[mask])
        loo_r.append(r_i)
    loo_r = np.array(loo_r)

    sign_expected = 1 if predicted_sign == "positive" else -1
    still_correct_signed = np.sum(np.sign(loo_r) == sign_expected)

    return {
        "n": n, "full_r": full_r, "full_p": full_p,
        "loo_r_min": loo_r.min(), "loo_r_max": loo_r.max(), "loo_r_std": loo_r.std(),
        "still_correct_signed": still_correct_signed,
    }


def main():
    print("Leave-one-month-out jackknife: RSAFS validation-block (2022-2024) correlations, USDJPY-II/EURUSD-EE/GBPUSD-FF\n")
    print(f"{'Pair':<14}{'n':>4}{'full r':>10}{'full p':>10}{'LOO r min':>12}{'LOO r max':>12}{'LOO r std':>11}{'sign-stable':>13}")
    print("-" * 90)
    for symbol, meta in PAIRS.items():
        df = build_dataset(symbol, VAL_START, VAL_END)
        res = jackknife(df, meta["predicted_sign"])
        print(f"{meta['label']:<14}{res['n']:>4}{res['full_r']:>+10.4f}{res['full_p']:>10.4f}"
              f"{res['loo_r_min']:>+12.4f}{res['loo_r_max']:>+12.4f}{res['loo_r_std']:>11.4f}"
              f"{res['still_correct_signed']:>10}/{res['n']}")


if __name__ == "__main__":
    main()
