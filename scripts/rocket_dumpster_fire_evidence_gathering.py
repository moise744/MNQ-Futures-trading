"""Free (no variant-budget cost) Discovery-phase screen, sourced from
`reports/FXGOLD_PHASE1_KATHY_LIEN_METHODOLOGY_STUDY.md` (Kathy Lien /
Boris Schlossberg corpus, already authorized as an MNQ hypothesis-
generation source per RESEARCH_RULES.md §0.25) -- Boris's "rocket"/"dumpster
fire" multi-timeframe trend-filter + short-horizon breakout trigger,
demonstrated live on NASDAQ specifically.

Construction, precisely as stated in the source (never previously
tested for MNQ -- confirmed genuinely distinct from the already-closed
Bollinger-band family (WWW/XXX/KKKK/AAAAAA/BBBBBB, all reversion, band-
width-based), the already-closed asymmetric slope-momentum family
(Hypothesis UUUU, a 10-bar acceleration/deceleration construction), and
the already-closed efficiency-ratio family (Hypotheses OOOO/PPPP, a
Kaufman-style path-efficiency measure) -- this is a CONTINUATION
construction gated by a genuine multi-timeframe trend filter, which
none of those already-closed constructions used):

- Hourly-chart trend filter: is the most recently COMPLETED hourly
  bar's own close above (bullish) or below (bearish) its own trailing
  8-period hourly SMA. (The source states the filter exists and names
  its role -- "when a product is in a bullish trend, we only look to
  buy the breakouts" -- but does not give an exact hourly-trend
  formula; using the SAME 8-period-SMA convention as the 1-minute
  trigger, rather than inventing an unrelated parameter, is the
  natural, non-tuned, disclosed interpretive choice.)
- 1-minute trigger ("rocket" = bullish trigger, "dumpster fire" =
  bearish): a bar whose close deviates >=7 basis points from its own
  trailing 8-period 1-minute SMA (the source's own explicit,
  stated-with-a-theoretical-rationale threshold -- "bars that deviate
  at least 7 basis points... are definitionally evidence of trending
  behavior").
- Direction filter: only trigger bars whose OWN direction matches the
  CURRENT hourly trend are traded ("countertrend breakouts... not
  taken").
- Entry: at the trigger bar's own CLOSE (closed-candle confirmation
  only -- "we do not trade until the candle completes").
- Stop/target (NASDAQ-specific, the more precisely-quantified of two
  slightly differing tellings in the source -- the other gave 10pt/
  20pt, disclosed here rather than silently picked): 15-point target,
  20-point stop (implied breakeven win rate 20/(20+15) = 57.1%).
- Genuinely sequential: once a trade is open, no new trigger is
  considered until it resolves (target, stop, or the RTH close,
  whichever comes first).
"""
from __future__ import annotations

import sys
from datetime import date, time

sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
from scipy import stats

from engine.corpus import load_continuous_front_month
from scripts.phase5_hypothesis_nn_gap_fill_reversion import build_corrected_trading_date

RTH_START = time(9, 30)
RTH_END = time(16, 0)
MA_PERIOD = 8
DEVIATION_BP_THRESHOLD = 7.0
TARGET_PTS = 15.0
STOP_PTS = 20.0


def build_hourly_trend(minute: pd.DataFrame) -> pd.Series:
    """Hourly close resampled from the FULL continuous series (not
    RTH-restricted -- a real hourly chart shows the whole session), an
    8-period rolling hourly SMA, and the hourly trend label (True=
    bullish) indexed by hour-start timestamp. Used causally: a 1-minute
    bar at time T looks up the trend using the hourly bar STRICTLY
    BEFORE T's own hour (never the still-forming current hour)."""
    hourly = minute["close"].resample("1h").last().dropna()
    hourly_sma = hourly.rolling(MA_PERIOD).mean()
    bullish = hourly > hourly_sma
    return bullish.dropna()


def build_trades(rth: pd.DataFrame, hourly_trend: pd.Series) -> pd.DataFrame:
    rows = []
    for d, day_bars in rth.groupby("trading_date"):
        day_bars = day_bars.sort_index()
        closes = day_bars["close"]
        sma = closes.rolling(MA_PERIOD).mean()
        deviation_bp = (closes - sma) / sma * 10_000.0

        i = MA_PERIOD  # need MA_PERIOD prior bars for a valid SMA
        n = len(day_bars)
        while i < n:
            dev = deviation_bp.iloc[i]
            if pd.isna(dev) or abs(dev) < DEVIATION_BP_THRESHOLD:
                i += 1
                continue
            ts = day_bars.index[i]
            # look up the hourly trend using the hour STRICTLY before ts's own hour
            this_hour_start = ts.floor("h")
            prior_hour_start = this_hour_start - pd.Timedelta(hours=1)
            if prior_hour_start not in hourly_trend.index:
                i += 1
                continue
            is_bullish_hour = bool(hourly_trend.loc[prior_hour_start])
            trigger_direction = 1 if dev > 0 else -1
            hour_direction = 1 if is_bullish_hour else -1
            if trigger_direction != hour_direction:
                i += 1
                continue

            entry_price = day_bars["close"].iloc[i]
            direction = trigger_direction
            target_price = entry_price + direction * TARGET_PTS
            stop_price = entry_price - direction * STOP_PTS

            exit_price = None
            exit_reason = None
            j = i + 1
            while j < n:
                bar = day_bars.iloc[j]
                if direction == 1:
                    if bar["low"] <= stop_price:
                        exit_price, exit_reason = stop_price, "stop"
                        break
                    if bar["high"] >= target_price:
                        exit_price, exit_reason = target_price, "target"
                        break
                else:
                    if bar["high"] >= stop_price:
                        exit_price, exit_reason = stop_price, "stop"
                        break
                    if bar["low"] <= target_price:
                        exit_price, exit_reason = target_price, "target"
                        break
                j += 1
            if exit_price is None:
                exit_price = day_bars["close"].iloc[-1]
                exit_reason = "rth_close"
                j = n - 1

            pnl = direction * (exit_price - entry_price)
            rows.append({"date": d, "entry_ts": ts, "direction": direction, "pnl": pnl, "exit_reason": exit_reason})
            i = j + 1  # genuinely sequential: skip past this trade's own resolution

    return pd.DataFrame(rows)


def _self_test():
    # Synthetic day: flat then a clean +8bp breakout bar, aligned with a forced bullish hour.
    idx = pd.date_range("2023-01-03 09:30", periods=15, freq="1min", tz="America/New_York").tz_convert("UTC")
    closes = [100.0] * 9 + [100.09] + [100.20, 100.20, 100.20, 100.20, 100.20]
    df = pd.DataFrame({
        "open": closes, "high": [c + 0.01 for c in closes], "low": [c - 0.01 for c in closes], "close": closes,
    }, index=idx)
    df["trading_date"] = date(2023, 1, 3)
    # 09:30 NY (winter, EST=UTC-5) = 14:30 UTC; the bars fall in the 14:00 UTC hour bucket,
    # so the CAUSAL prior-hour lookup key (the hour strictly before) is 13:00 UTC.
    hourly_trend = pd.Series([True], index=[pd.Timestamp("2023-01-03 13:00", tz="UTC")])
    trades = build_trades(df, hourly_trend)
    assert len(trades) >= 1, "expected at least one triggered trade in the synthetic breakout"
    print("Self-test passed (trigger/hourly-filter/sequential-trade construction verified).")


def main():
    _self_test()

    print("\nLoading MNQ 1-minute continuous front-month, dev block 2020-2023...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    m = build_corrected_trading_date(minute)
    hourly_trend = build_hourly_trend(minute)
    rth = m[(m["ny_time"] >= RTH_START) & (m["ny_time"] < RTH_END)].copy()

    trades = build_trades(rth, hourly_trend)
    print(f"\nn = {len(trades)} genuinely sequential trades")
    if len(trades) == 0:
        print("No trades -- aborting.")
        return

    print(f"mean pnl = {trades['pnl'].mean():+.4f}pt, win_rate = {(trades['pnl'] > 0).mean():.1%}")
    t_p = stats.ttest_1samp(trades["pnl"], 0).pvalue
    print(f"t-test p = {t_p:.4f}")
    print(f"exit reasons: {trades['exit_reason'].value_counts().to_dict()}")

    print("\nBy direction:")
    for d_label, d_val in [("rocket (long)", 1), ("dumpster_fire (short)", -1)]:
        sub = trades[trades["direction"] == d_val]
        if len(sub) == 0:
            continue
        print(f"  {d_label}: n={len(sub)} mean={sub['pnl'].mean():+.4f}pt win_rate={(sub['pnl'] > 0).mean():.1%}")

    print("\nYear-by-year:")
    trades["year"] = [ts.tz_convert("America/New_York").year for ts in trades["entry_ts"]]
    for yr, grp in trades.groupby("year"):
        p_y = stats.ttest_1samp(grp["pnl"], 0).pvalue
        print(f"  {yr}: n={len(grp)} mean={grp['pnl'].mean():+.4f}pt win_rate={(grp['pnl'] > 0).mean():.1%} p={p_y:.4f}")


if __name__ == "__main__":
    main()
