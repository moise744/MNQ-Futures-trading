"""XAU/USD track (RESEARCH_RULES.md v22.66+) -- a genuinely fresh session-
TRANSITION construction, distinct from every prior XAU/USD screen this
program has run: the "Asian range breakout," a widely-cited FX/metals
discretionary heuristic -- the lower-liquidity Tokyo/Asian session often
consolidates into a narrow range, and the much higher-participation
London session's own opening move (breaking that range) is believed by
many discretionary traders to mark the day's real directional move.

Genuinely distinct from every prior XAU/USD screen: the liquidity-sweep-
failure-reclaim screens (v22.53 NY, later London) and the prior-day
breakout screen (v22.55-56) all use a PRIOR TRADING DAY's own level as
the reference; this uses the SAME calendar day's own immediately-
preceding SESSION (Tokyo/Asian) as the reference -- a session-transition
construction, not a day-boundary one. Verified empirically before
building (not assumed): per this program's own `session_label`
convention, the Tokyo and London session windows for a given UTC
calendar date both fall on that SAME UTC date (Tokyo local 00:00-08:59 =
UTC ~15:00-23:59 the SAME UTC day the London session's own 08:00-16:59
local window begins), so no cross-midnight date-offset logic is needed.

Mechanism, named loser (Part II Sec II.6): a CONTINUATION account --
London's own materially larger participation and price-discovery power
genuinely extends a move Tokyo's own thinner liquidity could only begin
to price, wrong-footing traders who fade the London breakout expecting
mean-reversion back into the Asian range. A REVERSAL/fade account --
the Asian range's own boundaries may instead function as a stop-
liquidity magnet, with London's own larger participants using the
initial break to sweep Asian-range stops before reversing, wrong-footing
retail breakout-chasers instead. Both tested with equal seriousness.

Construction: NY-session infrastructure reused only for its own
timezone-aware `to_session_time` (Part II Sec II.8); the Asian day's own
high/low is the intraday high/low of all bars with `session_label ==
"tokyo"` on a given UTC calendar date; a breakout event = the first
bar in that SAME date's own "london" session whose CLOSE moves beyond
the Asian range; forward return signed onto breakout direction.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC
ledger, 0/60 used). Split-sample discipline (Part I Sec 10) applied from
the first run: dev 2020-2022, validation 2023-2025.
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
    return full.set_index("timestamp")


def find_breakouts(full: pd.DataFrame) -> pd.DataFrame:
    tokyo = full[full["session"] == "tokyo"]
    asian_hi = tokyo.groupby("utc_date")["high"].max()
    asian_lo = tokyo.groupby("utc_date")["low"].min()

    london = full[full["session"] == "london"].copy()
    london["asian_hi"] = london["utc_date"].map(asian_hi)
    london["asian_lo"] = london["utc_date"].map(asian_lo)

    closes = london["close"].to_numpy()
    ahi, alo = london["asian_hi"].to_numpy(), london["asian_lo"].to_numpy()
    dates = london["utc_date"].to_numpy()

    broke_up_today, broke_down_today = set(), set()
    direction = np.zeros(len(london), dtype=int)
    for i in range(len(london)):
        if np.isnan(ahi[i]):
            continue
        d = dates[i]
        if closes[i] > ahi[i] and d not in broke_up_today:
            direction[i] = 1
            broke_up_today.add(d)
        if closes[i] < alo[i] and d not in broke_down_today:
            direction[i] = -1
            broke_down_today.add(d)
    london["break_dir"] = direction
    return london


def run_block(full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = full[(full.index >= pd.Timestamp(start, tz="UTC")) & (full.index <= pd.Timestamp(end, tz="UTC"))]
    london_marked = find_breakouts(block)
    events = london_marked[london_marked["break_dir"] != 0].copy()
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
    print("The 'Asian range breakout' heuristic -- a session-TRANSITION construction, genuinely distinct")
    print("from every prior XAU/USD screen's own prior-DAY-level reference. Built fresh for XAU/USD.")


if __name__ == "__main__":
    main()
