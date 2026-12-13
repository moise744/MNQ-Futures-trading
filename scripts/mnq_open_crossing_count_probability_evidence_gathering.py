"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.385+)
-- Track B, first screen under the owner's own newly-refined objective
(v22.385): the primary output is CONDITIONAL DIRECTIONAL PROBABILITY
(P(up) vs. P(down)), its effect size, its year-by-year stability, and
its out-of-sample validation -- NOT a trading strategy. No thresholds,
entries, stops, or filters are engineered here; this is a pure
probability-measurement screen.

A genuinely fresh OHLC-derived condition, never tested in this program:
the number of times price CROSSES the day's own opening price during the
first 60 RTH minutes -- a "decisiveness" measure, distinct from every
prior first-hour construction (Initial Balance MIDPOINT-side bias,
v22.52, NULL; Initial Balance false breakout, v22.222, NULL; opening-bar
direction, v22.256, MARGINAL -- none count how many times price crosses
back and forth around the open itself).

Mechanism, both tested with equal seriousness (Part II Sec II.6, name the
loser): LOW crossing count (a decisive, one-directional first hour --
few participants disagree about direction) predicted to show
CONTINUATION of the first hour's own net direction into the remainder of
the session; HIGH crossing count (a genuinely contested, back-and-forth
first hour) predicted to show no reliable tendency either way (a
contrast/null case, not itself a reversal prediction) -- direction not
assumed in advance for either tercile.

Construction: RTH-only, pure OHLC. crossing_count = number of sign
changes in sign(bar_close - day_open) across the sequence of 1-minute
bars in the first 60 RTH minutes (09:30-10:29 ET); first_hour_bias =
sign(close of the 60th bar - day_open); target = sign of the remainder
-of-session return (10:30 ET close to RTH close). Terciled by crossing
count within each block. Primary output per cell: P(target direction
matches first_hour_bias), tested against a null of 0.5 via a moving
-block bootstrap on the binary match indicator (block_bootstrap_mean
with null_value=0.5) -- directly measuring the conditional directional
probability itself, not merely a mean-return significance test. Mean
signed return reported alongside as the effect-size context.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Split-sample discipline (Part I Sec 10): dev 2020-2022,
validation 2023-2025. MNQ_CAA1 entirely untouched -- this is a genuinely
NEW base mechanism, not a conditioning of an existing candidate, per the
v22.385 standing instruction to prioritize fresh mechanisms.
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

FIRST_HOUR_BARS = 60
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    rows = []
    for date, grp in rth.groupby("trade_date"):
        if len(grp) < FIRST_HOUR_BARS + 5:
            continue
        day_open = grp["open"].iloc[0]
        first_hour = grp.iloc[:FIRST_HOUR_BARS]
        rest = grp.iloc[FIRST_HOUR_BARS:]

        signs = np.sign(first_hour["close"].to_numpy() - day_open)
        signs_nonzero = signs[signs != 0]
        if len(signs_nonzero) < 2:
            continue
        crossing_count = int(np.sum(np.diff(signs_nonzero) != 0))

        first_hour_bias = np.sign(first_hour["close"].iloc[-1] - day_open)
        if first_hour_bias == 0:
            continue

        rest_ret = np.log(rest["close"].iloc[-1] / rest["open"].iloc[0])
        if rest_ret == 0:
            continue

        rows.append({
            "trade_date": pd.Timestamp(date), "crossing_count": crossing_count,
            "first_hour_bias": first_hour_bias, "rest_ret": rest_ret,
            "match": 1 if np.sign(rest_ret) == first_hour_bias else 0,
        })
    return pd.DataFrame(rows).set_index("trade_date").sort_index()


def run_block(daily: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = daily[(daily.index >= pd.Timestamp(start)) & (daily.index <= pd.Timestamp(end))]
    terciles = block["crossing_count"].quantile([1 / 3, 2 / 3])
    low = block[block["crossing_count"] <= terciles.iloc[0]]
    high = block[block["crossing_count"] > terciles.iloc[1]]
    print(f"  n total: {len(block):,}, LOW-crossing n={len(low):,}, HIGH-crossing n={len(high):,}")

    for name, sub in [("LOW-crossing (decisive first hour)", low), ("HIGH-crossing (contested first hour)", high)]:
        if len(sub) < 15:
            print(f"  {name}: too few obs, skipping")
            continue
        res = block_bootstrap_mean(sub["match"].tolist(), block_size=5, n_bootstrap=3000, seed=0, null_value=0.5)
        signed_ret = (sub["rest_ret"] * sub["first_hour_bias"]).tolist()
        ret_res = block_bootstrap_mean(signed_ret, block_size=5, n_bootstrap=3000, seed=0, null_value=0.0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"  {name}: n={len(sub):,}")
        print(f"    P(continuation)={res.point_estimate:.3f} [CI {res.ci_low:.3f},{res.ci_high:.3f}], "
              f"p(vs 0.5)={res.p_value:.4f} [{sig}]")
        print(f"    mean signed remainder-of-session return={ret_res.point_estimate:+.6f}, p={ret_res.p_value:.4f}")


def run_year_check(daily: pd.DataFrame, years: list[int]):
    print(f"\n{'=' * 90}\nYear-by-year: LOW-crossing tercile's own P(continuation)\n{'=' * 90}")
    for year in years:
        sub_all = daily[(daily.index >= pd.Timestamp(f"{year}-01-01")) & (daily.index <= pd.Timestamp(f"{year}-12-31"))]
        if len(sub_all) < 30:
            print(f"  {year}: too few obs, skipping")
            continue
        lo = sub_all["crossing_count"].quantile(1 / 3)
        low = sub_all[sub_all["crossing_count"] <= lo]
        if len(low) < 15:
            print(f"  {year}: too few LOW-crossing obs (n={len(low)}), skipping")
            continue
        res = block_bootstrap_mean(low["match"].tolist(), block_size=5, n_bootstrap=3000, seed=0, null_value=0.5)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"  {year}: n={len(low)}, P(continuation)={res.point_estimate:.3f}, p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building daily panel with first-hour open-crossing counts...")
    daily = build_daily(rth)
    print(f"Total usable trading days: {len(daily):,}")

    run_block(daily, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(daily, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")
    run_year_check(daily, [2020, 2021, 2022, 2023, 2024, 2025])

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Primary output: conditional directional probability (P(continuation) vs. 50%), effect size,")
    print("year-by-year stability, and dev/validation OOS result -- per the v22.385 refined objective.")
    print("No thresholds/entries/stops/filters engineered.")


if __name__ == "__main__":
    main()
