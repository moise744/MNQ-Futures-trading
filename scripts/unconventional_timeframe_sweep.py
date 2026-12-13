"""Owner-directed candidate: does testing UNCONVENTIONAL (non-round) intraday
window lengths -- 2, 7, 13, 22, 37, 47, 90 minutes, etc. -- reveal structure
that the standard, everyone-watches-them round numbers (5, 15, 30, 60 min)
don't, on the theory that heavily-watched round-number windows are more
likely to be arbitraged/crowded out? This is explicitly a SWEEP across many
window lengths for two mechanisms already tested today at round numbers
(opening-range breakout / TORB, and first-N-minutes-predicts-last-N-minutes
momentum / GHLZ), extended honestly across a much wider, mixed odd+round
set so the "unconventional beats conventional" theory can be checked
directly rather than assumed.

**Explicit multiple-testing warning, stated up front per RESEARCH_RULES.md 0.5/0.7/
0.19**: this script deliberately tests MANY window lengths per mechanism
(17 total per mechanism: 10 unconventional + 7 conventional/control). This
is a genuine expansion of the search space, not a single clean test -- ALL
results are reported honestly below, none cherry-picked, and any individual
p<0.05 hit among 17+ tries is interpreted with the appropriate skepticism
(a naive Bonferroni bar for 17 tries is p<0.05/17=0.0029) before being
treated as a lead, exactly the discipline already applied to every
extreme-subset "hit" this session (SMH, HYG/IEF credit proxy).

Mechanism 1 (ORB/TORB, reusing today's construction): resistance/support =
high/low of the first N minutes of the cash session; a later crossing
triggers a same-direction trade, closed at session end.

Mechanism 2 (first-N-minutes-predicts-last-N-minutes momentum, reusing
today's Gao/Han/Li/Zhou-style construction): does the first N minutes'
return (from prior close) predict the last N minutes' return (into the
close)?

Data: MNQ 1-minute OHLCV, 2020-2023 development block, cash session
(09:30-16:00 ET). Not a pre-registered hypothesis test. Block-bootstrap
significance throughout (block_size=1). No decision rule. Not logged
against the variant budget (RESEARCH_RULES.md 0.20) -- Discovery-phase sweep.
"""
from __future__ import annotations

from datetime import date, time, timedelta

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation, block_bootstrap_mean

CASH_OPEN = time(9, 30)
CASH_CLOSE = time(16, 0)
SESSION_MINUTES = 390  # 09:30-16:00 ET

# Unconventional (non-round) windows the owner specifically asked about, plus a few more spanning the range.
UNCONVENTIONAL_MINUTES = [2, 7, 13, 22, 37, 47, 67, 90, 113, 150]
# Standard/round windows already tested today (probe=1/5/15/30) plus a few more, as the control group.
CONVENTIONAL_MINUTES = [1, 5, 10, 15, 20, 30, 45, 60]

N_BOOTSTRAP = 3000


def build_ny_frame(close: pd.Series) -> pd.DataFrame:
    ny_index = close.index.tz_convert("America/New_York")
    return pd.DataFrame(
        {"close": close.to_numpy(), "ny_time": ny_index.time, "ny_date": ny_index.date},
        index=close.index,
    )


def torb_pnl_for_window(frame: pd.DataFrame, window_minutes: int) -> list[float]:
    pnls = []
    for ny_date, day_df in frame.groupby("ny_date"):
        session = day_df[(day_df["ny_time"] >= CASH_OPEN) & (day_df["ny_time"] <= CASH_CLOSE)]
        if len(session) < window_minutes + 5:
            continue
        observed = session.iloc[:window_minutes]
        rest = session.iloc[window_minutes:]
        if len(observed) == 0 or len(rest) == 0:
            continue
        resistance = observed["close"].max()
        support = observed["close"].min()
        close_px = session["close"].iloc[-1]
        rest_vals = rest["close"].to_numpy()
        above = np.where(rest_vals > resistance)[0]
        below = np.where(rest_vals < support)[0]
        first_above = above[0] if len(above) > 0 else None
        first_below = below[0] if len(below) > 0 else None
        if first_above is not None and (first_below is None or first_above < first_below):
            pnls.append(close_px - rest_vals[first_above])
        elif first_below is not None:
            pnls.append(-(close_px - rest_vals[first_below]))
    return pnls


def momentum_pairs_for_window(frame: pd.DataFrame, window_minutes: int) -> tuple[list[float], list[float]]:
    r_first, r_last = [], []
    dates = sorted(frame["ny_date"].unique())
    prev_close_px = None
    for ny_date in dates:
        day_df = frame[frame["ny_date"] == ny_date]
        session = day_df[(day_df["ny_time"] >= CASH_OPEN) & (day_df["ny_time"] <= CASH_CLOSE)]
        if len(session) < 2 * window_minutes + 1:
            prev_close_px = session["close"].iloc[-1] if len(session) else prev_close_px
            continue
        p_first_end = session["close"].iloc[window_minutes - 1]
        # Price N minutes before the close, so "last N minutes' return" = close_px - p_last_start is a
        # genuine N-minute return, not a degenerate zero (off-by-one bug caught before this ran: using
        # iloc[-window_minutes] instead of iloc[-(window_minutes+1)] made window=1's "last return" always
        # close_px - close_px = 0, a constant series that crashed the correlation bootstrap).
        p_last_start = session["close"].iloc[-(window_minutes + 1)]
        close_px = session["close"].iloc[-1]
        if prev_close_px is not None:
            r_first.append(p_first_end - prev_close_px)
            r_last.append(close_px - p_last_start)
        prev_close_px = close_px
    return r_first, r_last


def run_mechanism1(frame, label, windows):
    print(f"\n=== Mechanism 1 (ORB/TORB breakout) -- {label} windows ===")
    for w in windows:
        pnls = torb_pnl_for_window(frame, w)
        if len(pnls) < 30:
            print(f"  {w:>4}min: too few signal days ({len(pnls)}), skipped")
            continue
        res = block_bootstrap_mean(pnls, block_size=1, n_bootstrap=N_BOOTSTRAP, seed=0)
        flag = " <-- p<0.05" if res.p_value < 0.05 else ""
        print(f"  {w:>4}min: n={len(pnls):>4}, mean={res.point_estimate:+7.2f}pt, p={res.p_value:.4f}{flag}")


def run_mechanism2(frame, label, windows):
    print(f"\n=== Mechanism 2 (first-N-min predicts last-N-min) -- {label} windows ===")
    for w in windows:
        r_first, r_last = momentum_pairs_for_window(frame, w)
        if len(r_first) < 30:
            print(f"  {w:>4}min: too few observations ({len(r_first)}), skipped")
            continue
        res = block_bootstrap_correlation(r_first, r_last, block_size=1, n_bootstrap=N_BOOTSTRAP, seed=0)
        flag = " <-- p<0.05" if res.p_value < 0.05 else ""
        print(f"  {w:>4}min: n={len(r_first):>4}, r={res.point_estimate:+.4f}, p={res.p_value:.4f}{flag}")


def regime_check_mechanism2(frame, windows):
    print(f"\n=== Follow-up: regime breakdown for Mechanism 2's significant/near-significant large windows "
          f"(60/90/113/150min) -- stable across years, or driven by one regime? Also: is this just large "
          f"windows mechanically capturing same-day trend (first+last N covering most of a 390min session), "
          f"not a genuine leading-indicator effect? ===")
    import pandas as pd
    from scipy import stats
    dates = sorted(frame["ny_date"].unique())
    for w in windows:
        r_first, r_last, yrs = [], [], []
        prev_close_px = None
        for ny_date in dates:
            day_df = frame[frame["ny_date"] == ny_date]
            session = day_df[(day_df["ny_time"] >= CASH_OPEN) & (day_df["ny_time"] <= CASH_CLOSE)]
            if len(session) < 2 * w + 1:
                prev_close_px = session["close"].iloc[-1] if len(session) else prev_close_px
                continue
            p_first_end = session["close"].iloc[w - 1]
            p_last_start = session["close"].iloc[-(w + 1)]
            close_px = session["close"].iloc[-1]
            if prev_close_px is not None:
                r_first.append(p_first_end - prev_close_px)
                r_last.append(close_px - p_last_start)
                yrs.append(pd.Timestamp(ny_date).year)
            prev_close_px = close_px
        df = pd.DataFrame({"r_first": r_first, "r_last": r_last, "year": yrs})
        print(f"  --- window={w}min ---")
        for yr, sub in df.groupby("year"):
            if len(sub) < 30:
                continue
            r, p = stats.pearsonr(sub["r_first"], sub["r_last"])
            print(f"    {yr}: n={len(sub)}, naive r={r:+.4f}, p={p:.4f}")
        # Overlap fraction: what % of the session do first-N and last-N windows jointly cover?
        coverage_pct = 100 * (2 * w) / SESSION_MINUTES
        print(f"    (first {w}min + last {w}min = {coverage_pct:.0f}% of the {SESSION_MINUTES}min session)")


def main():
    print("Loading MNQ 1-minute continuous front-month series, 2020-2023 (development block)...")
    df = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    frame = build_ny_frame(df["close"])
    print(f"  {frame['ny_date'].nunique()} total trading days")

    all_windows = sorted(set(UNCONVENTIONAL_MINUTES) | set(CONVENTIONAL_MINUTES))
    labels = {w: ("unconventional" if w in UNCONVENTIONAL_MINUTES and w not in CONVENTIONAL_MINUTES
                  else "conventional") for w in all_windows}

    run_mechanism1(frame, "ALL (mixed, run once per window, labeled below)", all_windows)
    print("\n  Window-type key:", {w: labels[w] for w in all_windows})

    run_mechanism2(frame, "ALL (mixed, run once per window, labeled below)", all_windows)
    regime_check_mechanism2(frame, [60, 90, 113, 150])
    print("\n  Window-type key:", {w: labels[w] for w in all_windows})

    n_tests_per_mechanism = len(all_windows)
    bonferroni_bar = 0.05 / n_tests_per_mechanism
    print(f"\n{n_tests_per_mechanism} windows tested per mechanism ({n_tests_per_mechanism*2} tests total). "
          f"Naive Bonferroni bar for significance at this many tries: p < {bonferroni_bar:.4f}. "
          "All results reported above in full, none cherry-picked. Discovery-phase, not logged against "
          "the variant budget.")


if __name__ == "__main__":
    main()
