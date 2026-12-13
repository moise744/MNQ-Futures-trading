"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.24+) --
a genuinely fresh mechanism-inventory candidate, opened deliberately AFTER
the MNQ_CAA1 line of inquiry (5 independent conditioning attempts, 2
independent level-generalization replications, all NULL) was judged to
have reached diminishing returns rather than proposing a sixth cut of the
same candidate (RESEARCH_RULES.md Part I Sec 12's own anti-fishing discipline).

MECHANISM: intraday deviation from the session's own causal, volume-
weighted average price (VWAP). VWAP is not merely a technical indicator
here -- it is a widely used INSTITUTIONAL EXECUTION BENCHMARK: a large
share of algorithmic order flow (VWAP-slicing algos) is explicitly
programmed to execute AT or NEAR the day's own VWAP, buying below it and
selling above it as the day progresses to keep the parent order's own
average fill close to par. This gives a concrete, falsifiable, named-loser
story (Part II Sec II.6) for a MEAN-REVERSION account: a large extension
away from VWAP plausibly reflects transient order-flow imbalance (e.g. a
liquidity-taking burst) that VWAP-benchmarked execution algos are
structurally incentivized to lean against (buying dips below VWAP, selling
rallies above it) as the session progresses, providing the very liquidity
for reversion. The opposite, CONTINUATION account is also plausible (a
large VWAP deviation may instead reflect a genuine, still-unfolding
directional imbalance that liquidity-following flow accentuates) and is
tested with equal seriousness -- this screen does not assume which
direction wins.

This is a genuinely NEW construction, distinct from every level-based
screen already tested in this program (all of which used a STATIC
reference level fixed at the start of the window -- prior-day high/low,
overnight high/low, a fractal swing point, a round number): VWAP is a
DYNAMIC, continuously-updating intraday reference that only fully forms
by session end, giving it a structurally different character.

MARKET STATE -> EVENT -> MICROSTRUCTURE REACTION -> ENTRY -> STOP -> SCALP
-> EXIT (RESEARCH_RULES.md Sec 16): MARKET STATE = RTH session in progress, VWAP
computed causally from the session's own open. EVENT = price deviates an
extreme amount from VWAP (top/bottom decile of a trailing-normalized
z-score). MICROSTRUCTURE REACTION = tested directly via forward return,
signed onto the deviation's own direction (positive = above VWAP): a
negative mean signed return = reversion, a positive one = continuation.
ENTRY = at the extreme-deviation bar's own close. STOP/SCALP: not derived
here -- Stage 1 Discovery only (Part II Sec II.9); this screen answers
whether a genuine directional tendency exists at all, before any
scalp-conversion work is undertaken.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no additional variant budget consumed
(MNQ-OHLC ledger, 1/60 used by the already-logged MNQ_CAA1 trial). Split-
sample discipline (Part I Sec 10) applied from this first run: dev
2020-2022, validation 2023-2025. Data scope: pure OHLC+volume, RTH session
only (Part I Sec 3) -- MNQ's own exchange-reported volume is used freely
per that section, labeled OHLC+volume throughout.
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
EXTREME_DECILE = 0.10  # top/bottom decile of the trailing-normalized deviation z-score
ZSCORE_TRAILING_DAYS = 20  # causal, trailing window used to normalize the deviation series
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def compute_causal_vwap(rth: pd.DataFrame) -> pd.DataFrame:
    """Causal, within-session cumulative VWAP -- resets each trading day,
    uses only bars up to and including the current one (no lookahead)."""
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    typical_price = (rth["high"] + rth["low"] + rth["close"]) / 3.0
    pv = typical_price * rth["volume"]
    cum_pv = pv.groupby(rth["trade_date"]).cumsum()
    cum_vol = rth["volume"].groupby(rth["trade_date"]).cumsum()
    rth["vwap"] = cum_pv / cum_vol.replace(0, np.nan)
    rth["dev_points"] = rth["close"] - rth["vwap"]
    return rth


def add_zscore(rth: pd.DataFrame) -> pd.DataFrame:
    """Z-score the bar-level VWAP deviation against a CAUSAL trailing
    window of daily deviation-std (a rolling window of complete PRIOR
    days only -- shifted by one day so today's own still-forming
    distribution is never used to normalize today's own bars)."""
    rth = rth.copy()
    daily_std = rth.groupby("trade_date")["dev_points"].std()
    trailing_std = daily_std.rolling(ZSCORE_TRAILING_DAYS, min_periods=ZSCORE_TRAILING_DAYS).mean().shift(1)
    rth["trailing_std"] = rth["trade_date"].map(trailing_std)
    rth["dev_z"] = rth["dev_points"] / rth["trailing_std"]
    return rth


def run_block(rth_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = rth_full[(rth_full.index.date >= pd.Timestamp(start).date()) & (rth_full.index.date <= pd.Timestamp(end).date())]
    valid = block.dropna(subset=["dev_z"])
    if len(valid) < 100:
        print("  too few observations, skipping")
        return

    lo_thresh = valid["dev_z"].quantile(EXTREME_DECILE)
    hi_thresh = valid["dev_z"].quantile(1 - EXTREME_DECILE)
    events = valid[(valid["dev_z"] <= lo_thresh) | (valid["dev_z"] >= hi_thresh)].copy()
    events["direction"] = np.where(events["dev_z"] >= hi_thresh, 1, -1)
    n_above = (events["direction"] == 1).sum()
    n_below = (events["direction"] == -1).sum()
    print(f"  n extreme-VWAP-deviation events: {len(events):,} ({n_above:,} above-VWAP, {n_below:,} below-VWAP)")

    log_close = np.log(rth_full["close"])
    for h in FORWARD_HORIZONS_MIN:
        fwd = log_close.shift(-h) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = sub_fwd * e["direction"]
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "REVERSION" if res.point_estimate < 0 else "CONTINUATION"
        print(f"    horizon={h}m: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean}-leaning)")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth = compute_causal_vwap(rth)
    rth = add_zscore(rth)

    run_block(rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("A genuinely fresh mechanism (dynamic intraday VWAP deviation), distinct from every static-level")
    print("construction already tested. Both reversion and continuation are pre-registered as informative,")
    print("equally plausible outcomes -- this is not a directional bet either way.")


if __name__ == "__main__":
    main()
