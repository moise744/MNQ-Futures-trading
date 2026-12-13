"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.45+) --
a genuinely fresh, economically-motivated conditioning of the already-
tested gap-fill construction (v22.26/v22.43): does the RTH gap (prior RTH
close -> today's RTH open) behave differently on CPI or Non-Farm-Payrolls
(NFP) release days than on ordinary trading days? Distinct from the
already-tested FOMC screen (v22.37, NULL, power-limited by only ~8
meetings/year) -- CPI and NFP are genuinely different scheduled economic
releases (inflation and employment data, not a monetary-policy decision),
released PRE-MARKET (8:30am ET, before MNQ's own RTH open at 09:30am ET)
rather than mid-session like FOMC's 2:00pm announcement -- a structurally
different timing relationship to the RTH session entirely.

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: by RTH open, roughly an hour has passed since a CPI/NFP
release -- if that hour is enough for the pre-market, comparatively
thin-liquidity price discovery to fully digest the surprise, the RTH
gap on a release day should behave like an ordinary gap. If the surprise
is NOT fully digested (large, complex releases needing more than an hour
of price discovery, especially in comparatively illiquid premarket
trading), the CONTINUATION account holds: the RTH session's own gap
should continue resolving in the same direction through the open. The
REVERSION account: premarket reactions to headline economic releases are
frequently characterized as emotional/overextended (rapid moves on
thin volume), with the more liquid RTH session correcting the excess.

Reuses `build_daily_gaps` and the vectorized (searchsorted-based)
forward-return lookup from the already-fixed v22.43 weekend-gap screen
verbatim (Part II Sec II.8) -- only the day-classification (CPI/NFP
release day vs. ordinary day) differs.

Disclosed data-coverage limitation: `data/econ_calendar/
cpi_nfp_dates_2020_2024.csv` covers 2020-01 through 2024-12 only (no
2025 data) -- a within-window split (dev 2020-2022, validation 2023-2024)
is used instead of this program's own usual 2020-2022/2023-2025
convention, narrower and somewhat lower-power for the validation block
specifically (2 years instead of 3).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no additional variant budget consumed.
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

CALENDAR_PATH = Path(__file__).resolve().parent.parent / "data" / "econ_calendar" / "cpi_nfp_dates_2020_2024.csv"
FORWARD_HORIZONS_MIN = [5, 10, 15, 30, 60]
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2024-12-31"  # disclosed narrower window, calendar coverage ends 2024-12


def run_block(daily: pd.DataFrame, rth_full: pd.DataFrame, release_dates: set, start: str, end: str, label: str, release_only: bool):
    subset_label = "CPI/NFP release days" if release_only else "ordinary (non-release) days"
    print(f"\n{'=' * 78}\n{label} -- {subset_label}\n{'=' * 78}")
    block = daily[(daily.index >= pd.Timestamp(start).date()) & (daily.index <= pd.Timestamp(end).date())]
    is_release = pd.Series(block.index, index=block.index).isin(release_dates)
    events = block[(block["gap_direction"] != 0) & is_release].copy() if release_only else block[(block["gap_direction"] != 0) & ~is_release].copy()
    print(f"  n trading days with a nonzero gap: {len(events):,} "
          f"({(events['gap_direction'] == 1).sum():,} gap-up, {(events['gap_direction'] == -1).sum():,} gap-down)")
    if len(events) < 20:
        print("  too few events, skipping")
        return
    print(f"  mean |gap| = {events['gap_points'].abs().mean():.2f} points, "
          f"median |gap| = {events['gap_points'].abs().median():.2f} points")

    log_price = np.log(rth_full["close"])
    idx = rth_full.index
    idx_dates = idx.date
    for h in FORWARD_HORIZONS_MIN:
        fwd_rets = []
        for d, row in events.iterrows():
            target_ts = row["open_ts"] + pd.Timedelta(minutes=h)
            pos = idx.searchsorted(target_ts)
            if pos >= len(idx) or idx_dates[pos] != d:
                continue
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

    print("Loading CPI/NFP release calendar...")
    cal = pd.read_csv(CALENDAR_PATH, parse_dates=["date_parsed"])
    release_dates = set(cal["date_parsed"].dt.date)
    print(f"  {len(release_dates)} unique release dates, {cal['event_type'].value_counts().to_dict()}")

    for release_only in [True, False]:
        run_block(daily, rth, release_dates, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})", release_only)
        run_block(daily, rth, release_dates, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})", release_only)

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests whether the RTH gap behaves differently on CPI/NFP release days (released pre-market,")
    print("8:30am ET) vs. ordinary days. Disclosed coverage limitation: calendar covers 2020-2024 only.")


if __name__ == "__main__":
    main()
