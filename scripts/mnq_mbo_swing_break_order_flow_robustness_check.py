"""Pre-specified robustness/replication check on the swing-break order-flow
screen (mnq_mbo_swing_break_order_flow_evidence_gathering.py, 2020-only OHLC+
MBO). That screen found supporting aggressor flow at a swing-structure break
predicts MORE REVERSAL (not more continuation) at 15m, p=0.0007 -- the
opposite sign from the pre-registered mechanism, with a monotonically
strengthening gradient across 5/10/15m. Per Part I Sec 11 (threshold-artifact
risk) and Part I Sec 10 (split-sample discipline, applied here via the only
split this single-year, MBO-limited dataset allows), two checks, both
pre-specified before being run:

(1) OFI-WINDOW ROBUSTNESS: does the 15m result hold at window=1min and
    window=5min, not just the original window=3min choice?
(2) HALF-YEAR SPLIT: does the sign and rough magnitude hold in H1 2020
    (Jan-Jun) and H2 2020 (Jul-Dec) separately? This is NOT a substitute for
    a genuine multi-year dev/validation split (still not available given the
    MBO coverage gap) -- it is the only within-2020 check this dataset
    allows, and is reported as such.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation
from scripts.mnq_phaseB_swing_structure_break_evidence_gathering import build_signal, to_rth, FORWARD_HORIZONS
from scripts.mnq_mbo_swing_break_order_flow_evidence_gathering import load_2020_flow

BLOCK_SIZE = 30


def compute_agreement(sig: pd.DataFrame, flow: pd.DataFrame, window_min: int) -> pd.DataFrame:
    flow = flow.reindex(sig.index, fill_value=0)
    total = flow["buy_vol"] + flow["sell_vol"]
    signed = flow["buy_vol"] - flow["sell_vol"]
    roll_signed = signed.rolling(window_min).sum()
    roll_total = total.rolling(window_min).sum()
    ofi_at_bar = (roll_signed / roll_total.replace(0, np.nan))
    out = sig.copy()
    out["ofi_at_bar"] = ofi_at_bar.reindex(sig.index)
    out["agreement"] = out["ofi_at_bar"] * out["break_dir"]
    return out


def report_correlations(breaks: pd.DataFrame, label: str):
    print(f"\n  --- {label} (n_breaks={len(breaks):,}) ---")
    for h in FORWARD_HORIZONS:
        col = f"fwd_ret_signed_{h}m"
        sub = breaks.dropna(subset=[col, "agreement"])
        if len(sub) < 100:
            print(f"    horizon={h}m: too few obs (n={len(sub)}), skipping")
            continue
        res = block_bootstrap_correlation(sub["agreement"].tolist(), sub[col].tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        interp = "supporting flow -> MORE continuation" if res.point_estimate > 0 else "supporting flow -> MORE reversal"
        sig_str = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"    horizon={h}m: n={len(sub):,}, r={res.point_estimate:+.4f} [{interp}], p={res.p_value:.4f} [{sig_str}]")


def main():
    print("Loading 2020 MNQ OHLCV + swing-break signal + MBO flow...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth_2020 = rth[(rth.index.date >= pd.Timestamp("2020-01-01").date()) & (rth.index.date <= pd.Timestamp("2020-12-31").date())]
    sig = build_signal(rth_2020)
    flow = load_2020_flow()

    print("\n" + "=" * 78)
    print("CHECK 1: OFI-window robustness (original window=3min)")
    print("=" * 78)
    for window in [1, 3, 5]:
        tagged = compute_agreement(sig, flow, window)
        breaks = tagged[tagged["break_dir"] != 0].dropna(subset=["agreement"])
        report_correlations(breaks, f"window={window}min")

    print("\n" + "=" * 78)
    print("CHECK 2: half-year split (H1 Jan-Jun vs H2 Jul-Dec 2020), window=3min")
    print("(NOT a substitute for a genuine multi-year dev/validation split -- the only within-2020")
    print("check this MBO-coverage-limited dataset allows.)")
    print("=" * 78)
    tagged = compute_agreement(sig, flow, 3)
    breaks = tagged[tagged["break_dir"] != 0].dropna(subset=["agreement"])
    h1 = breaks[breaks.index.date < pd.Timestamp("2020-07-01").date()]
    h2 = breaks[breaks.index.date >= pd.Timestamp("2020-07-01").date()]
    report_correlations(h1, "H1 2020 (Jan-Jun)")
    report_correlations(h2, "H2 2020 (Jul-Dec)")

    print("\n" + "=" * 78)
    print("Robustness-check conclusion")
    print("=" * 78)


if __name__ == "__main__":
    main()
