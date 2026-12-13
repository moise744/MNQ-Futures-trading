"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.347+)
-- Track B, a tenth fresh BASE mechanism this segment: the classical
2-bar "Harami" candlestick pattern -- a large-bodied bar followed by a
bar whose own BODY is entirely contained within the FIRST bar's own
BODY (not its full range) -- genuinely distinct from the already-tested
inside bar (v19.24, NULL, which requires containment of the full
high-low RANGE, a materially looser condition) and from every Doji
construction (which defines "small" relative to the bar's OWN range,
not relative to a PRIOR bar's body).

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: REVERSAL account (the classical Nison-literature reading)
-- a large directional bar reflects one-sided conviction, and the
following bar's own inability to extend beyond that body (let alone the
full range) signals the losing side has already begun to reassert
two-sided interest, favoring a reversal of bar 1's own direction, the
losing counterparty being whoever remained committed to bar 1's own
trend. CONTINUATION account -- staleness gate (Part II Sec II.7): a
decades-old, widely-taught pattern; if genuinely priced in, the
"pause" is mere consolidation before bar 1's own trend resumes.

Construction: RTH-only, pure OHLC. "Large body" (bar 1) = body size at
least 1.5x a causal, trailing 20-day (previous-day-shifted) average
1-minute body size (identical convention to the Morning/Evening Star
screen). The harami event fires at bar 2's own close, the first bar
after bar 1 whose own body [min(open2,close2), max(open2,close2)] is
entirely contained within bar 1's own body
[min(open1,close1), max(open1,close1)] -- fully causal, no forward
confirmation needed. Forward return measured from bar 2's own close,
signed onto REVERSAL (against bar 1's own direction) and CONTINUATION
(with it).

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
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_signal(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    open_ = rth["open"].to_numpy()
    close = rth["close"].to_numpy()
    dates = rth["trade_date"].to_numpy()
    n = len(rth)
    body = np.abs(close - open_)

    df_body = pd.DataFrame({"trade_date": dates, "body": body})
    daily_avg = df_body.groupby("trade_date")["body"].mean()
    trailing_avg = daily_avg.rolling(AVG_BODY_WINDOW_DAYS, min_periods=AVG_BODY_WINDOW_DAYS).mean().shift(1)
    trailing_avg_arr = pd.Series(dates).map(trailing_avg).to_numpy()

    is_large = body >= LARGE_BODY_MULT * trailing_avg_arr

    body_lo = np.minimum(open_, close)
    body_hi = np.maximum(open_, close)

    fires = np.zeros(n, dtype=bool)
    bar1_dir = np.zeros(n, dtype=int)

    for i in range(1, n):
        if dates[i] != dates[i - 1]:
            continue
        if np.isnan(trailing_avg_arr[i - 1]):
            continue
        d1 = np.sign(close[i - 1] - open_[i - 1])
        if d1 == 0 or not is_large[i - 1]:
            continue
        # bar 2's own body must be fully contained within bar 1's own body
        if body_lo[i] >= body_lo[i - 1] and body_hi[i] <= body_hi[i - 1]:
            fires[i] = True
            bar1_dir[i] = int(d1)

    rth["harami_fire"] = fires
    rth["bar1_dir"] = bar1_dir
    log_close = np.log(rth["close"])
    for h in FORWARD_HORIZONS_MIN:
        rth[f"fwd_ret_{h}m"] = log_close.shift(-h) - log_close
    return rth


def run_block(df: pd.DataFrame, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    events = df[df["harami_fire"] & (df["bar1_dir"] != 0)]
    print(f"  n Harami events: {len(events):,}")
    if len(events) < 30:
        print("  too few events, skipping")
        return

    for name, sign in [("REVERSAL (against bar-1 direction)", -1), ("CONTINUATION (with bar-1 direction)", 1)]:
        print(f"  -- {name} --")
        for h in FORWARD_HORIZONS_MIN:
            col = f"fwd_ret_{h}m"
            sub = events.dropna(subset=[col])
            if len(sub) < 15:
                print(f"    horizon={h}m: too few obs, skipping")
                continue
            signed = (sub[col] * sub["bar1_dir"] * sign).to_numpy()
            res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            print(f"    horizon={h}m: n={len(signed):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building Harami pattern signal...")
    sig = build_signal(rth)
    n_events = int(sig["harami_fire"].sum())
    print(f"Total Harami events (2020-2025): {n_events:,}")

    dev = sig[(sig.index.date >= pd.Timestamp(DEV_START).date()) & (sig.index.date <= pd.Timestamp(DEV_END).date())]
    val = sig[(sig.index.date >= pd.Timestamp(VAL_START).date()) & (sig.index.date <= pd.Timestamp(VAL_END).date())]

    run_block(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("The classical 2-bar Harami pattern (body-in-body containment) -- never before tested in")
    print("this program -- genuinely distinct from the full-range-containment inside bar (v19.24, NULL).")


if __name__ == "__main__":
    main()
