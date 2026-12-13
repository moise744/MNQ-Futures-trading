"""Free (no variant-budget cost) Discovery-phase screen: does RESTING
order-book depth imbalance (bid_size - ask_size) / (bid_size + ask_size),
sampled from a genuinely reconstructed L2 book, predict short-horizon
forward price direction on MNQ?

Genuinely distinct from the already-tested and closed Hypothesis UUU
(trade-FLOW order-flow imbalance, weak/wrong-signed) -- this uses resting
LIMIT-ORDER DEPTH at the best bid/ask, never executed trades. Mechanism
(Cont-Kukanov-Stoikov 2014 and the broader market-microstructure
literature): a depth imbalance at the top of book reflects an immediate
supply/demand pressure differential that price tends to move toward
resolving, because the thinner side is consumed faster by ordinary
order flow, all else equal.

This exact idea was considered once before, under the archived v14.0
MBO-microstructure cycle, and DOWNGRADED PRE-CYCLE without ever being
empirically tested on this project's own data (see
`reports/PHASE4_MIDCYCLE_STOCKTAKE.md` row 10: "Lehalle's sub-tick
finding not yet directly re-confirmed on this corpus this cycle"). That
was a desk-review judgment call based on a citation that the effect is
strongest at sub-tick/ultra-high-frequency horizons, not an actual test
on this corpus -- and it was made under the OLD v14.0 objective
(passive-fill/queue-position quality for a prop-firm evaluation), not
this project's current directional-edge/scalp objective. Testing it
now, at several short-but-not-sub-tick horizons, is not a reopening of
a closed hypothesis (RESEARCH_RULES.md 0.22) -- it was never tested, only
pre-screened out.

Reuses `dominant_outright_instrument` (already-verified, RESEARCH_RULES.md 0.11)
from the UUU/HHHH MBO family. Genuinely sequential -- no future
information leaks into any sample. Dev-block only (2020 MBO); the
2026 Jan-May MBO validation block and the permanently-spent 2025 OHLCV
holdout are both untouched.
"""
from __future__ import annotations

import sys
import time
from datetime import date, datetime, timezone
from pathlib import Path

import numpy as np
from scipy import stats

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from engine.adapters.databento_pre import iter_canonical_events
from engine.book_builder import BookBuilder
from scripts.mbo_order_flow_imbalance_evidence_gathering import dominant_outright_instrument

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "mbo"
SAMPLE_INTERVAL_S = 30
MAX_EVENTS = 6_000_000
RTH_START_H, RTH_START_M = 9, 30  # America/New_York
RTH_END_H = 16

try:
    from zoneinfo import ZoneInfo
    NY = ZoneInfo("America/New_York")
except Exception:  # pragma: no cover
    NY = None


def ny_time(ts_ns: int):
    dt_utc = datetime.fromtimestamp(ts_ns / 1e9, tz=timezone.utc)
    return dt_utc.astimezone(NY)


def sample_day(path: Path) -> list[tuple[int, float, float]]:
    """Returns list of (ts_ns, mid_price, obi), RTH-only, one row per
    SAMPLE_INTERVAL_S, using top-of-book resting size at best bid/ask."""
    dominant = dominant_outright_instrument(path)
    builder = BookBuilder(strict=False)
    samples: list[tuple[int, float, float]] = []
    next_sample_ns: int | None = None
    n = 0
    for event in iter_canonical_events(path):
        builder.apply_event(event)
        n += 1
        if n >= MAX_EVENTS:
            break
        if dominant not in event.instrument_ids:
            continue
        ts = event.ts_event
        local = ny_time(ts)
        if not (
            (local.hour > RTH_START_H or (local.hour == RTH_START_H and local.minute >= RTH_START_M))
            and local.hour < RTH_END_H
        ):
            continue
        if next_sample_ns is None:
            next_sample_ns = ts
        if ts < next_sample_ns:
            continue
        book = builder.books.get(dominant)
        if book is None:
            continue
        bb, ba = book.best_bid(), book.best_ask()
        if bb is None or ba is None or bb >= ba:
            next_sample_ns = ts + SAMPLE_INTERVAL_S * 1_000_000_000
            continue
        bid_size = book.bids[bb].total_size
        ask_size = book.asks[ba].total_size
        total = bid_size + ask_size
        if total == 0:
            next_sample_ns = ts + SAMPLE_INTERVAL_S * 1_000_000_000
            continue
        obi = (bid_size - ask_size) / total
        mid = (bb + ba) / 2.0
        samples.append((ts, mid, obi))
        next_sample_ns = ts + SAMPLE_INTERVAL_S * 1_000_000_000
    return samples


def forward_returns(samples: list[tuple[int, float, float]], horizon_steps: int) -> tuple[np.ndarray, np.ndarray]:
    """Non-overlapping-in-spirit is not required here (this is a raw
    correlation screen, not a trade-construction test) -- returns
    (obi_array, forward_return_array) aligned pointwise, using every
    sample as its own observation with the horizon_steps-ahead sample as
    its target, dropped at the tail."""
    if len(samples) <= horizon_steps:
        return np.array([]), np.array([])
    obi = np.array([s[2] for s in samples[:-horizon_steps]])
    mid_now = np.array([s[1] for s in samples[:-horizon_steps]])
    mid_fwd = np.array([s[1] for s in samples[horizon_steps:]])
    ret = mid_fwd - mid_now
    return obi, ret


def main():
    days = [
        date(2020, 1, 2),
        date(2020, 3, 13),
        date(2020, 5, 15),
        date(2020, 7, 15),
        date(2020, 9, 15),
        date(2020, 11, 16),
    ]
    all_samples: list[tuple[int, float, float]] = []
    for d in days:
        fname = f"glbx-mdp3-mnq-mbo-{d.isoformat()}.dbn.zst"
        path = DATA_DIR / fname
        if not path.exists():
            print(f"SKIP (missing): {fname}")
            continue
        t0 = time.time()
        samples = sample_day(path)
        print(f"{fname}: {len(samples)} RTH samples in {time.time() - t0:.1f}s")
        all_samples.extend(samples)

    print(f"\nTotal pooled samples: {len(all_samples)}")
    if not all_samples:
        print("No samples -- aborting.")
        return

    for horizon_s, label in [(30, "30s"), (60, "1min"), (120, "2min"), (300, "5min")]:
        steps = horizon_s // SAMPLE_INTERVAL_S
        obi, ret = forward_returns(all_samples, steps)
        if len(obi) < 30:
            print(f"{label}: insufficient samples ({len(obi)})")
            continue
        r, p = stats.pearsonr(obi, ret)
        print(f"{label}: n={len(obi)} r={r:+.4f} p={p:.4f} mean_ret={ret.mean():+.4f}")


if __name__ == "__main__":
    main()
