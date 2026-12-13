"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.126+) --
a genuinely fresh WEEKLY-timeframe construction never tested in this
program: Monday's own RTH range (high/low) as a reference level for the
REST of the trading week. Motivated directly by the current search's
own accumulated lesson (v22.121-126: several candidates show real
statistical sign-consistency but fail once real costs are applied,
because their own gross per-trade magnitude is too small) -- a
multi-day holding period should mechanically produce LARGER, more
cost-resistant raw point moves than any intraday construction tested so
far, at the cost of much lower trade frequency (once per week).

Genuinely distinct from every prior weekly/daily-level construction:
day-of-week (v19.12, tests Monday's OWN return, not a level); turn-of-
month (v19.29); Friday close-unwind (v22.71/v22.111, tests the WEEK'S
OWN cumulative trend, not a level break); the weekend-gap family
(v22.43/46, tests the Friday-to-Monday GAP, not an intra-week level).

Mechanism, named loser (Part II Sec II.6): Monday is often the week's
own lowest-participation, most tentative session (many institutional
desks establish initial weekly positioning only after seeing Monday's
own reaction) -- a break of Monday's own range later in the week could
reflect either (a) the market resolving genuine uncertainty in the
break's own direction as the week's own real participation builds
(CONTINUATION), or (b) Monday's own initial range reflecting a
information-poor anchor that later, more informed weekly flow reverses
(REVERSAL). Both tested with equal seriousness.

Construction: RTH-only, pure OHLC. Monday range = that week's own
Monday RTH high/low (skipping weeks without a genuine Monday, e.g.
holiday weeks); event = the first bar Tuesday-Friday whose own close
breaks that range (per direction, first per week); target = the return
from the break's own close through that week's own Friday RTH close
(or the last trading day of the week, if Friday is a holiday).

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

BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_events(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    rth["dow"] = pd.to_datetime(rth["trade_date"]).dt.dayofweek
    rth["iso_year_week"] = pd.to_datetime(rth["trade_date"]).dt.strftime("%G-W%V")

    daily_hi = rth.groupby("trade_date")["high"].max()
    daily_lo = rth.groupby("trade_date")["low"].min()
    daily_close = rth.groupby("trade_date")["close"].last()

    monday_dates = sorted(set(rth.loc[rth["dow"] == 0, "trade_date"]))
    week_of = dict(zip(rth["trade_date"], rth["iso_year_week"]))

    monday_hi = {week_of[d]: daily_hi[d] for d in monday_dates}
    monday_lo = {week_of[d]: daily_lo[d] for d in monday_dates}

    week_last_date = rth.groupby("iso_year_week")["trade_date"].max()

    rows = []
    for wk, group in rth.groupby("iso_year_week"):
        if wk not in monday_hi:
            continue
        mhi, mlo = monday_hi[wk], monday_lo[wk]
        rest = group[group["dow"] > 0]
        if rest.empty:
            continue
        break_dir = 0
        break_idx = None
        for ts, row in rest.iterrows():
            if row["close"] > mhi:
                break_dir, break_idx = 1, ts
                break
            if row["close"] < mlo:
                break_dir, break_idx = -1, ts
                break
        if break_dir == 0:
            continue
        week_close_date = week_last_date[wk]
        week_close = daily_close[week_close_date]
        entry_close = rest.loc[break_idx, "close"]
        week_ret = np.log(week_close) - np.log(entry_close)
        rows.append({"week": wk, "break_ts": break_idx, "break_dir": break_dir, "week_ret": week_ret})

    return pd.DataFrame(rows).set_index("break_ts")


def run_block(events: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = events[(events.index >= pd.Timestamp(start, tz=events.index.tz)) &
                    (events.index <= pd.Timestamp(end, tz=events.index.tz))]
    print(f"  n events: {len(block):,} ({(block['break_dir']==1).sum():,} up, {(block['break_dir']==-1).sum():,} down)")
    signed = (block["week_ret"] * block["break_dir"]).tolist()
    res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL"
    print(f"  Return from break to week's own close, signed onto break direction: "
          f"mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}] ({lean}-leaning)")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    events = build_events(rth)

    run_block(events, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(events, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests a weekly-timeframe Monday-range breakout on MNQ -- motivated by the search for a")
    print("larger-magnitude, more cost-resistant candidate than the intraday screens tried so far.")


if __name__ == "__main__":
    main()
