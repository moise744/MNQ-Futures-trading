"""Discovery-phase evidence-gathering: cross-market overnight information
spillover -- do Nikkei 225 and DAX session returns (both trading BEFORE, or
mostly before, MNQ's own US cash session) predict MNQ's same-day and
forward returns? Genuinely new to this project: the first candidate using
externally-observed FOREIGN EQUITY index price action as a leading signal,
distinct from the already-closed conditional-overnight-reversal candidate
(which tested MNQ's OWN overnight price action, a noise-trader-liquidity
story, not genuine cross-market information transmission).

Real academic grounding (0.6, searched, not folklore-only): the "meteor
shower vs. heat wave" volatility/return-spillover literature across
non-overlapping time-zone trading sessions (Engle, Ito & Lin 1990 and
descendants), plus a directly on-topic recent paper (2025/2026, "Turning
cross index overnight returns into feasible forecasts of morning gaps,"
ScienceDirect) that examined DAX and Nikkei 225 specifically as overnight
predictors of morning gaps -- that paper's own summary (from search results,
full text paywalled) reported WEAK effects for both, an explicit low-prior
signal stated here for transparency, not silently omitted. Named loser:
US participants trading the cash open without incorporating information
already revealed during the Asian/European sessions that traded ahead of
them.

Timing honesty note (0.4): Nikkei's own trading day closes well before the
US session opens (Tokyo ~14:00-15:00 JST close = ~00:00-01:00 ET, same
Gregorian date as the US session that follows) -- a clean "leads" match.
DAX's session (09:00-17:30 CET = 03:00-11:30 ET) closes AFTER the US 09:30
ET open, so its own full-day return includes ~2 hours of US-session overlap
-- mostly, not entirely, pre-US-open information. This is disclosed
explicitly rather than glossed over; only daily (not intraday) DAX data was
used, so a fully clean pre-9:30-ET-only DAX return isn't constructed here.

Data: Nikkei 225 (^N225) and DAX (^GDAXI), Yahoo Finance, this session
(`build_intl_indices_dataset.py`) + MNQ's own already-owned OHLCV. Not a
pre-registered hypothesis test. Block-bootstrap significance throughout.
No decision rule. Not logged against the variant budget (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd
from scipy import stats

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation, block_bootstrap_mean

N225_PATH = "data/intl_indices/n225_daily_2020_2023.csv"
GDAXI_PATH = "data/intl_indices/gdaxi_daily_2020_2023.csv"
HORIZONS = {"1d": 1, "5d": 5, "20d": 20}


def load_and_merge():
    n225 = pd.read_csv(N225_PATH)
    n225["date_only"] = pd.to_datetime(n225["date"], utc=True).dt.date
    gdaxi = pd.read_csv(GDAXI_PATH)
    gdaxi["date_only"] = pd.to_datetime(gdaxi["date"], utc=True).dt.date

    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    daily = minute.resample("1D").agg({"close": "last"}).dropna()
    daily = daily.reset_index().rename(columns={daily.index.name or "index": "ts"})
    daily["date_only"] = daily["ts"].dt.date

    panel = daily[["date_only", "close"]].merge(n225[["date_only", "n225_close"]], on="date_only", how="left")
    panel = panel.merge(gdaxi[["date_only", "gdaxi_close"]], on="date_only", how="left")
    panel = panel.sort_values("date_only").reset_index(drop=True)
    return panel


def run_checks(panel: pd.DataFrame, signal_col: str, ret_col: str, label: str):
    panel = panel.copy()
    panel[ret_col] = 100 * panel[signal_col].pct_change()
    panel["mnq_ret_pct"] = 100 * panel["close"].pct_change()

    print(f"\n--- {label} ---")
    print(f"  {panel[ret_col].notna().sum()} days with a valid {label} return")

    print(f"  Check A (same calendar-date match: {label}'s own session return vs. MNQ's SAME-date return):")
    valid = panel.dropna(subset=[ret_col, "mnq_ret_pct"])
    res = block_bootstrap_correlation(valid[ret_col].tolist(), valid["mnq_ret_pct"].tolist(),
                                       block_size=5, n_bootstrap=5000, seed=0)
    print(f"    n={res.n_observations}, r={res.point_estimate:+.4f}, p={res.p_value:.4f}, "
          f"CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}]")

    close_arr = panel["close"].to_numpy()
    for h_label, h in HORIZONS.items():
        panel[f"fwd_ret_{h_label}"] = np.r_[close_arr[h:] - close_arr[:-h], [np.nan] * h]

    print(f"  Check B ({label}'s return predicting MNQ's FORWARD return, 1/5/20d, using {label}'s "
          f"return realized on date t to predict MNQ's return from date t's close onward):")
    for h_label, h in HORIZONS.items():
        col = f"fwd_ret_{h_label}"
        sub = panel.dropna(subset=[col, ret_col])
        res_h = block_bootstrap_correlation(sub[ret_col].tolist(), sub[col].tolist(), block_size=max(h, 1),
                                             n_bootstrap=5000, seed=0)
        print(f"    {h_label}: n={len(sub)}, r={res_h.point_estimate:+.4f}, p={res_h.p_value:.4f}")

    print(f"  Check C (regime breakdown by year, Check A's same-date match):")
    valid2 = valid.copy()
    valid2["year"] = pd.to_datetime(valid2["date_only"]).dt.year
    for yr, sub in valid2.groupby("year"):
        if len(sub) < 30:
            continue
        r, p = stats.pearsonr(sub[ret_col], sub["mnq_ret_pct"])
        print(f"    {yr}: n={len(sub)}, naive r={r:+.4f}, p={p:.4f}")


def main():
    print("Loading MNQ, Nikkei 225, and DAX daily closes...")
    panel = load_and_merge()
    print(f"  {len(panel)} total MNQ trading days")

    run_checks(panel, "n225_close", "n225_ret_pct", "Nikkei 225")
    run_checks(panel, "gdaxi_close", "gdaxi_ret_pct", "DAX")

    print("\n=== Follow-up: DAX's 1d-forward result was the only Check-B hit (p=0.042) -- regime "
          "breakdown by year before trusting it ===")
    panel2 = panel.copy()
    panel2["gdaxi_ret_pct"] = 100 * panel2["gdaxi_close"].pct_change()
    close_arr = panel2["close"].to_numpy()
    panel2["fwd_ret_1d"] = np.r_[close_arr[1:] - close_arr[:-1], [np.nan]]
    sub = panel2.dropna(subset=["gdaxi_ret_pct", "fwd_ret_1d"]).copy()
    sub["year"] = pd.to_datetime(sub["date_only"]).dt.year
    for yr, ysub in sub.groupby("year"):
        if len(ysub) < 30:
            continue
        r, p = stats.pearsonr(ysub["gdaxi_ret_pct"], ysub["fwd_ret_1d"])
        print(f"  {yr}: n={len(ysub)}, naive r={r:+.4f}, p={p:.4f}")

    print("\nAll checks are exploratory/descriptive (Discovery phase). No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
