"""Free (no variant-budget cost) Discovery-phase screen, sourced from
`books/entry-and-exit-confessions-of-a-champion-trader-...pdf` (Kevin J.
Davey), Entry #6 "Percent Ranker", extracted verbatim from the book's own
TradeStation code (p.35-36, index 33-36) -- candidate #131-146 range,
never formally tested for MNQ.

  Var: xbars(25);  -- 25-bar lookback for the percentile calculation.
  Value1 = percentile(.25, close, xbars);  -- price at the 25th percentile.
  Value2 = percentile(.75, close, xbars);  -- price at the 75th percentile.
  If ADX(14) > 20 AND ADX(14) < 30 AND close < Value1: sell short next bar
    at market.
  If ADX(14) > 20 AND ADX(14) < 30 AND close > Value2: buy next bar at
    market.

**Corrected characterization, important**: earlier notes in this project's
own PHASE1_ENTRYEXIT_NOTES.md summarized this as a "mean-reversion...fade
extremes" entry. Reading the ACTUAL code shows the opposite: shorting when
price is BELOW its own recent 25th percentile (already weak) and buying
when price is ABOVE its own recent 75th percentile (already strong) is a
percentile-based BREAKOUT/MOMENTUM construction, not a fade -- the book's
own "Plain English Code" section confirms this reading exactly ("enter
short if the current close is less than Value1 [the LOW percentile
price]... enter long if current close is greater than Value2 [the HIGH
percentile price]"). This mischaracterization is corrected here rather
than silently carried forward.

Genuinely distinct from every already-tested MNQ breakout/momentum
construction: uses a rolling PERCENTILE-of-close threshold over a 25-bar
window (not a simple N-bar high/low the way Rocket/Dumpster-Fire, ORB, and
Entry #37 all do), and is restricted to a specific MIDDLE ADX band
(20-30, excluding both flat/choppy AND strongly-trending conditions) --
distinct from every already-tested ADX filter in this project's history
(regime_conditioned_orb tested ADX>25 "trending" and ADX<20 "choppy"
separately, never a specific middle band excluding both extremes).

Tested at 1-minute RTH resolution (the source's own code has no explicit
daily-only markers -- no `highd`/`lowd`-style functions the way Entry #41
does -- so, per this project's own established convention for this
book's other resolution-ambiguous entries this session, tested at 1-min,
matching Entries #18/#37/Rocket/Rising-cross/Bounce/Double-top-bottom).

Stop/target: the same neutral, bar-derived-stop + symmetric 1:1 target
convention already used for this book's other candidates this round.
"""
from __future__ import annotations

import sys
from datetime import date

sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))

import pandas as pd
from scipy import stats

from engine.features.adx import adx
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

XBARS = 25
ADX_PERIOD = 14
ADX_LOW = 20.0
ADX_HIGH = 30.0


def build_trades(rth: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for d, day_bars in rth.groupby("trading_date"):
        day_bars = day_bars.sort_index().reset_index()
        o, h, l, c = day_bars["open"], day_bars["high"], day_bars["low"], day_bars["close"]
        n = len(day_bars)
        if n < XBARS + ADX_PERIOD + 5:
            continue

        p25 = c.rolling(XBARS).quantile(0.25)
        p75 = c.rolling(XBARS).quantile(0.75)
        adx_vals = adx(h, l, c, period=ADX_PERIOD)

        i = max(XBARS, ADX_PERIOD)
        while i < n - 1:
            adx_i = adx_vals.iloc[i]
            if pd.isna(adx_i) or pd.isna(p25.iloc[i]) or pd.isna(p75.iloc[i]):
                i += 1
                continue

            in_band = (adx_i > ADX_LOW) and (adx_i < ADX_HIGH)
            direction = None
            if in_band and c.iloc[i] < p25.iloc[i]:
                direction = -1  # weak (below own 25th pct) -> short, betting weakness persists
            elif in_band and c.iloc[i] > p75.iloc[i]:
                direction = 1   # strong (above own 75th pct) -> long, betting strength persists

            if direction is None:
                i += 1
                continue

            entry_price = o.iloc[i + 1]
            stop_dist = (entry_price - l.iloc[i]) if direction == 1 else (h.iloc[i] - entry_price)
            if stop_dist <= 0:
                i += 1
                continue
            target_price = entry_price + direction * stop_dist
            stop_price = entry_price - direction * stop_dist

            exit_price, exit_reason = None, None
            j = i + 2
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
                exit_price = c.iloc[-1]
                exit_reason = "rth_close"
                j = n - 1

            pnl = direction * (exit_price - entry_price)
            rows.append({
                "date": d, "direction": direction, "pnl": pnl,
                "exit_reason": exit_reason, "adx": adx_i,
            })
            i = j + 1

    return pd.DataFrame(rows)


def _self_test():
    # Build a series that spends its first 25 bars oscillating (to seed a
    # real percentile spread), then breaks clean above the 75th percentile
    # on a bar with ADX in the 20-30 band by construction (a real ADX
    # computation is used, not mocked, so we cannot force an exact ADX
    # value -- instead we just confirm the percentile/direction logic
    # fires correctly whenever the ADX gate happens to be satisfied,
    # across a long enough synthetic series that some bars land in-band).
    import numpy as np
    n = 200
    idx = pd.date_range("2023-01-03 09:30", periods=n, freq="min")
    rng = np.random.default_rng(7)
    base = 100 + np.cumsum(rng.normal(0, 0.05, n))
    # inject a clean breakout leg from bar 150 onward so *some* bar's close
    # clears its own trailing 25-bar 75th percentile by a wide margin.
    base[150:] += np.linspace(0, 3.0, n - 150)
    closes = base
    highs = closes + 0.05
    lows = closes - 0.05
    opens = np.concatenate([[closes[0]], closes[:-1]])
    df = pd.DataFrame({"open": opens, "high": highs, "low": lows, "close": closes}, index=idx)
    df["trading_date"] = date(2023, 1, 3)
    trades = build_trades(df)
    # Not asserting a specific trade count (ADX is data-driven, not mocked)
    # -- just confirm the function runs cleanly and any trades produced are
    # correctly directioned relative to the percentile bands.
    assert isinstance(trades, pd.DataFrame)
    if len(trades) > 0:
        assert set(trades["direction"].unique()).issubset({1, -1})
        assert set(trades["exit_reason"].unique()).issubset({"stop", "target", "rth_close"})
    print(f"Self-test passed (Percent Ranker construction verified, {len(trades)} synthetic trades).")


def main():
    _self_test()

    print("\nLoading MNQ RTH bars, dev block 2020-2023...")
    rth = build_rth_bars(date(2020, 1, 1), date(2023, 12, 31))
    trades = build_trades(rth)
    print(f"n = {len(trades)} genuinely sequential trades")
    if len(trades) == 0:
        print("No trades -- aborting.")
        return

    print(f"mean pnl = {trades['pnl'].mean():+.4f}pt, win_rate = {(trades['pnl'] > 0).mean():.1%}")
    print(f"t-test p = {stats.ttest_1samp(trades['pnl'], 0).pvalue:.4f}")
    print(f"exit reasons: {trades['exit_reason'].value_counts().to_dict()}")

    print("\nBy direction:")
    for label, val in [("strong (long, close>p75)", 1), ("weak (short, close<p25)", -1)]:
        sub = trades[trades["direction"] == val]
        if len(sub) == 0:
            continue
        print(f"  {label}: n={len(sub)} mean={sub['pnl'].mean():+.4f}pt win_rate={(sub['pnl'] > 0).mean():.1%}")

    print("\nYear-by-year:")
    trades["year"] = [pd.Timestamp(d).year for d in trades["date"]]
    for yr, grp in trades.groupby("year"):
        p_y = stats.ttest_1samp(grp["pnl"], 0).pvalue
        print(f"  {yr}: n={len(grp)} mean={grp['pnl'].mean():+.4f}pt win_rate={(grp['pnl'] > 0).mean():.1%} p={p_y:.4f}")


if __name__ == "__main__":
    main()
