"""XAU/USD track (RESEARCH_RULES.md v22.53+) -- continuing this track's own
independent research order (Part I Sec 25) from scratch. The
complementary construction to the just-tested liquidity-sweep-failure-
reclaim screen (v22.53, NULL, an intrabar wick beyond the level that
FAILS and reclaims): this tests a genuine BREAKOUT -- the first CLOSE
beyond the prior NY-session day's own high/low (not merely an intrabar
wick), asking whether that continues in the breakout's own direction.
Both this and the sweep-failure-reclaim screen probe the same general
"support/resistance" family (Part I Sec 25) from opposite sides: does
the level tend to hold (fade) or genuinely give way (continue)?

Mirrors MNQ's own Phase A screen 5 (prior-day high/low breakout, v19.5,
a clean NULL on MNQ at low power) structurally, but built and
parameterized entirely fresh for XAU/USD -- no result assumed in either
direction (Part I Sec 2/22's cross-asset-independence requirement).

Mechanism, named loser (Part II Sec II.6): a genuine close beyond a
widely-watched level (not just an intrabar probe) may reflect a real
shift in supply/demand balance -- late-arriving breakout participants
extend the move as resting orders on the other side of the level get
consumed, with participants still positioned for the old range the
losing side. Alternatively, a level break driven by a single session's
own limited liquidity could just as easily be a temporary imbalance that
reverts once broader participation returns -- both tested with equal
seriousness.

Construction: "prior day" = the immediately preceding NY-session trading
day (reusing the already-verified NY-session infrastructure). A break =
the first bar per day whose own CLOSE (not just high/low) is beyond the
prior day's own high/low. Forward return signed onto break direction.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC
ledger, 0/60 used). Split-sample discipline (Part I Sec 10): dev
2020-2022, validation 2023-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from xauusd_continuation_after_absorption_evidence_gathering import build_ny_session
from xauusd_liquidity_sweep_failure_reclaim_evidence_gathering import (
    build_prior_day_levels,
)
from engine.xauusd_corpus import load_range

FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def find_breakouts(ny: pd.DataFrame) -> pd.DataFrame:
    ny = ny.copy()
    closes = ny["close"].to_numpy()
    phi, plo = ny["prior_day_high"].to_numpy(), ny["prior_day_low"].to_numpy()
    dates = ny["trade_date"].to_numpy()

    broke_up_today, broke_down_today = set(), set()
    direction = np.zeros(len(ny), dtype=int)
    for i in range(len(ny)):
        if np.isnan(phi[i]):
            continue
        d = dates[i]
        if closes[i] > phi[i] and d not in broke_up_today:
            direction[i] = 1
            broke_up_today.add(d)
        if closes[i] < plo[i] and d not in broke_down_today:
            direction[i] = -1
            broke_down_today.add(d)
    ny["break_dir"] = direction
    return ny


def run_block(ny_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = ny_full[(ny_full["trade_date"] >= pd.Timestamp(start).date()) & (ny_full["trade_date"] <= pd.Timestamp(end).date())]
    marked = find_breakouts(block)
    events = marked[marked["break_dir"] != 0].copy()
    print(f"  n breakout events: {len(events):,} ({(events['break_dir']==1).sum():,} up, {(events['break_dir']==-1).sum():,} down)")
    if len(events) < 30:
        print("  too few events, skipping")
        return

    log_close = np.log(ny_full["close"])
    for h in FORWARD_HORIZONS_MIN:
        fwd = log_close.shift(-h) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = sub_fwd * e["break_dir"]
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL/FADE"
        print(f"    horizon={h}m: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean}-leaning)")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    ny = build_ny_session(full)
    ny = build_prior_day_levels(ny)

    run_block(ny, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(ny, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("The complementary test to v22.53's own sweep-failure-reclaim screen: does a genuine CLOSE-based")
    print("breakout of the prior day's own level continue, rather than fade? Built fresh for XAU/USD.")


if __name__ == "__main__":
    main()
