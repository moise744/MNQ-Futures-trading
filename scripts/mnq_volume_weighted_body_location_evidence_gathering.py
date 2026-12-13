"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.3) --
book-grounded ACTIVE-list direction #4 (Part I Sec 25), the last of the
four: a **volume-weighted candle-body-location proxy for queue
imbalance**.

Book grounding (`books/trades-quotes-and-prices/TQP_SYNTHESIS_AND_RESEARCH_
DIRECTIONS.md`, Sec 2 item 4, Sec 3.4): the book's own single cleanest
directional predictor (Fig. 7.2, "the worst kept secret of high-frequency
traders") is the LOB queue-imbalance ratio I = V_bid/(V_bid+V_ask) --
genuinely message-level (MBO-tier) data, not reopened here (Sec 3/v21.2
deprioritization stands). This screen tests the closest OHLC+volume-
native APPROXIMATION available: where the close sits within a bar's own
high-low range (a continuous analogue of "which side won the bar's own
tug-of-war"), filtered/weighted by volume (large-volume bars are where a
genuine imbalance is more plausibly reflected, vs. noise on a quiet bar).
This is explicitly pre-registered as a DEGRADED approximation of the
book's own actual finding, not assumed superior to it, and benchmarked
directly against the already-NULL v19.3 rejection-candle screen (which
tested the same underlying geometric idea -- wick/body proportions -- as
a discrete category rather than this screen's own continuous, volume-
weighted framing).

PRE-REGISTERED EXPECTATION, stated explicitly before any result is seen
(per RESEARCH_RULES.md Sec 25's own v22.0 addition): this screen may simply
replicate v19.3's own null. One focused test, not a large allocation.

Two pre-registered sub-tests, both reported regardless of outcome:
  (1) UNCONDITIONED -- body-location (continuous, all bars) vs. forward
      return, the direct benchmark comparison to v19.3's own discrete
      wick/body test.
  (2) VOLUME-WEIGHTED -- the same test restricted to the top-tercile-
      volume subset only, the genuinely novel "queue imbalance proxy"
      framing this direction is actually named for.

Construction: body_location_t = (close_t - low_t) / (high_t - low_t),
centered as (body_location - 0.5) so positive = close nearer the bar's
own high (a proxy for buy-side imbalance within the bar), negative =
close nearer the low (sell-side imbalance). Forward return correlated
directly (not decile-extreme-filtered, to avoid an arbitrary threshold
choice not motivated by the book's own continuous I variable).

Budget-free Discovery-phase screen (Part II Sec II.12) -- NOT a
pre-registered formal hypothesis, no variant budget consumed (MNQ-OHLC
ledger, 0/60 used). Split-sample discipline (Part I Sec 10): dev
2020-2022, validation 2023-2025. Data scope: OHLC+volume (Part I Sec 3
labeling discipline), RTH only.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation

RTH_START, RTH_END = "09:30", "16:00"
VOLUME_AVG_WINDOW_MIN = 20 * 390  # causal trailing ~20-trading-day volume baseline
HIGH_VOLUME_TERCILE = 2 / 3
FORWARD_HORIZONS = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def to_rth(df: pd.DataFrame) -> pd.DataFrame:
    idx_ny = df.index.tz_convert("America/New_York")
    mask = (idx_ny.time >= pd.Timestamp(RTH_START).time()) & (idx_ny.time <= pd.Timestamp(RTH_END).time())
    out = df.loc[mask].copy()
    out.index = idx_ny[mask]
    return out


def build_signal(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["log_close"] = np.log(df["close"])

    rng = df["high"] - df["low"]
    body_location = (df["close"] - df["low"]) / rng
    df["body_location_centered"] = (body_location - 0.5).where(rng > 0)

    vol_avg = df["volume"].rolling(VOLUME_AVG_WINDOW_MIN, min_periods=390).mean().shift(1)
    df["vol_ratio"] = df["volume"] / vol_avg

    for h in FORWARD_HORIZONS:
        df[f"fwd_ret_{h}m"] = df["log_close"].shift(-h) - df["log_close"]

    return df


def run_block(df: pd.DataFrame, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    valid = df.dropna(subset=["body_location_centered", "vol_ratio"])
    print(f"  n bars total: {len(valid):,}")

    vol_thresh = valid["vol_ratio"].quantile(HIGH_VOLUME_TERCILE)
    high_vol = valid[valid["vol_ratio"] >= vol_thresh]
    print(f"  high-volume subset (top tercile): {len(high_vol):,}")

    for subset_name, subset in [("(1) UNCONDITIONED, all bars", valid), ("(2) VOLUME-WEIGHTED, top-tercile volume only", high_vol)]:
        print(f"\n  --- {subset_name}, n={len(subset):,} ---")
        for h in FORWARD_HORIZONS:
            s = subset.dropna(subset=[f"fwd_ret_{h}m"])
            if len(s) < 100:
                print(f"    horizon={h}m: too few obs, skipping")
                continue
            xs = s["body_location_centered"].to_numpy()
            ys = s[f"fwd_ret_{h}m"].to_numpy()
            res = block_bootstrap_correlation(xs.tolist(), ys.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            interp = "CONTINUATION-leaning (close-near-high -> further up)" if res.point_estimate > 0 else "REVERSAL-leaning (close-near-high -> down)"
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            print(f"    horizon={h}m: n={len(s):,}, r={res.point_estimate:+.4f} [{interp}], p={res.p_value:.4f} "
                  f"[{sig}], CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    print(f"RTH bars loaded: {len(rth):,}, {rth.index.min()} .. {rth.index.max()}")

    sig = build_signal(rth)

    dev = sig[(sig.index.date >= pd.Timestamp(DEV_START).date()) & (sig.index.date <= pd.Timestamp(DEV_END).date())]
    val = sig[(sig.index.date >= pd.Timestamp(VAL_START).date()) & (sig.index.date <= pd.Timestamp(VAL_END).date())]

    run_block(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Last of the four book-grounded ACTIVE directions (Sec 25, v22.0). Pre-registered as a degraded")
    print("approximation of the book's own message-level queue-imbalance finding, explicitly benchmarked")
    print("against (not assumed superior to) the already-NULL v19.3 rejection-candle screen.")


if __name__ == "__main__":
    main()
