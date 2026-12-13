"""XAU/USD track (RESEARCH_RULES.md v22.194+) -- extending the spread-
conditioning idea (v22.192-193, MARGINAL wide-spread lead on the prior-
day breakout) to the OTHER already-tested prior-day-level mechanism on
this track: liquidity sweep-failure-reclaim (v22.53, NULL). Genuinely
distinct event type from the breakout (a FADE at the level, not a
genuine break through it) -- tests whether the same spread-level
conditioning dimension discriminates a structurally different
mechanism, not merely a second cut of the same one.

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: WIDE-SPREAD/GENUINE-REJECTION account -- a sweep-and-
reclaim accompanied by elevated spread reflects genuine dealer
uncertainty resolving decisively (the level held under real stress),
strengthening the fade signal, favoring REVERSAL (continuation of the
reclaim's own direction). NARROW-SPREAD/ORDINARY-FADE account (equally
plausible) -- an ordinary, low-stress reclaim under calm conditions
could be the more reliable, less noise-driven signal.

Construction: reuses the identical sweep-failure-reclaim event
definition from v22.53 verbatim (`find_sweeps_and_reclaims`) and the
causal spread z-score from v22.156 verbatim. Events split into within
-block spread-z terciles at the reclaim bar itself; forward return
signed onto reclaim direction, tested separately per tercile.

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
from xauusd_continuation_after_absorption_evidence_gathering import (
    build_ny_session,
    build_prior_day_levels,
)
from xauusd_liquidity_sweep_failure_reclaim_evidence_gathering import find_sweeps_and_reclaims
from xauusd_spread_spike_direction_evidence_gathering import build_signal as build_spread_signal

FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def run_group(ny_full: pd.DataFrame, events: pd.DataFrame, group_name: str):
    print(f"\n  {group_name}: n={len(events):,}")
    if len(events) < 30:
        print("    too few events, skipping")
        return
    log_close = np.log(ny_full["close"])
    for h in FORWARD_HORIZONS_MIN:
        fwd = log_close.shift(-h) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = (sub_fwd * e["reclaim_dir"]).tolist()
        res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "CONTINUATION (of reclaim)" if res.point_estimate > 0 else "REVERSAL (fade the reclaim)"
        print(f"    horizon={h}m: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean})")


def run_block(ny_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = ny_full[(ny_full["trade_date"] >= pd.Timestamp(start).date()) & (ny_full["trade_date"] <= pd.Timestamp(end).date())]
    marked = find_sweeps_and_reclaims(block)
    events = marked[(marked["reclaim_dir"] != 0) & np.isfinite(marked["spread_z"])].copy()

    threshold_lo = events["spread_z"].quantile(1 / 3)
    threshold_hi = events["spread_z"].quantile(2 / 3)
    narrow = events[events["spread_z"] <= threshold_lo]
    wide = events[events["spread_z"] >= threshold_hi]
    run_group(ny_full, wide, "WIDE spread at reclaim")
    run_group(ny_full, narrow, "NARROW spread at reclaim")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    ny = build_ny_session(full)
    ny = build_prior_day_levels(ny)

    spread_signal = build_spread_signal(full)
    ny["spread_z"] = spread_signal["spread_z"].reindex(ny.index)

    run_block(ny, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(ny, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Spread-level conditioning of the already-tested sweep-failure-reclaim (v22.53, NULL) --")
    print("a structurally distinct mechanism (fade, not breakout) from v22.192-193's own construction.")


if __name__ == "__main__":
    main()
