"""XAU/USD track (RESEARCH_RULES.md v22.156+) -- a symmetric, independently
-motivated follow-up to the spread-spike screen (v22.156, REJECTED on
cost for a structural reason: the event was DEFINED by an abnormally
wide spread, so entry cost was mechanically inflated exactly when the
signal fired). This is NOT a rescue of that rejected hypothesis (Part I
Sec 12) -- it asks the opposite, equally legitimate question about the
same fresh data channel (the real bid/ask spread): does an unusually
NARROW (compressed) spread show any directional tendency? Critically,
if a real effect exists here, entry cost is LOW exactly when the signal
fires (the opposite of the spike case's own fatal flaw), so this
candidate does not share that structural problem even before running.

Mechanism, named loser (Part II Sec II.6): a compressed spread reflects
a calm, high-liquidity, low-uncertainty moment -- either a stable
consensus that favors CONTINUATION of the prevailing short-term
direction (liquidity providers confident enough to quote tight because
they see no imminent surprise), or, per the book's own near-critical-
clustering account (already validated as a magnitude predictor via the
activity-clustering-ratio classifier, v22.1/v22.148), an unusually calm
moment that precedes a REVERSAL as soon as the "coiled spring" resolves.
Both tested with equal seriousness.

Construction: full corpus, 1-minute bars. Causal spread z-score against
a trailing 500-bar rolling distribution (identical to v22.156, only the
tail flipped); bottom-decile z-score defines a "spread-compression"
event; direction = sign of that bar's own (close - open); forward
5/10/15-minute return signed onto that direction.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC
ledger, 1/60 used). Split-sample discipline (Part I Sec 10) applied
from the first run: dev 2020-2022, validation 2023-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range
from xauusd_spread_spike_direction_evidence_gathering import build_signal

EXTREME_DECILE = 0.10  # bottom decile of spread z-score (compression)
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def run_block(full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = full[(full.index >= pd.Timestamp(start, tz="UTC")) & (full.index <= pd.Timestamp(end, tz="UTC"))]
    valid = block.dropna(subset=["spread_z"])
    threshold = valid["spread_z"].quantile(EXTREME_DECILE)
    events = valid[(valid["spread_z"] <= threshold) & (valid["bar_dir"] != 0)]
    print(f"  n spread-compression events: {len(events):,}")

    log_close = np.log(block["close"])
    for h in FORWARD_HORIZONS_MIN:
        fwd = log_close.shift(-h) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = sub_fwd * e["bar_dir"]
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL"
        print(f"    horizon={h}m: n={len(signed):,}, mean={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean}-leaning)")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    full = build_signal(full)

    run_block(full, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(full, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Tests spread COMPRESSION (the symmetric opposite of v22.156's own rejected spike test) --")
    print("entry cost is LOW exactly when this signal fires, sidestepping that candidate's own flaw.")


if __name__ == "__main__":
    main()
