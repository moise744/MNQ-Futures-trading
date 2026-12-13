"""XAU/USD track (RESEARCH_RULES.md v22.123+) -- a genuinely fresh session-
transition generalization test of the program's own strongest finding
(`XAUUSD_ARLB1`, the Asian-range/London-open breakout fade, "Judas
swing"), and directly motivated by the CURRENT search for a candidate
that fires in a genuinely DIFFERENT time window than the project's own
two existing star candidates (`MNQ_CAA1`, fires opportunistically
through the RTH day; `XAUUSD_ARLB1`, fires specifically at the London
open) -- since those two share enough common exposure that combining
them barely improved monthly consistency (v22.117, r=0.248 correlated
monthly P&L). A mechanism firing specifically during the ASIAN session
would be maximally time-separated from both.

This is the MIRROR-IMAGE session pair to the already-tested (and NULL)
London-range/NY-breakout generalization (v22.70): does the New York
session's own range, broken during the FOLLOWING Asian/Tokyo session,
also tend to fade? NY is gold's own deepest, most information-rich
session (COMEX, the natural home market for USD gold pricing); Tokyo is
the thinnest of the three. This liquidity-gap precondition is at least
as large as the Asian-to-London gap that made `XAUUSD_ARLB1` work (and
arguably larger, given NY's own outsized role in gold price discovery)
-- a genuinely different, and arguably BETTER-motivated, precondition
than the already-failed London-to-NY pair (v22.70, where both sessions
are already high-participation).

Mechanism, named loser (Part II Sec II.6): NY's own larger, more
information-rich participant base sets a range reflecting genuine
price discovery; the following Tokyo session's own comparatively thin
liquidity may allow an initial break of that range to be driven by a
smaller number of aggressive/reactive orders relative to true consensus
value, creating a stop-run/overreaction the market corrects once
liquidity normalizes -- the same account already validated for the
Asian-to-London pair, applied one session later, on the mirror-image
liquidity gap.

CAUSALITY, UTC-date handling: the NY session's own date-D high/low is
fully known and fixed before the Tokyo session begins; a full Tokyo
LOCAL trading session's own bars split across two UTC calendar dates
(a small tail on date D, the majority on date D+1) per this corpus's
own session-labeling convention -- this screen deliberately follows the
exact same established precedent already used for `XAUUSD_ARLB1` itself
(grouping Tokyo bars by their own utc_date and matching same-date,
i.e. date D+1's own Tokyo-tagged bars against date D's own NY range),
accepting the same small, already-precedented approximation (missing
the ~2-hour tail tagged to date D) rather than inventing a new
convention for this screen alone.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC
ledger, 1/60 used). Split-sample discipline (Part I Sec 10) applied
from the first run: dev 2020-2022, validation 2023-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range
from xauusd_asian_range_london_breakout_evidence_gathering import build_labeled

FORWARD_HORIZONS_MIN = [15, 30, 60]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def find_breakouts(full: pd.DataFrame) -> pd.DataFrame:
    ny_sess = full[full["session"] == "new_york"]
    ny_hi = ny_sess.groupby("utc_date")["high"].max()
    ny_lo = ny_sess.groupby("utc_date")["low"].min()
    # The Tokyo session tagged with utc_date D+1 is the one that FOLLOWS NY's own date-D range
    # (D's NY session ends ~21:59 UTC; the following Tokyo session's own majority falls on D+1,
    # per this corpus's own established session-labeling convention, already accepted for ARLB1).
    ny_hi_shifted = ny_hi.copy()
    ny_hi_shifted.index = pd.to_datetime(ny_hi_shifted.index) + pd.Timedelta(days=1)
    ny_hi_shifted.index = ny_hi_shifted.index.date
    ny_lo_shifted = ny_lo.copy()
    ny_lo_shifted.index = pd.to_datetime(ny_lo_shifted.index) + pd.Timedelta(days=1)
    ny_lo_shifted.index = ny_lo_shifted.index.date

    tokyo = full[full["session"] == "tokyo"].copy()
    tokyo["ny_hi"] = tokyo["utc_date"].map(ny_hi_shifted)
    tokyo["ny_lo"] = tokyo["utc_date"].map(ny_lo_shifted)

    closes = tokyo["close"].to_numpy()
    nhi, nlo = tokyo["ny_hi"].to_numpy(), tokyo["ny_lo"].to_numpy()
    dates = tokyo["utc_date"].to_numpy()

    broke_up_today, broke_down_today = set(), set()
    direction = np.zeros(len(tokyo), dtype=int)
    for i in range(len(tokyo)):
        if np.isnan(nhi[i]):
            continue
        d = dates[i]
        if closes[i] > nhi[i] and d not in broke_up_today:
            direction[i] = 1
            broke_up_today.add(d)
        if closes[i] < nlo[i] and d not in broke_down_today:
            direction[i] = -1
            broke_down_today.add(d)
    tokyo["break_dir"] = direction
    return tokyo


def run_block(full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = full[(full.index >= pd.Timestamp(start, tz="UTC")) & (full.index <= pd.Timestamp(end, tz="UTC"))]
    tokyo_marked = find_breakouts(block)
    events = tokyo_marked[tokyo_marked["break_dir"] != 0].copy()
    print(f"  n breakout events: {len(events):,} ({(events['break_dir']==1).sum():,} up, {(events['break_dir']==-1).sum():,} down)")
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

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests whether the Judas-swing session-transition-fade mechanism generalizes to the mirror")
    print("NY-to-Asian session pair -- motivated by the search for a candidate in a genuinely different")
    print("time window than MNQ_CAA1/XAUUSD_ARLB1's own shared exposure.")


if __name__ == "__main__":
    main()
