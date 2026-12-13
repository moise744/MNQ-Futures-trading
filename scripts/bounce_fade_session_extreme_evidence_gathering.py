"""Free (no variant-budget cost) Discovery-phase screen, sourced from
`reports/FXGOLD_PHASE1_KATHY_LIEN_METHODOLOGY_STUDY.md` (Kathy Lien /
Boris Schlossberg corpus, RESEARCH_RULES.md 0.25-authorized source) -- "Bounce"
system's Fade mode: never trade a reversal until price is at the
session's own ABSOLUTE (dynamically-updating) high or low, attributed
to Linda Raschke (a named, independently-identifiable Market Wizard) via
an auction-theory account (mispricing concentrates at extremes).

Genuinely distinct from every already-closed extreme/reversal
construction on this project: WWW/XXX/KKKK/AAAAAA/BBBBBB (a rolling
Bollinger BAND, i.e. a statistical distance-from-mean measure) and
Hypothesis DDDD (a rolling 20-MINUTE window extreme, not session-to-
date) -- this uses the session's own RUNNING, CAUSAL, TO-DATE high/low
specifically, a fundamentally different (absolute-for-the-day, not
rolling-window) reference. The full "Bounce" system's dual Flow/Fade
mode-switch (a session-timed rule built for FX's own 24-hour cycle) is
deliberately NOT ported wholesale -- MNQ has no directly comparable
"European session open" boundary within this project's own RTH-focused
convention -- this tests only the more precisely-specified, more
directly-attributed Fade-mode entry criterion on its own.

Stop/target: the source's own explicit 20-point/20-point (1:1) figures,
used as stated (not translated, since these are already given in
absolute points, not a cross-instrument tick count). The source's own
FX-spread-inclusive backtesting note (2pt of spread markup) is not
carried over -- MNQ's own realistic-cost handling is this project's own
already-established convention, kept separate from this raw signal
test.
"""
from __future__ import annotations

import sys
from datetime import date

sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))

import pandas as pd
from scipy import stats

from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

STOP_TARGET_PTS = 20.0


def build_trades(rth: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for d, day_bars in rth.groupby("trading_date"):
        day_bars = day_bars.sort_index().reset_index()
        n = len(day_bars)
        running_high = day_bars["high"].iloc[0]
        running_low = day_bars["low"].iloc[0]

        i = 1
        while i < n:
            bar = day_bars.iloc[i]
            direction = None
            if bar["close"] > running_high:
                direction = -1  # new session high -> fade = short
            elif bar["close"] < running_low:
                direction = 1  # new session low -> fade = long
            running_high = max(running_high, bar["high"])
            running_low = min(running_low, bar["low"])

            if direction is None:
                i += 1
                continue

            entry_price = bar["close"]
            target_price = entry_price + direction * STOP_TARGET_PTS
            stop_price = entry_price - direction * STOP_TARGET_PTS

            exit_price, exit_reason = None, None
            j = i + 1
            while j < n:
                b2 = day_bars.iloc[j]
                if direction == 1:
                    if b2["low"] <= stop_price:
                        exit_price, exit_reason = stop_price, "stop"
                        break
                    if b2["high"] >= target_price:
                        exit_price, exit_reason = target_price, "target"
                        break
                else:
                    if b2["high"] >= stop_price:
                        exit_price, exit_reason = stop_price, "stop"
                        break
                    if b2["low"] <= target_price:
                        exit_price, exit_reason = target_price, "target"
                        break
                running_high = max(running_high, b2["high"])
                running_low = min(running_low, b2["low"])
                j += 1
            if exit_price is None:
                exit_price = day_bars["close"].iloc[-1]
                exit_reason = "rth_close"
                j = n - 1

            pnl = direction * (exit_price - entry_price)
            rows.append({"date": d, "direction": direction, "pnl": pnl, "exit_reason": exit_reason})
            i = j + 1

    return pd.DataFrame(rows)


def _self_test():
    idx = pd.date_range("2023-01-03 09:30", periods=10, freq="min")
    closes = [100.0, 101.0, 102.0, 103.0, 104.0, 100.0, 96.0, 96.0, 96.0, 96.0]
    highs = [c + 0.1 for c in closes]
    lows = [c - 0.1 for c in closes]
    df = pd.DataFrame({"open": closes, "high": highs, "low": lows, "close": closes}, index=idx)
    df["trading_date"] = date(2023, 1, 3)
    trades = build_trades(df)
    assert len(trades) >= 1, f"expected at least one new-extreme fade trade, got {len(trades)}"
    print("Self-test passed (running session-extreme fade construction verified).")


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
    for label, val in [("fade_high (short)", -1), ("fade_low (long)", 1)]:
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
