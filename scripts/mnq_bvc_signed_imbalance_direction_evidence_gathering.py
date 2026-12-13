"""Direct directional follow-up to the VPIN magnitude finding
(mnq_vpin_toxicity_magnitude_evidence_gathering.py, two-gate PROMISING/
EXPLORATORY for forward volatility). VPIN itself is a magnitude-only
measure (|V_buy - V_sell|/V, an absolute-value toxicity index) -- this
tests the natural Question B (direction) companion using the same
Bulk-Volume-Classification (BVC) machinery: does the SIGNED order-flow
imbalance (V_buy - V_sell)/V of a volume-clock bucket, when extreme,
predict the SUBSEQUENT direction of price (continuation of the inferred
informed flow) or its reversal (the flow was already absorbed/priced
in by the time of measurement)?

Mechanism, named loser (Part II Sec II.6): a strongly buy-imbalanced
bucket (BVC infers most of the bucket's own volume was buyer-initiated)
reflects informed buying pressure that market makers, once they detect
it, must either (a) continue trading against at a worsening price
(CONTINUATION -- the makers are the losing side, adverse selection) or
(b) have already absorbed and re-priced by the time of measurement,
in which case the imbalance is stale information and predicts nothing,
or even a mild reversal as the informed move exhausts itself. Both
tested with equal seriousness -- this is a genuinely different question
from VPIN's own unsigned toxicity, using the identical underlying BVC
buy/sell split for the first time as a directional (not magnitude)
signal.

Construction: reuses the identical volume-clock buckets and BVC
buy/sell split from the VPIN script verbatim. Signed imbalance =
(V_buy - V_sell) / V per bucket; causal (shifted by 1 bucket); extreme
decile (top AND bottom, both directions) defines an event; forward
return over the next 5/10/15 minutes (RTH 1-minute bars, nearest-match
to the bucket's own timestamp) signed onto the imbalance's own
direction (positive = continuation).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
2/60 used). Split-sample discipline (Part I Sec 10) applied from the
first run: dev 2020-2022, validation 2023-2025.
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
from mnq_vpin_toxicity_magnitude_evidence_gathering import build_volume_buckets

EXTREME_DECILE = 0.90
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_signed_imbalance(buckets: pd.DataFrame) -> pd.DataFrame:
    from scipy.stats import norm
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


def run_block(rth_full: pd.DataFrame, buckets_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    b_block = buckets_full[(buckets_full.index >= pd.Timestamp(start, tz="America/New_York")) &
                            (buckets_full.index <= pd.Timestamp(end, tz="America/New_York"))]
    valid = b_block.dropna(subset=["signed_imbalance"])
    lo = valid["signed_imbalance"].quantile(1 - EXTREME_DECILE)
    hi = valid["signed_imbalance"].quantile(EXTREME_DECILE)
    events = valid[(valid["signed_imbalance"] <= lo) | (valid["signed_imbalance"] >= hi)].copy()
    events["direction"] = np.sign(events["signed_imbalance"])
    print(f"  n extreme-imbalance events: {len(events):,} "
          f"({(events['direction']==1).sum():,} buy-imbalanced, {(events['direction']==-1).sum():,} sell-imbalanced)")

    r_block = rth_full[(rth_full.index >= pd.Timestamp(start, tz="America/New_York")) &
                        (rth_full.index <= pd.Timestamp(end, tz="America/New_York"))]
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
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    print("Building volume-clock buckets...")
    buckets = build_volume_buckets(rth)
    buckets = build_signed_imbalance(buckets)

    run_block(rth, buckets, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, buckets, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Tests the SIGNED BVC order-flow imbalance as a directional predictor -- the natural")
    print("Question B companion to the VPIN magnitude finding, using the identical BVC machinery.")


if __name__ == "__main__":
    main()
