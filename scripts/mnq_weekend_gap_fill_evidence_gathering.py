"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.42+) --
a genuinely distinct, narrower cut of the already-tested overnight
gap-fill screen (v22.26, MARGINAL): the WEEKEND gap specifically (Friday
RTH close -> Monday RTH open), compared against ordinary weekday-to-
weekday overnight gaps. The weekend gap has a structurally different
character from an ordinary overnight gap: roughly 2.5 days of information
accumulation (vs. ~17.5 hours) with thin, low-liquidity Sunday-evening
Globex reopening in between, rather than a continuous overnight session.

This is also a distinct question from the already-tested day-of-week
screen (v19.12, MARGINAL -- Monday's own full-SESSION return traced
mostly to a single unusual year, not replicated per-year) -- that screen
tested the full Monday RTH session's own return; this tests specifically
the GAP component (Friday close to Monday open) and whether IT fills or
extends, independent of what the rest of Monday's own session does.

Mechanism, named loser (Part II Sec II.6): the weekend gap-fill (reversion)
account is the same as the daily version (v22.26) but potentially
stronger -- thin weekend/Sunday-evening liquidity may produce an even
less "information-efficient" gap than an ordinary weekday overnight move,
with more room for informed Monday-session participants to correct it.
The weekend gap-and-go (continuation) account holds that 2.5 days of
accumulated information (weekend news, data releases, geopolitical
developments) is structurally MORE likely to reflect genuine new
information than an ordinary single overnight session, and should
therefore be LESS likely to fully reverse. Both tested with equal
seriousness -- this screen does not assume the weekend version is simply
a stronger copy of the daily one in either direction.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no additional variant budget consumed
(MNQ-OHLC ledger, 1/60 used). Split-sample discipline (Part I Sec 10)
applied from this first run: dev 2020-2022, validation 2023-2025. Reuses
`build_daily_gaps`/`window_log_return`-style construction from v22.26
verbatim where applicable (Part II Sec II.8).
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

FORWARD_HORIZONS_MIN = [5, 10, 15, 30, 60]
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def run_block(daily: pd.DataFrame, rth_full: pd.DataFrame, start: str, end: str, label: str, weekend_only: bool):
    subset_label = "WEEKEND gaps (Fri close -> Mon open)" if weekend_only else "WEEKDAY gaps (ordinary overnight)"
    print(f"\n{'=' * 78}\n{label} -- {subset_label}\n{'=' * 78}")
    block = daily[(daily.index >= pd.Timestamp(start).date()) & (daily.index <= pd.Timestamp(end).date())]
    is_monday = pd.to_datetime(pd.Series(block.index, index=block.index)).dt.dayofweek == 0
    if weekend_only:
        events = block[(block["gap_direction"] != 0) & is_monday].copy()
    else:
        events = block[(block["gap_direction"] != 0) & ~is_monday].copy()
    print(f"  n trading days with a nonzero gap: {len(events):,} "
          f"({(events['gap_direction'] == 1).sum():,} gap-up, {(events['gap_direction'] == -1).sum():,} gap-down)")
    if len(events) < 20:
        print("  too few events, skipping")
        return
    print(f"  mean |gap| = {events['gap_points'].abs().mean():.2f} points, "
          f"median |gap| = {events['gap_points'].abs().median():.2f} points")

    log_price = np.log(rth_full["close"])
    idx = rth_full.index
    idx_dates = idx.date  # computed ONCE, not per-event -- the original per-event `.index.date`
    # recomputation over the FULL series was the actual bottleneck (O(events * n_total_bars)).
    for h in FORWARD_HORIZONS_MIN:
        fwd_rets = []
        for d, row in events.iterrows():
            target_ts = row["open_ts"] + pd.Timedelta(minutes=h)
            pos = idx.searchsorted(target_ts)  # O(log n) binary search, not a full-series scan
            if pos >= len(idx) or idx_dates[pos] != d:
                continue  # target falls outside this same trading day -- skip (no cross-day leakage)
            fwd_ret = log_price.iloc[pos] - np.log(row["rth_open"])
            fwd_rets.append(fwd_ret * row["gap_direction"])
        if len(fwd_rets) < 20:
            print(f"    horizon={h}m: too few observations, skipping")
            continue
        res = block_bootstrap_mean(fwd_rets, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "GAP-FILL/REVERSION" if res.point_estimate < 0 else "GAP-AND-GO/CONTINUATION"
        print(f"    horizon={h}m: n={len(fwd_rets):,}, mean_signed_ret={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean}-leaning)")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    daily = build_daily_gaps(rth)

    for weekend_only in [True, False]:
        run_block(daily, rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})", weekend_only)
        run_block(daily, rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})", weekend_only)

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests whether the WEEKEND gap (Fri close -> Mon open) shows a different fill/continuation")
    print("character than an ordinary weekday overnight gap -- not assumed to be a stronger copy in")
    print("either direction. Both subsets reported in full regardless of outcome (Part I Sec 12).")


if __name__ == "__main__":
    main()
