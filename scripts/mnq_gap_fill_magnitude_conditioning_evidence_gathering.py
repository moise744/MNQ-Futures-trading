"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.122+) --
a fresh conditioning of the already-tested overnight gap-fill candidate
(v22.26, MARGINAL for MNQ: development significant at 5m only, p=0.0040,
reversion-leaning, fading through 60m; validation stays correctly signed
but never significant) -- never before conditioned by the GAP's OWN
MAGNITUDE. Prior conditioning attempts split by weekday (v22.43, sharpened
the weekday-ex-Monday subset) and by CPI/NFP release days (v22.46,
strongest single dev effect in the family, still non-replicating). This
tests a structurally different dimension: does the reversion concentrate
in LARGER gaps, which would also produce a bigger, more economically
material per-trade move -- directly relevant to the current search for a
candidate whose own gross edge comfortably clears real transaction costs
(the lesson from v22.122's own cost rejection of a different candidate).

Mechanism, named loser (Part II Sec II.6): a larger overnight gap
plausibly reflects a proportionally larger overreaction in the thinner
overnight liquidity pool, giving RTH's own deeper liquidity more room to
correct it (favoring a STRONGER reversion in large gaps) -- or,
alternatively, a larger gap more often reflects genuine, substantial
overnight information that the RTH session continues to price in
(favoring WEAKER reversion, or even continuation, in large gaps). Both
tested with equal seriousness.

Construction: reuses `build_daily_gaps` verbatim; gaps split into
within-block terciles by |gap_points|; forward return at the horizon
already found strongest in the original screen (5 minutes), signed onto
gap direction, tested separately per tercile.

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
from engine.features.significance import block_bootstrap_mean
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth
from mnq_overnight_gap_fill_evidence_gathering import build_daily_gaps

HORIZON_MIN = 5
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def fwd_return_for_event(rth_full: pd.DataFrame, row, horizon_min: int):
    open_ts = row["open_ts"]
    log_price = np.log(rth_full["close"])
    target_ts = open_ts + pd.Timedelta(minutes=horizon_min)
    d = open_ts.date()
    future_slice = log_price.loc[log_price.index.date == d]
    future_slice = future_slice[future_slice.index >= target_ts]
    if future_slice.empty:
        return None
    return future_slice.iloc[0] - np.log(row["rth_open"])


def run_block(daily: pd.DataFrame, rth_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = daily[(daily.index >= pd.Timestamp(start).date()) & (daily.index <= pd.Timestamp(end).date())]
    events = block[block["gap_direction"] != 0].copy()
    events["abs_gap"] = events["gap_points"].abs()

    lo_thresh = events["abs_gap"].quantile(1 / 3)
    hi_thresh = events["abs_gap"].quantile(2 / 3)
    print(f"  n gaps: {len(events):,}  (tercile cuts: {lo_thresh:.1f} / {hi_thresh:.1f} points)")

    for name, mask in [
        ("SMALL gaps", events["abs_gap"] <= lo_thresh),
        ("MEDIUM gaps", (events["abs_gap"] > lo_thresh) & (events["abs_gap"] < hi_thresh)),
        ("LARGE gaps", events["abs_gap"] >= hi_thresh),
    ]:
        sub = events.loc[mask]
        fwd_rets = []
        for d, row in sub.iterrows():
            r = fwd_return_for_event(rth_full, row, HORIZON_MIN)
            if r is not None:
                fwd_rets.append(r * row["gap_direction"])
        if len(fwd_rets) < 20:
            print(f"    {name:>12}: n={len(fwd_rets)} (too few, skipped)")
            continue
        res = block_bootstrap_mean(fwd_rets, block_size=BLOCK_SIZE, n_bootstrap=2000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "GAP-FILL" if res.point_estimate < 0 else "GAP-AND-GO"
        mean_abs_gap_pts = sub["abs_gap"].mean()
        print(f"    {name:>12}: n={len(fwd_rets):,}, mean|gap|={mean_abs_gap_pts:.1f}pt, "
              f"mean_signed_ret={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    daily = build_daily_gaps(rth)

    run_block(daily, rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(daily, rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Tests whether the already-MARGINAL gap-fill effect (v22.26) concentrates in LARGER gaps --")
    print("a fresh conditioning dimension never tried on this candidate before.")


if __name__ == "__main__":
    main()
