"""Free (no variant-budget cost) Discovery-phase screen, sourced from
`reports/FXGOLD_PHASE1_KATHY_LIEN_METHODOLOGY_STUDY.md` (Kathy Lien /
Boris Schlossberg corpus, RESEARCH_RULES.md 0.25-authorized source) --
"Session-Open Reference-Price Trend": trend classified by price's
position relative to the most recent MAJOR session-open level, not any
moving average -- an explicit, deliberately-stated design choice
("every single moving average... is a blend of past history... by
definition a lagging value"). For a US equity-index future specifically
(this source's own stated instrument-timing convention), the ordered
reference levels through the trading day are the Asia open (17:00
Chicago), the European/London open (03:00 Chicago), and the US
cash-equity open (08:30 Chicago = 09:30 ET). Since MNQ's own RTH
(09:30-16:00 ET) begins exactly at the US cash-open reference level and
no later reference level occurs before RTH ends, the "most recent
relevant reference" for every RTH bar reduces, for this specific
instrument and session, to a single fixed level: THAT DAY'S OWN RTH
OPEN PRICE.

Paired with the SAME 1-minute breakout trigger already used for
"rocket"/"dumpster fire" (tested earlier this round, clean null when
gated by an HOURLY MOVING-AVERAGE trend filter) -- reusing the trigger
unchanged and swapping ONLY the trend-filter definition is a genuine,
single-variable isolation test (matching this project's own established
WWW->XXX / HHHH->IIII discipline), directly testing the source's own
explicit critique that a moving-average trend filter is lagging/
blended, vs. a pure-price session-open reference.
"""
from __future__ import annotations

import sys
from datetime import date

sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))

import pandas as pd
from scipy import stats

from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

MA_PERIOD = 8
DEVIATION_BP_THRESHOLD = 7.0
TARGET_PTS = 15.0
STOP_PTS = 20.0


def build_trades(rth: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for d, day_bars in rth.groupby("trading_date"):
        day_bars = day_bars.sort_index().reset_index()
        closes = day_bars["close"]
        sma = closes.rolling(MA_PERIOD).mean()
        deviation_bp = (closes - sma) / sma * 10_000.0
        session_open = day_bars["open"].iloc[0]

        n = len(day_bars)
        i = MA_PERIOD
        while i < n:
            dev = deviation_bp.iloc[i]
            if pd.isna(dev) or abs(dev) < DEVIATION_BP_THRESHOLD:
                i += 1
                continue
            current_price = closes.iloc[i]
            is_bullish_session = current_price > session_open
            trigger_direction = 1 if dev > 0 else -1
            session_direction = 1 if is_bullish_session else -1
            if trigger_direction != session_direction:
                i += 1
                continue

            entry_price = closes.iloc[i]
            direction = trigger_direction
            target_price = entry_price + direction * TARGET_PTS
            stop_price = entry_price - direction * STOP_PTS

            exit_price, exit_reason = None, None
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
                exit_price = closes.iloc[-1]
                exit_reason = "rth_close"
                j = n - 1

            pnl = direction * (exit_price - entry_price)
            rows.append({"date": d, "direction": direction, "pnl": pnl, "exit_reason": exit_reason})
            i = j + 1

    return pd.DataFrame(rows)


def _self_test():
    idx = pd.date_range("2023-01-03 09:30", periods=15, freq="min")
    closes = [100.0] * 9 + [100.09] + [100.20] * 5
    df = pd.DataFrame({
        "open": closes, "high": [c + 0.01 for c in closes], "low": [c - 0.01 for c in closes], "close": closes,
    }, index=idx)
    df["trading_date"] = date(2023, 1, 3)
    trades = build_trades(df)
    assert len(trades) >= 1, f"expected at least one triggered trade, got {len(trades)}"
    assert trades.iloc[0]["direction"] == 1, "session open == 100.0, price at trigger (100.09) is above it -> long"
    print("Self-test passed (session-open trend-filter construction verified).")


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
    for label, val in [("long (above session open)", 1), ("short (below session open)", -1)]:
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
