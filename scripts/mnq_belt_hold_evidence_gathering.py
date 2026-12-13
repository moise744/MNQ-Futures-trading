"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.349+)
-- Track B, a twelfth fresh BASE mechanism this segment: the classical
single-bar "Belt Hold" candlestick pattern -- a bar that OPENS at (or
very near) its own extreme (the low for a bullish belt hold, the high
for a bearish one), with no opposite wick, and closes strongly in the
opposite direction with a large body -- genuinely distinct from every
other single-bar construction already tested this program: the rejection
candle (v19.3, NULL, requires a large WICK, the opposite geometry), the
conviction bar (v22.259, MARGINAL, large range + close near an extreme,
but does NOT require the OPEN to be at the opposite extreme), and the
two-sided rejection bar (v22.279, NULL, requires wicks on BOTH ends).

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: CONTINUATION account (the classical Nison-literature
reading) -- a bar opening at its own extreme with no opposing wick and
a large body reflects one-sided conviction from the very first tick,
suggesting genuine, still-unfolding pressure likely to continue, the
losing counterparty being whoever faded the move from its own open.
REVERSAL account -- staleness gate (Part II Sec II.7): a single bar
this extreme is a violent, unsustainable move on thin momentary
participation, more likely to revert once genuine two-sided interest
reasserts.

Construction: RTH-only, pure OHLC. "Opens at its own extreme" = the
open is within 10% of the bar's own range from the low (bullish) or high
(bearish) -- i.e. essentially no opposing wick. "Large body" = at least
1.5x the same causal trailing-20-day average 1-minute body-size
threshold already used for the Morning/Evening Star and Harami screens
(shifted one day, no lookahead). Fires at the bar's own close -- fully
causal, single-bar, no forward confirmation needed. Forward return
measured from the belt-hold bar's own close, signed onto CONTINUATION
(with the bar's own direction) and REVERSAL (against it).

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
AVG_BODY_WINDOW_DAYS = 20
OPEN_AT_EXTREME_FRAC = 0.10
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

    df_body = pd.DataFrame({"trade_date": dates, "body": body})
    daily_avg = df_body.groupby("trade_date")["body"].mean()
    trailing_avg = daily_avg.rolling(AVG_BODY_WINDOW_DAYS, min_periods=AVG_BODY_WINDOW_DAYS).mean().shift(1)
    trailing_avg_arr = pd.Series(dates).map(trailing_avg).to_numpy()

    is_large = body >= LARGE_BODY_MULT * trailing_avg_arr

    with np.errstate(divide="ignore", invalid="ignore"):
        open_pos = np.where(rng > 0, (open_ - low) / rng, 0.5)  # 0 = at low, 1 = at high

    fires = np.zeros(n, dtype=bool)
    bar_dir = np.zeros(n, dtype=int)

    for i in range(n):
        if np.isnan(trailing_avg_arr[i]) or not is_large[i]:
            continue
        d = np.sign(close[i] - open_[i])
        if d == 0:
            continue
        # bullish belt hold: open near the LOW, closes bullish
        if d == 1 and open_pos[i] <= OPEN_AT_EXTREME_FRAC:
            fires[i] = True
            bar_dir[i] = 1
        # bearish belt hold: open near the HIGH, closes bearish
        elif d == -1 and open_pos[i] >= 1.0 - OPEN_AT_EXTREME_FRAC:
            fires[i] = True
            bar_dir[i] = -1

    rth["belt_fire"] = fires
    rth["bar_dir"] = bar_dir
    log_close = np.log(rth["close"])
    for h in FORWARD_HORIZONS_MIN:
        rth[f"fwd_ret_{h}m"] = log_close.shift(-h) - log_close
    return rth


def run_block(df: pd.DataFrame, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    events = df[df["belt_fire"] & (df["bar_dir"] != 0)]
    n_bull = int((events["bar_dir"] == 1).sum())
    n_bear = int((events["bar_dir"] == -1).sum())
    print(f"  n bullish belt-hold events: {n_bull:,}  n bearish belt-hold events: {n_bear:,}  total: {len(events):,}")
    if len(events) < 30:
        print("  too few events, skipping")
        return

    for name, sign in [("CONTINUATION (with belt-hold direction)", 1), ("REVERSAL (against it)", -1)]:
        print(f"  -- {name} --")
        for h in FORWARD_HORIZONS_MIN:
            col = f"fwd_ret_{h}m"
            sub = events.dropna(subset=[col])
            if len(sub) < 15:
                print(f"    horizon={h}m: too few obs, skipping")
                continue
            signed = (sub[col] * sub["bar_dir"] * sign).to_numpy()
            res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            print(f"    horizon={h}m: n={len(signed):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building Belt Hold signal...")
    sig = build_signal(rth)
    n_events = int(sig["belt_fire"].sum())
    print(f"Total Belt Hold events (2020-2025): {n_events:,}")

    dev = sig[(sig.index.date >= pd.Timestamp(DEV_START).date()) & (sig.index.date <= pd.Timestamp(DEV_END).date())]
    val = sig[(sig.index.date >= pd.Timestamp(VAL_START).date()) & (sig.index.date <= pd.Timestamp(VAL_END).date())]

    run_block(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("The classical single-bar Belt Hold pattern (opens at its own extreme, large body,")
    print("no opposing wick) -- never before tested in this program.")


if __name__ == "__main__":
    main()
