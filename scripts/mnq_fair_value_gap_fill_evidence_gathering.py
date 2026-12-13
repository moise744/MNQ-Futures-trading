"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.55+) --
a genuinely creative, never-before-tested candidate on MNQ: the "Fair
Value Gap" (FVG), a specific 3-candle liquidity-void pattern from the
"Smart Money Concepts" / ICT retail trading methodology that has become
widely popular only in roughly the last 3-5 years -- recent enough that
it plausibly has NOT yet been as thoroughly arbitraged away as this
program's own decades-old candidates (round numbers, day-of-week, turn-
of-month), all of which showed the expected staleness-gate null. This is
a genuinely different mechanism family from everything else tested: it
is not a level, not a candle-body/wick geometry, not a volume construct
-- it is a discrete THREE-BAR range-discontinuity event.

Definition: a BULLISH FVG forms at bar i when bar[i-2]'s own high is
strictly below bar[i]'s own low -- the middle bar (i-1) traded entirely
through a price zone neither of its neighbors touched, leaving a "gap"
in the [bar[i-2].high, bar[i].low] zone that no bar has yet traded back
into. A BEARISH FVG is the mirror: bar[i-2]'s own low is strictly above
bar[i]'s own high, gap zone [bar[i].high, bar[i-2].low].

Mechanism, named loser (Part II Sec II.6): the "fill" account (a genuinely
falsifiable, popularly-believed claim in this trading community) holds
that a gap zone represents a region of "inefficient" price discovery
(one side of the market was aggressive enough that resting orders in
that zone were never matched) which price is later drawn back to as
the market "seeks liquidity" left behind -- a MAGNET account. Once price
returns and fills the gap, two further, competing accounts are tested
with equal seriousness: BOUNCE (the gap zone itself acts as support/
resistance once revisited, consistent with an "order block" reading --
resting orders originally unable to transact in that zone finally get
filled, providing genuine support/resistance) vs. PASS-THROUGH (the gap
gets filled and price simply continues past it, the popular "magnet"
belief having no genuine predictive content beyond the well-known
mean-reversion-prone nature of any recent price zone).

Construction: RTH-only, pure OHLC (Part I Sec 3) -- this is a pure
range-geometry construction, no volume needed. FVGs tracked only within
the same trading day (no overnight carry, consistent with this program's
own intraday-deployment focus, Part I Sec 2). The FIRST bar that trades
back into a still-unfilled gap zone defines the "fill" event; forward
return from the fill bar's own close, signed onto the gap's own
direction (bullish FVG = expect a bounce UP; bearish FVG = expect a
bounce DOWN) -- a positive result confirms BOUNCE, a negative result
confirms PASS-THROUGH.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no additional variant budget consumed
(MNQ-OHLC ledger, 1/60 used). Split-sample discipline (Part I Sec 10)
applied from the first run: dev 2020-2022, validation 2023-2025.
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


def find_fvg_fills(rth: pd.DataFrame) -> pd.DataFrame:
    """For each RTH day independently, detect 3-bar Fair Value Gaps and track the first bar that
    later fills each one. Returns one row per fill event: direction (+1 bullish FVG filled from
    below -> expect bounce up, -1 bearish FVG filled from above -> expect bounce down)."""
    rth = rth.copy()
    highs = rth["high"].to_numpy()
    lows = rth["low"].to_numpy()
    dates = rth["trade_date"].to_numpy()
    idx = rth.index
    n = len(rth)

    fill_dir = np.zeros(n, dtype=int)
    open_bull_gaps = []  # list of (gap_low, gap_high, day) still unfilled -- bullish: zone below current price
    open_bear_gaps = []  # bearish: zone above current price

    for i in range(n):
        d = dates[i]
        # Drop any open gaps from a prior day (no overnight carry).
        open_bull_gaps = [g for g in open_bull_gaps if g[2] == d]
        open_bear_gaps = [g for g in open_bear_gaps if g[2] == d]

        # Check if this bar fills any open gap (price trades back into the gap zone).
        for g in list(open_bull_gaps):
            gap_low, gap_high, gd = g
            if lows[i] <= gap_high:  # price has traded back down into the bullish gap zone
                fill_dir[i] = 1
                open_bull_gaps.remove(g)
                break
        for g in list(open_bear_gaps):
            gap_low, gap_high, gd = g
            if highs[i] >= gap_low:  # price has traded back up into the bearish gap zone
                fill_dir[i] = -1
                open_bear_gaps.remove(g)
                break

        # Detect a NEW 3-bar FVG ending at this bar (i-2, i-1, i), same day only.
        if i >= 2 and dates[i - 2] == d:
            if highs[i - 2] < lows[i]:  # bullish FVG: gap zone [highs[i-2], lows[i]]
                open_bull_gaps.append((highs[i - 2], lows[i], d))
            if lows[i - 2] > highs[i]:  # bearish FVG: gap zone [highs[i], lows[i-2]]
                open_bear_gaps.append((highs[i], lows[i - 2], d))

    rth["fill_dir"] = fill_dir
    return rth


def run_block(rth_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = rth_full[(rth_full.index.date >= pd.Timestamp(start).date()) & (rth_full.index.date <= pd.Timestamp(end).date())]
    events = block[block["fill_dir"] != 0]
    print(f"  n FVG-fill events: {len(events):,} "
          f"({(events['fill_dir']==1).sum():,} bullish-fill/expect-bounce-up, {(events['fill_dir']==-1).sum():,} bearish-fill/expect-bounce-down)")
    if len(events) < 30:
        print("  too few events, skipping")
        return

    log_close = np.log(rth_full["close"])
    for h in FORWARD_HORIZONS_MIN:
        fwd = log_close.shift(-h) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = sub_fwd * e["fill_dir"]
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "BOUNCE (gap acts as support/resistance)" if res.point_estimate > 0 else "PASS-THROUGH (gap fails to hold)"
        print(f"    horizon={h}m: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth["trade_date"] = rth.index.date

    print("Detecting Fair Value Gaps and their own fill events (within-day only)...")
    rth = find_fvg_fills(rth)

    run_block(rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("A genuinely fresh, currently-popular retail concept (Fair Value Gap / liquidity void) never")
    print("tested in this program -- recent enough to plausibly not yet be fully arbitraged away, unlike")
    print("this program's own decades-old candidates. Bounce and pass-through pre-registered as equally")
    print("plausible, informative outcomes.")


if __name__ == "__main__":
    main()
