"""Discovery-phase evidence-gathering: the "lunch effect" -- morning trend
(9:30-11:30 ET) resuming in the afternoon (13:30-16:00 ET) after a quiet
midday consolidation (11:30-13:30 ET), a real, specifically-named
practitioner/academic concept (QuantPedia has a dedicated article, "Lunch
Effect in the U.S. Stock Market Indices"; also referenced in this
project's own video-transcript corpus reading notes). Genuinely distinct
from the already-tested `LIQUIDITY_CONDITIONED_BREAKOUT_EVIDENCE_
GATHERING.md` candidate (which conditioned an ordinary breakout SIGNAL's
reliability on trading during the low-liquidity lunch window) -- this
tests whether the morning TREND resumes afternoon, conditional on lunch
being genuinely quiet (a consolidation, not a reversal).

Mechanism (0.6): lunch (roughly 11:30-13:30 ET) is documented as MNQ's
thinnest-liquidity window (already sanity-checked in the liquidity-
conditioned-breakout candidate: volume dips ~45% from the open). A quiet
lunch (low range relative to normal) reflects genuine consolidation rather
than a change of view -- once higher-liquidity afternoon participants
return, the prior (morning) trend should be more likely to resume. A
volatile/reversing lunch, by contrast, suggests the morning trend was
already breaking down. Named loser: participants who fade the morning
trend during the quiet lunch period without pricing in that thin-liquidity
consolidation is a weak signal of an actual reversal.

Data: MNQ 1-minute OHLCV, 2020-2023 development block, cash session
(09:30-16:00 ET). Not a pre-registered hypothesis test. Block-bootstrap
significance throughout. No decision rule. Not logged against the variant
budget (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

from datetime import date, time

import numpy as np
import pandas as pd
from scipy import stats

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation, block_bootstrap_mean

MORNING_START = time(9, 30)
MORNING_END = time(11, 30)
LUNCH_END = time(13, 30)
AFTERNOON_END = time(16, 0)
N_BOOTSTRAP = 5000


def main():
    print("Loading MNQ 1-minute continuous front-month series, 2020-2023...")
    df = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    ny_index = df.index.tz_convert("America/New_York")
    frame = pd.DataFrame({"close": df["close"].to_numpy(), "high": df["high"].to_numpy(),
                          "low": df["low"].to_numpy(), "ny_time": ny_index.time, "ny_date": ny_index.date},
                         index=df.index)

    rows = []
    for ny_date, day_df in frame.groupby("ny_date"):
        morning = day_df[(day_df["ny_time"] >= MORNING_START) & (day_df["ny_time"] < MORNING_END)]
        lunch = day_df[(day_df["ny_time"] >= MORNING_END) & (day_df["ny_time"] < LUNCH_END)]
        afternoon = day_df[(day_df["ny_time"] >= LUNCH_END) & (day_df["ny_time"] <= AFTERNOON_END)]
        if len(morning) == 0 or len(lunch) == 0 or len(afternoon) == 0:
            continue
        rows.append({
            "date": ny_date,
            "morning_ret": morning["close"].iloc[-1] - morning["close"].iloc[0],
            "lunch_range": lunch["high"].max() - lunch["low"].min(),
            "afternoon_ret": afternoon["close"].iloc[-1] - afternoon["close"].iloc[0],
        })
    days = pd.DataFrame(rows).sort_values("date").reset_index(drop=True)
    print(f"  {len(days)} usable trading days")
    print(f"  Lunch range: mean={days['lunch_range'].mean():.2f}, median={days['lunch_range'].median():.2f}")

    print("\n=== Check 1: does morning trend predict afternoon return UNCONDITIONALLY (the basic "
          "continuation claim)? ===")
    res_uncond = block_bootstrap_correlation(days["morning_ret"].tolist(), days["afternoon_ret"].tolist(),
                                              block_size=1, n_bootstrap=N_BOOTSTRAP, seed=0)
    print(f"  n={len(days)}, r={res_uncond.point_estimate:+.4f}, p={res_uncond.p_value:.4f}")

    print("\n=== Check 2: does the relationship STRENGTHEN when lunch is QUIET (bottom half of lunch_range)? "
          "-- the actual 'lunch effect' claim ===")
    median_range = days["lunch_range"].median()
    quiet = days[days["lunch_range"] <= median_range]
    volatile = days[days["lunch_range"] > median_range]
    res_quiet = block_bootstrap_correlation(quiet["morning_ret"].tolist(), quiet["afternoon_ret"].tolist(),
                                             block_size=1, n_bootstrap=N_BOOTSTRAP, seed=0)
    res_volatile = block_bootstrap_correlation(volatile["morning_ret"].tolist(), volatile["afternoon_ret"].tolist(),
                                                block_size=1, n_bootstrap=N_BOOTSTRAP, seed=0)
    print(f"  Quiet-lunch half: n={len(quiet)}, r={res_quiet.point_estimate:+.4f}, p={res_quiet.p_value:.4f}")
    print(f"  Volatile-lunch half: n={len(volatile)}, r={res_volatile.point_estimate:+.4f}, "
          f"p={res_volatile.p_value:.4f}")

    print("\n=== Check 3: economic significance -- trading rule (sign(morning_ret) trades afternoon_ret), "
          "quiet-lunch subset only ===")
    side = np.sign(quiet["morning_ret"])
    pnl = (side * quiet["afternoon_ret"]).to_numpy()
    pnl_valid = pnl[side != 0]
    res_pnl = block_bootstrap_mean(list(pnl_valid), block_size=1, n_bootstrap=N_BOOTSTRAP, seed=0)
    print(f"  n={res_pnl.n_observations}, mean P&L={res_pnl.point_estimate:+.3f}pt, p={res_pnl.p_value:.4f}")

    print("\n=== Check 4: regime breakdown by year, quiet-lunch subset ===")
    quiet2 = quiet.copy()
    quiet2["year"] = pd.to_datetime(quiet2["date"]).dt.year
    for yr, sub in quiet2.groupby("year"):
        if len(sub) < 30:
            continue
        r, p = stats.pearsonr(sub["morning_ret"], sub["afternoon_ret"])
        print(f"  {yr}: n={len(sub)}, naive r={r:+.4f}, p={p:.4f}")

    print("\nAll checks are exploratory/descriptive (Discovery phase). No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
