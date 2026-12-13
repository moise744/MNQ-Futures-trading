"""Control check on the CS-spread illiquidity-reversal result: is the
reversion specific to Corwin-Schultz's spread estimate, or is it just a
generic property of any unusually large 1-minute TRUE RANGE bar (a
well-known, mechanical bid-ask-bounce/overshoot artifact, not a genuine
liquidity-premium signal)? If triggering on raw range alone produces the
same magnitude of reversion, the CS-spread result adds no real information
beyond "big-range bars partially retrace," which is a known microstructure
artifact, not economically meaningful. Run BEFORE writing up any
conclusion from `cs_spread_illiquidity_reversal_evidence_gathering.py`,
per this project's own "verify a too-good-looking result extra hard"
discipline.
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.corwin_schultz import corwin_schultz_spread
from engine.features.significance import block_bootstrap_mean

SPIKE_PERCENTILE = 0.99
HORIZONS = {"5m": 5, "15m": 15, "30m": 30, "60m": 60}


def main():
    print("Loading MNQ 1-minute continuous front-month OHLCV (2020-2023)...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    minute = minute.copy()

    minute["cs_spread"] = corwin_schultz_spread(minute["high"], minute["low"])
    minute["true_range"] = minute["high"] - minute["low"]
    minute["move_dir"] = np.sign(minute["close"] - minute["open"])

    closes = minute["close"].to_numpy()
    for label, h in HORIZONS.items():
        fwd = np.r_[closes[h:] - closes[:-h], [np.nan] * h]
        minute[f"markout_{label}"] = fwd * minute["move_dir"]

    print("\n=== CONTROL: trigger on raw TRUE RANGE spike (top 1%) instead of CS-spread -- "
          "does simple large-range-bar reversion alone explain the earlier result? ===")
    tr_threshold = minute["true_range"].quantile(SPIKE_PERCENTILE)
    tr_spikes = minute[(minute["true_range"] >= tr_threshold) & (minute["move_dir"] != 0)]
    print(f"  {len(tr_spikes)} true-range-spike events (threshold={tr_threshold:.2f} pts)\n")
    for label, h in HORIZONS.items():
        col = f"markout_{label}"
        sub = tr_spikes.dropna(subset=[col])
        res = block_bootstrap_mean(sub[col].tolist(), block_size=h, n_bootstrap=5000, seed=0)
        print(f"  {label}: n={len(sub)}, mean markout={res.point_estimate:+.3f} pts, p={res.p_value:.4f}")

    print("\n=== For comparison, the ORIGINAL CS-spread-triggered result (recomputed here) ===")
    cs_threshold = minute["cs_spread"].quantile(SPIKE_PERCENTILE)
    cs_spikes = minute[(minute["cs_spread"] >= cs_threshold) & (minute["move_dir"] != 0)]
    print(f"  {len(cs_spikes)} CS-spread-spike events (threshold={cs_threshold:.6f})\n")
    for label, h in HORIZONS.items():
        col = f"markout_{label}"
        sub = cs_spikes.dropna(subset=[col])
        res = block_bootstrap_mean(sub[col].tolist(), block_size=h, n_bootstrap=5000, seed=0)
        print(f"  {label}: n={len(sub)}, mean markout={res.point_estimate:+.3f} pts, p={res.p_value:.4f}")

    print("\n=== Overlap check: what fraction of CS-spread spikes are ALSO true-range spikes? ===")
    overlap = cs_spikes.index.intersection(tr_spikes.index)
    print(f"  {len(overlap)} of {len(cs_spikes)} CS-spread spikes ({len(overlap)/len(cs_spikes):.1%}) "
          f"are also in the top-1% true-range set")

    print("\n=== Typical bar size context: what is a 'normal' 1-minute true range and close-open move? ===")
    print(minute["true_range"].describe().round(3).to_string())


if __name__ == "__main__":
    main()
