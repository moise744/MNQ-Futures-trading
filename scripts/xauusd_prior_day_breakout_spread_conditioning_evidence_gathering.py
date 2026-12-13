"""XAU/USD track (RESEARCH_RULES.md v22.191+) -- continuing the fourth
-independent-directional-edge search: a fresh conditioning of the
already-tested prior-day-level breakout (v22.54, NULL for the pooled
mechanism, its own apparent validation significance traced to a single
unusual year) using the real bid/ask spread channel -- never used as a
conditioning variable for any directional breakout construction on this
program before. Motivated directly by this session's own newly-
established finding that spread level carries genuine, non-confounded
volatility information (v22.188-190).

Not a rescue of v22.54's own already-closed pooled result (Part I Sec
12) -- this tests a genuinely new, independently-motivated dimension
(spread level AT the breakout bar itself) that was never examined in
that screen.

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: WIDE-SPREAD/GENUINE-MOVE account -- a breakout accompanied
by an elevated spread reflects genuine dealer uncertainty about a real,
still-unfolding price shift (consistent with this session's own
"spread widens reactively to real volatility" account, v22.190),
favoring CONTINUATION, with participants fading a genuinely uncertain
move the losing side. NARROW-SPREAD/THIN-BREAKOUT account (equally
plausible) -- a breakout occurring while spreads remain normal/tight
could instead reflect calm, orderly (and therefore more likely genuine,
not panic-driven) participation, also favoring continuation -- so
BOTH accounts are stated honestly as potentially favoring the SAME
direction; the analysis is reported for both terciles regardless,
without assuming which (if either) shows the stronger effect.

Construction: reuses the identical prior-day-level breakout event
definition from v22.54 verbatim (`find_breakouts`, `build_prior_day_
levels`) and the causal spread z-score from v22.156 verbatim. Breakout
events split into within-block spread-z terciles (at the breakout bar
itself); forward return signed onto breakout direction, tested
separately per tercile.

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
from xauusd_prior_day_breakout_evidence_gathering import find_breakouts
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
        signed = (sub_fwd * e["break_dir"]).tolist()
        res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL"
        print(f"    horizon={h}m: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean}-leaning)")


def run_block(ny_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = ny_full[(ny_full["trade_date"] >= pd.Timestamp(start).date()) & (ny_full["trade_date"] <= pd.Timestamp(end).date())]
    marked = find_breakouts(block)
    events = marked[(marked["break_dir"] != 0) & np.isfinite(marked["spread_z"])].copy()

    threshold_lo = events["spread_z"].quantile(1 / 3)
    threshold_hi = events["spread_z"].quantile(2 / 3)
    narrow = events[events["spread_z"] <= threshold_lo]
    wide = events[events["spread_z"] >= threshold_hi]
    run_group(ny_full, wide, "WIDE spread at breakout")
    run_group(ny_full, narrow, "NARROW spread at breakout")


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
    print("Spread-level conditioning of the already-tested prior-day-level breakout (v22.54, NULL) --")
    print("a genuinely new dimension, motivated by this session's own spread-magnitude finding (v22.190).")


if __name__ == "__main__":
    main()
