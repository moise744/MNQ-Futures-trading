"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.345+)
-- Track B, an eighth fresh BASE mechanism this session: a SINGLE Doji
bar (body <= 15% of its own range, the same threshold already used for
the Doji CLUSTER screens, v22.273/282/293, MARGINAL) followed by the
immediately NEXT bar's own directional close -- genuinely distinct from
the cluster screens (which require 3+ consecutive Dojis, a far rarer,
more selective event) and from the already-tested single-bar rejection
candle (v19.3, NULL, a wick-based geometry, not a small-body one).

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: CONTINUATION account -- the Doji reflects a genuine,
momentary pause/indecision, and the very next bar's own directional
resolution reveals which side actually won the standoff, favoring
continuation in that direction; the losing side of the standoff (still
positioned against the resolution) is the losing counterparty.
REVERSAL account -- a single bar of indecision this brief is itself
noise, and the immediately following bar's own direction is more likely
a random continuation of whatever pressure existed before the Doji, due
to revert once genuine two-sided interest reasserts.

Construction: RTH-only, pure OHLC. A single-Doji event requires the
prior bar to NOT itself be a Doji (isolating a genuinely single,
isolated pause, not the start of a cluster already tested separately).
The event fires at the bar immediately after the Doji whose own close
differs from its own open (a genuine directional resolution bar) --
fully causal, no forward confirmation. Forward return measured from that
resolution bar's own close, signed onto CONTINUATION (with the
resolution bar's own direction) and REVERSAL (against it).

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

DOJI_BODY_RATIO = 0.15
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_signal(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    open_ = rth["open"].to_numpy()
    high = rth["high"].to_numpy()
    low = rth["low"].to_numpy()
    close = rth["close"].to_numpy()
    dates = rth["trade_date"].to_numpy()
    n = len(rth)
    rng = high - low
    with np.errstate(divide="ignore", invalid="ignore"):
        body_ratio = np.where(rng > 0, np.abs(close - open_) / rng, 1.0)
    is_doji = body_ratio <= DOJI_BODY_RATIO

    fires = np.zeros(n, dtype=bool)
    res_dir = np.zeros(n, dtype=int)
    for i in range(1, n):
        if dates[i] != dates[i - 1]:
            continue
        if not is_doji[i - 1]:
            continue
        # require the doji to be genuinely ISOLATED (not the 2nd+ bar of an
        # already-forming cluster, which the separate cluster screens cover)
        if i - 2 >= 0 and dates[i - 2] == dates[i - 1] and is_doji[i - 2]:
            continue
        d = np.sign(close[i] - open_[i])
        if d == 0:
            continue
        fires[i] = True
        res_dir[i] = int(d)

    rth["resolution_fire"] = fires
    rth["resolution_dir"] = res_dir
    log_close = np.log(rth["close"])
    for h in FORWARD_HORIZONS_MIN:
        rth[f"fwd_ret_{h}m"] = log_close.shift(-h) - log_close
    return rth


def run_block(df: pd.DataFrame, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    events = df[df["resolution_fire"] & (df["resolution_dir"] != 0)]
    print(f"  n single-Doji resolution events: {len(events):,}")
    if len(events) < 30:
        print("  too few events, skipping")
        return

    for name, sign in [("CONTINUATION (with resolution bar direction)", 1), ("REVERSAL (against it)", -1)]:
        print(f"  -- {name} --")
        for h in FORWARD_HORIZONS_MIN:
            col = f"fwd_ret_{h}m"
            sub = events.dropna(subset=[col])
            if len(sub) < 15:
                print(f"    horizon={h}m: too few obs, skipping")
                continue
            signed = (sub[col] * sub["resolution_dir"] * sign).to_numpy()
            res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            print(f"    horizon={h}m: n={len(signed):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building single-Doji resolution-bar signal...")
    sig = build_signal(rth)
    n_events = int(sig["resolution_fire"].sum())
    print(f"Total single-Doji resolution events (2020-2025): {n_events:,}")

    dev = sig[(sig.index.date >= pd.Timestamp(DEV_START).date()) & (sig.index.date <= pd.Timestamp(DEV_END).date())]
    val = sig[(sig.index.date >= pd.Timestamp(VAL_START).date()) & (sig.index.date <= pd.Timestamp(VAL_END).date())]

    run_block(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("A SINGLE, isolated Doji bar (never before tested on its own) followed by the immediately")
    print("next bar's own directional resolution -- genuinely distinct from the already-tested cluster.")


if __name__ == "__main__":
    main()
