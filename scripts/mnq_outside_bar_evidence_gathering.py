"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.26+) --
a genuinely fresh candle-structure candidate: the OUTSIDE bar (engulfing
range), the natural counterpart to the already-tested INSIDE bar (v19.24,
a clean, well-powered NULL). Never tested in this program before.

Part I Sec 5's own "candle structure" family, generalized from measurable
range geometry (not a named-pattern library, per that section's own
explicit warning). An outside bar is defined purely relative to the
single immediately preceding bar: its own high exceeds the prior bar's
high AND its own low is below the prior bar's low -- i.e. it fully
CONTAINS the prior bar's own range. This is the classic "engulfing"
candlestick structure from technical-analysis literature (e.g. Marshall,
Young & Rose 2006, an academic test of candlestick reversal patterns on
the Dow), tested here via a generalized, reproducible range-containment
definition rather than a strict open/close engulfing rule.

MECHANISM, named loser (Part II Sec II.6), both tested with equal
seriousness: an outside bar reflects a decisive net directional
resolution after a period where two consecutive bars disagreed on range
-- classic technical-analysis teaching reads this as a REVERSAL signal
(the bar's own directional close, against the token resistance/support
implied by containing the prior bar, marks exhaustion of the prior move
and a change in control between buyers and sellers -- the "losers" being
participants caught positioned against the outside bar's own resolved
direction). An equally plausible CONTINUATION account: the outside bar's
range expansion reflects a genuine acceleration of the already-prevailing
directional pressure (more aggressive participation, not exhaustion) --
in which case the bar's own directional close simply confirms and extends
the existing move, and the "losers" are those fading a move that is in
fact accelerating, not exhausting.

MARKET STATE -> EVENT -> MICROSTRUCTURE REACTION -> ENTRY -> STOP -> SCALP
-> EXIT (RESEARCH_RULES.md Sec 16): MARKET STATE = two consecutive bars exist.
EVENT = the second bar's own range fully contains the first (an outside
bar). MICROSTRUCTURE REACTION = tested directly via forward return signed
onto the outside bar's own directional close (close > open = bullish
outside bar). ENTRY = at the outside bar's own close (the earliest point
its own direction is fully known). STOP/SCALP: not derived here -- Stage
1 Discovery only.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no additional variant budget consumed
(MNQ-OHLC ledger, 1/60 used by the already-logged MNQ_CAA1 trial). Split-
sample discipline (Part I Sec 10) applied from this first run: dev
2020-2022, validation 2023-2025. Data scope: pure OHLC only, RTH session
only (Part I Sec 3) -- mirrors the inside-bar screen's own data scope
exactly, for a clean like-for-like comparison between the two structurally
opposite candle geometries.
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


def build_outside_bars(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    prior_high = rth["high"].shift(1)
    prior_low = rth["low"].shift(1)
    is_outside = (rth["high"] > prior_high) & (rth["low"] < prior_low)
    direction = np.sign(rth["close"] - rth["open"])
    rth["is_outside"] = is_outside & (direction != 0)
    rth["direction"] = direction
    return rth


def run_block(rth_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = rth_full[(rth_full.index.date >= pd.Timestamp(start).date()) & (rth_full.index.date <= pd.Timestamp(end).date())]
    events = block[block["is_outside"]].copy()
    n_bull = (events["direction"] == 1).sum()
    n_bear = (events["direction"] == -1).sum()
    print(f"  n outside-bar events: {len(events):,} ({n_bull:,} bullish, {n_bear:,} bearish)")

    log_close = np.log(rth_full["close"])
    for h in FORWARD_HORIZONS_MIN:
        fwd = log_close.shift(-h) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = sub_fwd * e["direction"]
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL"
        print(f"    horizon={h}m: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean}-leaning)")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth = build_outside_bars(rth)

    run_block(rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("A genuinely fresh candle-structure candidate (outside/engulfing bar), the natural counterpart")
    print("to the already-tested inside bar (v19.24, NULL). Continuation and reversal pre-registered as")
    print("equally plausible, informative outcomes -- not a directional bet.")


if __name__ == "__main__":
    main()
