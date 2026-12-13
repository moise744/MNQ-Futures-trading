"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.249+)

Track B (owner-directed 2026-09-08/09, standing "continue and never stop
until we found things" instruction): the "weekend Judas swing" construction
just tested on XAU/USD (v22.246-247, MARGINAL statistical existence,
REJECTED on realistic cost specifically due to XAU/USD's own structurally
wide Monday-reopen spread) -- applied fresh to MNQ. Built independently,
no assumption of transfer (Part I Sec 2/22). MNQ lacks real bid/ask
spread data in this corpus (OHLCV only) -- this sidesteps the exact
mechanism that rejected the XAU/USD version (an endogenously elevated
entry-bar spread), so this tests the underlying mechanism's own gross
statistical existence on a genuinely different instrument with a
genuinely different (and, per this program's own standing disclosed
1.5-point convention, much smaller and non-endogenous) cost structure.

Mechanism, named loser, same account as the XAU/USD version: FADE
(Sunday evening's own thin Globex reopen sweeps stops resting just
beyond Friday's own RTH range before deeper Monday RTH liquidity takes
the other side) vs. CONTINUATION (a genuine weekend information move
that the market continues pricing in). Both tested equally.

Construction: Friday's own RTH (09:30-16:00 ET) high/low as the
reference; breakout = the first bar in the following "weekend Globex"
window (Sunday 18:00 ET reopen through Monday's own RTH open 09:30 ET)
whose own close breaks that range; forward return signed onto the
FADE direction (opposite the breakout's own direction), matching the
XAU/USD version's own reporting convention.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- not
a pre-registered hypothesis, no variant budget consumed. Split-sample
discipline applied from the first run: dev 2020-2022, validation 2023
-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean

RTH_START, RTH_END = "09:30", "16:00"
FORWARD_HORIZONS_MIN = [15, 30, 60]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def prepare(full: pd.DataFrame) -> pd.DataFrame:
    full = full.copy()
    idx_ny = full.index.tz_convert("America/New_York")
    full.index = idx_ny
    full = full.sort_index()
    full["dow"] = full.index.dayofweek  # Monday=0 .. Sunday=6
    full["time"] = full.index.time
    full["trade_date"] = full.index.date
    return full


def find_weekend_breakouts(full: pd.DataFrame) -> pd.DataFrame:
    rth_mask = (full["time"] >= pd.Timestamp(RTH_START).time()) & (full["time"] < pd.Timestamp(RTH_END).time())
    friday_rth = full[rth_mask & (full["dow"] == 4)]
    friday_hi = friday_rth.groupby("trade_date")["high"].max()
    friday_lo = friday_rth.groupby("trade_date")["low"].min()

    # Weekend Globex window: Sunday 18:00 ET onward, or Monday before RTH open.
    weekend_mask = ((full["dow"] == 6) & (full["time"] >= pd.Timestamp("18:00").time())) | \
                   ((full["dow"] == 0) & (full["time"] < pd.Timestamp(RTH_START).time()))
    globex = full[weekend_mask].copy()

    monday_dates = sorted(set(globex.loc[globex["dow"] == 0, "trade_date"]))
    monday_to_friday = {}
    for mon in monday_dates:
        candidate = pd.Timestamp(mon) - pd.Timedelta(days=3)
        if candidate.date() in friday_hi.index:
            monday_to_friday[mon] = candidate.date()
        else:
            # if Friday 3 days prior doesn't exist (holiday), search back up to 5 days
            for delta in range(4, 6):
                c2 = pd.Timestamp(mon) - pd.Timedelta(days=delta)
                if c2.date() in friday_hi.index:
                    monday_to_friday[mon] = c2.date()
                    break

    globex["ref_hi"] = globex["trade_date"].map(lambda d: friday_hi.get(monday_to_friday.get(d if d in monday_dates else None), np.nan)
                                                  if d in monday_dates else np.nan)
    globex["ref_lo"] = globex["trade_date"].map(lambda d: friday_lo.get(monday_to_friday.get(d if d in monday_dates else None), np.nan)
                                                  if d in monday_dates else np.nan)
    # For Sunday bars, map via the following Monday's own reference (weekend session spans Sun->Mon).
    sunday_mask = globex["dow"] == 6
    if sunday_mask.any():
        sun_dates = sorted(set(globex.loc[sunday_mask, "trade_date"]))
        sun_to_monday = {d: (pd.Timestamp(d) + pd.Timedelta(days=1)).date() for d in sun_dates}
        for d, mon in sun_to_monday.items():
            if mon in monday_to_friday:
                fri = monday_to_friday[mon]
                mask = (globex["trade_date"] == d)
                globex.loc[mask, "ref_hi"] = friday_hi.get(fri, np.nan)
                globex.loc[mask, "ref_lo"] = friday_lo.get(fri, np.nan)

    closes = globex["close"].to_numpy()
    rhi, rlo = globex["ref_hi"].to_numpy(), globex["ref_lo"].to_numpy()
    weekend_key = globex.apply(lambda r: r["trade_date"] if r["dow"] == 0 else
                                (pd.Timestamp(r["trade_date"]) + pd.Timedelta(days=1)).date(), axis=1).to_numpy()

    broke_up, broke_down = set(), set()
    direction = np.zeros(len(globex), dtype=int)
    for i in range(len(globex)):
        if np.isnan(rhi[i]):
            continue
        wk = weekend_key[i]
        if closes[i] > rhi[i] and wk not in broke_up:
            direction[i] = 1
            broke_up.add(wk)
        if closes[i] < rlo[i] and wk not in broke_down:
            direction[i] = -1
            broke_down.add(wk)
    globex["break_dir"] = direction
    return globex


def run_block(full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = full[(full.index >= pd.Timestamp(start, tz="America/New_York")) &
                 (full.index <= pd.Timestamp(end, tz="America/New_York"))]
    marked = find_weekend_breakouts(block)
    events = marked[marked["break_dir"] != 0].copy()
    print(f"  n weekend breakout events: {len(events):,} "
          f"({(events['break_dir']==1).sum():,} up, {(events['break_dir']==-1).sum():,} down)")
    if len(events) < 20:
        print("  too few events, skipping")
        return

    log_close = np.log(full["close"])
    for h in FORWARD_HORIZONS_MIN:
        fwd = log_close.shift(-h) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        fade_signed = sub_fwd * (-e["break_dir"])  # fade direction
        res = block_bootstrap_mean(fade_signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"    horizon={h}m (FADE): n={len(fade_signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    prepared = prepare(full)

    run_block(prepared, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(prepared, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis)")
    print("=" * 90)
    print("Tests whether the weekend Judas-swing fade (v22.246-247, MARGINAL on XAU/USD, cost")
    print("-REJECTED) shows a similar gross statistical tendency on MNQ, which lacks real spread")
    print("data and so is not subject to the same endogenous-cost rejection mechanism.")


if __name__ == "__main__":
    main()
