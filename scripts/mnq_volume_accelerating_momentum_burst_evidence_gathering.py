"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.274+) --
Track B, OHLC-native price-structure search (owner redirect 2026-09-10:
"Find new mechanisms ... using OHLC. why are you using macro?").

A genuinely fresh, OHLC+volume-native combination: a 3-bar same-direction
streak in which volume also STRICTLY INCREASES bar-over-bar (a "volume-
accelerating momentum burst"). Distinct from every prior streak
construction: plain streak persistence (v19.2, MARGINAL, no volume
condition), the causal in-progress streak-shape screen (v22.118, NULL,
conditioned on BODY-SIZE shape, not volume), and the already-BLOCKED
`MNQ_SMBR1` (v22.76, monotonic body SIZE, retrospectively confirmed
final bar -- a confirmed lookahead flaw, v22.100). This construction is
DELIBERATELY designed to avoid that exact trap: it fires at the FIRST
bar where the 3-bar pattern (direction AND volume ordering) already
fully qualifies, using only that bar and the two bars strictly before it
-- never requiring knowledge of what happens next, genuinely causal by
construction (the same causal-by-design discipline already verified for
v22.118).

Mechanism, named loser (Part II Sec II.6): CONTINUATION account -- rising
volume alongside a persisting directional move reflects a genuine,
still-building participation surge (more traders committing capital in
the same direction), which should carry forward. EXHAUSTION account --
an accelerating volume burst reflects a climactic, late-stage rush (FOMO
buying / panic selling) that consumes the available counterparty
liquidity and reverses once that burst is absorbed. Both tested with
equal seriousness.

Construction: RTH-only, OHLC+volume. Event fires at bar i (i>=2, same
trading day only) when sign(close[i]-open[i]) == sign(close[i-1]-open[i-1])
== sign(close[i-2]-open[i-2]) != 0, AND volume[i] > volume[i-1] >
volume[i-2]. Forward return from bar i's own close, signed onto the
streak's own direction, 5/10/15-minute horizons.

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
    v = rth["volume"].to_numpy()
    dates = rth.index.date
    direction = np.sign(c - o)

    n = len(rth)
    event_dir = np.zeros(n, dtype=int)
    for i in range(2, n):
        if dates[i] != dates[i - 1] or dates[i] != dates[i - 2]:
            continue
        d0, d1, d2 = direction[i], direction[i - 1], direction[i - 2]
        if d0 == 0 or d0 != d1 or d1 != d2:
            continue
        if v[i] > v[i - 1] > v[i - 2]:
            event_dir[i] = int(d0)

    rth = rth.copy()
    rth["event_dir"] = event_dir
    return rth


def run_block(rth_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = rth_full[(rth_full.index.date >= pd.Timestamp(start).date()) & (rth_full.index.date <= pd.Timestamp(end).date())].copy()
    marked = find_events(block)
    events = marked[marked["event_dir"] != 0].copy()
    print(f"  n volume-accelerating-burst events: {len(events):,} ({(events['event_dir']==1).sum():,} up, {(events['event_dir']==-1).sum():,} down)")
    if len(events) < 30:
        print("  too few events, skipping")
        return

    log_close = np.log(marked["close"])
    for h_min in FORWARD_HORIZONS_MIN:
        fwd = log_close.shift(-h_min) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = sub_fwd * e["event_dir"]
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL/EXHAUSTION"
        print(f"    horizon={h_min}m: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean}-leaning)")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    run_block(rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests a 3-bar same-direction streak with strictly increasing volume -- fully causal")
    print("by construction (fires at the first qualifying bar, never requiring later confirmation).")


if __name__ == "__main__":
    main()
