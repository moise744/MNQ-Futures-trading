"""XAU/USD track (RESEARCH_RULES.md v22.89+) -- a genuinely fresh, fundamentally-
grounded conditioning variable never tested on this active program's own
track: the day-over-day change in the trade-weighted US Dollar Index
(FRED DTWEXBGS, broad index) -- already-owned data. Gold's own price is
denominated in USD, so dollar strength/weakness has one of the most
direct, mechanical relationships to gold's own price of any macro
variable tested in this program -- arguably more direct than the real-
yield channel just tested (v22.87-89, mixed/null results).

Mechanism, named loser (Part II Sec II.6): a MECHANICAL/INVERSE account
-- dollar strength makes USD-denominated gold mechanically more
expensive in other currencies, reducing non-USD demand and pressuring
price; dollar weakness eases that constraint. A contrarian/already-
priced-in account tested with equal seriousness -- per the staleness
gate (Part II Sec II.7), the gold/dollar inverse relationship is widely
known and could already be efficiently priced at the daily-change
frequency tested here.

Construction: identical framing to the real-yield screens (v22.87-89) --
DTWEXBGS's own 1-day-lagged day-over-day change vs. XAU/USD's own
forward 1/3/5-trading-day (NY-session) close-to-close return, signed
onto the NEGATIVE of the dollar-index change's own direction (so a
positive result = confirms the inverse account).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC
ledger, 0/60 used). Split-sample discipline (Part I Sec 10): dev
2020-2022, validation 2023-2025.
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
from xauusd_real_yield_change_direction_evidence_gathering import build_daily_closes

DXY_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "fred_dtwexbgs.csv"
FORWARD_HORIZONS_DAYS = [1, 3, 5]
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def load_dollar_change() -> pd.Series:
    df = pd.read_csv(DXY_PATH, parse_dates=["observation_date"])
    df = df.set_index("observation_date")["DTWEXBGS"].dropna().sort_index()
    change = df.diff()
    return change.shift(1)


def run_block(daily_close: pd.Series, dxy_change: pd.Series, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    idx = daily_close.index
    dc_aligned = dxy_change.reindex(idx, method="ffill")

    block_mask = (idx >= pd.Timestamp(start)) & (idx <= pd.Timestamp(end))
    for h in FORWARD_HORIZONS_DAYS:
        fwd = np.log(daily_close.shift(-h)) - np.log(daily_close)
        sub = pd.DataFrame({"dc": dc_aligned, "fwd": fwd}).loc[block_mask].dropna()
        sub = sub[sub["dc"] != 0]
        # signed onto the NEGATIVE of dollar-index change: positive result = confirms inverse account
        signed = (sub["fwd"] * -np.sign(sub["dc"])).tolist()
        res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "CONFIRMS inverse dollar account" if res.point_estimate > 0 else "CONTRADICTS inverse dollar account"
        print(f"  horizon={h}d: n={len(signed):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    ny = build_ny_session(full)
    daily_close = build_daily_closes(ny)
    dxy_change = load_dollar_change()

    run_block(daily_close, dxy_change, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(daily_close, dxy_change, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests the mechanical/inverse gold-vs-dollar-index relationship, arguably more direct than the")
    print("real-yield channel already tested. Never before tested on this active program's own track.")


if __name__ == "__main__":
    main()
