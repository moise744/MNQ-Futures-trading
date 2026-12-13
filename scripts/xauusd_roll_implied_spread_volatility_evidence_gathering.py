"""XAU/USD track (RESEARCH_RULES.md v22.290+) -- Roll's (1984) OHLC-only implied
-spread magnitude classifier just decisively validated on MNQ (v22.290,
PROMISING/EXPLORATORY, 6/6-year replication), applied fresh to XAU/USD's
own NY session. Built and parameterized entirely independently, per
Part I Sec 2/22's own cross-asset-independence requirement -- no
assumption the MNQ result transfers.

Mechanism (Question A / magnitude only, RESEARCH_RULES.md Sec 6 -- no directional
claim): identical to the MNQ version -- an elevated Roll-implied spread
reflects a genuinely less liquid, more uncertain environment, plausibly
predicting larger forward realized volatility.

Construction: NY-session-only, pure OHLC. Trailing 20-bar rolling
covariance of consecutive price changes, per-day, shifted by one bar
(no lookahead); Roll spread terciled within each block; forward
realized volatility at 5/10/15-minute horizons.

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

ROLL_WINDOW = 20
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_panel(ny: pd.DataFrame) -> pd.DataFrame:
    ny = ny.copy()
    dP = ny["close"].diff()
    dP_prior = dP.shift(1)

    def roll_cov(g: pd.DataFrame) -> pd.Series:
        a = g["dP"]
        b = g["dP_prior"]
        cov = a.rolling(ROLL_WINDOW, min_periods=ROLL_WINDOW).cov(b)
        return cov.shift(1)

    tmp = pd.DataFrame({"dP": dP, "dP_prior": dP_prior, "trade_date": ny["trade_date"]})
    cov_by_day = tmp.groupby("trade_date", group_keys=False).apply(roll_cov)
    roll_spread = 2 * np.sqrt(np.clip(-cov_by_day, 0, None))

    log_ret = np.log(ny["close"]).diff()
    panel = pd.DataFrame({"roll_spread": roll_spread})
    for h in FORWARD_HORIZONS_MIN:
        if h > 1:
            fwd_vol = log_ret.shift(-h + 1).rolling(h).std().shift(-(h - 1))
        else:
            fwd_vol = log_ret.shift(-1).abs()
        panel[f"fwd_vol_{h}"] = fwd_vol
    panel["trade_date"] = ny["trade_date"]
    return panel.dropna()


def run_block(panel: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = panel[(panel.index.date >= pd.Timestamp(start).date()) & (panel.index.date <= pd.Timestamp(end).date())]
    lo = block["roll_spread"].quantile(1 / 3)
    hi = block["roll_spread"].quantile(2 / 3)
    low_g = block[block["roll_spread"] <= lo]
    high_g = block[block["roll_spread"] >= hi]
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
    print("Tests Roll's (1984) OHLC-only implied spread estimator on XAU/USD (MNQ v22.290, PROMISING) --")
    print("built independently. Question A only, no directional claim.")


if __name__ == "__main__":
    main()
