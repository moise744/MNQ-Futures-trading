"""Multi-timeframe research design, owner-directed: a HIGHER-timeframe
mechanism (daily trend-regime, via Wilder's ADX) establishing context, a
LOWER-timeframe rule (30-minute Opening Range Breakout, already tested
unconditionally and found null across every window length in
`torb_evidence_gathering.py` / `unconventional_timeframe_sweep.py`) used
only for execution. The owner explicitly requested this structure: identify
a mechanism/regime at the timeframe where it's most clearly expressed, then
ask whether a finer-timeframe execution rule performs differently
CONDITIONAL on that regime -- discovery timeframe and execution timeframe
need not be identical.

Mechanism (0.6): breakout continuation should be more reliable in a
trending regime (directional order flow more likely to persist through the
session) than in a choppy/range-bound regime (breakouts more likely to be
faded/mean-reverted by range-bound participants). This is a real, common,
long-standing practitioner heuristic (trade breakouts WITH the higher-
timeframe trend, fade them or avoid them in chop) -- tested here directly,
not assumed. Reuses `engine/features/adx.py` (Wilder's ADX, already
implemented, verified, and used by Hypothesis D) -- not rebuilt. Named
loser: range-bound-regime breakout traders who don't check whether the
higher-timeframe context actually favors continuation before taking a
same-direction bet.

Regime definition uses Wilder's own standard, textbook thresholds (ADX>25 =
trending, ADX<20 = non-trending) -- NOT fitted or tuned to this data, per
RESEARCH_RULES.md 0.5's "theory before statistics." ADX is computed on daily bars
and LAGGED BY ONE DAY (yesterday's close-of-day ADX reading gates today's
intraday trade) -- the regime must be knowable before today's session
starts, avoiding any lookahead into the same day's still-unfolding range.

Data: MNQ 1-minute OHLCV, 2020-2023 development block, cash session
(09:30-16:00 ET). Not a pre-registered hypothesis test. Block-bootstrap
significance throughout. No decision rule. Not logged against the variant
budget (RESEARCH_RULES.md 0.20) -- this is Discovery-phase regime-conditioning
exploration of an already-tested (unconditionally null) mechanism, distinct
from re-running the same unconditional test (0.19 -- a regime condition is
a new, separately-logged variant if this ever reaches pre-registration).
"""
from __future__ import annotations

from datetime import date, time

import numpy as np
import pandas as pd
from scipy import stats

from engine.corpus import load_continuous_front_month
from engine.features.adx import adx
from engine.features.significance import block_bootstrap_difference, block_bootstrap_mean

CASH_OPEN = time(9, 30)
CASH_CLOSE = time(16, 0)
ORB_PROBE_MINUTES = 30  # standard, already-tested window -- isolating the regime-conditioning question,
                         # not re-sweeping window length on top of it.
ADX_PERIOD = 14
TRENDING_THRESHOLD = 25.0  # Wilder's own standard textbook threshold, not fitted.
CHOPPY_THRESHOLD = 20.0
N_BOOTSTRAP = 5000


def build_ny_frame(close: pd.Series) -> pd.DataFrame:
    ny_index = close.index.tz_convert("America/New_York")
    return pd.DataFrame(
        {"close": close.to_numpy(), "ny_time": ny_index.time, "ny_date": ny_index.date},
        index=close.index,
    )


def compute_orb_trades(frame: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for ny_date, day_df in frame.groupby("ny_date"):
        session = day_df[(day_df["ny_time"] >= CASH_OPEN) & (day_df["ny_time"] <= CASH_CLOSE)]
        if len(session) < ORB_PROBE_MINUTES + 5:
            continue
        observed = session.iloc[:ORB_PROBE_MINUTES]
        rest = session.iloc[ORB_PROBE_MINUTES:]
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
        side, pnl = 0, None
        if first_above is not None and (first_below is None or first_above < first_below):
            side, pnl = 1, close_px - rest_vals[first_above]
        elif first_below is not None:
            side, pnl = -1, -(close_px - rest_vals[first_below])
        if side != 0:
            rows.append({"date": ny_date, "side": side, "pnl": pnl})
    return pd.DataFrame(rows).sort_values("date").reset_index(drop=True)


def main():
    print("Loading MNQ 1-minute continuous front-month series, 2020-2023 (development block)...")
    df = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))

    print("Computing daily OHLC bars and Wilder's ADX(14) for the higher-timeframe regime signal...")
    daily = df.resample("1D").agg({"high": "max", "low": "min", "close": "last"}).dropna()
    daily["adx"] = adx(daily["high"], daily["low"], daily["close"], period=ADX_PERIOD)
    # LAG by 1 day: today's regime gate uses YESTERDAY's close-of-day ADX reading, known before today's
    # session opens -- never today's own (still-unfolding, lookahead) ADX value.
    daily["adx_lag1"] = daily["adx"].shift(1)
    daily["date_only"] = daily.index.date
    print(f"  {daily['adx'].notna().sum()} days with a valid ADX reading")

    frame = build_ny_frame(df["close"])
    trades = compute_orb_trades(frame)
    trades = trades.merge(daily[["date_only", "adx_lag1"]], left_on="date", right_on="date_only", how="left")
    trades = trades.dropna(subset=["adx_lag1"]).reset_index(drop=True)
    print(f"  {len(trades)} ORB signal-days with a valid lagged ADX reading")

    print(f"\n=== Unconditional baseline (matches yesterday's already-known-null 30min ORB result) ===")
    res_all = block_bootstrap_mean(trades["pnl"].tolist(), block_size=1, n_bootstrap=N_BOOTSTRAP, seed=0)
    print(f"  n={len(trades)}, mean={res_all.point_estimate:+.2f}pt, p={res_all.p_value:.4f}")

    trending = trades[trades["adx_lag1"] > TRENDING_THRESHOLD]
    choppy = trades[trades["adx_lag1"] < CHOPPY_THRESHOLD]
    print(f"\n=== Check 1: ORB conditional on TRENDING regime (lagged ADX > {TRENDING_THRESHOLD}) ===")
    res_t = block_bootstrap_mean(trending["pnl"].tolist(), block_size=1, n_bootstrap=N_BOOTSTRAP, seed=0)
    print(f"  n={len(trending)}, mean={res_t.point_estimate:+.2f}pt, p={res_t.p_value:.4f}")

    print(f"\n=== Check 2: ORB conditional on CHOPPY regime (lagged ADX < {CHOPPY_THRESHOLD}) ===")
    res_c = block_bootstrap_mean(choppy["pnl"].tolist(), block_size=1, n_bootstrap=N_BOOTSTRAP, seed=0)
    print(f"  n={len(choppy)}, mean={res_c.point_estimate:+.2f}pt, p={res_c.p_value:.4f}")

    print(f"\n=== Check 3: direct difference (trending minus choppy) -- the actual regime-conditioning claim ===")
    res_diff = block_bootstrap_difference(trending["pnl"].tolist(), choppy["pnl"].tolist(),
                                           block_size_a=1, block_size_b=1, n_bootstrap=N_BOOTSTRAP, seed=0)
    print(f"  diff={res_diff.point_estimate:+.2f}pt, CI=[{res_diff.ci_low:+.2f},{res_diff.ci_high:+.2f}], "
          f"p={res_diff.p_value:.4f}")

    print(f"\n=== Check 4: regime breakdown by year (trending subset) ===")
    trending2 = trending.copy()
    trending2["year"] = pd.to_datetime(trending2["date"]).dt.year
    for yr, sub in trending2.groupby("year"):
        if len(sub) < 15:
            continue
        t, p = stats.ttest_1samp(sub["pnl"], 0)
        print(f"  {yr}: n={len(sub)}, naive mean={sub['pnl'].mean():+.2f}, naive p={p:.4f}")

    print("\nAll checks are exploratory/descriptive (Discovery phase). No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
