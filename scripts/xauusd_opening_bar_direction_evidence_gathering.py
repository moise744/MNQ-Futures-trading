"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.256+)

Track B (owner-directed, standing fully autonomous "continue and never
stop until you find something" instruction, 2026-09-09): the MNQ opening
-bar-direction construction just tested (v22.256, MARGINAL: real dev
effect that fades in validation) applied fresh to XAU/USD -- built and
parameterized independently, no assumption of transfer (Part I Sec 2/22).
Uses the London-session open specifically (07:00 London local, the most
directly comparable "primary session open" for gold to MNQ's own RTH
open, per this program's own established convention that London is
gold's own historical primary trading hub).

Mechanism, named loser, same as the MNQ version: CONTINUATION (the first
minute reflects the immediate resolution of overnight order imbalance
meeting the session's own deepest liquidity for the first time) vs.
REVERSAL (the very first print is disproportionately driven by stop
-running/order-imbalance noise specific to the open).

Construction: London-session-only. Direction = sign(close-open) of the
first London-session bar each day; target = the remainder-of-London
-session return, signed onto that direction.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- not
a pre-registered hypothesis, no variant budget consumed. Split-sample
discipline applied from the first run: dev 2020-2022, validation 2023
-2025.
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

BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily_panel(full: pd.DataFrame) -> pd.DataFrame:
    full = full.copy()
    full["session"] = session_label(full["timestamp"])
    full["utc_date"] = full["timestamp"].dt.date
    london = full[full["session"] == "london"].sort_values("timestamp").reset_index(drop=True)
    london["minutes_since_open"] = london.groupby("utc_date").cumcount()

    first_bar = london[london["minutes_since_open"] == 0].set_index("utc_date")
    session_close = london.groupby("utc_date")["close"].last()

    daily = pd.DataFrame({
        "first_bar_open": first_bar["open"], "first_bar_close": first_bar["close"],
        "session_close": session_close,
    }).dropna()
    daily.index = pd.to_datetime(daily.index)
    daily = daily.sort_index()
    daily["direction"] = np.sign(daily["first_bar_close"] - daily["first_bar_open"])
    daily["remainder_ret"] = np.log(daily["session_close"]) - np.log(daily["first_bar_close"])
    return daily


def run_block(daily: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = daily[(daily.index >= pd.Timestamp(start)) & (daily.index <= pd.Timestamp(end))]
    events = block[block["direction"] != 0]
    print(f"  n days: {len(events):,} ({(events['direction']==1).sum():,} up-open, "
          f"{(events['direction']==-1).sum():,} down-open)")

    signed = (events["remainder_ret"] * events["direction"]).tolist()
    res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL"
    print(f"    remainder-of-session return: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
          f"p={res.p_value:.4f} [{sig}] ({lean}-leaning)")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")

    daily = build_daily_panel(full)
    print(f"Total trading days in panel: {len(daily):,}")

    run_block(daily, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(daily, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis)")
    print("=" * 90)
    print("Tests the opening-bar-direction construction just tried on MNQ (v22.256, MARGINAL),")
    print("fresh on XAU/USD's own London session -- built independently, no assumed transfer.")


if __name__ == "__main__":
    main()
