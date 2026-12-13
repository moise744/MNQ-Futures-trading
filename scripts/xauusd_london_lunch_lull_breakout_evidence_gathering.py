"""XAU/USD track (RESEARCH_RULES.md v22.149+) -- a genuinely fresh, independently
-motivated time-of-day construction never tested on this track: the
"London lunch lull" breakout. Distinct from the already-tested Initial
Balance (v22.79, NULL), NR7 (v22.84, NULL), and the session-transition
Judas-swing family (Asian-London, London-NY, NY-Asian, all already
tested) -- this targets a well-documented quiet WITHIN-London-session
window (roughly 12:00-13:00 London local time, when European traders
break for lunch and volume/participation typically thins before the
NY session's own pre-open positioning begins), genuinely distinct from
every prior XAU/USD time-of-day screen.

Mirrors the MNQ midday-lull breakout construction (v22.125-126,
MARGINAL with 5/6-year consistency but failed the cost-net two-gate) --
built entirely fresh here, not assumed to transfer, per Part I Sec 2/22
own cross-asset-independence requirement.

Mechanism, named loser (Part II Sec II.6): the London lunch lull is an
unusually thin, low-conviction window within an otherwise high-
participation session -- a breakout of its own range once London's own
afternoon desks return could reflect either a genuine, informed
resolution (CONTINUATION) or a low-conviction move corrected once real
liquidity returns (REVERSAL), both tested equally.

Construction: bars restricted to a 06:00-20:00 London-local-clock-time
window (NOT the categorical 'session' label -- see find_breakouts's own
docstring for why: the London/NY overlap silently relabels afternoon
bars as 'new_york'). Lull range = high/low of bars between 12:00 and
13:00 London local time; first bar after 13:00 London time whose own
close breaks that range (per direction, first per day) defines the
event; forward return signed onto breakout direction.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC
ledger, 1/60 used). Split-sample discipline (Part I Sec 10) applied
from the first run.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.features.xauusd_sessions import to_session_time
from engine.xauusd_corpus import load_range
from xauusd_asian_range_london_breakout_evidence_gathering import build_labeled

LULL_START, LULL_END = "12:00", "13:00"
FORWARD_HORIZONS_MIN = [5, 10, 15, 30]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def find_breakouts(full: pd.DataFrame) -> pd.DataFrame:
    """IMPORTANT: does NOT filter by the categorical 'session' == 'london' label, by design --
    that label is overwritten to 'new_york' for the London/NY overlap hours (session_label's own
    documented convention: overlap hours are assigned to the LATER session), which would silently
    exclude every bar from ~13:00 London time onward -- exactly the afternoon window this screen
    needs to test breakouts in. Both the lull window and the afternoon breakout window are instead
    defined purely by LONDON LOCAL CLOCK TIME on the full corpus, regardless of the 'session' tag."""
    full = full.copy()
    local = to_session_time(full.reset_index(), "Europe/London")
    full["local_time"] = local.dt.time.values
    full["local_date"] = local.dt.date.values

    # Restrict to a reasonable London-day window (06:00-20:00 local) so a lull/afternoon pairing
    # is only formed from bars genuinely within the same London trading day.
    day_mask = (full["local_time"] >= pd.Timestamp("06:00").time()) & (full["local_time"] <= pd.Timestamp("20:00").time())
    day = full.loc[day_mask].copy()

    lull_mask = (day["local_time"] >= pd.Timestamp(LULL_START).time()) & \
                (day["local_time"] <= pd.Timestamp(LULL_END).time())
    afternoon_mask = day["local_time"] > pd.Timestamp(LULL_END).time()

    lull_hi = day.loc[lull_mask].groupby("local_date")["high"].max()
    lull_lo = day.loc[lull_mask].groupby("local_date")["low"].min()
    day["lull_hi"] = day["local_date"].map(lull_hi)
    day["lull_lo"] = day["local_date"].map(lull_lo)

    closes = day["close"].to_numpy()
    lhi, llo = day["lull_hi"].to_numpy(), day["lull_lo"].to_numpy()
    dates = day["local_date"].to_numpy()
    is_afternoon = afternoon_mask.to_numpy()

    broke_up_today, broke_down_today = set(), set()
    direction = np.zeros(len(day), dtype=int)
    for i in range(len(day)):
        if not is_afternoon[i] or np.isnan(lhi[i]):
            continue
        d = dates[i]
        if closes[i] > lhi[i] and d not in broke_up_today:
            direction[i] = 1
            broke_up_today.add(d)
        if closes[i] < llo[i] and d not in broke_down_today:
            direction[i] = -1
            broke_down_today.add(d)
    day["break_dir"] = direction
    return day


def run_block(full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = full[(full.index >= pd.Timestamp(start, tz="UTC")) & (full.index <= pd.Timestamp(end, tz="UTC"))]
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
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    labeled = build_labeled(full)

    run_block(labeled, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(labeled, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Tests the London lunch-lull breakout on XAU/USD -- a genuinely fresh time-of-day construction,")
    print("mirrors MNQ's own midday-lull breakout (v22.125-126) but built entirely fresh.")


if __name__ == "__main__":
    main()
