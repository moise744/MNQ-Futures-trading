"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.159+) --
a genuinely fresh construction, resuming the search for a fourth
independent edge with strong microstructure grounding: VPIN (Volume-
Synchronized Probability of Informed Trading), per Easley, Lopez de
Prado & O'Hara, "Flow Toxicity and Liquidity in a High-Frequency World"
(Review of Financial Studies, 2012). Never attempted in this program --
distinct from every prior construction in TWO independent ways: (1) it
resamples onto a VOLUME CLOCK (fixed-volume buckets) rather than a time
clock, the standard every other screen in this program has used; (2) it
estimates order-flow imbalance via Bulk Volume Classification (BVC), a
probabilistic price-change-based buy/sell split, genuinely different
from the crude candle-body-location "queue imbalance" proxy already
tested and found NULL (v22.4) or the simple two-sided volume level
already used for the activity-clustering-ratio classifier (v22.1).

Mechanism, named loser (Part II Sec II.6): VPIN measures "order flow
toxicity" -- the degree to which volume in a given window is one-sided
(informed) rather than balanced (uninformed/noise). The original paper's
own central claim is that elevated VPIN precedes liquidity withdrawal
by market makers (who cannot distinguish informed flow from noise in
real time, and protect themselves by widening/pulling quotes once they
infer informed flow is present from the imbalance itself) -- market
makers who fail to react are the named losing counterparty, adversely
selected by informed traders. This produces a MAGNITUDE prediction
(elevated near-term volatility/liquidity stress), not a directional one
-- tested here as Question A only (Part I Sec 6), exactly the discipline
already applied to the activity-clustering-ratio classifier (v22.1)
before it was ever used as a direction predictor.

Construction (Bulk Volume Classification, purely OHLCV-native, no MBO
required): resample RTH 1-minute bars onto a volume clock -- fixed-size
buckets containing BUCKET_FRACTION of the trailing 20-day average daily
volume (a causal, time-varying bucket size, following the standard VPIN
convention of ~50 buckets/day); within each bucket, split volume into
"buy" and "sell" via BVC: V_buy = V * Phi(dP / sigma), V_sell = V -
V_buy, where dP is the bucket's own price change (close-to-close across
the bucket), sigma is a trailing rolling std of dP (causal, shifted),
and Phi is the standard normal CDF. VPIN_t = trailing mean over N_BUCKETS
buckets of |V_buy - V_sell| / V. Causal VPIN (shifted by 1 bucket, no
lookahead) in the top decile defines an "elevated toxicity" event;
target = forward realized volatility (std of 1-minute log returns) over
the next 5/10/15 minutes, tested via block-bootstrap correlation.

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
from scipy.stats import norm

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth

BUCKETS_PER_DAY = 50
N_BUCKETS_VPIN = 50  # trailing window for the VPIN average, in buckets (~1 day)
SIGMA_WINDOW_BUCKETS = 50
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_volume_buckets(rth: pd.DataFrame) -> pd.DataFrame:
    """Resample RTH 1-minute bars onto a volume clock. Bucket size is
    causal and time-varying: trailing 20-day average daily RTH volume /
    BUCKETS_PER_DAY, recomputed once per calendar day (using only prior
    days' own volume, no lookahead)."""
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    daily_vol = rth.groupby("trade_date")["volume"].sum()
    daily_vol.index = pd.to_datetime(daily_vol.index)
    trailing_avg_vol = daily_vol.rolling(20, min_periods=20).mean().shift(1)
    bucket_size_by_date = (trailing_avg_vol / BUCKETS_PER_DAY)

    rth["bucket_size"] = rth["trade_date"].map(lambda d: bucket_size_by_date.get(pd.Timestamp(d), np.nan))
    rth = rth.dropna(subset=["bucket_size"])

    bucket_id, bucket_ts, bucket_close, bucket_vol = [], [], [], []
    cum_vol = 0.0
    cur_bucket = 0
    for ts, row in rth.iterrows():
        cum_vol += row["volume"]
        bucket_id.append(cur_bucket)
        if cum_vol >= row["bucket_size"]:
            bucket_ts.append(ts)
            bucket_close.append(row["close"])
            bucket_vol.append(cum_vol)
            cum_vol = 0.0
            cur_bucket += 1

    buckets = pd.DataFrame({"timestamp": bucket_ts, "close": bucket_close, "volume": bucket_vol})
    return buckets.set_index("timestamp")


def build_vpin(buckets: pd.DataFrame) -> pd.DataFrame:
    buckets = buckets.copy()
    buckets["dP"] = buckets["close"].diff()
    sigma = buckets["dP"].rolling(SIGMA_WINDOW_BUCKETS, min_periods=SIGMA_WINDOW_BUCKETS).std().shift(1)
    z = buckets["dP"] / sigma
    buy_frac = norm.cdf(z.fillna(0))
    buckets["v_buy"] = buckets["volume"] * buy_frac
    buckets["v_sell"] = buckets["volume"] - buckets["v_buy"]
    imbalance = (buckets["v_buy"] - buckets["v_sell"]).abs() / buckets["volume"]
    buckets["vpin"] = imbalance.rolling(N_BUCKETS_VPIN, min_periods=N_BUCKETS_VPIN).mean().shift(1)
    return buckets


def run_block(rth_full: pd.DataFrame, buckets_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    b_block = buckets_full[(buckets_full.index >= pd.Timestamp(start, tz="America/New_York")) &
                            (buckets_full.index <= pd.Timestamp(end, tz="America/New_York"))]
    valid = b_block.dropna(subset=["vpin"])
    threshold = valid["vpin"].quantile(0.90)
    events = valid[valid["vpin"] >= threshold]
    print(f"  n volume-buckets total: {len(b_block):,}, n elevated-VPIN events: {len(events):,}")

    r_block = rth_full[(rth_full.index >= pd.Timestamp(start, tz="America/New_York")) &
                        (rth_full.index <= pd.Timestamp(end, tz="America/New_York"))]
    log_close = np.log(r_block["close"])
    ret_1m = log_close.diff()

    for h in FORWARD_HORIZONS_MIN:
        fwd_vol = ret_1m.rolling(h).std().shift(-h)
        # Map each bucket's own timestamp to the nearest RTH bar's own forward realized vol.
        matched = fwd_vol.reindex(events.index, method="nearest", tolerance=pd.Timedelta(minutes=2)).dropna()
        vpin_vals = events["vpin"].reindex(matched.index)
        res = block_bootstrap_correlation(vpin_vals.tolist(), matched.tolist(), block_size=BLOCK_SIZE,
                                           n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"    horizon={h}m: n={len(matched):,}, r={res.point_estimate:+.4f}, p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    print("Building volume-clock buckets (this may take a moment)...")
    buckets = build_volume_buckets(rth)
    buckets = build_vpin(buckets)
    print(f"Total volume buckets constructed: {len(buckets):,} (~{len(buckets)/len(rth)*100:.1f}% of RTH bar count, "
          f"target ~{BUCKETS_PER_DAY} buckets/day)")

    run_block(rth, buckets, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, buckets, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Tests VPIN (Easley/Lopez de Prado/O'Hara 2012) as a forward-volatility predictor --")
    print("a genuinely fresh volume-clock, BVC-based construction, Question A (magnitude) only.")


if __name__ == "__main__":
    main()
