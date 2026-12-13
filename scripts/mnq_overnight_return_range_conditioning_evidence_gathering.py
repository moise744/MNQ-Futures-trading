"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.282+) --
Track B, OHLC-native price-structure search (owner redirect 2026-09-10:
"Find new mechanisms ... using OHLC. why are you using macro?").

A genuinely fresh combination of two already-established but never-
jointly-tested constructions: the overnight-return-predicts-first-half
-hour-RTH-reaction screen (v19.21, MARGINAL -- a real, directionally
consistent reversal-at-the-open lean that traced substantially to 2020)
conditioned on the already-validated overnight-RANGE magnitude classifier
(v22.185, PROMISING/EXPLORATORY for forward RTH realized volatility).
This asks: does the reversal-at-the-open effect concentrate specifically
in the LOW-overnight-range subset (a genuine "gap not backed by real
participation" account -- more likely a thin, stale move to be
corrected) or the HIGH-overnight-range subset (a large overnight move
that unfolded over real range/participation -- more likely genuine, no
reversion expected)? Both accounts tested with equal seriousness,
neither assumed.

Construction: reuses v22.185's own `build_daily_overnight_range` helper
verbatim for the overnight-range metric; reuses v19.21's own overnight
-return-vs-prior-close and first-half-hour RTH reaction definitions.
Overnight range split into within-block terciles; forward return from
the RTH open to 09:30+30min, signed onto the overnight return's own
direction (REVERSAL account = negative estimate).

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
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth
from mnq_overnight_range_rth_volatility_evidence_gathering import build_daily_overnight_range

RTH_START = "09:30"
HALF_HOUR_END = "10:00"
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_panel(full: pd.DataFrame, rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    daily = rth.groupby("trade_date").agg(rth_open=("open", "first"), rth_close=("close", "last"))
    daily.index = pd.to_datetime(daily.index)
    daily["prior_close"] = daily["rth_close"].shift(1)
    daily["overnight_return"] = daily["rth_open"] - daily["prior_close"]

    onr = build_daily_overnight_range(full, rth)
    daily = daily.join(onr, how="inner")

    open_ts_map = rth.groupby("trade_date").apply(lambda d: d.index[0])
    half_hour_close = {}
    for d, grp in rth.groupby("trade_date"):
        target = pd.Timestamp.combine(d, pd.Timestamp(HALF_HOUR_END).time()).tz_localize(grp.index.tz)
        sub = grp[grp.index <= target]
        if len(sub):
            half_hour_close[d] = sub["close"].iloc[-1]
    daily["half_hour_close"] = daily.index.map(lambda d: half_hour_close.get(d.date(), np.nan))

    daily = daily.dropna(subset=["prior_close", "overnight_range", "half_hour_close"])
    daily["reaction_return"] = np.log(daily["half_hour_close"]) - np.log(daily["rth_open"])
    daily["overnight_dir"] = np.sign(daily["overnight_return"])
    return daily[daily["overnight_dir"] != 0]


def run_block(panel: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = panel[(panel.index >= pd.Timestamp(start)) & (panel.index <= pd.Timestamp(end))]
    lo = block["overnight_range"].quantile(1 / 3)
    hi = block["overnight_range"].quantile(2 / 3)
    low_g = block[block["overnight_range"] <= lo]
    high_g = block[block["overnight_range"] >= hi]
    print(f"  n days: {len(block):,}, low-range n={len(low_g):,}, high-range n={len(high_g):,}")

    for name, sub in [("LOW-overnight-range", low_g), ("HIGH-overnight-range", high_g)]:
        signed = sub["reaction_return"] * sub["overnight_dir"]
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL"
        print(f"    {name}: n={len(signed):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    panel = build_panel(full, rth)
    print(f"Total qualifying days: {len(panel):,}")

    run_block(panel, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(panel, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests whether overnight-range size discriminates the v19.21 reversal-at-open effect.")


if __name__ == "__main__":
    main()
