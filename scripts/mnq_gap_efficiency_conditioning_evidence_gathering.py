"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.186+)
-- continuing the fourth-independent-directional-edge search: a
genuinely fresh conditioning of the already-established overnight
gap-fill tendency (v22.26/v22.43, MARGINAL) using a dimension never
applied on this program -- OVERNIGHT EFFICIENCY, Kaufman's classic
Efficiency Ratio concept (net directional move / total distance
traveled) applied to the overnight session specifically.

Not a rescue of a failed idea (Part I Sec 12) -- v22.26's own gap-fill
finding is MARGINAL, not NULL, and this tests a genuinely new,
independently-motivated dimension, stated and reasoned before any
result is seen, exactly the discipline already applied elsewhere on
this program (e.g. the "surprise-conditioned" retests, v22.3).

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: HIGH-EFFICIENCY account -- a gap where the overnight
session moved mostly directly toward its own close (little backing-and
-filling along the way) reflects genuine, low-noise directional
conviction, which should be LESS likely to reverse/fill once RTH opens
(the move already "earned" its own level cleanly). LOW-EFFICIENCY
account -- a gap reached via a choppy, back-and-forth overnight session
(a large overnight RANGE relative to its own small net move) reflects
noise/indecision rather than genuine conviction, and should be MORE
likely to fill as RTH's own deeper liquidity resolves the indecision.

Construction: reuses the identical overnight-gap infrastructure from
v22.26 (`build_daily_gaps`) and the overnight-range infrastructure from
v22.185 (`build_daily_overnight_range`) verbatim. Efficiency =
|gap_points| / overnight_range (Kaufman's Efficiency Ratio, bounded
[0,1], undefined/excluded when overnight_range is degenerate). Gap
events split into within-block efficiency terciles; forward return
signed onto the gap's own direction, tested separately per tercile.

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
from engine.features.significance import block_bootstrap_mean
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth
from mnq_overnight_gap_fill_evidence_gathering import build_daily_gaps
from mnq_overnight_range_rth_volatility_evidence_gathering import build_daily_overnight_range

FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_panel(full: pd.DataFrame, rth: pd.DataFrame) -> pd.DataFrame:
    daily = build_daily_gaps(rth)
    daily.index = pd.to_datetime(daily.index)  # normalize from python `date` to Timestamp, verified below
    overnight_range = build_daily_overnight_range(full, rth)  # already a Timestamp index
    panel = daily.join(overnight_range, how="inner")
    assert len(panel) > 0.5 * min(len(daily), len(overnight_range)), \
        "join produced far fewer rows than expected -- index-type mismatch suspected"
    panel = panel[panel["overnight_range"] > 0]
    panel["efficiency"] = panel["gap_points"].abs() / panel["overnight_range"]
    panel["efficiency"] = panel["efficiency"].clip(upper=1.0)
    return panel


def run_group(rth_full: pd.DataFrame, events: pd.DataFrame, group_name: str):
    print(f"\n  {group_name}: n={len(events):,}")
    if len(events) < 30:
        print("    too few events, skipping")
        return
    log_price = np.log(rth_full["close"])
    for h in FORWARD_HORIZONS_MIN:
        fwd_rets = []
        for d, row in events.iterrows():
            d_date = d.date() if hasattr(d, "date") else d  # events.index is Timestamp; compare vs .index.date (python date)
            open_ts = row["open_ts"]
            target_ts = open_ts + pd.Timedelta(minutes=h)
            future_slice = log_price.loc[log_price.index.date == d_date]
            future_slice = future_slice[future_slice.index >= target_ts]
            if future_slice.empty:
                continue
            fwd_ret = future_slice.iloc[0] - np.log(row["rth_open"])
            fwd_rets.append(fwd_ret * row["gap_direction"])
        if len(fwd_rets) < 30:
            print(f"    horizon={h}m: too few observations, skipping")
            continue
        res = block_bootstrap_mean(fwd_rets, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "GAP-FILL/REVERSION" if res.point_estimate < 0 else "GAP-AND-GO/CONTINUATION"
        print(f"    horizon={h}m: n={len(fwd_rets):,}, mean_signed_ret={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean}-leaning)")


def run_block(rth_full: pd.DataFrame, panel: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = panel[(panel.index >= pd.Timestamp(start)) & (panel.index <= pd.Timestamp(end))]
    block = block[block["gap_direction"] != 0]
    threshold_lo = block["efficiency"].quantile(1 / 3)
    threshold_hi = block["efficiency"].quantile(2 / 3)
    low_eff = block[block["efficiency"] <= threshold_lo]
    high_eff = block[block["efficiency"] >= threshold_hi]
    run_group(rth_full, high_eff, "HIGH efficiency (directional, low-noise overnight)")
    run_group(rth_full, low_eff, "LOW efficiency (choppy, indecisive overnight)")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building overnight-gap + overnight-range panel, computing efficiency ratio...")
    panel = build_panel(full, rth)
    print(f"Total usable gap-days (2020-2025): {len(panel):,}")

    run_block(rth, panel, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, panel, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Overnight-efficiency conditioning of the already-established gap-fill tendency (v22.26,")
    print("MARGINAL) -- HIGH-efficiency/continuation and LOW-efficiency/fill pre-registered with equal")
    print("seriousness (Part I Sec 71).")


if __name__ == "__main__":
    main()
