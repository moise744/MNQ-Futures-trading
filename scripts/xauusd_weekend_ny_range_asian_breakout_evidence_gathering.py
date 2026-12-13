"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.245+)

Track B (owner-directed 2026-09-08/09, standing "continue and never stop
until we found things" instruction): a genuinely fresh extension of the
`XAUUSD_ARLB1` mechanism (Asian-range/London-breakout fade, "Judas
swing") to the single LARGEST inter-session liquidity gap of the entire
trading week -- the weekend (Friday's own NY-session close through
Monday's own Asian/Tokyo-session open) -- never tested. Genuinely
distinct from every prior session-pair generalization already tested:
NY-range->Asian breakout (v22.70, the mirror pair on an ORDINARY day,
NULL) and London-range->NY breakout (also NULL) both used adjacent
WEEKDAY sessions; this isolates the WEEKEND gap specifically, plausibly
an even larger liquidity discontinuity than any single weekday
transition (2+ days of accumulated positioning/news vs. Sat/Sun's own
near-total closure). Also genuinely distinct from the already-tested
weekend GAP-FILL family (MNQ v22.43/46, POINT-to-point gap, not a RANGE
break) and Friday close-unwind (v22.71/111, tests the week's own
cumulative TREND, not a level break).

Mechanism, named loser (Part II Sec II.6), same as `XAUUSD_ARLB1`'s own
already-validated account: FADE (Monday's own thinner Asian session
sweeps stops resting just beyond Friday's own NY range before larger
participants take the other side once London/NY reopen properly) vs.
CONTINUATION (a genuine information-driven weekend move that the market
continues pricing in). Both tested with equal seriousness -- explicitly
NOT assumed to replicate `XAUUSD_ARLB1`'s own fade direction merely
because the underlying idea is structurally similar.

Construction: reuses the `find_breakouts`-style logic from `XAUUSD_ARLB1`
verbatim, only the reference/breakout session pair changes -- reference
= the immediately preceding Friday's own `new_york`-labeled session high
/low; breakout = the first `tokyo`-labeled bar (Monday's own Asian
session) whose own close breaks that range.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- not
a pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC
ledger, 1/60 used). Split-sample discipline applied from the first run:
dev 2020-2022, validation 2023-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.features.xauusd_sessions import session_label
from engine.xauusd_corpus import load_range

FORWARD_HORIZONS_MIN = [15, 30, 60]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_labeled(full: pd.DataFrame) -> pd.DataFrame:
    full = full.copy()
    full["session"] = session_label(full["timestamp"])
    full["utc_date"] = full["timestamp"].dt.date
    full["dow"] = full["timestamp"].dt.dayofweek  # Monday=0 .. Sunday=6
    return full.set_index("timestamp")


def find_weekend_breakouts(full: pd.DataFrame) -> pd.DataFrame:
    ny = full[(full["session"] == "new_york") & (full["dow"] == 4)]  # Friday NY session
    friday_hi = ny.groupby("utc_date")["high"].max()
    friday_lo = ny.groupby("utc_date")["low"].min()
    friday_dates = sorted(friday_hi.index)

    tokyo = full[(full["session"] == "tokyo") & (full["dow"] == 0)].copy()  # Monday Asian session
    monday_dates = sorted(set(tokyo["utc_date"]))

    # Map each Monday to the immediately preceding Friday (3 days prior).
    monday_to_friday = {}
    for mon in monday_dates:
        candidate = pd.Timestamp(mon) - pd.Timedelta(days=3)
        if candidate.date() in friday_hi.index:
            monday_to_friday[mon] = candidate.date()

    tokyo["ref_hi"] = tokyo["utc_date"].map(lambda d: friday_hi.get(monday_to_friday.get(d), np.nan))
    tokyo["ref_lo"] = tokyo["utc_date"].map(lambda d: friday_lo.get(monday_to_friday.get(d), np.nan))

    closes = tokyo["close"].to_numpy()
    rhi, rlo = tokyo["ref_hi"].to_numpy(), tokyo["ref_lo"].to_numpy()
    dates = tokyo["utc_date"].to_numpy()

    broke_up_today, broke_down_today = set(), set()
    direction = np.zeros(len(tokyo), dtype=int)
    for i in range(len(tokyo)):
        if np.isnan(rhi[i]):
            continue
        d = dates[i]
        if closes[i] > rhi[i] and d not in broke_up_today:
            direction[i] = 1
            broke_up_today.add(d)
        if closes[i] < rlo[i] and d not in broke_down_today:
            direction[i] = -1
            broke_down_today.add(d)
    tokyo["break_dir"] = direction
    return tokyo


def run_block(full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = full[(full.index >= pd.Timestamp(start, tz="UTC")) & (full.index <= pd.Timestamp(end, tz="UTC"))]
    monday_marked = find_weekend_breakouts(block)
    events = monday_marked[monday_marked["break_dir"] != 0].copy()
    print(f"  n weekend breakout events: {len(events):,} "
          f"({(events['break_dir']==1).sum():,} up, {(events['break_dir']==-1).sum():,} down)")
    if len(events) < 30:
        print("  too few events, skipping")
        return

    log_close = np.log(block["close"])
    for h in FORWARD_HORIZONS_MIN:
        fwd = log_close.shift(-h) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = sub_fwd * e["break_dir"]
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL/FADE"
        print(f"    horizon={h}m: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean}-leaning)")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    labeled = build_labeled(full)

    run_block(labeled, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(labeled, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis)")
    print("=" * 90)
    print("Tests whether the LARGEST inter-session liquidity gap of the week (Friday NY close ->")
    print("Monday Asian open) shows the same fade tendency already validated for XAUUSD_ARLB1's")
    print("own Asian-to-London daily transition.")


if __name__ == "__main__":
    main()
