"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.184+)
-- a genuinely fresh, MAGNITUDE-ONLY (Question A, RESEARCH_RULES.md Sec 6)
construction: does an elevated overnight (CME Globex) PRICE RANGE predict
a LARGER realized-volatility RTH session the following day? Distinct
from the already-validated overnight VOLUME version (v22.102, PROMISING/
EXPLORATORY) -- range and volume are genuinely different data channels
that can diverge (a large range on thin volume vs. heavy volume within a
tight range both happen in practice), and distinct from the already
-tested XAU/USD Asian-RANGE version (v22.73, NULL there).

Mechanism (Question A only -- no directional claim, RESEARCH_RULES.md Sec 6):
an elevated overnight range plausibly reflects a genuine, still-
unresolved price-discovery event playing out in a thinner-liquidity
environment -- a "coiled spring" account structurally identical to the
overnight-volume screen's own reasoning, but testing whether the PRICE
outcome of overnight activity (not merely its volume) is itself
predictive, since the two need not coincide (e.g. a large volume day
that is nonetheless range-bound would confirm volume but not range as
the active channel, and vice versa).

Construction: reuses the identical daily-panel and RTH-realized
-volatility infrastructure from v22.102 verbatim -- only the overnight
metric itself changes (max-high minus min-low over the overnight window,
not summed volume).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Split-sample discipline (Part I Sec 10) applied from the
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
from mnq_overnight_volume_rth_volatility_evidence_gathering import build_rth_realized_vol

RTH_START, RTH_END = "09:30", "16:00"
ADR_WINDOW = 20
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily_overnight_range(full: pd.DataFrame, rth: pd.DataFrame) -> pd.DataFrame:
    idx_ny = full.index.tz_convert("America/New_York")
    full = full.copy()
    full.index = idx_ny
    full = full.sort_index()

    trading_dates = sorted(set(rth.index.tz_convert("America/New_York").date))
    rows = []
    for i in range(1, len(trading_dates)):
        today = trading_dates[i]
        prior_day = trading_dates[i - 1]
        start_ts = pd.Timestamp.combine(prior_day, pd.Timestamp(RTH_END).time()).tz_localize("America/New_York")
        end_ts = pd.Timestamp.combine(today, pd.Timestamp(RTH_START).time()).tz_localize("America/New_York")
        window = full.loc[start_ts:end_ts]
        window = window[(window.index > start_ts) & (window.index < end_ts)]
        overnight_range = (window["high"].max() - window["low"].min()) if len(window) else np.nan
        rows.append({"trade_date": pd.Timestamp(today), "overnight_range": overnight_range})
    return pd.DataFrame(rows).set_index("trade_date").sort_index()


def run_block(panel: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = panel[(panel.index >= pd.Timestamp(start)) & (panel.index <= pd.Timestamp(end))].dropna()
    threshold_lo = block["orange_ratio"].quantile(1 / 3)
    threshold_hi = block["orange_ratio"].quantile(2 / 3)
    low = block[block["orange_ratio"] <= threshold_lo]
    high = block[block["orange_ratio"] >= threshold_hi]
    print(f"  n days: {len(block):,}, low-tercile n={len(low):,}, high-tercile n={len(high):,}")
    print(f"  low-tercile mean RTH realized vol: {low['rth_rv'].mean():.6f}")
    print(f"  high-tercile mean RTH realized vol: {high['rth_rv'].mean():.6f}")

    diff = block_bootstrap_difference(high["rth_rv"].tolist(), low["rth_rv"].tolist(),
                                       block_size_a=BLOCK_SIZE, block_size_b=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if diff.p_value < 0.05 else "not significant"
    lean = "HIGH overnight range -> LARGER RTH vol (coiled spring)" if diff.point_estimate > 0 else "HIGH overnight range -> SMALLER RTH vol"
    print(f"  diff (high - low): {diff.point_estimate:+.6f}, p={diff.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    daily_orange = build_daily_overnight_range(full, rth)
    daily_orange["orange_avg20"] = daily_orange["overnight_range"].shift(1).rolling(ADR_WINDOW).mean()
    daily_orange["orange_ratio"] = daily_orange["overnight_range"] / daily_orange["orange_avg20"]

    rth_rv = build_rth_realized_vol(rth)
    panel = daily_orange.join(rth_rv.rename("rth_rv"), how="inner")

    run_block(panel, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(panel, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (Question A/magnitude only, not a formal hypothesis)")
    print("=" * 78)
    print("Tests whether elevated overnight PRICE RANGE predicts a LARGER following RTH realized-vol day --")
    print("distinct data channel from the already-validated overnight-VOLUME version (v22.102).")


if __name__ == "__main__":
    main()
