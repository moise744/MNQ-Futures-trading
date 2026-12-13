"""Owner-directed candidate, second pass on the unconventional-timeframe
idea: does short-horizon return AUTOCORRELATION (does bar t's return
predict bar t+1's return, at a given bar-aggregation length) behave
differently at unconventional bar periods (2, 7, 13, 22, 37, 47, 67, 90
minutes) than at conventional ones (1, 5, 10, 15, 20, 30, 45, 60 minutes)?

Distinct from yesterday's two swept mechanisms (opening-range breakout;
first-N-minutes-predicts-last-N-minutes momentum) -- this tests bar-to-bar
serial correlation across the WHOLE session, resampled at each candidate
bar length, not just two special windows at the open/close.

Real academic grounding (0.6): short-horizon return autocorrelation is
classic, heavily-studied microstructure territory (Lo & MacKinlay 1988 and
descendants) -- very short bars typically show NEGATIVE autocorrelation
(bid-ask bounce / microstructure noise), which can flip toward positive at
longer aggregation as genuine order-flow/information persistence dominates
noise. Named loser (0.6): liquidity-consuming traders whose own price
impact creates the short-horizon mean-reversion noise-traders get picked
off by, or (if positive autocorrelation is found at some horizon)
participants who don't react to genuine short-term order-flow persistence.

Explicit multiple-testing warning (0.5/0.7/0.19): 18 bar lengths tested.
Naive Bonferroni bar for this many tries: p < 0.05/18 = 0.0028. All results
reported in full below, none cherry-picked.

Data: MNQ 1-minute OHLCV, 2020-2023 development block, cash session
(09:30-16:00 ET) resampled to each candidate bar length. Not a
pre-registered hypothesis test. Block-bootstrap significance. No decision
rule. Not logged against the variant budget (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

from datetime import date, time

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation, block_bootstrap_mean

CASH_OPEN = time(9, 30)
CASH_CLOSE = time(16, 0)

UNCONVENTIONAL_MINUTES = [2, 7, 13, 22, 37, 47, 67, 90]
CONVENTIONAL_MINUTES = [1, 5, 10, 15, 20, 30, 45, 60]
N_BOOTSTRAP = 3000


def compute_bar_returns(minute_close: pd.Series, bar_minutes: int) -> pd.Series:
    """Resamples to `bar_minutes` bars WITHIN each cash session separately (never spanning
    the overnight gap, so a bar's return never silently straddles two different sessions)."""
    ny_index = minute_close.index.tz_convert("America/New_York")
    frame = pd.DataFrame({"close": minute_close.to_numpy(), "ny_time": ny_index.time, "ny_date": ny_index.date},
                          index=minute_close.index)
    all_rets = []
    for ny_date, day_df in frame.groupby("ny_date"):
        session = day_df[(day_df["ny_time"] >= CASH_OPEN) & (day_df["ny_time"] <= CASH_CLOSE)]
        if len(session) < 2 * bar_minutes:
            continue
        bar_closes = session["close"].iloc[bar_minutes - 1::bar_minutes]
        if len(bar_closes) < 3:
            continue
        rets = bar_closes.diff().dropna()
        all_rets.append(rets)
    if not all_rets:
        return pd.Series(dtype=float)
    return pd.concat(all_rets)


def main():
    print("Loading MNQ 1-minute continuous front-month series, 2020-2023 (development block)...")
    df = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    close = df["close"]
    print(f"  {close.index.tz_convert('America/New_York').date.__len__()} total 1-minute bars loaded")

    all_windows = sorted(set(UNCONVENTIONAL_MINUTES) | set(CONVENTIONAL_MINUTES))
    labels = {w: ("unconventional" if w in UNCONVENTIONAL_MINUTES else "conventional") for w in all_windows}

    print(f"\n=== Bar-to-bar (lag-1) return autocorrelation, within-session, across {len(all_windows)} "
          f"bar lengths ===")
    results = {}
    for w in all_windows:
        rets = compute_bar_returns(close, w)
        if len(rets) < 100:
            print(f"  {w:>4}min ({labels[w]:>14}): too few bars ({len(rets)}), skipped")
            continue
        r_t = rets.iloc[:-1].to_numpy()
        r_tp1 = rets.iloc[1:].to_numpy()
        res = block_bootstrap_correlation(list(r_t), list(r_tp1), block_size=1, n_bootstrap=N_BOOTSTRAP, seed=0)
        results[w] = res
        flag = " <-- p<0.05" if res.p_value < 0.05 else ""
        print(f"  {w:>4}min ({labels[w]:>14}): n={len(r_t):>6}, r={res.point_estimate:+.4f}, "
              f"p={res.p_value:.4f}{flag}")

    print("\n=== Economic-significance check for any window crossing p<0.05: sign(bar t return) predicts "
          "bar t+1's return, simple trading rule ===")
    for w, res in results.items():
        if res.p_value >= 0.05:
            continue
        rets = compute_bar_returns(close, w)
        r_t = rets.iloc[:-1].to_numpy()
        r_tp1 = rets.iloc[1:].to_numpy()
        side = np.sign(r_t)
        pnl = side * r_tp1
        pnl_valid = pnl[side != 0]
        res_pnl = block_bootstrap_mean(list(pnl_valid), block_size=1, n_bootstrap=N_BOOTSTRAP, seed=0)
        print(f"  {w}min: n={res_pnl.n_observations}, mean P&L={res_pnl.point_estimate:+.3f}pts/bar, "
              f"p={res_pnl.p_value:.4f}")

    print("\n=== Cost-realism check for the 1min hit (huge n, p=0.0000, but is the gross edge economically "
          "meaningful before even reaching cost?) -- this project's own standard round-trip cost tiers "
          "(LOW/MEDIUM/HIGH = 0.5/1.0/2.0pts, phase7_hypothesis_s_cost_viability.py convention) ===")
    if 1 in results:
        rets = compute_bar_returns(close, 1)
        r_t = rets.iloc[:-1].to_numpy()
        r_tp1 = rets.iloc[1:].to_numpy()
        side = np.sign(r_t)
        pnl_gross = side * r_tp1
        pnl_valid = pnl_gross[side != 0]
        for label, cost_pts in [("Gross", 0.0), ("LOW (0.5pt RT)", 0.5), ("MEDIUM (1.0pt RT)", 1.0),
                                 ("HIGH (2.0pt RT)", 2.0)]:
            net = pnl_valid - cost_pts
            res_c = block_bootstrap_mean(list(net), block_size=1, n_bootstrap=2000, seed=0)
            print(f"  {label:20s}: mean={res_c.point_estimate:+.4f}pts/bar, p={res_c.p_value:.4f}")

    n_tests = len(all_windows)
    bonferroni_bar = 0.05 / n_tests
    print(f"\n{n_tests} bar lengths tested. Naive Bonferroni bar: p < {bonferroni_bar:.4f}. "
          "All results reported in full, none cherry-picked. Discovery-phase, not logged against "
          "the variant budget.")


if __name__ == "__main__":
    main()
