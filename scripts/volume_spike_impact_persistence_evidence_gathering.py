"""Discovery-phase evidence-gathering: Volume Spike Price-Impact Persistence
-- a genuinely different mechanism class from Hypothesis S (order-flow/
market-impact, not volume-distribution-by-price) and from the just-closed
IB-extension candidate. Deliberately chosen for low expected correlation
with H_S: very short horizon (minutes, not days), different signal
construction entirely (single-bar volume anomaly, not a multi-day profile).

Mechanism (classic market microstructure -- Kyle 1985, Almgren-Chriss
temporary-vs-permanent impact literature): an unusually large trade
(here, proxied by an unusually large single 1-minute volume spike relative
to recent typical volume) can reflect one of two populations -- an
INFORMED participant trading on new information (whose price impact should
be PERMANENT/persistent, i.e. price continues in that direction), or a
LARGE UNINFORMED/liquidity-driven order (whose price impact is TEMPORARY,
i.e. price should partially revert once the order's liquidity need is
satisfied). Named loser: whichever population is smaller/wrong -- if
spikes are predominantly informed, uninformed liquidity-takers chasing or
fading them lose; if predominantly liquidity-driven, momentum-chasers of
the spike lose.

Data: MNQ's own already-owned 1-minute OHLCV. Zero new data cost. Not a
pre-registered hypothesis test. Block-bootstrap significance throughout.
No decision rule. Not logged against the variant budget (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd
from scipy import stats

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean

ROLLING_WINDOW = 30  # minutes, causal
SPIKE_MULTIPLE = 5.0
HORIZONS = {"5m": 5, "15m": 15, "30m": 30, "60m": 60}


def main():
    print("Loading MNQ 1-minute continuous front-month OHLCV (2020-2023)...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    minute = minute.copy()

    print(f"Computing trailing {ROLLING_WINDOW}-minute average volume (causal) and flagging spikes "
          f">= {SPIKE_MULTIPLE}x that average...")
    minute["rolling_avg_vol"] = minute["volume"].shift(1).rolling(ROLLING_WINDOW, min_periods=ROLLING_WINDOW).mean()
    minute["is_spike"] = minute["volume"] >= SPIKE_MULTIPLE * minute["rolling_avg_vol"]
    minute["spike_dir"] = np.sign(minute["close"] - minute["open"])

    closes = minute["close"].to_numpy()
    for label, h in HORIZONS.items():
        fwd = np.r_[closes[h:] - closes[:-h], [np.nan] * h]
        minute[f"fwd_ret_{label}"] = fwd
        # markout in the SPIKE's OWN direction
        minute[f"markout_{label}"] = fwd * minute["spike_dir"]

    spikes = minute[(minute["is_spike"]) & (minute["spike_dir"] != 0)].dropna(subset=["rolling_avg_vol"]).copy()
    print(f"  {len(spikes)} spike events found (out of {len(minute)} total 1-minute bars)\n")

    print("=== Check 1: does the spike's own directional move persist (continuation) or revert, "
          "at multiple horizons? ===")
    for label, h in HORIZONS.items():
        col = f"markout_{label}"
        sub = spikes.dropna(subset=[col])
        res = block_bootstrap_mean(sub[col].tolist(), block_size=h, n_bootstrap=5000, seed=0)
        print(f"  {label}: n={len(sub)}, mean markout={res.point_estimate:+.3f} pts, p={res.p_value:.4f}, "
              f"CI=[{res.ci_low:+.3f},{res.ci_high:+.3f}]")

    print("\n=== Check 2: extreme spikes only (top decile of volume ratio) -- should show the "
          "STRONGEST effect if either story (informed or liquidity-driven) is real ===")
    spikes["vol_ratio"] = spikes["volume"] / spikes["rolling_avg_vol"]
    threshold = spikes["vol_ratio"].quantile(0.90)
    extreme = spikes[spikes["vol_ratio"] >= threshold]
    for label, h in HORIZONS.items():
        col = f"markout_{label}"
        sub = extreme.dropna(subset=[col])
        res = block_bootstrap_mean(sub[col].tolist(), block_size=h, n_bootstrap=5000, seed=0)
        print(f"  {label}: n={len(sub)}, mean markout={res.point_estimate:+.3f} pts, p={res.p_value:.4f}")

    print("\n=== Check 3: regime breakdown by year, 30-minute horizon ===")
    spikes2 = spikes.dropna(subset=["markout_30m"]).copy()
    spikes2["year"] = spikes2.index.year
    for yr in sorted(spikes2["year"].unique()):
        sub = spikes2[spikes2["year"] == yr]
        if len(sub) < 100:
            continue
        t, p = stats.ttest_1samp(sub["markout_30m"], 0)
        print(f"  {yr}: n={len(sub)}, naive mean={sub['markout_30m'].mean():+.3f}, naive p={p:.4f} "
              "(naive, quick regime scan only)")

    print("\nAll checks are exploratory/descriptive (Discovery phase). No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
