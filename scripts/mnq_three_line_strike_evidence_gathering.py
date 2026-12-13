"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.286+) --
Track B, OHLC-native price-structure search (owner redirect 2026-09-10:
"Find new mechanisms ... using OHLC. why are you using macro?").

A genuinely fresh, classical 4-bar candlestick pattern never before
tested in this program: the "Three Line Strike" -- three consecutive
same-direction bars, immediately followed by a fourth bar in the
OPPOSITE direction that closes beyond the OPEN of the FIRST of the
three bars (fully engulfing the entire 3-bar move in a single bar).
Distinct from Three White Soldiers/Black Crows (v22.120/121, requires
each of 3 bars to close strongly near its own extreme, no requirement
about a 4th engulfing bar at all) and from the plain outside/engulfing
bar (v22.27/85, a 2-bar relationship only, no 3-bar precursor
requirement).

Mechanism, named loser (Part II Sec II.6), staleness gate disclosed up
front -- a well-known named pattern in retail candlestick literature:
CONTINUATION account (the classical, counter-intuitive prediction
associated with this specific pattern's own folklore -- the aggressive
engulfing bar reflects trapped counter-trend traders being forced out,
and the underlying 3-bar trend soon reasserts) vs. REVERSAL account (the
more conventional reading -- an engulfing bar this large reflects a
genuine change in control and the new direction persists). Both tested
with equal seriousness, neither assumed superior in advance.

Construction: RTH-only, pure OHLC. Three consecutive same-direction bars
(sign(close-open) identical and nonzero for 3 bars, same trading day);
the fourth bar (same day) is a "strike" if its own direction is opposite
AND its own close is beyond the FIRST of the three bars' own open.
Forward return from the strike bar's own close, signed onto the
ORIGINAL 3-bar trend's own direction (positive = continuation account),
5/10/15-minute horizons.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Split-sample discipline (Part I Sec 10): dev 2020-2022,
validation 2023-2025.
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

FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def find_events(rth: pd.DataFrame) -> pd.DataFrame:
    o = rth["open"].to_numpy()
    c = rth["close"].to_numpy()
    dates = rth.index.date
    direction = np.sign(c - o)

    n = len(rth)
    trend_dir = np.zeros(n, dtype=int)
    for i in range(3, n):
        if dates[i] != dates[i - 1] or dates[i] != dates[i - 2] or dates[i] != dates[i - 3]:
            continue
        d1, d2, d3 = direction[i - 3], direction[i - 2], direction[i - 1]
        if d1 == 0 or d1 != d2 or d2 != d3:
            continue
        strike_dir = direction[i]
        if strike_dir == 0 or strike_dir == d1:
            continue
        first_open = o[i - 3]
        if strike_dir == 1 and c[i] > first_open:
            trend_dir[i] = int(d1)  # original (bullish) 3-bar trend
        elif strike_dir == -1 and c[i] < first_open:
            trend_dir[i] = int(d1)  # original (bearish) 3-bar trend

    rth = rth.copy()
    rth["trend_dir"] = trend_dir
    return rth


def run_block(rth_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = rth_full[(rth_full.index.date >= pd.Timestamp(start).date()) & (rth_full.index.date <= pd.Timestamp(end).date())].copy()
    marked = find_events(block)
    events = marked[marked["trend_dir"] != 0].copy()
    print(f"  n three-line-strike events: {len(events):,} ({(events['trend_dir']==1).sum():,} bullish-trend, {(events['trend_dir']==-1).sum():,} bearish-trend)")
    if len(events) < 30:
        print("  too few events, skipping")
        return

    log_close = np.log(marked["close"])
    for h_min in FORWARD_HORIZONS_MIN:
        fwd = log_close.shift(-h_min) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = sub_fwd * e["trend_dir"]
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "CONTINUATION (of orig. trend)" if res.point_estimate > 0 else "REVERSAL (strike direction wins)"
        print(f"    horizon={h_min}m: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    run_block(rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests the classical 4-bar 'Three Line Strike' pattern -- genuinely distinct from")
    print("Three Soldiers/Crows and the plain 2-bar engulfing/outside bar.")


if __name__ == "__main__":
    main()
