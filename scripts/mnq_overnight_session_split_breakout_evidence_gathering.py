"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.262+)

Track B, refocused on genuinely fresh OHLC-native price-structure
mechanisms per owner redirect (2026-09-10). A fresh application of the
OTHER mechanism family that has produced a real success in this program
-- session-transition liquidity (`XAUUSD_ARLB1`'s own Asian-range/
London-breakout fade, "Judas swing") -- to MNQ's own overnight Globex
structure, which carries an analogous global liquidity rhythm (thin
during US-evening/Asian trading hours, picking up during European
trading hours, peaking at the US RTH open). Genuinely distinct from
every already-tested overnight construction (all of which treat the
ENTIRE overnight window as a single block -- overnight range/return/
volume screens, v19.21/v21.6/v22.185/v22.238) -- this is the first
screen to split MNQ's own overnight session into two sub-windows and
test whether the range set during the quieter one gets swept during the
more active one, mirroring `XAUUSD_ARLB1`'s own construction exactly.

MARKET STATE -> EVENT -> MICROSTRUCTURE REACTION -> ENTRY (RESEARCH_RULES.md
Sec 16): MARKET STATE = the "Asian-equivalent" window's own high/low
(20:00-01:00 ET, US-evening/Asian trading hours, historically MNQ's own
thinnest overnight liquidity). EVENT = the first bar in the following
"European-equivalent" window (02:00-08:00 ET, pre-RTH European trading
hours) whose own close breaks that range. MICROSTRUCTURE REACTION =
tested both as FADE (a stop-sweep as deeper European participation
arrives) and CONTINUATION, mirroring `XAUUSD_ARLB1`'s own two
-hypothesis test.

Mechanism, named loser (Part II Sec II.6), the same account already
validated for `XAUUSD_ARLB1`: FADE (the thinner Asian-equivalent
session's own range reflects a level easily swept by the deeper
European session's own opening participants, stops resting just beyond
it triggered before the level is genuinely defended) vs. CONTINUATION (a
genuine information-driven move that the market continues pricing in).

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

ASIAN_EQUIV_START, ASIAN_EQUIV_END = "20:00", "01:00"  # ET, spans midnight
EURO_EQUIV_START, EURO_EQUIV_END = "02:00", "08:00"  # ET
FORWARD_HORIZONS_MIN = [15, 30, 60]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def prepare(full: pd.DataFrame) -> pd.DataFrame:
    full = full.copy()
    idx_ny = full.index.tz_convert("America/New_York")
    full.index = idx_ny
    full = full.sort_index()
    full["time"] = full.index.time
    full["calendar_date"] = full.index.date
    return full


def find_breakouts(full: pd.DataFrame) -> pd.DataFrame:
    t = full["time"]
    # Asian-equivalent window spans midnight: 20:00-23:59 belongs to "today's" own overnight
    # window (labeled by the CALENDAR DATE the window STARTS on); 00:00-01:00 belongs to the
    # same window, labeled by the PRIOR calendar date.
    asian_mask = (t >= pd.Timestamp(ASIAN_EQUIV_START).time()) | (t < pd.Timestamp(ASIAN_EQUIV_END).time())
    asian = full[asian_mask].copy()
    # assign each Asian-equivalent bar to the "session date" = the date the window started
    # (bars after midnight belong to the PRIOR calendar date's own window)
    is_after_midnight = asian["time"] < pd.Timestamp(ASIAN_EQUIV_END).time()
    asian["session_date"] = asian["calendar_date"]
    asian.loc[is_after_midnight, "session_date"] = asian.loc[is_after_midnight, "calendar_date"] - pd.Timedelta(days=1)

    asian_hi = asian.groupby("session_date")["high"].max()
    asian_lo = asian.groupby("session_date")["low"].min()

    euro_mask = (t >= pd.Timestamp(EURO_EQUIV_START).time()) & (t < pd.Timestamp(EURO_EQUIV_END).time())
    euro = full[euro_mask].copy()
    # the European-equivalent window on calendar date D follows the Asian-equivalent window
    # that STARTED on date D-1 (20:00 the evening before)
    euro["session_date"] = euro["calendar_date"] - pd.Timedelta(days=1)

    euro["ref_hi"] = euro["session_date"].map(asian_hi)
    euro["ref_lo"] = euro["session_date"].map(asian_lo)

    closes = euro["close"].to_numpy()
    rhi, rlo = euro["ref_hi"].to_numpy(), euro["ref_lo"].to_numpy()
    dates = euro["session_date"].to_numpy()

    broke_up_today, broke_down_today = set(), set()
    direction = np.zeros(len(euro), dtype=int)
    for i in range(len(euro)):
        if np.isnan(rhi[i]):
            continue
        d = dates[i]
        if closes[i] > rhi[i] and d not in broke_up_today:
            direction[i] = 1
            broke_up_today.add(d)
        if closes[i] < rlo[i] and d not in broke_down_today:
            direction[i] = -1
            broke_down_today.add(d)
    euro["break_dir"] = direction
    return euro


def run_block(full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = full[(full.index >= pd.Timestamp(start, tz="America/New_York")) &
                 (full.index <= pd.Timestamp(end, tz="America/New_York"))]
    euro_marked = find_breakouts(block)
    events = euro_marked[euro_marked["break_dir"] != 0].copy()
    print(f"  n breakout events: {len(events):,} "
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
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    prepared = prepare(full)

    run_block(prepared, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(prepared, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis)")
    print("=" * 90)
    print("Tests whether MNQ's own overnight liquidity rhythm (thin US-evening/Asian hours, more")
    print("active European hours) shows the same session-transition fade already validated for")
    print("XAUUSD_ARLB1's own Asian-range/London-breakout mechanism.")


if __name__ == "__main__":
    main()
