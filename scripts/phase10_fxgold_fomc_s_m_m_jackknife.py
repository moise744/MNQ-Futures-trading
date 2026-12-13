"""FX & XAU/USD track, cross-pair Phase 10 -- leave-one-meeting-out
jackknife robustness diagnostic on the FOMC decision-vs-minutes magnitude
family's own DEVELOPMENT-block result (Hypotheses USDJPY-S, EURUSD-M,
GBPUSD-M, pooled as Cross-Pair Hypothesis T -- Gate 1 (dev) PASSES at the
pooled level, Z=+2.2980, p=0.0108, the only one of this track's 4 pooled
meta-analyses whose DEV block, not validation block, is the one that
clears significance).

Diagnostic, NOT logged against the variant budget. A genuinely different
jackknife design from the CFNAI/RSAFS correlation-based ones: this family
uses block_bootstrap_difference on two GROUPS (decision days vs. minutes
days), not a correlation -- so "leave one meeting out" means removing
that meeting's own PAIRED decision-day and minutes-day observations
together (both group A's and group B's own entry for that meeting), then
recomputing the difference-of-means test.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_difference
from engine.fx_corpus import load_range, resample

BLOCK_SIZE = 5
FOMC_CSV = "data/external_macro/fomc_meeting_dates.csv"
MINUTES_LAG_DAYS = 21
DEV_START, DEV_END = "2011-01-01", "2021-12-31"

PAIRS = {
    "usdjpy": "USD/JPY-S",
    "eurusd": "EUR/USD-M",
    "gbpusd": "GBP/USD-M",
}


def build_daily(symbol: str, start: str, end: str) -> pd.DataFrame:
    minute = load_range(symbol, start, end)
    daily = resample(minute, "1D")
    daily["date_only"] = pd.to_datetime(daily["timestamp"]).dt.tz_localize(None)
    daily = daily.sort_values("date_only").reset_index(drop=True)
    daily = daily.dropna(subset=["open", "close"]).reset_index(drop=True)
    return daily[["date_only", "open", "close"]]


def two_day_reaction_for_date(daily: pd.DataFrame, dates: list, opens: np.ndarray, closes: np.ndarray, n: int, target_date):
    for i in range(n - 2):
        if pd.Timestamp(dates[i]).normalize() == target_date:
            return abs(np.log(closes[i + 2]) - np.log(opens[i]))
    return None


def main():
    fomc = pd.read_csv(FOMC_CSV)
    fomc["decision_date"] = pd.to_datetime(fomc["fomc_statement_date"]).dt.normalize()
    fomc["minutes_date"] = fomc["decision_date"] + pd.Timedelta(days=MINUTES_LAG_DAYS)
    dev_fomc = fomc[(fomc["decision_date"] >= DEV_START) & (fomc["decision_date"] <= DEV_END)].reset_index(drop=True)

    print(f"Leave-one-meeting-out jackknife: FOMC decision-vs-minutes |2-day reaction| difference, "
          f"development block (2011-2021), {len(dev_fomc)} meetings\n")
    print(f"{'Pair':<12}{'n_meetings':>11}{'full diff':>12}{'full p':>9}{'LOO diff min':>14}{'LOO diff max':>14}{'sign-stable':>13}")
    print("-" * 90)

    for symbol, label in PAIRS.items():
        daily = build_daily(symbol, DEV_START, DEV_END)
        dates = daily["date_only"].tolist()
        opens = daily["open"].to_numpy()
        closes = daily["close"].to_numpy()
        n = len(daily)

        # Precompute per-meeting decision/minutes values, dropping meetings with missing data
        meeting_vals = []
        for _, row in dev_fomc.iterrows():
            dv = two_day_reaction_for_date(daily, dates, opens, closes, n, row["decision_date"])
            mv = two_day_reaction_for_date(daily, dates, opens, closes, n, row["minutes_date"])
            if dv is not None and mv is not None:
                meeting_vals.append((dv, mv))

        decision_vals = [v[0] for v in meeting_vals]
        minutes_vals = [v[1] for v in meeting_vals]
        full_res = block_bootstrap_difference(
            decision_vals, minutes_vals, block_size_a=BLOCK_SIZE, block_size_b=BLOCK_SIZE, n_bootstrap=5000, seed=0,
        )

        loo_diffs = []
        n_meetings = len(meeting_vals)
        for i in range(n_meetings):
            dvs = decision_vals[:i] + decision_vals[i + 1:]
            mvs = minutes_vals[:i] + minutes_vals[i + 1:]
            res_i = block_bootstrap_difference(
                dvs, mvs, block_size_a=BLOCK_SIZE, block_size_b=BLOCK_SIZE, n_bootstrap=500, seed=0,
            )
            loo_diffs.append(res_i.point_estimate)
        loo_diffs = np.array(loo_diffs)
        sign_stable = np.sum(loo_diffs > 0)  # predicted positive for all three pairs (magnitude comparison)

        print(f"{label:<12}{n_meetings:>11}{full_res.point_estimate:>+12.6f}{full_res.p_value:>9.4f}"
              f"{loo_diffs.min():>+14.6f}{loo_diffs.max():>+14.6f}{sign_stable:>10}/{n_meetings}")


if __name__ == "__main__":
    main()
