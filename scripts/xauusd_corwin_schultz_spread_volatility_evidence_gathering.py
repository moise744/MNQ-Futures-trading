"""XAU/USD track (RESEARCH_RULES.md v22.294+) -- the Corwin & Schultz (2012)
OHLC-only high-low spread estimator just decisively validated on MNQ
(v22.294, PROMISING/EXPLORATORY), applied fresh to XAU/USD's own NY
session. Built and parameterized entirely independently, per Part I
Sec 2/22's own cross-asset-independence requirement -- no assumption
the MNQ result transfers.

Construction: NY-session-only, pure OHLC. Identical 2-period Corwin-
Schultz formula, computed per-day, strictly causal. Terciled within
each block; target = forward realized volatility at 5/10/15-minute
horizons.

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

from engine.features.significance import block_bootstrap_difference
from engine.xauusd_corpus import load_range
from xauusd_continuation_after_absorption_evidence_gathering import build_ny_session

K1 = 3 - 2 * np.sqrt(2)
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def compute_cs_spread(ny: pd.DataFrame) -> pd.Series:
    ny = ny.copy()
    log_h = np.log(ny["high"])
    log_l = np.log(ny["low"])

    def per_day(g: pd.DataFrame) -> pd.Series:
        h, l = g["log_h"], g["log_l"]
        h_next, l_next = h.shift(-1), l.shift(-1)
        beta = (h - l) ** 2 + (h_next - l_next) ** 2
        hh = pd.concat([h, h_next], axis=1).max(axis=1)
        ll = pd.concat([l, l_next], axis=1).min(axis=1)
        gamma = (hh - ll) ** 2
        alpha = (np.sqrt(2 * beta) - np.sqrt(beta)) / K1 - np.sqrt(gamma / K1)
        spread = 2 * (np.exp(alpha) - 1) / (1 + np.exp(alpha))
        spread = spread.clip(lower=0)
        return spread.shift(2)

    tmp = pd.DataFrame({"log_h": log_h, "log_l": log_l, "trade_date": ny["trade_date"]})
    cs = tmp.groupby("trade_date", group_keys=False).apply(per_day)
    return cs


def build_panel(ny: pd.DataFrame) -> pd.DataFrame:
    cs_spread = compute_cs_spread(ny)
    log_ret = np.log(ny["close"]).diff()
    panel = pd.DataFrame({"cs_spread": cs_spread})
    for h in FORWARD_HORIZONS_MIN:
        if h > 1:
            fwd_vol = log_ret.shift(-h + 1).rolling(h).std().shift(-(h - 1))
        else:
            fwd_vol = log_ret.shift(-1).abs()
        panel[f"fwd_vol_{h}"] = fwd_vol
    return panel.dropna()


def run_block(panel: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = panel[(panel.index.date >= pd.Timestamp(start).date()) & (panel.index.date <= pd.Timestamp(end).date())]
    lo = block["cs_spread"].quantile(1 / 3)
    hi = block["cs_spread"].quantile(2 / 3)
    low_g = block[block["cs_spread"] <= lo]
    high_g = block[block["cs_spread"] >= hi]
    print(f"  n bars: {len(block):,}, low-tercile n={len(low_g):,}, high-tercile n={len(high_g):,}")

    for h in FORWARD_HORIZONS_MIN:
        col = f"fwd_vol_{h}"
        res = block_bootstrap_difference(high_g[col].dropna().tolist(), low_g[col].dropna().tolist(),
                                          block_size_a=BLOCK_SIZE, block_size_b=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"    horizon={h}m: high_mean={high_g[col].mean():.6f}, low_mean={low_g[col].mean():.6f}, "
              f"diff={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    ny = build_ny_session(full)
    panel = build_panel(ny)
    print(f"Total qualifying bars: {len(panel):,}")

    run_block(panel, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(panel, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests the Corwin-Schultz OHLC-only spread estimator on XAU/USD (MNQ v22.294, PROMISING) --")
    print("built independently. Question A only, no directional claim.")


if __name__ == "__main__":
    main()
