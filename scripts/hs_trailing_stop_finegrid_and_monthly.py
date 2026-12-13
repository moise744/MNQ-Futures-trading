"""Follow-up on hs_trailing_stop_to_breakeven.py: a finer threshold grid
around the observed 1.0x-ATR interior optimum (Part I Sec 11 threshold-
artifact-risk discipline -- is this a stable region or an isolated
spike?), plus monthly-consistency stats for the standout combination
(FILTER + breakeven @ 1.0x ATR) against the already-recommended FILTER
baseline. Loads the corpus once, reuses the frozen self-tested logic
from hs_trailing_stop_to_breakeven.py verbatim.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd

from engine.corpus import load_continuous_front_month
from scripts.hs_regenerate_monthly_performance import build_corrected_ohlc_profile
from scripts.hs_volatility_regime_risk_management import SAMPLE_START, SAMPLE_END, summarize
from scripts.hs_trailing_stop_to_breakeven import build_signals, build_trades, _self_test

FINE_THRESHOLDS = [0.85, 0.9, 1.0, 1.1, 1.25, 1.5, 2.0]


def monthly_stats(label: str, tdf: pd.DataFrame):
    if len(tdf) == 0:
        print(f"  {label}: no trades")
        return
    d = tdf.copy()
    d["ym"] = d["exit_date"].dt.to_period("M")
    monthly = d.groupby("ym")["gross_usd"].sum()
    pos, neg = (monthly > 0).sum(), (monthly < 0).sum()
    print(f"  {label}: {len(monthly)} active months, {pos} positive ({100*pos/len(monthly):.1f}%), "
          f"{neg} losing ({100*neg/len(monthly):.1f}%), worst month=${monthly.min():+,.2f}, "
          f"best month=${monthly.max():+,.2f}")


def main():
    _self_test()
    print(f"\nLoading MNQ 1-minute continuous front-month, {SAMPLE_START} -> {SAMPLE_END} ...")
    minute = load_continuous_front_month(start=SAMPLE_START, end=SAMPLE_END)
    profile = build_corrected_ohlc_profile(minute)
    eff, profile = build_signals(profile)
    filter_pop = eff[~eff["is_high_vol"]].copy()

    print(f"\n{'='*90}\nFINE THRESHOLD GRID ON THE FILTER (LOW-vol) POPULATION\n{'='*90}")
    for t in FINE_THRESHOLDS:
        tdf = build_trades(filter_pop, profile, threshold=t)
        summarize(f"FILTER + breakeven @ {t}x ATR", tdf)

    print(f"\n{'='*90}\nMONTHLY CONSISTENCY: FILTER baseline vs. FILTER + breakeven @ 1.0x ATR\n{'='*90}")
    base = build_trades(filter_pop, profile, threshold=None)
    best = build_trades(filter_pop, profile, threshold=1.0)
    monthly_stats("FILTER baseline (no breakeven)", base)
    monthly_stats("FILTER + breakeven @ 1.0x ATR", best)

    print(f"\n{'='*90}\nYEAR-BY-YEAR: FILTER baseline vs. FILTER + breakeven @ 1.0x ATR (total $)\n{'='*90}")
    for name, df in [("baseline", base), ("breakeven@1.0x", best)]:
        df["yr"] = df["exit_date"].dt.year
    for yr in sorted(base["yr"].unique()):
        b = base[base["yr"] == yr]["gross_usd"].sum()
        k = best[best["yr"] == yr]["gross_usd"].sum()
        print(f"  {yr}: baseline=${b:+,.2f}   breakeven@1.0x=${k:+,.2f}")


if __name__ == "__main__":
    main()
