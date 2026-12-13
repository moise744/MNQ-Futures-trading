"""XAU/USD track (RESEARCH_RULES.md v22.104+) -- round-number psychological price
barriers, the same classical construction already tested on MNQ
(v19.25, MARGINAL), never before tested on XAU/USD. Designed as a
candidate for an independent second XAU/USD-OHLC formal trial (to give
XAUUSD_ARLB1's own DSR calculation a genuine second data point) after
two other candidates (the NFP reaction fade, and the streak-reversal
cross-instrument replication) were closed -- NULL and causally-
inexecutable, respectively.

CAUSALITY, verified BEFORE any statistical testing (the lesson learned
from the streak-reversal candidate): a round-number level CROSSING is
a genuinely real-time, causally-confirmable event -- the level itself
is a fixed, pre-known constant (a multiple of $25), and "did THIS bar's
own close cross it" requires no information beyond that bar's own OHLC.
No retrospective dependency of any kind.

Mechanism, named loser (Part II Sec II.6): round-number psychological
barriers (Donaldson & Kim 1993-style) attract clustered resting orders
(stops and limits) at salient price levels; a genuine close beyond such
a level may reflect a real order-flow imbalance as those orders are
consumed, favoring CONTINUATION -- or the level may act as a magnet/
resistance that price rejects, favoring REVERSAL. Both tested with
equal seriousness; per the staleness gate (Part II Sec II.7), MNQ's own
version of this exact test showed only a narrow, non-replicating dev
effect.

Construction: NY-session-only, pure OHLC. Round levels = multiples of
$25 (a disclosed, reasonable choice for gold's own price scale,
$1800-2700 over this sample -- roughly 1 level per ~1% of price, a
comparable granularity to MNQ's own "multiples of 100 index points"
convention relative to MNQ's own price level). First bar per day
whose own close crosses a round level (relative to the prior bar's own
close) defines the event; forward return signed onto crossing
direction.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis. Split-sample discipline (Part I Sec 10)
applied from the first run: dev 2020-2022, validation 2023-2025.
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

ROUND_INCREMENT = 25.0
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def find_crossings(ny: pd.DataFrame) -> pd.DataFrame:
    ny = ny.copy()
    closes = ny["close"].to_numpy()
    dates = ny["trade_date"].to_numpy()
    n = len(ny)

    direction = np.zeros(n, dtype=int)
    crossed_today = set()
    for i in range(1, n):
        d = dates[i]
        if d in crossed_today:
            continue
        prev_level = np.floor(closes[i - 1] / ROUND_INCREMENT)
        cur_level = np.floor(closes[i] / ROUND_INCREMENT)
        if cur_level > prev_level:
            direction[i] = 1
            crossed_today.add(d)
        elif cur_level < prev_level:
            direction[i] = -1
            crossed_today.add(d)
    ny["cross_dir"] = direction
    return ny


def run_block(ny_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = ny_full[(ny_full.index >= pd.Timestamp(start, tz=ny_full.index.tz)) & (ny_full.index <= pd.Timestamp(end, tz=ny_full.index.tz))]
    marked = find_crossings(block)
    events = marked[marked["cross_dir"] != 0].copy()
    print(f"  n round-number crossings: {len(events):,} ({(events['cross_dir']==1).sum():,} up, {(events['cross_dir']==-1).sum():,} down)")

    log_close = np.log(marked["close"])
    for h in FORWARD_HORIZONS_MIN:
        fwd = log_close.shift(-h) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = sub_fwd * e["cross_dir"]
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL/REJECTION"
        print(f"    horizon={h}m: n={len(signed):,}, mean={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean}-leaning)")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    ny = build_ny_session(full)

    run_block(ny, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(ny, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not yet a formal hypothesis)")
    print("=" * 78)
    print("Tests round-number ($25 increment) barrier crossings on XAU/USD -- genuinely causal by")
    print("construction, never before tested on this instrument.")


if __name__ == "__main__":
    main()
