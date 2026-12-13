"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.335+)
-- Track B, fifth application of the intraday Roll-implied illiquidity
estimator (v22.290-291) as a conditioning variable, continuing the
segment's own moderately productive lever (2/4 partial results so far:
v22.332 swing-break, v22.335 gap-fill). Applies it to the breakout ->
absorption -> failure candidate (v21.4, MARGINAL -- a real, well-powered
development effect, p<=0.005 at all 3 horizons, that shows literally ZERO
effect in validation, MAE/MFE ratio at exact parity 1.000).

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: HIGH-illiquidity account -- a high-volume breakout that
fails to extend while the effective bid-ask spread is genuinely wide is
more likely a real passive counterparty (a resting institutional order)
absorbing flow in a thin market, a mechanically forced, decisive
signature -- favoring a STRONGER fade. LOW-illiquidity account -- the
same absorption pattern occurring in an efficient, liquid environment is
less mechanically forced and more likely incidental, favoring a WEAKER
fade.

Construction: reuses the frozen breakout-absorption event population
verbatim (v21.4: build_signal, the top-tercile-volume/no-follow-through
absorption definition); reuses the already-validated intraday Roll-spread
bar-level construction verbatim (20-bar trailing rolling covariance of
consecutive close-to-close price changes, per-day, shifted by one bar --
no lookahead), measured AT THE CONFIRMATION BAR (breakout bar +
FOLLOWTHROUGH_BARS, the same bar the original screen's own forward-return
window starts from -- matching the causal-measurement-point discipline
already learned at v22.260), terciled within each block.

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
from mnq_breakout_absorption_failure_evidence_gathering import (
    to_rth, build_signal, FOLLOWTHROUGH_BARS,
)
from mnq_swing_break_roll_spread_conditioning_evidence_gathering import add_roll_spread

FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def run_block(df: pd.DataFrame, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    breaks = df[df["break_dir"] != 0].dropna(subset=["vol_ratio", "followthrough_signed"])
    vol_thresh = breaks["vol_ratio"].quantile(2 / 3)
    high_vol = breaks[breaks["vol_ratio"] >= vol_thresh]
    absorption = high_vol[high_vol["followthrough_signed"] <= 0].copy()
    print(f"  n absorption events: {len(absorption):,}")
    if len(absorption) < 30:
        print("  too few events, skipping")
        return

    n = len(df)
    idx_pos = {ts: i for i, ts in enumerate(df.index)}
    roll_spread_arr = df["roll_spread"].to_numpy()
    confirm_illiq = []
    for ts in absorption.index:
        pos = idx_pos.get(ts)
        confirm_pos = pos + FOLLOWTHROUGH_BARS if pos is not None else None
        confirm_illiq.append(roll_spread_arr[confirm_pos] if confirm_pos is not None and confirm_pos < n else np.nan)
    absorption["confirm_illiq"] = confirm_illiq
    absorption = absorption.dropna(subset=["confirm_illiq"])
    print(f"  n absorption events with valid illiquidity reading: {len(absorption):,}")
    if len(absorption) < 30:
        print("  too few events, skipping")
        return

    lo = absorption["confirm_illiq"].quantile(1 / 3)
    hi = absorption["confirm_illiq"].quantile(2 / 3)

    log_close = df["log_close"]
    for name, mask in [("LOW illiquidity (efficient)", absorption["confirm_illiq"] <= lo),
                        ("MID illiquidity", (absorption["confirm_illiq"] > lo) & (absorption["confirm_illiq"] < hi)),
                        ("HIGH illiquidity (thin, mechanical)", absorption["confirm_illiq"] >= hi)]:
        sub = absorption.loc[mask]
        print(f"  -- {name} (n={len(sub):,}) --")
        for h in FORWARD_HORIZONS_MIN:
            fwd = log_close.shift(-(h + FOLLOWTHROUGH_BARS)) - log_close.shift(-FOLLOWTHROUGH_BARS)
            sub_fwd = fwd.reindex(sub.index).dropna()
            e = sub.loc[sub_fwd.index]
            if len(sub_fwd) < 15:
                print(f"    horizon={h}m: too few obs, skipping")
                continue
            signed = sub_fwd * (-e["break_dir"])  # fade
            res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            print(f"    horizon={h}m: n={len(signed):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building breakout-absorption signal and intraday Roll-spread series...")
    sig = build_signal(rth)
    sig = add_roll_spread(sig)

    dev = sig[(sig.index.date >= pd.Timestamp(DEV_START).date()) & (sig.index.date <= pd.Timestamp(DEV_END).date())]
    val = sig[(sig.index.date >= pd.Timestamp(VAL_START).date()) & (sig.index.date <= pd.Timestamp(VAL_END).date())]

    run_block(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Intraday Roll-implied illiquidity, applied for the first time as a conditioning variable")
    print("on the breakout-absorption-failure candidate.")


if __name__ == "__main__":
    main()
