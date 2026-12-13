"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.242+)

Track B (owner-directed 2026-09-08/09, standing "continue and never stop
until we found things" instruction): the week-over-week return
-persistence construction just tested on MNQ (v22.242, NULL) applied
fresh to XAU/USD -- built and parameterized independently, no assumption
the MNQ result transfers (Part I Sec 2/22's own cross-asset
-independence requirement). NY-session-only, matching this track's own
established weekly-construction convention (v22.71 Friday close-unwind).

Mechanism, named loser, both tested equally: CONTINUATION (a full
week's own realized direction reflects a genuine, still-unfolding
positioning shift persisting into the following week) vs. REVERSAL (a
full week's own move mean-reverts once the following week's own flow
normalizes).

Construction: NY-session-only. Each week's own full return (Monday's
own NY-session open through Friday's own NY-session close, skipping any
week missing a genuine Monday or Friday); target = the immediately
FOLLOWING week's own full NY-session return, signed onto the current
week's own direction.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- not
a pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC
ledger, 1/60 used). Split-sample discipline applied from the first run:
dev 2020-2022, validation 2023-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range
from xauusd_continuation_after_absorption_evidence_gathering import build_ny_session

BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_weekly_returns(ny: pd.DataFrame) -> pd.DataFrame:
    ny = ny.copy()
    daily_open = ny.groupby("trade_date")["open"].first()
    daily_close = ny.groupby("trade_date")["close"].last()
    daily_open.index = pd.to_datetime(daily_open.index)
    daily_close.index = pd.to_datetime(daily_close.index)
    dow = daily_open.index.dayofweek  # Monday=0 .. Friday=4

    monday_opens = daily_open[dow == 0]
    friday_closes = daily_close[dow == 4]
    friday_dates = sorted(friday_closes.index)

    rows = []
    for fri in friday_dates:
        week_start = fri - pd.Timedelta(days=4)
        mon_candidates = monday_opens[(monday_opens.index >= week_start) & (monday_opens.index <= fri)]
        if mon_candidates.empty:
            continue
        mon_open = mon_candidates.iloc[0]
        fri_close = friday_closes.loc[fri]
        week_ret = np.log(fri_close) - np.log(mon_open)
        rows.append({"friday": fri, "week_ret": week_ret})

    return pd.DataFrame(rows).set_index("friday").sort_index()


def run_block(weekly: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    weekly = weekly.copy()
    weekly["prior_ret"] = weekly["week_ret"].shift(1)
    block = weekly[(weekly.index >= pd.Timestamp(start)) & (weekly.index <= pd.Timestamp(end))].dropna(
        subset=["prior_ret", "week_ret"])
    print(f"  n weeks: {len(block):,}")

    signed = (block["week_ret"] * np.sign(block["prior_ret"])).tolist()
    res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    lean = "continuation" if res.point_estimate > 0 else "reversal"
    print(f"  n={len(signed):>3} mean={res.point_estimate:+.6f} p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading XAU/USD 1-minute Dukascopy corpus...")
    full = load_range("2019-12-01", "2026-01-01")
    ny = build_ny_session(full)

    weekly = build_weekly_returns(ny)
    print(f"Total weeks in panel: {len(weekly):,}")

    run_block(weekly, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(weekly, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis)")
    print("=" * 90)
    print("Tests whether a full week's own realized NY-session return predicts the FOLLOWING week's")
    print("own return -- the MNQ version of this construction (v22.242) was NULL; built fresh here.")


if __name__ == "__main__":
    main()
