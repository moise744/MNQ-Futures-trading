"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.324+) --
continuing the owner-authorized MBO reopening for Track B. Tests the
remaining genuinely untested PARKED mechanism: **order-flow behavior
CONDITIONED ON VOLATILITY REGIME** (RESEARCH_RULES.md Part I Sec 25) -- distinct
from the already-tested "order-flow conditioned on GEX regime" (v20.10,
NULL, an OPTIONS-derived regime) -- this uses a pure OHLC-derived
realized-volatility regime instead, a genuinely different conditioning
dimension never applied to raw order-flow imbalance before.

Reuses the raw, unconditioned order-flow-imbalance construction verbatim
from v20.1 (NULL unconditionally, both 2020 and 2026 blocks) -- the
question here is narrower and independently motivated, not a rescue:
does OFI's own predictive content (if any) concentrate specifically in
HIGH-volatility regimes (more forced/urgent flow, clearer information
content) or LOW-volatility regimes (calmer, more genuinely informed
positioning, less noise)? Both directions of the regime-discrimination
hypothesis tested with equal seriousness.

Construction: causal trailing 20-day realized RTH daily-return
volatility (reused verbatim from the already-established Phase D
volatility-regime convention, v19.14), median-split into HIGH/LOW
regimes WITHIN each available MBO period separately; the already-cached,
already-verified rolling 5-minute OFI (v20.1) computed per period;
forward 5/10/15-minute return regressed on OFI within each regime.

Genuinely OHLC+MBO -- labeled as such (Part I Sec 3). Both available MBO
periods (2020 full year, 2026 Jan-May) reported side by side, neither a
matched two-gate test (the disclosed MBO coverage gap is unchanged).
Budget-free Discovery-phase screen -- no variant budget consumed
(MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely
untouched.
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation

RTH_START, RTH_END = "09:30", "16:00"
IMBALANCE_WINDOW_MIN = 5
FORWARD_HORIZONS = [5, 10, 15]
BLOCK_SIZE = 30
VOL_TRAILING_DAYS = 20
CACHE_DIR = Path(__file__).resolve().parent.parent / "reports" / "_mbo_cache"


def to_rth(df: pd.DataFrame) -> pd.DataFrame:
    idx_ny = df.index.tz_convert("America/New_York")
    mask = (idx_ny.time >= pd.Timestamp(RTH_START).time()) & (idx_ny.time <= pd.Timestamp(RTH_END).time())
    out = df.loc[mask].copy()
    out.index = idx_ny[mask]
    return out


def add_volatility_regime(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    daily_ret = rth.groupby("trade_date")["close"].last().pct_change()
    trailing_vol = daily_ret.rolling(VOL_TRAILING_DAYS, min_periods=VOL_TRAILING_DAYS).std().shift(1)
    median_vol = trailing_vol.median()
    regime_by_day = np.where(trailing_vol >= median_vol, "HIGH", "LOW")
    regime_map = dict(zip(trailing_vol.index, regime_by_day))
    rth["vol_regime"] = rth["trade_date"].map(regime_map)
    return rth


def run_block(label: str, rth: pd.DataFrame, minute_flow: pd.DataFrame, has_close: bool, start=None, end=None):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")

    if not has_close:
        mf_full = minute_flow.set_index("minute").sort_index()
        rth_full = to_rth(mf_full).copy()
        rth_full["close"] = rth_full["close"].ffill()
        rth_full = rth_full.dropna(subset=["close"])
        rth_full["log_close"] = np.log(rth_full["close"])
    else:
        full = load_continuous_front_month(start=start, end=end, roll_adjust=True)
        rth_full = to_rth(full).copy()
        rth_full["log_close"] = np.log(rth_full["close"])
        mf = minute_flow.set_index("minute")
        mf = mf.reindex(rth_full.index, fill_value=0)
        rth_full["buy_vol"] = mf["buy_vol"]
        rth_full["sell_vol"] = mf["sell_vol"]

    rth_full = add_volatility_regime(rth_full)

    total = rth_full["buy_vol"] + rth_full["sell_vol"]
    signed = rth_full["buy_vol"] - rth_full["sell_vol"]
    roll_signed = signed.rolling(IMBALANCE_WINDOW_MIN).sum()
    roll_total = total.rolling(IMBALANCE_WINDOW_MIN).sum()
    ofi = (roll_signed / roll_total.replace(0, np.nan)).shift(1)
    rth_full["ofi"] = ofi

    for regime in ["HIGH", "LOW"]:
        sub_regime = rth_full[rth_full["vol_regime"] == regime]
        print(f"  -- {regime}-volatility regime (n bars={len(sub_regime):,}) --")
        for h in FORWARD_HORIZONS:
            fwd = sub_regime["log_close"].shift(-h) - sub_regime["log_close"]
            sub = pd.DataFrame({"ofi": sub_regime["ofi"], "fwd": fwd}).dropna()
            if len(sub) < 100:
                print(f"    horizon={h}m: too few obs (n={len(sub)}), skipping")
                continue
            res = block_bootstrap_correlation(sub["ofi"].tolist(), sub["fwd"].tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            interp = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL"
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            print(f"    horizon={h}m: n={len(sub):,}, r={res.point_estimate:+.4f} [{interp}], p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading cached 2020 MBO order-flow...")
    flow_2020 = pd.read_parquet(CACHE_DIR / "flow_2020.parquet")
    flow_2020 = flow_2020.groupby("minute", as_index=False).agg(buy_vol=("buy_vol", "sum"), sell_vol=("sell_vol", "sum"))
    run_block("2020 (OHLC+MBO, full year, single-period, NOT a matched two-gate test)",
              None, flow_2020, has_close=True, start=date(2020, 1, 1), end=date(2020, 12, 31))

    print("\nLoading cached 2026 MBO order-flow (includes close)...")
    flow_2026 = pd.read_parquet(CACHE_DIR / "flow_2026_v2.parquet")
    flow_2026 = flow_2026.groupby("minute", as_index=False).agg(
        buy_vol=("buy_vol", "sum"), sell_vol=("sell_vol", "sum"), close=("close", "last"))
    run_block("2026 Jan-May (OHLC+MBO, MBO-price-reconstructed close, single-period, NOT a matched two-gate test)",
              None, flow_2026, has_close=False)

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Raw OFI conditioned on a pure OHLC-derived volatility regime (distinct from the already-")
    print("tested GEX-regime conditioning, v20.10). Two honest single-period reads, not a two-gate test.")


if __name__ == "__main__":
    main()
