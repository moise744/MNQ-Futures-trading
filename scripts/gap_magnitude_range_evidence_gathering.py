"""Discovery-phase evidence-gathering: overnight gap MAGNITUDE (not
direction -- distinct from every already-tested gap-direction candidate
this session) predicting same-day intraday range. Genuinely new to this
project (confirmed via grep). Own-data-only, no external fetch.

Mechanism (0.6): volatility clustering (well-documented, GARCH-family) --
a large overnight gap reflects significant new information arriving while
the market was closed; that information needs to be digested through
active trading, which should widen the day's realized range beyond a
typical day. This is a volatility-REGIME claim (does the day trade bigger),
distinct from every already-tested gap-DIRECTION claim (does price continue
or reverse) -- e.g. distinct from the closed overnight-reversal and
weekend-gap candidates, which tested direction/return, not range/
magnitude. Named loser: participants sizing positions or setting targets
without accounting for a pre-market signal (the gap itself) that predicts
how much room the day is likely to have.

Genuinely multi-timeframe in spirit (0.16, owner-directed): the gap forms
overnight/pre-market (higher-timeframe context, known before the cash open)
and the claim concerns the INTRADAY session's own range -- if real, this
would directly inform an intraday execution decision (e.g., wider profit
targets/stops on large-gap days).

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

CASH_OPEN = time(9, 30)
CASH_CLOSE = time(16, 0)
N_BOOTSTRAP = 5000


def build_ny_frame(df: pd.DataFrame) -> pd.DataFrame:
    ny_index = df.index.tz_convert("America/New_York")
    out = df.copy()
    out["ny_time"] = ny_index.time
    out["ny_date"] = ny_index.date
    return out


def main():
    print("Loading MNQ 1-minute continuous front-month series, 2020-2023...")
    df = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    frame = build_ny_frame(df)

    rows = []
    prev_close = None
    for ny_date, day_df in frame.groupby("ny_date"):
        session = day_df[(day_df["ny_time"] >= CASH_OPEN) & (day_df["ny_time"] <= CASH_CLOSE)]
        if len(session) == 0:
            continue
        open_px = session["close"].iloc[0]
        day_high = session["high"].max()
        day_low = session["low"].min()
        close_px = session["close"].iloc[-1]
        if prev_close is not None:
            rows.append({
                "date": ny_date,
                "gap_abs": abs(open_px - prev_close),
                "day_range": day_high - day_low,
            })
        prev_close = close_px

    days = pd.DataFrame(rows).sort_values("date").reset_index(drop=True)
    print(f"  {len(days)} usable trading days")
    print(f"  Gap magnitude: mean={days['gap_abs'].mean():.2f}, median={days['gap_abs'].median():.2f}")
    print(f"  Day range: mean={days['day_range'].mean():.2f}, median={days['day_range'].median():.2f}")

    print("\n=== Check 1: does gap magnitude predict SAME-DAY range (the core volatility-clustering claim)? ===")
    res = block_bootstrap_correlation(days["gap_abs"].tolist(), days["day_range"].tolist(), block_size=5,
                                       n_bootstrap=N_BOOTSTRAP, seed=0)
    print(f"  n={len(days)}, r={res.point_estimate:+.4f}, p={res.p_value:.4f}, "
          f"CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}]")

    print("\n=== Check 2: extreme-gap days only (top decile), same-day range vs. baseline ===")
    threshold = days["gap_abs"].quantile(0.90)
    extreme = days[days["gap_abs"] >= threshold]
    res_extreme = block_bootstrap_mean(extreme["day_range"].tolist(), block_size=5, n_bootstrap=N_BOOTSTRAP, seed=0)
    baseline = days["day_range"].mean()
    print(f"  n={len(extreme)}, mean range={res_extreme.point_estimate:.2f} (baseline={baseline:.2f}), "
          f"p={res_extreme.p_value:.4f}")

    print("\n=== Check 3: does the effect (if any) generalize NEXT day too, or is it same-day only? ===")
    days["next_day_range"] = days["day_range"].shift(-1)
    sub = days.dropna(subset=["next_day_range"])
    res_next = block_bootstrap_correlation(sub["gap_abs"].tolist(), sub["next_day_range"].tolist(), block_size=5,
                                            n_bootstrap=N_BOOTSTRAP, seed=0)
    print(f"  n={len(sub)}, r={res_next.point_estimate:+.4f}, p={res_next.p_value:.4f}")

    print("\n=== Check 4: regime breakdown by year, Check 1's same-day relationship ===")
    days2 = days.copy()
    days2["year"] = pd.to_datetime(days2["date"]).dt.year
    for yr, sub_y in days2.groupby("year"):
        if len(sub_y) < 30:
            continue
        r, p = stats.pearsonr(sub_y["gap_abs"], sub_y["day_range"])
        print(f"  {yr}: n={len(sub_y)}, naive r={r:+.4f}, p={p:.4f}")

    print("\nAll checks are exploratory/descriptive (Discovery phase). No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
