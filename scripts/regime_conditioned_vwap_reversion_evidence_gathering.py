"""Multi-timeframe research design, fourth pass: daily ADX trend/chop
regime (already-built infrastructure, `engine/features/adx.py`) gating a
THIRD distinct intraday execution mechanism -- VWAP-deviation reversion
(already tested unconditionally as Phase 5 Hypothesis L and cleanly
falsified, `PHASE5_HYPOTHESIS_L_RESULTS.md`: zero horizons even nominally
significant, 5/15/30/60min all null).

Distinct theoretical prediction from the earlier ORB/momentum regime tests
(both trend-following mechanisms, hypothesized to work BETTER in trending
regimes): VWAP-deviation reversion is a MEAN-REVERSION mechanism, and
should theoretically work BETTER in choppy/range-bound regimes (price
oscillates around fair value, reversion is the norm) and WORSE in strong
trends (price can trend persistently away from VWAP without reverting,
against the bet). This is the opposite-direction regime prediction from
the trend-following mechanisms already tested -- a genuinely distinct,
falsifiable claim, not the same test repeated.

Reuses the EXACT signal construction from Hypothesis L's own pre-registered
script (`phase5_hypothesis_l_test.py`) -- session VWAP deviation exceeding
0.5x prior-day ATR(20), fresh threshold crossing only, 30-minute session
warmup exclusion -- for direct methodological consistency (0.11), adding
only the ADX regime gate (daily ADX, lagged 1 day, standard thresholds
ADX>25 trending / <20 choppy, matching the ORB/momentum regime tests
exactly).

Data: MNQ 1-minute OHLCV, 2020-2023 development block (full 24h session,
matching Hypothesis L's own session-boundary convention, not the cash-only
convention used by the ORB/momentum tests). Not a pre-registered hypothesis
test -- Hypothesis L itself is already closed/falsified; this is a regime-
conditioning follow-up on that closed result, a materially different
variant per RESEARCH_RULES.md 0.19, not a re-run. Block-bootstrap significance. No
decision rule. Not logged against the variant budget (0.20).
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd
from scipy import stats

from engine.corpus import load_continuous_front_month
from engine.features.adx import adx
from engine.features.session_vwap import session_cumulative_vwap, session_id
from engine.features.significance import block_bootstrap_difference, block_bootstrap_mean

ATR_MULTIPLE = 0.5
ATR_WINDOW = 20
WARMUP_MINUTES = 30
HORIZON = 30  # minutes -- the single cleanest horizon from Hyp L's own 4, used here to keep this
              # regime follow-up to one focused test rather than re-sweeping all 4 horizons again.
ADX_PERIOD = 14
TRENDING_THRESHOLD = 25.0
CHOPPY_THRESHOLD = 20.0
N_BOOTSTRAP = 5000


def build_session_daily_bars(df: pd.DataFrame, sid: pd.Series) -> pd.DataFrame:
    g = df.groupby(sid)
    return pd.DataFrame({
        "open": g["open"].first(), "high": g["high"].max(),
        "low": g["low"].min(), "close": g["close"].last(),
    })


def main():
    print("Loading 1-minute continuous front-month series, 2020-2023...")
    df = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    close = df["close"]

    sid = session_id(close.index)
    vwap = session_cumulative_vwap(df["high"], df["low"], df["close"], df["volume"])
    deviation = close - vwap

    daily = build_session_daily_bars(df, sid)
    prev_close = daily["close"].shift(1)
    true_range = pd.concat([
        daily["high"] - daily["low"], (daily["high"] - prev_close).abs(), (daily["low"] - prev_close).abs(),
    ], axis=1).max(axis=1)
    atr20 = true_range.rolling(ATR_WINDOW).mean().shift(1)
    threshold = sid.map((ATR_MULTIPLE * atr20).to_dict())

    print("Computing daily ADX(14) for the higher-timeframe regime signal (same session-boundary daily "
          "bars used for the ATR computation above, for direct consistency)...")
    daily["adx"] = adx(daily["high"], daily["low"], daily["close"], period=ADX_PERIOD)
    daily["adx_lag1"] = daily["adx"].shift(1)
    adx_by_session = daily["adx_lag1"].to_dict()

    session_start_ts = close.index.to_series().groupby(sid).transform("first")
    elapsed = close.index.to_series() - session_start_ts
    warmup_ok = elapsed >= pd.Timedelta(minutes=WARMUP_MINUTES)

    extended = deviation.abs() > threshold
    was_inside = (~extended).shift(1).fillna(False)
    fresh_cross = extended & was_inside & warmup_ok & threshold.notna()
    print(f"  {int(fresh_cross.sum())} fresh threshold-crossing signals detected")

    signal_idx = close.index[fresh_cross.to_numpy()]
    side = pd.Series(np.where(deviation.loc[signal_idx] > 0, -1, 1), index=signal_idx)  # reversion bet
    signal_sid = sid.loc[signal_idx]
    signal_adx = signal_sid.map(adx_by_session)

    close_arr = close.to_numpy()
    idx_pos = {ts: i for i, ts in enumerate(close.index)}
    pnls, adx_vals, dates = [], [], []
    for ts, s in side.items():
        i = idx_pos[ts]
        if i + HORIZON >= len(close_arr):
            continue
        entry_px = close_arr[i]
        exit_px = close_arr[i + HORIZON]
        pnls.append(s * (exit_px - entry_px))
        adx_vals.append(signal_adx.loc[ts])
        dates.append(ts)

    trades = pd.DataFrame({"pnl": pnls, "adx_lag1": adx_vals, "date": dates}).dropna(subset=["adx_lag1"])
    print(f"  {len(trades)} signals with a valid lagged ADX reading, {HORIZON}min horizon")

    res_all = block_bootstrap_mean(trades["pnl"].tolist(), block_size=30, n_bootstrap=N_BOOTSTRAP, seed=0)
    print(f"\nUnconditional (consistency check vs. already-known Hyp L null): n={len(trades)}, "
          f"mean={res_all.point_estimate:+.3f}pt, p={res_all.p_value:.4f}")

    trending = trades[trades["adx_lag1"] > TRENDING_THRESHOLD]
    choppy = trades[trades["adx_lag1"] < CHOPPY_THRESHOLD]
    res_t = block_bootstrap_mean(trending["pnl"].tolist(), block_size=30, n_bootstrap=N_BOOTSTRAP, seed=0)
    print(f"\nTrending regime (ADX>{TRENDING_THRESHOLD}) -- theory predicts WORSE reversion performance here: "
          f"n={len(trending)}, mean={res_t.point_estimate:+.3f}pt, p={res_t.p_value:.4f}")
    res_c = block_bootstrap_mean(choppy["pnl"].tolist(), block_size=30, n_bootstrap=N_BOOTSTRAP, seed=0)
    print(f"Choppy regime (ADX<{CHOPPY_THRESHOLD}) -- theory predicts BETTER reversion performance here: "
          f"n={len(choppy)}, mean={res_c.point_estimate:+.3f}pt, p={res_c.p_value:.4f}")

    res_diff = block_bootstrap_difference(choppy["pnl"].tolist(), trending["pnl"].tolist(),
                                           block_size_a=30, block_size_b=30, n_bootstrap=N_BOOTSTRAP, seed=0)
    print(f"\nDirect difference (choppy minus trending -- the actual regime-conditioning claim, positive "
          f"expected if theory holds): {res_diff.point_estimate:+.3f}pt, "
          f"CI=[{res_diff.ci_low:+.3f},{res_diff.ci_high:+.3f}], p={res_diff.p_value:.4f}")

    print("\nChoppy-regime breakdown by year:")
    choppy2 = choppy.copy()
    choppy2["year"] = pd.to_datetime(choppy2["date"]).dt.year
    for yr, sub in choppy2.groupby("year"):
        if len(sub) < 15:
            continue
        t, p = stats.ttest_1samp(sub["pnl"], 0)
        print(f"  {yr}: n={len(sub)}, naive mean={sub['pnl'].mean():+.3f}, naive p={p:.4f}")

    print("\nAll checks are exploratory/descriptive (Discovery phase). No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
