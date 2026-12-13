"""FX & XAU/USD track, cross-pair Phase 10 -- leave-one-month-out
(jackknife) robustness diagnostic on the CFNAI family's own striking,
tightly-clustered validation-block passes (Hypotheses GBPUSD-JJ,
EURUSD-KK, USDJPY-MM, pooled as Cross-Pair Hypothesis NN).

Diagnostic, NOT logged against the variant budget (USD/JPY's own budget
is fully exhausted regardless). A year-by-year breakdown (the usual
diagnostic style used elsewhere in this track) is a poor fit here: the
validation block is only 35 monthly observations across 3 years (~12 per
year), too thin for a meaningful per-year correlation, AND unlike the
dollar-momentum family's own 2020-concentration finding, 2020 itself is
not even inside this validation block (2022-2024) -- so a leave-one-month-
out jackknife is used instead, checking whether the pooled 35-month
result is driven by a small number of extreme observations or is
genuinely distributed across the sample.
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from scipy import stats

from engine.fx_corpus import load_range, resample

CFNAI_PATH = "data/external_macro/fred_cfnai.csv"
VAL_START, VAL_END = "2022-01-01", "2024-12-31"

# predicted sign per pair, per each hypothesis's own pre-registration
PAIRS = {
    "gbpusd": {"label": "GBP/USD-JJ", "predicted_sign": "negative"},
    "eurusd": {"label": "EUR/USD-KK", "predicted_sign": "negative"},
    "usdjpy": {"label": "USD/JPY-MM", "predicted_sign": "positive"},
}


def load_cfnai() -> pd.DataFrame:
    df = pd.read_csv(CFNAI_PATH)
    df["month"] = pd.to_datetime(df["observation_date"]).dt.to_period("M").dt.to_timestamp()
    df["cfnai_level"] = pd.to_numeric(df["CFNAI"], errors="coerce")
    return df.dropna(subset=["cfnai_level"])[["month", "cfnai_level"]]


def build_dataset(symbol: str, start: str, end: str) -> pd.DataFrame:
    minute = load_range(symbol, start, end)
    monthly = resample(minute, "MS")
    monthly = monthly.sort_values("timestamp").reset_index(drop=True)
    monthly = monthly.dropna(subset=["close"])
    monthly["month"] = pd.to_datetime(monthly["timestamp"]).dt.tz_localize(None).dt.to_period("M").dt.to_timestamp()

    cfnai = load_cfnai()
    merged = monthly[["month", "close"]].merge(cfnai, on="month", how="inner").sort_values("month").reset_index(drop=True)
    log_close = np.log(merged["close"].to_numpy())
    merged["fwd_ret"] = np.r_[log_close[1:] - log_close[:-1], [np.nan]]
    merged = merged[(merged["month"] >= pd.Timestamp(start)) & (merged["month"] <= pd.Timestamp(end))]
    return merged.dropna(subset=["cfnai_level", "fwd_ret"]).reset_index(drop=True)


def jackknife(df: pd.DataFrame, predicted_sign: str):
    x = df["cfnai_level"].to_numpy()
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
    print("Leave-one-month-out jackknife: CFNAI validation-block (2022-2024) correlations, GBPUSD-JJ/EURUSD-KK/USDJPY-MM\n")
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
