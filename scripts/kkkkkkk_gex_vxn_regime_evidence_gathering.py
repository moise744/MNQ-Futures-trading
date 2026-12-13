"""Evidence-gathering (Discovery phase, RESEARCH_RULES.md 0.15/0.20, budget-free,
not a pre-registered hypothesis): does conditioning KKKKKKK's own already-
closed fast-approach signal (WWW's tight touch-bar stop, 10-minute hold,
speed>=22.0pt) on the already-validated GEX-amplifying and/or high-VXN
regime concentrate its effect -- mirroring the exact technique that
produced Hypothesis GGGGGGG's own near-miss on TTTTTT (GEX_ORB_
CONTINUATION_FADE_EVIDENCE_GATHERING.md /
PHASE5_HYPOTHESIS_GGGGGGG_PREREGISTRATION.md), applied here for the first
time to the KKKKKKK/WWW family specifically. Still within the owner's own
explicit "stay focused on the Bollinger speed-of-approach near-miss
family" scope -- this is a regime-conditioning refinement of that same
signal, not unrelated broad hunting.
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd
from scipy import stats

from scripts.phase5_hypothesis_aaaaaaa_vxn_opening_range_mnq import load_vxn
from scripts.phase5_hypothesis_rrrrrr_gex_forward_range import load_gex
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.www_speed_of_approach_evidence_gathering import build_signals_with_speed

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
SPEED_THRESHOLD = 22.0000  # KKKKKKK's own already-frozen threshold, reused unchanged


def lookup_before(series: pd.Series, d) -> float:
    """Most recent value strictly before date d (avoids lookahead)."""
    d_ts = pd.Timestamp(d)
    before = series.index[series.index < d_ts]
    if len(before) == 0:
        return float("nan")
    return series.loc[before[-1]]


def main() -> None:
    print("Loading MNQ RTH bars, dev block 2020-2023...")
    rth = build_rth_bars(DEV_START, DEV_END)
    signals = build_signals_with_speed(rth)
    fast = signals[signals["speed"] >= SPEED_THRESHOLD].copy()
    print(f"KKKKKKK's own fast-approach population (dev, unconditioned): n={len(fast)}")
    t, p = stats.ttest_1samp(fast["trade_return"], 0)
    print(f"  Unconditioned: mean={fast['trade_return'].mean():+.4f}pt  p={p:.4f}")

    gex = load_gex()
    dev_gex = gex[(gex.index >= pd.Timestamp(DEV_START)) & (gex.index <= pd.Timestamp(DEV_END))]
    gex_median = float(dev_gex.median())

    vxn = load_vxn()
    vxn_lookup = vxn.set_index("date")["VXNCLS"]
    dev_vxn = vxn[(vxn["date"] >= pd.Timestamp(DEV_START)) & (vxn["date"] <= pd.Timestamp(DEV_END))]
    vxn_median = float(dev_vxn["VXNCLS"].median())

    print(f"\nGEX dev median: {gex_median:.2f}   VXN dev median: {vxn_median:.4f}")

    fast["gex_val"] = fast["trading_date"].apply(lambda d: lookup_before(gex, d))
    fast["vxn_val"] = fast["trading_date"].apply(lambda d: lookup_before(vxn_lookup, d))
    fast = fast.dropna(subset=["gex_val", "vxn_val"])
    fast["gex_amplifying"] = fast["gex_val"] < gex_median
    fast["vxn_high"] = fast["vxn_val"] >= vxn_median

    def report(subset: pd.DataFrame, label: str) -> None:
        if len(subset) < 5:
            print(f"  {label}: n={len(subset)} -- too few to test")
            return
        t, p = stats.ttest_1samp(subset["trade_return"], 0)
        print(f"  {label}: n={len(subset):5d}  mean={subset['trade_return'].mean():+.4f}pt  p={p:.4f}  "
              f"win={100*(subset['trade_return'] > 0).mean():.1f}%")

    print("\n--- Single-condition splits ---")
    report(fast[fast["gex_amplifying"]], "GEX-amplifying")
    report(fast[~fast["gex_amplifying"]], "GEX-dampening")
    report(fast[fast["vxn_high"]], "VXN-high")
    report(fast[~fast["vxn_high"]], "VXN-low")

    print("\n--- Joint splits (mirroring GGGGGGG's own construction) ---")
    report(fast[fast["gex_amplifying"] & fast["vxn_high"]], "GEX-amp AND VXN-high")
    report(fast[fast["gex_amplifying"] & ~fast["vxn_high"]], "GEX-amp AND VXN-low")
    report(fast[~fast["gex_amplifying"] & fast["vxn_high"]], "GEX-damp AND VXN-high")
    report(fast[~fast["gex_amplifying"] & ~fast["vxn_high"]], "GEX-damp AND VXN-low")


if __name__ == "__main__":
    main()
