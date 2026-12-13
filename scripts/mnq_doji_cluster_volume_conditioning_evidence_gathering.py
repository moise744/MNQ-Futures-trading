"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.328+)
-- continuing the systematic application of the "reference-level
activity-regime" filter recipe (v22.206-210) to the Doji-cluster breakout
candidate (v22.273/282, MARGINAL: real, moderately-replicated continuation
effect in gross terms, but does not clear cost-net significance in either
block, v22.282 -- a genuine power/materiality limitation, not sign
instability). Distinct from the already-tried Roll-spread liquidity
conditioning on this same candidate (v22.293, NULL) -- this uses the
CLUSTER'S OWN accompanying VOLUME instead of an OHLC-only spread proxy,
the more direct "reference-level activity" variable for a volume-capable
instrument like MNQ.

Mechanism, both tested with equal seriousness: HIGH-volume account -- a
Doji cluster accompanied by genuinely heavy volume reflects a real,
heavily-contested standoff between committed buyers and sellers; once
that standoff resolves, the breakout should carry real conviction and
continue. LOW-volume account -- a thin-volume Doji cluster reflects a
quiet lull rather than a genuine battle, and any breakout is more likely
a false, low-conviction move that reverts once real participation
returns.

Construction: reuses the frozen Doji-cluster-breakout event population
verbatim (3+ consecutive small-body bars, breakout = first close beyond
the cluster's own high/low); each event tagged with the MEAN volume of
its own cluster's own bars, terciled within each block separately (the
established within-block-tercile convention used throughout this
program's own Discovery-phase conditioning screens).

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
from mnq_doji_cluster_breakout_evidence_gathering import DOJI_BODY_RATIO, CLUSTER_MIN

FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def find_breakout_events_with_volume(rth: pd.DataFrame) -> pd.DataFrame:
    o = rth["open"].to_numpy()
    h = rth["high"].to_numpy()
    l = rth["low"].to_numpy()
    c = rth["close"].to_numpy()
    v = rth["volume"].to_numpy()
    dates = rth.index.date
    rng = h - l
    with np.errstate(divide="ignore", invalid="ignore"):
        body_ratio = np.where(rng > 0, np.abs(c - o) / rng, 1.0)
    is_doji = body_ratio <= DOJI_BODY_RATIO

    n = len(rth)
    direction = np.zeros(n, dtype=int)
    cluster_vol = np.full(n, np.nan)
    i = 0
    while i < n - 1:
        if not is_doji[i]:
            i += 1
            continue
        j = i
        day = dates[i]
        while j + 1 < n and is_doji[j + 1] and dates[j + 1] == day:
            j += 1
        cluster_len = j - i + 1
        if cluster_len >= CLUSTER_MIN:
            cluster_hi = h[i:j + 1].max()
            cluster_lo = l[i:j + 1].min()
            mean_vol = v[i:j + 1].mean()
            k = j + 1
            while k < n and dates[k] == day:
                if c[k] > cluster_hi:
                    direction[k] = 1
                    cluster_vol[k] = mean_vol
                    break
                if c[k] < cluster_lo:
                    direction[k] = -1
                    cluster_vol[k] = mean_vol
                    break
                k += 1
            i = j + 1
        else:
            i = j + 1

    rth = rth.copy()
    rth["break_dir"] = direction
    rth["cluster_vol"] = cluster_vol
    return rth


def run_block(rth_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = rth_full[(rth_full.index.date >= pd.Timestamp(start).date()) & (rth_full.index.date <= pd.Timestamp(end).date())].copy()
    marked = find_breakout_events_with_volume(block)
    events = marked[marked["break_dir"] != 0].copy()
    print(f"  n Doji-cluster-breakout events: {len(events):,}")
    if len(events) < 30:
        print("  too few events, skipping")
        return

    vol_lo = events["cluster_vol"].quantile(1 / 3)
    vol_hi = events["cluster_vol"].quantile(2 / 3)

    log_close = np.log(marked["close"])
    for name, mask in [("LOW cluster volume", events["cluster_vol"] <= vol_lo),
                        ("MID cluster volume", (events["cluster_vol"] > vol_lo) & (events["cluster_vol"] < vol_hi)),
                        ("HIGH cluster volume", events["cluster_vol"] >= vol_hi)]:
        sub = events.loc[mask]
        print(f"  -- {name} (n={len(sub):,}) --")
        for h_min in FORWARD_HORIZONS_MIN:
            fwd = log_close.shift(-h_min) - log_close
            sub_fwd = fwd.reindex(sub.index).dropna()
            e = sub.loc[sub_fwd.index]
            if len(sub_fwd) < 15:
                print(f"    horizon={h_min}m: too few obs (n={len(sub_fwd)}), skipping")
                continue
            signed = sub_fwd * e["break_dir"]
            res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL/FADE"
            print(f"    horizon={h_min}m: n={len(signed):,}, mean={res.point_estimate:+.6f}, "
                  f"p={res.p_value:.4f} [{sig}] ({lean}-leaning)")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    run_block(rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Applies the reference-level activity-regime filter recipe (cluster's own accompanying")
    print("volume) to the Doji-cluster-breakout candidate for the first time.")


if __name__ == "__main__":
    main()
