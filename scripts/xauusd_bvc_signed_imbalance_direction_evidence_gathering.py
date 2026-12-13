"""XAU/USD track (RESEARCH_RULES.md v22.223+) -- the directional companion to
the XAU/USD VPIN magnitude finding (xauusd_vpin_toxicity_magnitude_
evidence_gathering.py, clean fade/flip, does NOT replicate MNQ's own
VPIN magnitude result). VPIN itself is a magnitude-only measure -- this
tests the natural Question B (direction) companion on XAU/USD for the
first time, using the identical Bulk-Volume-Classification (BVC)
machinery already used for MNQ's own directional companion (v22.160,
NULL). No assumption the MNQ result transfers (Part I Sec 2/22) --
built independently on XAU/USD's own bucket construction.

Mechanism, named loser, identical framing to the MNQ screen: a strongly
buy-imbalanced bucket (BVC infers most of the bucket's own volume was
buyer-initiated) reflects informed buying pressure that market makers
must either continue trading against at a worsening price
(CONTINUATION, adverse selection) or have already absorbed and
re-priced by the time of measurement (no effect, or a mild REVERSAL as
the informed move exhausts itself). Both tested equally.

Construction: reuses the identical volume-clock bucket construction from
the XAU/USD VPIN script verbatim (stale/zero-volume bars already
excluded per v20.15's own fix). Signed imbalance = (V_buy - V_sell) / V
per bucket (same BVC split as MNQ's own script); causal (shifted by 1
bucket); extreme decile (top AND bottom) defines an event; forward
return over the next 5/10/15 minutes signed onto the imbalance's own
direction (positive = continuation).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC
ledger, 1/60 used). Split-sample discipline (Part I Sec 10): dev
2020-2022, validation 2023-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
from scipy.stats import norm

from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range
from xauusd_vpin_toxicity_magnitude_evidence_gathering import build_volume_buckets

EXTREME_DECILE = 0.90
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_signed_imbalance(buckets: pd.DataFrame) -> pd.DataFrame:
    buckets = buckets.copy()
    buckets["dP"] = buckets["close"].diff()
    sigma = buckets["dP"].rolling(50, min_periods=50).std().shift(1)
    z = buckets["dP"] / sigma
    buy_frac = norm.cdf(z.fillna(0))
    v_buy = buckets["volume"] * buy_frac
    v_sell = buckets["volume"] - v_buy
    signed = (v_buy - v_sell) / buckets["volume"]
    buckets["signed_imbalance"] = signed.shift(1)  # causal, no lookahead
    return buckets


def run_block(full_indexed: pd.DataFrame, buckets_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    b_block = buckets_full[(buckets_full.index >= pd.Timestamp(start, tz="UTC")) &
                            (buckets_full.index <= pd.Timestamp(end, tz="UTC"))]
    valid = b_block.dropna(subset=["signed_imbalance"])
    lo = valid["signed_imbalance"].quantile(1 - EXTREME_DECILE)
    hi = valid["signed_imbalance"].quantile(EXTREME_DECILE)
    events = valid[(valid["signed_imbalance"] <= lo) | (valid["signed_imbalance"] >= hi)].copy()
    events["direction"] = np.sign(events["signed_imbalance"])
    print(f"  n extreme-imbalance events: {len(events):,} "
          f"({(events['direction']==1).sum():,} buy-imbalanced, {(events['direction']==-1).sum():,} sell-imbalanced)")

    r_block = full_indexed[(full_indexed.index >= pd.Timestamp(start, tz="UTC")) &
                            (full_indexed.index <= pd.Timestamp(end, tz="UTC"))]
    log_close = np.log(r_block["close"])

    for h in FORWARD_HORIZONS_MIN:
        fwd = log_close.shift(-h) - log_close
        matched = fwd.reindex(events.index, method="nearest", tolerance=pd.Timedelta(minutes=2)).dropna()
        e = events.loc[matched.index]
        signed = matched * e["direction"]
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL"
        print(f"    horizon={h}m: n={len(signed):,}, mean={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean}-leaning)")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    print("Building volume-clock buckets...")
    buckets = build_volume_buckets(full)
    buckets = build_signed_imbalance(buckets)
    full_indexed = full.set_index("timestamp")

    run_block(full_indexed, buckets, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(full_indexed, buckets, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Cross-instrument test of MNQ's own v22.160 directional-companion finding (NULL), built fresh.")


if __name__ == "__main__":
    main()
