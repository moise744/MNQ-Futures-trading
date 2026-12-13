"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.355+)
-- Track B, a sixteenth fresh BASE mechanism this segment: a "V-shaped
capitulation reversal" -- two consecutive large-bodied bars in the same
direction (a streak forming), immediately followed by a large-bodied
bar in the OPPOSITE direction whose own body is at least as large as
the combined move of the two prior bars (a proportionally large
snap-back) -- genuinely distinct from Morning/Evening Star (v22.347,
NULL, requires a SMALL middle "indecision" bar, not a continuing large
one), Three White Soldiers/Black Crows (v22.120, MARGINAL, requires 3
SAME-direction strong-close bars, no reversal stage), and momentum
ignition (v22.339, NULL, streak + range expansion, no reversal
component at all).

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: CONTINUATION account -- the reversal bar reflects a
genuine regime change; whoever remained positioned with the original
2-bar streak is the losing counterparty, and the new direction is
likely to continue as fresh participants join it. REVERSAL/EXHAUSTION
account -- staleness gate (Part II Sec II.7) -- a violent snap-back
this large is itself a capitulation/climax event, and mean-reverts
further once the initial shock is absorbed (i.e. price partially
retraces the V-bar's own move, resuming something closer to the
original streak's own direction).

Construction: RTH-only, pure OHLC. "Large body" = at least 1.5x the
same causal trailing-20-day average 1-minute body-size threshold
already used for the Morning/Evening Star, Harami, and Belt Hold
screens (shifted one day, no lookahead). Streak: bar(i-2) and bar(i-1)
both large-bodied, same direction d. Reversal bar: bar i large-bodied,
opposite direction -d, with |body_i| >= |body_(i-2)| + |body_(i-1)|
(a snap-back at least as large as the combined 2-bar move it reverses).
Fires at bar i's own close -- fully causal, no forward confirmation
needed. Forward return signed onto CONTINUATION (with bar i's own new
direction) and REVERSAL (against it, i.e. resumes the original streak).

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

    fires = np.zeros(n, dtype=bool)
    rev_dir = np.zeros(n, dtype=int)  # bar i's own new direction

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
            continue  # need a genuine 2-bar streak first
        if d3 != -d1:
            continue  # bar i must reverse the streak
        if body[i] < body[i - 2] + body[i - 1]:
            continue  # snap-back must be at least as large as the combined streak move
        fires[i] = True
        rev_dir[i] = int(d3)

    rth["vshape_fire"] = fires
    rth["rev_dir"] = rev_dir
    log_close = np.log(rth["close"])
    for h in FORWARD_HORIZONS_MIN:
        rth[f"fwd_ret_{h}m"] = log_close.shift(-h) - log_close
    return rth


def run_block(df: pd.DataFrame, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    events = df[df["vshape_fire"] & (df["rev_dir"] != 0)]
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
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building V-shaped capitulation-reversal signal...")
    sig = build_signal(rth)
    n_events = int(sig["vshape_fire"].sum())
    print(f"Total V-shaped reversal events (2020-2025): {n_events:,}")

    dev = sig[(sig.index.date >= pd.Timestamp(DEV_START).date()) & (sig.index.date <= pd.Timestamp(DEV_END).date())]
    val = sig[(sig.index.date >= pd.Timestamp(VAL_START).date()) & (sig.index.date <= pd.Timestamp(VAL_END).date())]

    run_block(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("A V-shaped capitulation reversal (2-bar streak + a proportionally large snap-back) --")
    print("never before tested in this program.")


if __name__ == "__main__":
    main()
