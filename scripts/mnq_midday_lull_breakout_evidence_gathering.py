"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.124+) --
a genuinely fresh time-of-day construction never tested in this program:
the MIDDAY LULL breakout. Part I Sec 5/19 explicitly lists "midday" as
its own session-structure category; every prior time-of-day screen has
tested the OPEN (opening-range breakout, v19.11; Initial Balance,
v22.52) or the CLOSE (closing-window, v19.13) -- the low-volume midday
period itself, and whether a breakout of ITS OWN range once afternoon
trading resumes carries directional information, has never been tested
as its own dedicated screen.

Directly motivated by the current search for a candidate operating in a
time window genuinely distinct from the project's own two existing star
candidates (`MNQ_CAA1`, which fires opportunistically at prior-day-level
tests throughout the RTH day; `XAUUSD_ARLB1`, which fires specifically
at the London/Asian-session transition, hours before MNQ's own RTH even
opens) -- a midday-specific MNQ mechanism would be time-separated from
both.

Mechanism, named loser (Part II Sec II.6): the midday period (roughly
12:00-13:30 ET) is well-documented as MNQ's own lowest-volume, most
range-bound window of the RTH day (the "lunch doldrums") -- a breakout
of this unusually thin, low-conviction range once more active afternoon
participants return could reflect either (a) a genuine, informed
directional resolution that thin midday liquidity could not have
absorbed properly (favoring CONTINUATION), or (b) a low-conviction move
during thin trading that gets reversed once real afternoon liquidity
returns and reasserts the day's own genuine equilibrium (favoring
REVERSAL) -- both tested with equal seriousness.

Construction: RTH-only, pure OHLC. Midday range = high/low of bars
between 12:00 and 13:30 ET (a 90-minute window); first bar after 13:30
ET whose own close breaks that range (per direction, first per day)
defines the event; forward return signed onto breakout direction.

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

MIDDAY_START, MIDDAY_END = "12:00", "13:30"
FORWARD_HORIZONS_MIN = [5, 10, 15, 30]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def find_breakouts(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    time_of_day = rth.index.time
    midday_mask = (time_of_day >= pd.Timestamp(MIDDAY_START).time()) & (time_of_day <= pd.Timestamp(MIDDAY_END).time())
    afternoon_mask = time_of_day > pd.Timestamp(MIDDAY_END).time()

    midday_hi = rth.loc[midday_mask].groupby("trade_date")["high"].max()
    midday_lo = rth.loc[midday_mask].groupby("trade_date")["low"].min()
    rth["midday_hi"] = rth["trade_date"].map(midday_hi)
    rth["midday_lo"] = rth["trade_date"].map(midday_lo)

    closes = rth["close"].to_numpy()
    mhi, mlo = rth["midday_hi"].to_numpy(), rth["midday_lo"].to_numpy()
    dates = rth["trade_date"].to_numpy()
    is_afternoon = afternoon_mask

    broke_up_today, broke_down_today = set(), set()
    direction = np.zeros(len(rth), dtype=int)
    for i in range(len(rth)):
        if not is_afternoon[i] or np.isnan(mhi[i]):
            continue
        d = dates[i]
        if closes[i] > mhi[i] and d not in broke_up_today:
            direction[i] = 1
            broke_up_today.add(d)
        if closes[i] < mlo[i] and d not in broke_down_today:
            direction[i] = -1
            broke_down_today.add(d)
    rth["break_dir"] = direction
    return rth


def run_block(rth_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = rth_full[(rth_full.index >= pd.Timestamp(start, tz=rth_full.index.tz)) &
                      (rth_full.index <= pd.Timestamp(end, tz=rth_full.index.tz))]
    marked = find_breakouts(block)
    events = marked[marked["break_dir"] != 0]
    print(f"  n breakout events: {len(events):,} ({(events['break_dir']==1).sum():,} up, "
          f"{(events['break_dir']==-1).sum():,} down)")

    log_close = np.log(marked["close"])
    for h in FORWARD_HORIZONS_MIN:
        fwd = log_close.shift(-h) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = sub_fwd * e["break_dir"]
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL"
        print(f"    horizon={h}m: n={len(signed):,}, mean={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean}-leaning)")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    run_block(rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Tests the midday-lull (12:00-13:30 ET) breakout on MNQ -- a genuinely fresh time-of-day")
    print("construction, never tested as its own dedicated screen before.")


if __name__ == "__main__":
    main()
