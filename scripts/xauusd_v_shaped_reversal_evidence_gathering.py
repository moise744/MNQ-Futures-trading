"""XAU/USD track (RESEARCH_RULES.md v22.356+) -- the V-shaped capitulation-
reversal construction just tested on MNQ (v22.356, MARGINAL, decisively
favoring CONTINUATION in development) -- applied fresh to XAU/USD.
Built and parameterized independently per Part I Sec 2/22's own
cross-asset-independence requirement, no assumption the MNQ result
transfers.

Mechanism, named loser, both tested equally -- identical framing to the
MNQ screen: CONTINUATION account (the reversal bar reflects a genuine
regime change, likely to continue) vs. REVERSAL/EXHAUSTION account (a
violent snap-back is itself a capitulation/climax event, mean-reverting
further once absorbed).

Construction: NY-session-only 1-minute bars (build_ny_session,
already-established convention). "Large body" = at least 1.5x a causal
trailing-20-day average 1-minute body-size threshold (own instrument's
own scale, computed fresh, not copied from MNQ). Streak: two
consecutive large-bodied bars, same direction. Reversal bar: a third
large-bodied bar, opposite direction, with body >= the combined body of
the two prior bars. Fires at the reversal bar's own close.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC
ledger, 1/60 used). Split-sample discipline (Part I Sec 10): dev
2020-2022, validation 2023-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range
from xauusd_continuation_after_absorption_evidence_gathering import build_ny_session

LARGE_BODY_MULT = 1.5
AVG_BODY_WINDOW_DAYS = 20
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_signal(ny: pd.DataFrame) -> pd.DataFrame:
    ny = ny.copy()
    dates = ny["trade_date"].to_numpy()
    open_ = ny["open"].to_numpy()
    close = ny["close"].to_numpy()
    n = len(ny)
    body = np.abs(close - open_)

    df_body = pd.DataFrame({"trade_date": dates, "body": body})
    daily_avg = df_body.groupby("trade_date")["body"].mean()
    trailing_avg = daily_avg.rolling(AVG_BODY_WINDOW_DAYS, min_periods=AVG_BODY_WINDOW_DAYS).mean().shift(1)
    trailing_avg_arr = pd.Series(dates).map(trailing_avg).to_numpy()

    is_large = body >= LARGE_BODY_MULT * trailing_avg_arr

    fires = np.zeros(n, dtype=bool)
    rev_dir = np.zeros(n, dtype=int)

    for i in range(2, n):
        if dates[i] != dates[i - 1] or dates[i - 1] != dates[i - 2]:
            continue
        if np.isnan(trailing_avg_arr[i]):
            continue
        if not (is_large[i - 2] and is_large[i - 1] and is_large[i]):
            continue
        d1 = np.sign(close[i - 2] - open_[i - 2])
        d2 = np.sign(close[i - 1] - open_[i - 1])
        d3 = np.sign(close[i] - open_[i])
        if d1 == 0 or d2 == 0 or d3 == 0:
            continue
        if d1 != d2:
            continue
        if d3 != -d1:
            continue
        if body[i] < body[i - 2] + body[i - 1]:
            continue
        fires[i] = True
        rev_dir[i] = int(d3)

    ny["vshape_fire"] = fires
    ny["rev_dir"] = rev_dir
    log_close = np.log(ny["close"])
    for h in FORWARD_HORIZONS_MIN:
        ny[f"fwd_ret_{h}m"] = log_close.shift(-h) - log_close
    return ny


def run_block(df: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = df[(df.index.date >= pd.Timestamp(start).date()) & (df.index.date <= pd.Timestamp(end).date())]
    events = block[block["vshape_fire"] & (block["rev_dir"] != 0)]
    print(f"  n V-shaped reversal events: {len(events):,}")
    if len(events) < 30:
        print("  too few events, skipping")
        return

    for name, sign in [("CONTINUATION (with bar-i's own new direction)", 1), ("REVERSAL (resumes original streak)", -1)]:
        print(f"  -- {name} --")
        for h in FORWARD_HORIZONS_MIN:
            col = f"fwd_ret_{h}m"
            sub = events.dropna(subset=[col])
            if len(sub) < 15:
                print(f"    horizon={h}m: too few obs, skipping")
                continue
            signed = (sub[col] * sub["rev_dir"] * sign).to_numpy()
            res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            print(f"    horizon={h}m: n={len(signed):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    ny = build_ny_session(full)

    print("Building V-shaped capitulation-reversal signal...")
    sig = build_signal(ny)
    n_events = int(sig["vshape_fire"].sum())
    print(f"Total V-shaped reversal events (2020-2025): {n_events:,}")

    run_block(sig, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(sig, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("V-shaped capitulation reversal, just tested on MNQ (v22.356, MARGINAL, decisively favoring")
    print("CONTINUATION in development) -- does the same shape hold on XAU/USD?")


if __name__ == "__main__":
    main()
