"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v20.0+) --
a genuinely new OHLC+MBO+options combination, flagged as an untested
candidate in the v20.7 synthesis (`MNQ_OHLC_MBO_OPTIONS_V20_SYNTHESIS.md`):
does intraday order-flow imbalance (v20.1, raw/unconditioned: NULL) become
informative once conditioned on the day's own dealer GEX regime (v20.3,
OHLC+options: NULL but directionally consistent with dealer-hedging
theory)? Independently motivated, not a rescue of either prior null --
GEX-regime conditioning is a theory-driven refinement (dealer gamma-
hedging flow either reinforces or dampens aggressor order flow depending
on regime), the same combination-logic already used for the OHLC extreme-
move x GEX-regime screen (v20.3), now applied to MBO order flow instead of
price momentum.

Mechanism, named loser (Part II Sec II.6): in a NEGATIVE-gamma regime,
option dealers are short gamma and must trade WITH the prevailing
direction to stay hedged -- this dealer flow should REINFORCE aggressor
order-flow imbalance's own predictive content (buy-side aggression +
dealer buying-to-hedge = a stronger, more informative continuation
signal). In a POSITIVE-gamma regime, dealers hedge counter-cyclically
(against the move) -- this should DAMPEN or REVERSE whatever raw
predictive content aggressor order flow has on its own. Uninformed
participants trading on raw order-flow imbalance without accounting for
which gamma regime is active are the structurally slow counterparty.

Data-coverage limitation (disclosed, same as v20.1/v20.2): the MBO corpus
covers only 2020 (full year) and Jan-May 2026 -- both blocks reported
independently, NOT a matched two-gate dev/validation split. Reuses the
already-cached MBO extraction (`reports/_mbo_cache/flow_2020.parquet`,
`flow_2026_v2.parquet`) and the GEX loading/causal-lag utilities
(`ml3_gex_vxn_momentum_direction_evidence_gathering.py`) verbatim per
Part II Sec II.8 -- no new extraction needed.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed. Explicitly labeled
OHLC+MBO+options per Part I Sec 3's own labeling discipline.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation
from scripts.ml3_gex_vxn_momentum_direction_evidence_gathering import load_gex, prior_value

CACHE_DIR = Path(__file__).resolve().parent.parent / "reports" / "_mbo_cache"
RTH_START, RTH_END = "09:30", "16:00"
IMBALANCE_WINDOW_MIN = 5
FORWARD_HORIZONS = [5, 10, 15]
BLOCK_SIZE = 30


def to_rth(df: pd.DataFrame) -> pd.DataFrame:
    idx_ny = df.index.tz_convert("America/New_York")
    mask = (idx_ny.time >= pd.Timestamp(RTH_START).time()) & (idx_ny.time <= pd.Timestamp(RTH_END).time())
    out = df.loc[mask].copy()
    out.index = idx_ny[mask]
    return out


def load_cached_flow(cache_name: str) -> pd.DataFrame:
    df = pd.read_parquet(CACHE_DIR / f"{cache_name}.parquet")
    agg_spec = {"buy_vol": ("buy_vol", "sum"), "sell_vol": ("sell_vol", "sum")}
    if "close" in df.columns:
        agg_spec["close"] = ("close", "last")
    df = df.groupby("minute", as_index=False).agg(**agg_spec)
    df["minute"] = pd.to_datetime(df["minute"], utc=True).dt.tz_convert("America/New_York")
    return df.set_index("minute").sort_index()


def run_block(label: str, minute_flow: pd.DataFrame, start: str, end: str, use_mbo_price_fallback: bool, gex: pd.Series):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")

    if use_mbo_price_fallback:
        rth = to_rth(minute_flow)
        rth = rth.copy()
        rth["close"] = rth["close"].ffill()
        rth = rth.dropna(subset=["close"])
        rth["log_close"] = np.log(rth["close"])
    else:
        from datetime import date
        full = load_continuous_front_month(start=date.fromisoformat(start), end=date.fromisoformat(end), roll_adjust=True)
        rth = to_rth(full)
        rth = rth.copy()
        rth["log_close"] = np.log(rth["close"])

    mf = minute_flow.reindex(rth.index, fill_value=0)
    total = mf["buy_vol"] + mf["sell_vol"]
    signed = mf["buy_vol"] - mf["sell_vol"]
    roll_signed = signed.rolling(IMBALANCE_WINDOW_MIN).sum()
    roll_total = total.rolling(IMBALANCE_WINDOW_MIN).sum()
    rth["ofi"] = (roll_signed / roll_total.replace(0, np.nan)).shift(1).reindex(rth.index)

    # GEX regime: prior trading day's own value, causal, broadcast to every RTH bar that day.
    rth["trade_date"] = pd.to_datetime(rth.index.date)
    daily_dates = pd.DatetimeIndex(sorted(rth["trade_date"].unique()))
    gex_prior = prior_value(gex, daily_dates)
    gex_map = dict(zip(daily_dates, gex_prior))
    rth["gex_prior"] = rth["trade_date"].map(gex_map)

    for h in FORWARD_HORIZONS:
        rth[f"fwd_{h}"] = rth["log_close"].shift(-h) - rth["log_close"]

    n_valid = rth["ofi"].notna().sum()
    print(f"  n bars with valid OFI: {n_valid:,} / {len(rth):,}")

    for regime_name, mask_fn in [
        ("NEGATIVE-gamma (predicted: OFI MORE informative)", lambda df: df["gex_prior"] < 0),
        ("POSITIVE-gamma (predicted: OFI LESS informative/reversed)", lambda df: df["gex_prior"] >= 0),
    ]:
        regime_df = rth[mask_fn(rth)]
        print(f"\n  --- {regime_name}, n_days~{regime_df['trade_date'].nunique()} ---")
        for h in FORWARD_HORIZONS:
            sub = regime_df.dropna(subset=["ofi", f"fwd_{h}"])
            if len(sub) < 100:
                print(f"    horizon={h}m: too few obs (n={len(sub)}), skipping")
                continue
            res = block_bootstrap_correlation(sub["ofi"].tolist(), sub[f"fwd_{h}"].tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            interp = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL"
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            print(f"    horizon={h}m: n={len(sub):,}, r={res.point_estimate:+.4f} [{interp}], p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading cached MBO order flow (2020, 2026)...")
    flow_2020 = load_cached_flow("flow_2020")
    flow_2026 = load_cached_flow("flow_2026_v2")

    print("Loading GEX (SqueezeMetrics)...")
    gex = load_gex()

    run_block("2020 (OHLC+MBO+options)", flow_2020, "2020-01-01", "2020-12-31", use_mbo_price_fallback=False, gex=gex)
    run_block("2026 Jan-May (OHLC+MBO+options, MBO-reconstructed prices)", flow_2026, "2026-01-01", "2026-05-31", use_mbo_price_fallback=True, gex=gex)

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("OHLC+MBO+options screen (Part I Sec 3). Coverage gap means this is NOT a matched dev/validation")
    print("split -- both blocks reported independently. 2020 deserves the same skepticism already applied")
    print("to other 2020-only findings this session.")


if __name__ == "__main__":
    main()
