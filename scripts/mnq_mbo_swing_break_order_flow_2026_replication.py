"""Second-period replication of the swing-break order-flow screen
(mnq_mbo_swing_break_order_flow_evidence_gathering.py, 2020-only: supporting
aggressor flow at a swing-structure break predicts MORE REVERSAL, not more
continuation, significant at 15m p=0.0007, robust across OFI-window choices
and a within-2020 half-year split -- see the accompanying robustness-check
script and report).

This is the single most important open question about that finding: does it
hold on a genuinely different period, or is it another instance of this
project's own repeatedly-observed 2020-specific-regime effect (COVID crash/
recovery)? The MBO corpus's own coverage gap (2021-2025 missing) means the
only other period available is Jan-May 2026 -- and using it properly (rather
than the earlier close-only price proxy) required re-extracting true
intrabar OHLC directly from the MBO trade tape (see
mnq_mbo_2026_true_ohlc_extraction.py), so this construction now matches the
2020 test exactly: real intrabar high/low for swing-point detection, real
aggressor-side buy/sell volume for the order-flow-agreement feature.

Pre-registered before this result is seen: identical construction to the
2020 screen (swing_k=3, OFI window=3min, forward horizons 5/10/15min,
block-bootstrap correlation between agreement and forward signed return).
Reported in full regardless of outcome.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_correlation
from scripts.mnq_phaseB_swing_structure_break_evidence_gathering import build_signal, FORWARD_HORIZONS

CACHE_DIR = Path(__file__).resolve().parent.parent / "reports" / "_mbo_cache"
RTH_START, RTH_END = "09:30", "16:00"
BLOCK_SIZE = 30
OFI_WINDOW_MIN = 3


def load_2026_true_ohlc() -> pd.DataFrame:
    df = pd.read_parquet(CACHE_DIR / "flow_2026_true_ohlc.parquet")
    df["minute"] = pd.to_datetime(df["minute"], utc=True).dt.tz_convert("America/New_York")
    df = df.groupby("minute", as_index=False).agg(
        open=("open", "first"), high=("high", "max"), low=("low", "min"), close=("close", "last"),
        buy_vol=("buy_vol", "sum"), sell_vol=("sell_vol", "sum"),
    )
    df = df.set_index("minute").sort_index()
    idx_ny = df.index
    mask = (idx_ny.time >= pd.Timestamp(RTH_START).time()) & (idx_ny.time <= pd.Timestamp(RTH_END).time())
    return df.loc[mask]


def main():
    print("Loading 2026 true-OHLC MBO reconstruction (open/high/low/close from trade tape)...")
    rth = load_2026_true_ohlc()
    print(f"  2026 RTH minutes with trades: {len(rth):,}")

    print("Building swing-break signal (identical construction to the 2020 screen)...")
    sig = build_signal(rth)
    n_up = (sig["break_dir"] == 1).sum()
    n_down = (sig["break_dir"] == -1).sum()
    print(f"  Swing-K=3 breaks in 2026 (Jan-May): up={n_up:,}, down={n_down:,}, total={n_up + n_down:,}")

    flow = rth[["buy_vol", "sell_vol"]]
    total = flow["buy_vol"] + flow["sell_vol"]
    signed = flow["buy_vol"] - flow["sell_vol"]
    roll_signed = signed.rolling(OFI_WINDOW_MIN).sum()
    roll_total = total.rolling(OFI_WINDOW_MIN).sum()
    ofi_at_bar = (roll_signed / roll_total.replace(0, np.nan))
    sig["ofi_at_bar"] = ofi_at_bar.reindex(sig.index)

    breaks = sig[sig["break_dir"] != 0].copy()
    breaks["agreement"] = breaks["ofi_at_bar"] * breaks["break_dir"]
    breaks = breaks.dropna(subset=["agreement"])
    print(f"  Break bars with valid OFI: {len(breaks):,}")

    print(f"\n{'=' * 78}\n2026 REPLICATION -- order-flow agreement at break vs. forward signed return")
    print("=" * 78)
    for h in FORWARD_HORIZONS:
        col = f"fwd_ret_signed_{h}m"
        sub = breaks.dropna(subset=[col, "agreement"])
        if len(sub) < 100:
            print(f"  horizon={h}m: too few obs (n={len(sub)}), skipping")
            continue
        res = block_bootstrap_correlation(sub["agreement"].tolist(), sub[col].tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        interp = "supporting flow -> MORE continuation" if res.point_estimate > 0 else "supporting flow -> MORE reversal"
        sig_str = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"  horizon={h}m: n={len(sub):,}, r={res.point_estimate:+.4f} [{interp}], "
              f"p={res.p_value:.4f} [{sig_str}], CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}]")

    print(f"\n{'=' * 78}\nReplication conclusion")
    print("=" * 78)
    print("Pre-registered, identical construction to the 2020 screen. If the sign matches (reversal)")
    print("and at least one horizon is significant, that is genuine cross-period corroboration --")
    print("the strongest evidence standard this MBO-coverage-limited dataset can currently produce.")
    print("If the sign flips or nothing is significant, the 2020 finding should be treated as a")
    print("single-period result only, consistent with this session's own repeated 2020-regime caution.")


if __name__ == "__main__":
    main()
