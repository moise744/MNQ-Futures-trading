"""Multi-timeframe research design, sixth pass: gap-magnitude regime (just
validated as real, robust, and remarkably year-stable in
`gap_magnitude_range_evidence_gathering.py` -- unlike the already-tested
ADX and VIX regime signals, which showed no such stability) gating the
already-tested-and-null 30min ORB execution mechanism.

Rationale (0.6): ORB's own mechanism requires enough realized intraday
range for a breakout, once triggered, to travel meaningfully before the
session ends -- TORB's own construction is fundamentally range-dependent.
If large-gap days reliably produce wider realized ranges (just confirmed,
r=+0.36, stable across all 4 years), ORB signals taken specifically on
large-gap days should have more "room to run" than on small-gap days,
where a breakout might trigger but have nowhere to go before mean-
reverting back into a tight range. This is a more specific, better-
grounded prediction than the ADX/VIX regime tests (which conditioned on
trend-strength and implied volatility LEVEL, not a robustly-validated
same-day range predictor).

Data: MNQ 1-minute OHLCV, 2020-2023 development block, cash session
(09:30-16:00 ET). Not a pre-registered hypothesis test. Block-bootstrap
significance throughout. No decision rule. Not logged against the variant
budget (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

from datetime import date, time

import numpy as np
import pandas as pd
from scipy import stats

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_difference, block_bootstrap_mean

CASH_OPEN = time(9, 30)
CASH_CLOSE = time(16, 0)
ORB_PROBE_MINUTES = 30
N_BOOTSTRAP = 5000


def build_ny_frame(df: pd.DataFrame) -> pd.DataFrame:
    ny_index = df.index.tz_convert("America/New_York")
    out = df.copy()
    out["ny_time"] = ny_index.time
    out["ny_date"] = ny_index.date
    return out


def compute_orb_trades_and_gaps(frame: pd.DataFrame) -> pd.DataFrame:
    rows = []
    prev_close = None
    for ny_date, day_df in frame.groupby("ny_date"):
        session = day_df[(day_df["ny_time"] >= CASH_OPEN) & (day_df["ny_time"] <= CASH_CLOSE)]
        if len(session) < ORB_PROBE_MINUTES + 5:
            prev_close = session["close"].iloc[-1] if len(session) else prev_close
            continue
        open_px = session["close"].iloc[0]
        observed = session.iloc[:ORB_PROBE_MINUTES]
        rest = session.iloc[ORB_PROBE_MINUTES:]
        resistance, support = observed["close"].max(), observed["close"].min()
        close_px = session["close"].iloc[-1]
        rest_vals = rest["close"].to_numpy()
        above = np.where(rest_vals > resistance)[0]
        below = np.where(rest_vals < support)[0]
        first_above = above[0] if len(above) > 0 else None
        first_below = below[0] if len(below) > 0 else None
        pnl = None
        if first_above is not None and (first_below is None or first_above < first_below):
            pnl = close_px - rest_vals[first_above]
        elif first_below is not None:
            pnl = -(close_px - rest_vals[first_below])
        gap_abs = abs(open_px - prev_close) if prev_close is not None else None
        if pnl is not None and gap_abs is not None:
            rows.append({"date": ny_date, "pnl": pnl, "gap_abs": gap_abs})
        prev_close = close_px
    return pd.DataFrame(rows).sort_values("date").reset_index(drop=True)


def main():
    print("Loading MNQ 1-minute continuous front-month series, 2020-2023...")
    df = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    frame = build_ny_frame(df)
    trades = compute_orb_trades_and_gaps(frame)
    print(f"  {len(trades)} ORB signal-days with a valid gap reading")

    median_gap = trades["gap_abs"].median()
    print(f"  Median gap: {median_gap:.2f}pt")

    res_all = block_bootstrap_mean(trades["pnl"].tolist(), block_size=1, n_bootstrap=N_BOOTSTRAP, seed=0)
    print(f"\nUnconditional (consistency check vs. already-known null): n={len(trades)}, "
          f"mean={res_all.point_estimate:+.2f}pt, p={res_all.p_value:.4f}")

    large_gap = trades[trades["gap_abs"] >= median_gap]
    small_gap = trades[trades["gap_abs"] < median_gap]
    res_large = block_bootstrap_mean(large_gap["pnl"].tolist(), block_size=1, n_bootstrap=N_BOOTSTRAP, seed=0)
    res_small = block_bootstrap_mean(small_gap["pnl"].tolist(), block_size=1, n_bootstrap=N_BOOTSTRAP, seed=0)
    print(f"\nLarge-gap half (>=median): n={len(large_gap)}, mean={res_large.point_estimate:+.2f}pt, "
          f"p={res_large.p_value:.4f}")
    print(f"Small-gap half (<median):  n={len(small_gap)}, mean={res_small.point_estimate:+.2f}pt, "
          f"p={res_small.p_value:.4f}")

    res_diff = block_bootstrap_difference(large_gap["pnl"].tolist(), small_gap["pnl"].tolist(),
                                           block_size_a=1, block_size_b=1, n_bootstrap=N_BOOTSTRAP, seed=0)
    print(f"\nDifference (large-gap minus small-gap -- the actual regime-conditioning claim, positive "
          f"expected): {res_diff.point_estimate:+.2f}pt, CI=[{res_diff.ci_low:+.2f},{res_diff.ci_high:+.2f}], "
          f"p={res_diff.p_value:.4f}")

    print("\nTop-decile gap subset (most extreme version of the claim):")
    top_decile_threshold = trades["gap_abs"].quantile(0.90)
    top_decile = trades[trades["gap_abs"] >= top_decile_threshold]
    res_top = block_bootstrap_mean(top_decile["pnl"].tolist(), block_size=1, n_bootstrap=N_BOOTSTRAP, seed=0)
    print(f"  n={len(top_decile)}, mean={res_top.point_estimate:+.2f}pt, p={res_top.p_value:.4f}")

    print("\nLarge-gap-half regime breakdown by year:")
    lg2 = large_gap.copy()
    lg2["year"] = pd.to_datetime(lg2["date"]).dt.year
    for yr, sub in lg2.groupby("year"):
        if len(sub) < 15:
            continue
        t, p = stats.ttest_1samp(sub["pnl"], 0)
        print(f"  {yr}: n={len(sub)}, naive mean={sub['pnl'].mean():+.2f}, naive p={p:.4f}")

    print("\nAll checks are exploratory/descriptive (Discovery phase). No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
