"""XAU/USD track (RESEARCH_RULES.md v22.70+) -- a genuinely fresh weekly-cycle
construction never tested on this track: does the week's own cumulative
trend REVERSE into Friday's own NY-session close, consistent with a
"weekend position-unwind" account (traders de-risking directional
exposure ahead of the weekend's own well-documented gap/thin-liquidity
risk, RESEARCH_RULES.md's own already-verified Saturday reopen gap)?

Genuinely distinct from every prior XAU/USD screen: the weekend-gap
family (MNQ's own v22.43) tests the GAP itself (Friday close to Sunday
reopen); this tests whether the WEEK'S OWN ACCUMULATED TREND (Monday
through Thursday) predicts a reversal specifically in Friday's own
final NY-session hour, a distinct, pre-weekend positioning mechanism,
not a post-weekend gap-fill mechanism.

Mechanism, named loser (Part II Sec II.6): traders carrying a
directional position accumulated over the week may reduce or square it
ahead of the weekend to avoid gap risk on the week's own final trading
session -- a mechanically REVERSING flow relative to the week's own
prevailing direction (the position being unwound), wrong-footing
traders who extrapolate the week's own trend into Friday's close.
Alternatively, genuine information driving the week's own trend could
simply continue into Friday's close with no special unwind effect --
both tested with equal seriousness.

Construction: NY-session-only. Week return = cumulative NY-session
return from Monday's own NY-session open through Thursday's own
NY-session close (skipping any week missing a genuine Monday or
Thursday, e.g. a holiday week). Target = Friday's own final 60 minutes
of the NY session, signed onto the week return's own direction (a
negative signed result = reversal/unwind; positive = continuation).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC
ledger, 0/60 used). Split-sample discipline (Part I Sec 10) applied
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
from xauusd_continuation_after_absorption_evidence_gathering import build_ny_session

BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_weekly_events(ny: pd.DataFrame) -> pd.DataFrame:
    ny = ny.copy()
    ny["dow"] = pd.to_datetime(ny["trade_date"]).dt.dayofweek  # Monday=0 .. Friday=4
    daily_open = ny.groupby("trade_date")["open"].first()
    daily_close = ny.groupby("trade_date")["close"].last()
    daily_open.index = pd.to_datetime(daily_open.index)
    daily_close.index = pd.to_datetime(daily_close.index)
    dow = daily_open.index.dayofweek

    monday_opens = daily_open[dow == 0]
    thursday_closes = daily_close[dow == 3]
    friday_dates = sorted(set(pd.to_datetime(ny.loc[ny["dow"] == 4, "trade_date"])))

    rows = []
    for fri in friday_dates:
        week_start = fri - pd.Timedelta(days=4)  # the Monday of that ISO week
        mon_candidates = monday_opens[(monday_opens.index >= week_start) & (monday_opens.index < fri)]
        thu_candidates = thursday_closes[(thursday_closes.index >= week_start) & (thursday_closes.index < fri)]
        if mon_candidates.empty or thu_candidates.empty:
            continue
        mon_open = mon_candidates.iloc[0]
        thu_close = thu_candidates.iloc[-1]
        week_ret = np.log(thu_close) - np.log(mon_open)

        fri_bars = ny[ny["trade_date"] == fri.date()]
        if len(fri_bars) < 60:
            continue
        last_hour = fri_bars.iloc[-60:]
        fri_last_hour_ret = np.log(last_hour["close"].iloc[-1]) - np.log(last_hour["open"].iloc[0])
        rows.append({"friday": fri, "week_ret": week_ret, "fri_last_hour_ret": fri_last_hour_ret})

    return pd.DataFrame(rows).set_index("friday")


def run_block(events: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = events[(events.index >= pd.Timestamp(start)) & (events.index <= pd.Timestamp(end))].dropna()
    week_dir = np.sign(block["week_ret"])
    valid = block[week_dir != 0]
    signed = (valid["fri_last_hour_ret"] * np.sign(valid["week_ret"])).tolist()
    print(f"  n Fridays: {len(signed):,}")
    res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL/UNWIND"
    print(f"  Friday last-hour return signed onto week's own trend: mean={res.point_estimate:+.6f}, "
          f"p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    ny = build_ny_session(full)
    events = build_weekly_events(ny)

    run_block(events, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(events, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests a 'weekend position-unwind' mechanism: does the week's own cumulative trend (Mon-Thu)")
    print("reverse into Friday's own final NY-session hour? Genuinely fresh weekly-cycle construction.")


if __name__ == "__main__":
    main()
