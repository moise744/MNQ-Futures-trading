"""Discovery-phase evidence-gathering: ICT "Judas Swing" concept, part of the
owner-requested ICT deep-dive. Verified via primary-source web research
before operationalizing (RESEARCH_RULES.md 0.15).

Claim: the initial price move at the start of a major session (commonly the
NY cash-equity open, 09:30 ET, the most mechanistically relevant session for
an equity-index product like MNQ) is a deceptive false move ("Judas Swing")
that traps breakout traders before reversing into the session's true
directional move.

This is the SPECIFIC, previously-flagged-but-never-executed candidate #147
("short-horizon reversal, surfaced during Hypothesis B") noted as still
open in `PHASE5_HYPOTHESIS_C_RESULTS.md` §4 -- Hypothesis C tested the
OPPOSITE claim (opening-range BREAKOUT CONTINUATION, falsified) using the
same 09:30-10:00 ET opening-range convention; this is not a re-litigation
of C (RESEARCH_RULES.md 0.22) but the genuinely different reversal mechanism C's own
closing note flagged as still lacking a developed mechanism -- the ICT
Judas Swing framing supplies exactly that.

Mechanism (RESEARCH_RULES.md 0.6 -- source material gives "manipulation to trap
breakout traders" as pattern language; an independent structural version is
developed here): the cash open concentrates order flow from participants
who could not act overnight (Hypothesis C's own stated premise, reused
here). If the FIRST wave of that flow is dominated by fast, reactive
participants (breakout algorithms, stop-triggered orders) rather than the
larger, slower institutional flow the open is genuinely concentrating,
the initial direction may not represent the dominant informed flow -- which
only shows up as the slower participants' orders continue arriving,
potentially in the opposite direction. Named loser: traders who chase the
FIRST few minutes' direction (the fast/reactive flow) before the larger,
slower flow has fully arrived.

Mechanism-timeframe check (0.16): session dynamics, minutes to hours --
1-minute OHLCV is directly appropriate, full 2020-2023 development block,
no MBO needed. Uses the exact same 09:30 ET open convention as Hypothesis C
for direct methodological consistency (RESEARCH_RULES.md 0.11).

Staleness gate (0.7): "fade the open" / "judas swing" is a well-known
retail concept; high prior. No independent academic validation found in
web research (checked explicitly).

Not a pre-registered hypothesis test. No decision rule. Not logged against
the variant budget (RESEARCH_RULES.md 0.20). Three initial-window widths (5/15/30
minutes) are tested together as a stated-in-advance robustness set, not
picked after seeing results -- if this clears initial screening, ONE
specification would need formal pre-registration before any validation
claim, per 0.7/0.19.
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd
from scipy import stats as scipy_stats

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean

INITIAL_WINDOWS_MIN = [5, 15, 30]
LATER_WINDOW_MIN = 180  # fixed absolute horizon from the open, consistent across all three initial windows
BLOCK_SIZE = 5  # ~1 trading week of daily observations, day-level data (not intraday-dense like G/L/O)
N_BOOTSTRAP = 5000


def main():
    print("Loading 1-minute continuous front-month series, 2020-2023 (development block)...")
    df = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    close = df["close"]
    close_et = close.copy()
    close_et.index = close_et.index.tz_convert("America/New_York")
    print(f"  {len(close_et):,} 1-minute bars, converted to America/New_York for session-time alignment")

    dates = sorted({ts.date() for ts in close_et.index})
    print(f"  {len(dates)} distinct calendar dates in the development block")

    rows = []
    for d in dates:
        day_bars = close_et[close_et.index.date == d]
        if day_bars.empty:
            continue
        open_candidates = day_bars.index[day_bars.index.time >= pd.Timestamp("09:30").time()]
        if len(open_candidates) == 0:
            continue
        open_ts = open_candidates[0]
        if open_ts.time() > pd.Timestamp("09:35").time():
            continue  # no bar close to the actual 09:30 open this day (holiday/early close/gap) -- skip, don't fabricate
        open_price = float(day_bars.loc[open_ts])

        row = {"date": d, "open_price": open_price}
        for w in INITIAL_WINDOWS_MIN:
            target_w = open_ts + pd.Timedelta(minutes=w)
            after_w = day_bars.index[day_bars.index >= target_w]
            row[f"px_{w}m"] = float(day_bars.loc[after_w[0]]) if len(after_w) else np.nan
        target_later = open_ts + pd.Timedelta(minutes=LATER_WINDOW_MIN)
        after_later = day_bars.index[day_bars.index >= target_later]
        row["px_later"] = float(day_bars.loc[after_later[0]]) if len(after_later) else np.nan
        rows.append(row)

    day_df = pd.DataFrame(rows).dropna()
    print(f"  {len(day_df)} usable trading days after requiring all windows present")

    print(f"\n=== Judas Swing check: does the initial {INITIAL_WINDOWS_MIN}-minute move at the 09:30 ET open "
          f"predict a REVERSAL (negative correlation) or CONTINUATION (positive) over the following "
          f"{LATER_WINDOW_MIN} minutes? ===")

    for w in INITIAL_WINDOWS_MIN:
        initial_move = day_df[f"px_{w}m"] - day_df["open_price"]
        later_move = day_df["px_later"] - day_df[f"px_{w}m"]

        r, p = scipy_stats.pearsonr(initial_move, later_move)
        print(f"\n  Initial window = {w}m:")
        print(f"    Correlation(initial_move, later_move): r={r:+.4f}, p={p:.4f} "
              f"({'REVERSAL (Judas Swing-consistent)' if r < 0 else 'CONTINUATION (opposite of claim)'})")

        nonzero = initial_move[initial_move != 0]
        later_nz = later_move.loc[nonzero.index]
        reversal_rate = (np.sign(later_nz) != np.sign(nonzero)).mean()
        print(f"    Reversal rate (later_move opposite sign to initial_move): {reversal_rate:.1%} "
              f"(50% = coin flip), n={len(nonzero)}")

        # Judas-Swing-implied trading rule: bet AGAINST the initial move,
        # entered at the initial window's close, measured to the fixed
        # later horizon -- the direct, tradeable version of the claim.
        side = -np.sign(initial_move)
        pnl = side * later_move
        pnl_valid = pnl[side != 0].to_numpy()
        res = block_bootstrap_mean(list(pnl_valid), block_size=BLOCK_SIZE, n_bootstrap=N_BOOTSTRAP, seed=0)
        print(f"    Judas-Swing-implied fade rule mean P&L: {res.point_estimate:+.2f}pts "
              f"CI=[{res.ci_low:+.2f},{res.ci_high:+.2f}] p={res.p_value:.3f} n={res.n_observations}")

    print("\nDiscovery-phase evidence-gathering only. No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
