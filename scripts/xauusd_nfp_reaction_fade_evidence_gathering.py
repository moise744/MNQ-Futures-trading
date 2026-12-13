"""XAU/USD track (RESEARCH_RULES.md v22.103+) -- designed specifically to serve
as a genuinely INDEPENDENT second formal trial on the XAU/USD-OHLC
ledger, per the owner's own explicit request to close the DSR gap for
XAUUSD_ARLB1 without modifying its own registered hypothesis. This is a
deliberately DIFFERENT mechanism family from ARLB1's own session-
liquidity-sweep account -- a scheduled-macro-event knee-jerk-reaction
fade, genuinely uncorrelated in its own causal story.

Mechanism, named loser (Part II Sec II.6): the monthly US Non-Farm
Payrolls release (8:30am ET) is one of the single most-watched scheduled
economic releases for gold specifically (via its own USD/rate-
expectations channel) -- the FIRST few minutes of price action
immediately following release often reflect algorithmic/knee-jerk
reaction on thin, panic-driven liquidity before more considered flow
arrives and partially reverses the initial overshoot. Traders who
chase the initial spike are the structurally likely losing
counterparty. A continuation account (the initial move reflects
genuine, still-unfolding repricing) is tested with equal seriousness.

Construction: NY-session-only. Pre-release reference price = the
8:29am ET bar's own close (final price before the 8:30 release).
Initial reaction = signed return from 8:29 close to 8:35 close (6
minutes, capturing the sharpest knee-jerk window). Forward test window
= 8:35 to 9:35 (60 minutes), signed onto the NEGATIVE of the initial
reaction's own direction (a positive result = confirms the fade
account).

Disclosed data-coverage limitation: the NFP release-date calendar
(`data/external_macro/nfp_release_dates.csv`) covers 2020-2024 only
(no 2025 data) -- a narrower validation window (2023-2024) is used
here, matching the identical, already-disclosed limitation from the
MNQ CPI/NFP gap screen (v22.46).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis YET (pre-registration, if warranted, is a
separate, explicit step). Split-sample discipline (Part I Sec 10)
applied from the first run: dev 2020-2022, validation 2023-2024.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range, to_session_time

NFP_DATES_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "nfp_release_dates.csv"
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2024-12-31"
BLOCK_SIZE = 5


def load_nfp_dates() -> list:
    df = pd.read_csv(NFP_DATES_PATH, parse_dates=["release_date"])
    return df["release_date"].dt.date.tolist()


def build_events(full: pd.DataFrame) -> pd.DataFrame:
    ny_local = to_session_time(full, "America/New_York")
    full = full.copy()
    full["ny_time"] = ny_local
    full["ny_date"] = ny_local.dt.date
    full["ny_hour"] = ny_local.dt.hour
    full["ny_minute"] = ny_local.dt.minute

    nfp_dates = set(load_nfp_dates())
    rows = []
    for d in sorted(nfp_dates):
        day_bars = full[full["ny_date"] == d]
        if len(day_bars) < 60:
            continue
        pre = day_bars[(day_bars["ny_hour"] == 8) & (day_bars["ny_minute"] == 29)]
        reaction = day_bars[(day_bars["ny_hour"] == 8) & (day_bars["ny_minute"] == 35)]
        target = day_bars[(day_bars["ny_hour"] == 9) & (day_bars["ny_minute"] == 35)]
        if len(pre) == 0 or len(reaction) == 0 or len(target) == 0:
            continue
        pre_close = pre["close"].iloc[0]
        reaction_close = reaction["close"].iloc[0]
        target_close = target["close"].iloc[0]
        initial_ret = np.log(reaction_close / pre_close)
        forward_ret = np.log(target_close / reaction_close)
        rows.append({"date": d, "initial_ret": initial_ret, "forward_ret": forward_ret})
    return pd.DataFrame(rows).set_index("date")


def run_block(events: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = events[(events.index >= pd.Timestamp(start).date()) & (events.index <= pd.Timestamp(end).date())]
    block = block[block["initial_ret"] != 0]
    signed = (block["forward_ret"] * -np.sign(block["initial_ret"])).tolist()
    print(f"  n NFP releases: {len(signed):,}")
    res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    lean = "CONFIRMS fade account" if res.point_estimate > 0 else "CONTRADICTS fade account (continuation)"
    print(f"  60-min forward return signed onto NEGATIVE of initial reaction: mean={res.point_estimate:+.6f}, "
          f"p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2024)...")
    full = load_range("2020-01-01", "2024-12-31")
    events = build_events(full)

    run_block(events, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(events, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END}, disclosed narrower window)")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not yet a formal hypothesis)")
    print("=" * 78)
    print("Tests whether XAU/USD's own initial knee-jerk reaction to the NFP release fades over the")
    print("following hour -- designed as a genuinely independent mechanism from XAUUSD_ARLB1's own.")


if __name__ == "__main__":
    main()
