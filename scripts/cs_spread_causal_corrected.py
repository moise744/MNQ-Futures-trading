"""Corrected re-test of the CS-spread illiquidity-reversal candidate.

`cs_spread_illiquidity_reversal_evidence_gathering.py`'s result (p<0.0001
at every horizon, strengthening in the extreme subset, consistent across
all 4 years -- far cleaner than anything else found this entire session)
did not survive scrutiny: `corwin_schultz_spread(high, low)[i]` is, by the
module's own docstring, computed from bar i AND bar i+1 (via
`high.shift(-1)`) -- fine for descriptive historical spread estimation,
but NOT knowable at decision time i, since it requires bar i+1's own
high/low. The original script used `cs_spread[i]` directly as an "as of
bar i" trigger, then measured forward returns starting at bar i's close --
meaning bar i+1's data, already leaked into the trigger, sat inside every
tested forward-return window. This is exactly the kind of look-ahead
contamination RESEARCH_RULES.md 0.7's named-bias checklist requires checking
explicitly per feature.

Fix: use `cs_spread.shift(1)` as the signal at bar i -- this is the
spread estimate for the PAIR (i-1, i), fully resolved and knowable by the
close of bar i, safe to trigger a decision made at bar i's close with
forward markout measured from bar i onward.
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd
from scipy import stats

from engine.corpus import load_continuous_front_month
from engine.features.corwin_schultz import corwin_schultz_spread
from engine.features.significance import block_bootstrap_mean

SPIKE_PERCENTILE = 0.99
HORIZONS = {"5m": 5, "15m": 15, "30m": 30, "60m": 60}


def main():
    print("Loading MNQ 1-minute continuous front-month OHLCV (2020-2023)...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    minute = minute.copy()

    raw_cs_spread = corwin_schultz_spread(minute["high"], minute["low"])
    # CAUSAL FIX: shift forward by 1 so the value used "at bar i" is the (i-1, i) pair estimate,
    # fully knowable by the close of bar i -- not the (i, i+1) pair, which needs bar i+1's data.
    minute["cs_spread_causal"] = raw_cs_spread.shift(1)
    minute["move_dir"] = np.sign(minute["close"] - minute["open"])

    closes = minute["close"].to_numpy()
    for label, h in HORIZONS.items():
        fwd = np.r_[closes[h:] - closes[:-h], [np.nan] * h]
        minute[f"markout_{label}"] = fwd * minute["move_dir"]

    threshold = minute["cs_spread_causal"].quantile(SPIKE_PERCENTILE)
    spikes = minute[(minute["cs_spread_causal"] >= threshold) & (minute["move_dir"] != 0)].dropna(
        subset=["cs_spread_causal"])
    print(f"  {len(spikes)} causally-valid illiquidity-spike events (threshold={threshold:.6f})\n")

    print("=== Check 1 (CORRECTED, causal signal): does the price move on a bar flagged by the PRIOR "
          "bar's own CS-spread estimate revert or persist? ===")
    for label, h in HORIZONS.items():
        col = f"markout_{label}"
        sub = spikes.dropna(subset=[col])
        res = block_bootstrap_mean(sub[col].tolist(), block_size=h, n_bootstrap=5000, seed=0)
        print(f"  {label}: n={len(sub)}, mean markout={res.point_estimate:+.3f} pts, p={res.p_value:.4f}, "
              f"CI=[{res.ci_low:+.3f},{res.ci_high:+.3f}]")

    print("\n=== Check 2 (extreme subset, corrected) ===")
    q90 = spikes["cs_spread_causal"].quantile(0.90)
    extreme = spikes[spikes["cs_spread_causal"] >= q90]
    for label, h in HORIZONS.items():
        col = f"markout_{label}"
        sub = extreme.dropna(subset=[col])
        res = block_bootstrap_mean(sub[col].tolist(), block_size=h, n_bootstrap=5000, seed=0)
        print(f"  {label}: n={len(sub)}, mean markout={res.point_estimate:+.3f} pts, p={res.p_value:.4f}")

    print("\n=== Check 3: regime breakdown by year, 30-minute horizon (corrected) ===")
    spikes2 = spikes.dropna(subset=["markout_30m"]).copy()
    spikes2["year"] = spikes2.index.year
    for yr in sorted(spikes2["year"].unique()):
        sub = spikes2[spikes2["year"] == yr]
        if len(sub) < 100:
            continue
        t, p = stats.ttest_1samp(sub["markout_30m"], 0)
        print(f"  {yr}: n={len(sub)}, naive mean={sub['markout_30m'].mean():+.3f}, naive p={p:.4f} "
              "(naive, quick regime scan only)")


if __name__ == "__main__":
    main()
