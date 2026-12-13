"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.302+) --
Track B, OHLC-native microstructure search, continuing the pivot back to
genuine price-structure constructions after the classical-indicator
sweep.

A symmetric, independently-motivated follow-up to v22.302 (Roll-spread
SPIKE direction, MARGINAL) -- explicitly NOT a rescue (Part I Sec 12):
does the OPPOSITE tail, a sudden COMPRESSION of Roll's implied spread
(a moment of unusually tight, efficient liquidity), show any directional
tendency? Mirrors XAU/USD's own real-spread-compression-direction screen
(v22.157, NULL, the recurring "real dev effect, fades in validation"
shape) -- but on MNQ, using Roll's OHLC-only implied estimator as the
liquidity proxy since MNQ has no real bid/ask spread data.

Mechanism, named loser (Part II Sec II.6), both tested equally: a sudden
COMPRESSION in Roll's implied spread reflects an unusually orderly,
low-bounce trading environment -- either (a) CONTINUATION: tight,
efficient liquidity lets a genuine directional move propagate cleanly
with little mean-reverting noise to fight against, or (b) REVERSION: an
abnormally calm reading is itself the "compressed coil" that just
preceded the spike-driven reversion already tested in v22.302, so the
same reversion account could apply at the opposite liquidity extreme too.

Construction: identical to v22.302's own build_signal() (RTH-only, pure
OHLC, Roll spread reused verbatim from v22.290, causal z-score against a
trailing 500-bar distribution computed on the compact non-NaN series --
the same bug-fixed convention). Bottom-decile z-score defines a
COMPRESSION event (mirror image of v22.302's own top-decile SPIKE);
direction = sign of that bar's own (close-open); forward 5/10/15-minute
return signed onto that direction.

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
from mnq_roll_spread_spike_direction_evidence_gathering import build_signal, BLOCK_SIZE

COMPRESSION_DECILE = 0.10
FORWARD_HORIZONS_MIN = [5, 10, 15]
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def run_block(rth: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = rth[(rth.index.date >= pd.Timestamp(start).date()) & (rth.index.date <= pd.Timestamp(end).date())]
    valid = block.dropna(subset=["spread_spike_z"])
    threshold = valid["spread_spike_z"].quantile(COMPRESSION_DECILE)
    events = valid[(valid["spread_spike_z"] <= threshold) & (valid["bar_dir"] != 0)]
    print(f"  n roll-spread-compression events: {len(events):,}")

    log_close = np.log(block["close"])
    for h in FORWARD_HORIZONS_MIN:
        fwd = log_close.shift(-h) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = sub_fwd * e["bar_dir"]
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSION"
        print(f"    horizon={h}m: n={len(signed):,}, mean={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean}-leaning)")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth = build_signal(rth)

    run_block(rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Tests the OPPOSITE tail (compression) of Roll's OHLC-only implied spread estimator --")
    print("a symmetric, independently-motivated follow-up to v22.302's own spike-direction screen.")


if __name__ == "__main__":
    main()
