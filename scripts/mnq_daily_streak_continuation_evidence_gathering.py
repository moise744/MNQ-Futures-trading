"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.136+) --
a genuinely fresh DAILY-resolution streak construction, distinct from
every prior streak screen (all of which used 1-minute intraday bars,
e.g. v19.2/v22.76's own MNQ streak-length/body-shape families) and from
the MAGNITUDE-based multi-day extreme-move construction (v22.128, which
requires an extreme Z-SCORED move, not merely same-direction days).
This tests plain daily-close direction persistence: 3+ consecutive
same-direction daily closes (no magnitude requirement at all) predicting
the NEXT few days' own return.

Directly motivated by the current search for a genuinely diversifying
mechanism: this program has repeatedly found that most of its own
directional constructions lean MEAN-REVERTING whenever they lean
anywhere at all (v22.31's own disclosed cross-cutting texture) --
including both existing star candidates (`MNQ_CAA1` is a continuation-
after-absorption bet, but empirically behaves similarly to `XAUUSD_
ARLB1`'s own fade in monthly correlation, v22.117). A genuine, validated
MOMENTUM/TREND-FOLLOWING daily-level edge, if one exists, would plausibly
concentrate its own profits in different (trending) months than the
two existing candidates' own shared mean-reversion-adjacent exposure --
directly relevant to the monthly-consistency search.

Mechanism, named loser (Part II Sec II.6): a multi-day directional
streak (unlike a single extreme move) reflects a sustained, still-
unfolding trend that under-reacting participants continue to chase
(CONTINUATION/momentum) -- or reflects an overextended run vulnerable to
mean-reversion once trend-followers are fully positioned (REVERSAL).
Both tested with equal seriousness -- no assumption of which one wins.

Construction: RTH-only, pure OHLC. Streak = 3+ consecutive same-
direction daily closes (event fires the FIRST day the streak reaches
length 3, a fully causal "at least 3" trigger, not a retrospective
"final bar" definition); forward 3-day and 5-day cumulative return
signed onto the streak's own direction.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
2/60 used). Split-sample discipline (Part I Sec 10) applied from the
first run: dev 2020-2022, validation 2023-2025.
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
from mnq_multiday_extreme_move_reversal_evidence_gathering import build_daily_closes

MIN_STREAK = 3
FORWARD_HORIZONS_DAYS = [3, 5]
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_streak_events(daily_close: pd.Series) -> pd.Series:
    """Causal: fires the FIRST day a same-direction streak reaches MIN_STREAK, using only
    already-observed days -- never a retrospective 'final bar' definition."""
    close_dir = np.sign(daily_close.diff()).fillna(0).to_numpy()
    n = len(daily_close)
    event_dir = np.zeros(n, dtype=int)
    streak_start = 0
    for k in range(1, n):
        if close_dir[k] == 0 or close_dir[k] != close_dir[k - 1]:
            streak_start = k
            continue
        length = k - streak_start + 1
        if length == MIN_STREAK:
            event_dir[k] = int(close_dir[k])
    return pd.Series(event_dir, index=daily_close.index)


def run_block(daily_close: pd.Series, event_dir: pd.Series, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block_mask = (daily_close.index >= pd.Timestamp(start)) & (daily_close.index <= pd.Timestamp(end))
    events = event_dir.loc[block_mask]
    events = events[events != 0]
    print(f"  n streak events: {len(events):,}")

    log_close = np.log(daily_close)
    for h in FORWARD_HORIZONS_DAYS:
        fwd = log_close.shift(-h) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = sub_fwd * e
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL"
        print(f"    horizon={h}d: n={len(signed):,}, mean={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean}-leaning)")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    daily_close = build_daily_closes(rth)
    event_dir = build_streak_events(daily_close)

    run_block(daily_close, event_dir, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(daily_close, event_dir, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests plain daily-close streak persistence (3+ consecutive same-direction days, no magnitude")
    print("requirement) -- motivated by the search for a genuinely diversifying, non-mean-reverting edge.")


if __name__ == "__main__":
    main()
