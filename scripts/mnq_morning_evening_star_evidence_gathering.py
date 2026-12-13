"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.346+)
-- Track B, a ninth fresh BASE mechanism this segment: the classical
3-bar "Morning Star" / "Evening Star" candlestick reversal pattern
(Nison-style Japanese candlestick literature) -- genuinely distinct from
every other candle-sequence construction already tested this program
(Doji cluster/single-Doji, plain engulfing, Three White Soldiers/Black
Crows, Three Line Strike, conviction bar, two-sided rejection, body-gap
run) -- none of which require the specific THREE-STAGE shape a Morning/
Evening Star does: a large directional bar, a small-body "indecision"
bar, then a large opposite-directional bar closing back past the first
bar's own midpoint.

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: PATTERN-CONFIRMED account -- the sequence reflects a
genuine capitulation (bar 1), a pause where control changes hands
(bar 2), and a decisive reversal (bar 3) that continues in bar 3's own
new direction, the losing counterparty being whoever remained
positioned with the original (bar 1) trend. PATTERN-FAILURE account --
this is one of the most widely-taught, decades-old candlestick patterns
in existence (staleness gate, Part II Sec II.7); if genuinely priced
in/arbitraged, bar 3's own apparent reversal is noise and price is more
likely to resume the ORIGINAL (bar 1) direction.

Construction: RTH-only, pure OHLC. "Large body" = body size at least
1.5x a causal, trailing 20-day (previous-day-shifted) average 1-minute
body size. "Small body" (bar 2) = body <= 30% of its own range (looser
than the DOJI_BODY_RATIO=0.15 used for the dedicated Doji screens, since
Morning/Evening Star does not require a true Doji, only a
comparatively small "indecision" body). Confirmation requires bar 3's
own close to cross back past bar 1's own midpoint ((open1+close1)/2),
the standard confirmation criterion in the classical literature. Fires
at bar 3's own close -- fully causal, no forward confirmation needed.
Forward return measured from bar 3's own close.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Split-sample discipline (Part I Sec 10): dev 2020-2022,
validation 2023-2025. MNQ_CAA1/XAUUSD_ARLB1 entirely untouched.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth

LARGE_BODY_MULT = 1.5
SMALL_BODY_RATIO = 0.30
AVG_BODY_WINDOW_DAYS = 20
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_signal(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    open_ = rth["open"].to_numpy()
    high = rth["high"].to_numpy()
    low = rth["low"].to_numpy()
    close = rth["close"].to_numpy()
    dates = rth["trade_date"].to_numpy()
    n = len(rth)
    rng = high - low
    body = np.abs(close - open_)
    with np.errstate(divide="ignore", invalid="ignore"):
        body_ratio = np.where(rng > 0, body / rng, 1.0)
    is_small = body_ratio <= SMALL_BODY_RATIO

    # causal trailing daily average body size, shifted 1 day (no lookahead):
    # today's own threshold uses only PRIOR days' own average body size.
    df_body = pd.DataFrame({"trade_date": dates, "body": body})
    daily_avg = df_body.groupby("trade_date")["body"].mean()
    trailing_avg = daily_avg.rolling(AVG_BODY_WINDOW_DAYS, min_periods=AVG_BODY_WINDOW_DAYS).mean().shift(1)
    trailing_avg_arr = pd.Series(dates).map(trailing_avg).to_numpy()

    is_large = body >= LARGE_BODY_MULT * trailing_avg_arr

    fires = np.zeros(n, dtype=bool)
    star_dir = np.zeros(n, dtype=int)  # +1 = Morning Star (bullish reversal), -1 = Evening Star (bearish)

    for i in range(2, n):
        if dates[i] != dates[i - 1] or dates[i - 1] != dates[i - 2]:
            continue
        if np.isnan(trailing_avg_arr[i - 2]):
            continue
        bar1_bear = close[i - 2] < open_[i - 2]
        bar1_bull = close[i - 2] > open_[i - 2]
        if not (is_large[i - 2] and (bar1_bear or bar1_bull)):
            continue
        if not is_small[i - 1]:
            continue
        bar3_bull = close[i] > open_[i]
        bar3_bear = close[i] < open_[i]
        if not (is_large[i] and (bar3_bull or bar3_bear)):
            continue
        midpoint1 = (open_[i - 2] + close[i - 2]) / 2.0

        # Morning Star: bar1 bearish, bar3 bullish, closes back above bar1's own midpoint
        if bar1_bear and bar3_bull and close[i] > midpoint1:
            fires[i] = True
            star_dir[i] = 1
        # Evening Star: bar1 bullish, bar3 bearish, closes back below bar1's own midpoint
        elif bar1_bull and bar3_bear and close[i] < midpoint1:
            fires[i] = True
            star_dir[i] = -1

    rth["star_fire"] = fires
    rth["star_dir"] = star_dir
    log_close = np.log(rth["close"])
    for h in FORWARD_HORIZONS_MIN:
        rth[f"fwd_ret_{h}m"] = log_close.shift(-h) - log_close
    return rth


def run_block(df: pd.DataFrame, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    events = df[df["star_fire"] & (df["star_dir"] != 0)]
    n_morning = int((events["star_dir"] == 1).sum())
    n_evening = int((events["star_dir"] == -1).sum())
    print(f"  n Morning Star events: {n_morning:,}  n Evening Star events: {n_evening:,}  total: {len(events):,}")
    if len(events) < 30:
        print("  too few events, skipping")
        return

    for name, sign in [("PATTERN-CONFIRMED (with bar-3 direction)", 1), ("PATTERN-FAILURE (against it)", -1)]:
        print(f"  -- {name} --")
        for h in FORWARD_HORIZONS_MIN:
            col = f"fwd_ret_{h}m"
            sub = events.dropna(subset=[col])
            if len(sub) < 15:
                print(f"    horizon={h}m: too few obs, skipping")
                continue
            signed = (sub[col] * sub["star_dir"] * sign).to_numpy()
            res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            print(f"    horizon={h}m: n={len(signed):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building Morning Star / Evening Star signal...")
    sig = build_signal(rth)
    n_events = int(sig["star_fire"].sum())
    print(f"Total Morning/Evening Star events (2020-2025): {n_events:,}")

    dev = sig[(sig.index.date >= pd.Timestamp(DEV_START).date()) & (sig.index.date <= pd.Timestamp(DEV_END).date())]
    val = sig[(sig.index.date >= pd.Timestamp(VAL_START).date()) & (sig.index.date <= pd.Timestamp(VAL_END).date())]

    run_block(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("The classical 3-bar Morning Star / Evening Star reversal pattern -- never before tested")
    print("in this program -- large/small/large body sequence, confirmed by a midpoint-crossing close.")


if __name__ == "__main__":
    main()
