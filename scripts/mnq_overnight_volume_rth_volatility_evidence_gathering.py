"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.101+) --
a genuinely fresh, MAGNITUDE-ONLY (Question A, RESEARCH_RULES.md Sec 6)
construction: does elevated overnight (CME Globex) trading VOLUME
predict a LARGER realized-volatility RTH session the following day?
Distinct from the already-validated clustering-ratio classifier (v22.1,
which uses a rolling Fano-factor of INTRADAY volume variance-to-mean,
not an overnight volume LEVEL) and from every options-based volatility
predictor already tested (GEX, VXN, VIX9D level/velocity).

Mechanism (Question A only -- no directional claim, RESEARCH_RULES.md Sec 6):
elevated overnight volume plausibly reflects a genuine information
event (news, a macro data surprise, a large institutional order) being
priced in outside RTH's own deeper liquidity pool -- a "coiled spring"
account analogous to the already-tested XAU/USD Asian-range version
(v22.73, NULL there), but using MNQ's own genuinely exchange-reported
volume (Part I Sec 3 -- MNQ volume, unlike XAU/USD's, may be used
freely) rather than a range-based proxy.

Construction: RTH-only for the TARGET (realized volatility = std of
1-minute RTH log returns); the PREDICTOR uses the FULL (non-RTH-
filtered) corpus to sum overnight-session (16:00 ET prior day through
09:30 ET current day) volume. Overnight volume causally normalized by a
trailing 20-day average (to control for MNQ's own genuine multi-year
volume-level drift) before terciling.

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
from engine.features.significance import block_bootstrap_difference
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth

RTH_START, RTH_END = "09:30", "16:00"
ADR_WINDOW = 20
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily_panel(full: pd.DataFrame, rth: pd.DataFrame) -> pd.DataFrame:
    idx_ny = full.index.tz_convert("America/New_York")
    full = full.copy()
    full.index = idx_ny
    full = full.sort_index()
    full["date"] = full.index.date
    full["time"] = full.index.time

    trading_dates = sorted(set(rth.index.tz_convert("America/New_York").date))
    rows = []
    for i in range(1, len(trading_dates)):
        today = trading_dates[i]
        prior_day = trading_dates[i - 1]
        start_ts = pd.Timestamp.combine(prior_day, pd.Timestamp(RTH_END).time()).tz_localize("America/New_York")
        end_ts = pd.Timestamp.combine(today, pd.Timestamp(RTH_START).time()).tz_localize("America/New_York")
        window = full.loc[start_ts:end_ts]
        window = window[(window.index > start_ts) & (window.index < end_ts)]
        overnight_vol = window["volume"].sum() if len(window) else np.nan
        rows.append({"trade_date": pd.Timestamp(today), "overnight_volume": overnight_vol})
    return pd.DataFrame(rows).set_index("trade_date").sort_index()


def build_rth_realized_vol(rth: pd.DataFrame) -> pd.Series:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    rth["log_ret"] = np.log(rth["close"]).diff()
    rv = rth.groupby("trade_date")["log_ret"].std()
    rv.index = pd.to_datetime(rv.index)
    return rv


def run_block(panel: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = panel[(panel.index >= pd.Timestamp(start)) & (panel.index <= pd.Timestamp(end))].dropna()
    threshold_lo = block["ovol_ratio"].quantile(1 / 3)
    threshold_hi = block["ovol_ratio"].quantile(2 / 3)
    low = block[block["ovol_ratio"] <= threshold_lo]
    high = block[block["ovol_ratio"] >= threshold_hi]
    print(f"  n days: {len(block):,}, low-tercile n={len(low):,}, high-tercile n={len(high):,}")
    print(f"  low-tercile mean RTH realized vol: {low['rth_rv'].mean():.6f}")
    print(f"  high-tercile mean RTH realized vol: {high['rth_rv'].mean():.6f}")

    diff = block_bootstrap_difference(high["rth_rv"].tolist(), low["rth_rv"].tolist(),
                                       block_size_a=BLOCK_SIZE, block_size_b=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if diff.p_value < 0.05 else "not significant"
    lean = "HIGH overnight volume -> LARGER RTH vol (coiled spring)" if diff.point_estimate > 0 else "HIGH overnight volume -> SMALLER RTH vol"
    print(f"  diff (high - low): {diff.point_estimate:+.6f}, p={diff.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    daily_ovol = build_daily_panel(full, rth)
    daily_ovol["ovol_avg20"] = daily_ovol["overnight_volume"].shift(1).rolling(ADR_WINDOW).mean()
    daily_ovol["ovol_ratio"] = daily_ovol["overnight_volume"] / daily_ovol["ovol_avg20"]

    rth_rv = build_rth_realized_vol(rth)
    panel = daily_ovol.join(rth_rv.rename("rth_rv"), how="inner")

    run_block(panel, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(panel, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (Question A/magnitude only, not a formal hypothesis)")
    print("=" * 78)
    print("Tests whether elevated overnight (Globex) volume predicts a LARGER following RTH realized-vol")
    print("day. Explicitly Question A only -- no directional claim (RESEARCH_RULES.md Sec 6).")


if __name__ == "__main__":
    main()
