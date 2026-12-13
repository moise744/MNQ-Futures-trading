"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.239+)

Track B (owner-directed 2026-09-08/09, standing "continue" instruction
2026-09-09): a genuinely fresh, MNQ-specific, causal, real-time
-observable data channel never tested in this program -- the front-vs
-next-month MNQ FUTURES CALENDAR SPREAD (`data/mnq_calendar_spread_
2020_2023.csv`, daily close, MNQH0-MNQM0 style contract pairs, 2020-01
through 2023-12, no gap in coverage but the file itself does not extend
past 2023 -- disclosed narrower-window limitation, matching the already
-established precedent for other narrow-coverage series in this program
(VIX9D, SMH: dev 2020-2021 / validation 2022-2023).

Mechanism, named loser, both tested equally (deliberately agnostic on
the a-priori sign, since a defensible carry-cost-theory prediction would
require dividend/rate assumptions this environment cannot independently
verify): an abnormally large day-over-day SHIFT in the calendar spread
reflects a genuine change in relative positioning/demand between the
near-term (front) and deferred (next) contract -- CONTINUATION (the
shift reflects fresh, urgent front-month-specific information or
positioning that also moves the underlying) vs. MEAN-REVERSION (the
shift reflects a temporary curve-arbitrage dislocation that corrects,
uncorrelated with or opposed to the underlying's own subsequent
direction). The spread's raw LEVEL is not used directly (it trends
strongly with the macro rate/dividend-yield backdrop over 2020-2023 and
jumps mechanically at each of the 17 quarterly rollovers in the file --
using the level directly risks exactly the kind of macro-trend or roll
-jump confound this program's own methodology exists to catch). Instead,
this uses the raw day-over-day CHANGE in spread_close, computed only
between CONSECUTIVE observations of the SAME spread_symbol (i.e., never
across a roll -- the first observation of each new contract pair is
dropped, removing the roll-jump artifact entirely).

Construction: causal z-score of the same-symbol day-over-day spread
change against a trailing 20-observation window; top/bottom decile
defines an extreme-shift event; forward 1/3/5-trading-day MNQ return
(continuous front-month OHLCV) signed onto the spread change's own sign.
Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- not
a pre-registered hypothesis, no variant budget consumed. Split-sample
discipline applied from the first run, narrowed per the file's own
2020-2023-only coverage: dev 2020-2021, validation 2022-2023.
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

Z_WINDOW = 20
EXTREME_DECILE = 0.10
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2021-12-31"
VAL_START, VAL_END = "2022-01-01", "2023-12-31"
HORIZONS = [1, 3, 5]


def build_spread_panel() -> pd.DataFrame:
    df = pd.read_csv("data/mnq_calendar_spread_2020_2023.csv", parse_dates=["date_only"])
    df = df.sort_values("date_only").reset_index(drop=True)
    # day-over-day change only within the SAME contract pair -- never across a roll.
    df["prev_symbol"] = df["spread_symbol"].shift(1)
    df["prev_close"] = df["spread_close"].shift(1)
    df["spread_change"] = np.where(df["spread_symbol"] == df["prev_symbol"],
                                    df["spread_close"] - df["prev_close"], np.nan)
    df = df.dropna(subset=["spread_change"]).set_index("date_only")

    trailing_mean = df["spread_change"].shift(1).rolling(Z_WINDOW, min_periods=Z_WINDOW).mean()
    trailing_std = df["spread_change"].shift(1).rolling(Z_WINDOW, min_periods=Z_WINDOW).std()
    df["change_z"] = (df["spread_change"] - trailing_mean) / trailing_std
    return df.dropna(subset=["change_z"])[["spread_change", "change_z"]]


def build_daily_close(rth: pd.DataFrame) -> pd.Series:
    daily = rth.groupby(rth.index.tz_convert("America/New_York").date)["close"].last()
    daily.index = pd.to_datetime(daily.index)
    return daily.sort_index()


def run_block(panel: pd.DataFrame, daily_close: pd.Series, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = panel[(panel.index >= pd.Timestamp(start)) & (panel.index <= pd.Timestamp(end))]
    lo = block["change_z"].quantile(EXTREME_DECILE)
    hi = block["change_z"].quantile(1 - EXTREME_DECILE)
    extreme = block[(block["change_z"] <= lo) | (block["change_z"] >= hi)]
    print(f"  n days in block: {len(block):,}, extreme-shift events: {len(extreme):,}")

    close_dates = daily_close.index.to_numpy()
    close_vals = daily_close.to_numpy()

    for h in HORIZONS:
        signed_rets = []
        for event_date, row in extreme.iterrows():
            pos = np.searchsorted(close_dates, np.datetime64(event_date))
            if pos >= len(close_dates) or close_dates[pos] != np.datetime64(event_date):
                continue
            if pos + h >= len(close_dates):
                continue
            fwd_ret = np.log(close_vals[pos + h] / close_vals[pos])
            signed_rets.append(fwd_ret * np.sign(row["change_z"]))
        if len(signed_rets) < 10:
            print(f"  {h}d: too few events ({len(signed_rets)})")
            continue
        res = block_bootstrap_mean(signed_rets, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "continuation" if res.point_estimate > 0 else "mean-reversion"
        print(f"  {h}d: n={len(signed_rets):>3} mean={res.point_estimate:+.6f} p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading MNQ calendar-spread panel and continuous front-month OHLCV corpus...")
    panel = build_spread_panel()
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    daily_close = build_daily_close(rth)

    print(f"Spread panel: {len(panel):,} usable same-symbol daily changes, "
          f"{panel.index.min().date()} to {panel.index.max().date()}")

    run_block(panel, daily_close, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(panel, daily_close, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis)")
    print("=" * 90)
    print("Tests whether an abnormal day-over-day shift in the MNQ front-vs-next-month calendar")
    print("spread (never across a roll) predicts the underlying's own forward direction.")


if __name__ == "__main__":
    main()
