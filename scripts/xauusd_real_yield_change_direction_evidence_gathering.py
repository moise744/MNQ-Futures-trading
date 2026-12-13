"""XAU/USD track (RESEARCH_RULES.md v22.88+) -- the real-yield (FRED DFII10)
day-over-day change construction just tested on MNQ (v22.87, MARGINAL),
applied to XAU/USD directly. Arguably an even MORE directly motivated
test here than on MNQ: gold is a zero-yielding asset, so the "rising
real yields raise the opportunity cost of holding a non-yielding store
of value" account is one of the single most widely-discussed real-yield
relationships in all of macro finance (more so, if anything, than the
growth-stock discount-rate account tested on MNQ). Built and tested
fresh for XAU/USD -- no assumption the MNQ result transfers (Part I
Sec 2/22).

Mechanism, named loser (Part II Sec II.6): rising real yields raise the
opportunity cost of holding non-yielding gold relative to real assets
that do yield (TIPS specifically), pressuring gold; falling real yields
ease it. A contrarian/already-priced-in account tested with equal
seriousness -- per the staleness gate, this exact relationship is
arguably THE most publicly-discussed gold-macro relationship, so a null
or non-replicating result would not be surprising despite (or because
of) its strong theoretical grounding.

Construction: identical to the MNQ version -- DFII10's own 1-day-lagged
day-over-day change vs. XAU/USD's own forward 1/3/5-trading-day
(NY-session) close-to-close return, signed onto the yield change's own
direction (negative = confirms the opportunity-cost account).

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

DFII10_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "fred_dfii10.csv"
FORWARD_HORIZONS_DAYS = [1, 3, 5]
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def load_yield_change() -> pd.Series:
    df = pd.read_csv(DFII10_PATH, parse_dates=["observation_date"])
    df = df.set_index("observation_date")["DFII10"].dropna().sort_index()
    change = df.diff()
    return change.shift(1)


def build_daily_closes(ny: pd.DataFrame) -> pd.Series:
    closes = ny.groupby("trade_date")["close"].last()
    closes.index = pd.to_datetime(closes.index)
    return closes.sort_index()


def run_block(daily_close: pd.Series, yield_change: pd.Series, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    idx = daily_close.index
    yc_aligned = yield_change.reindex(idx, method="ffill")

    block_mask = (idx >= pd.Timestamp(start)) & (idx <= pd.Timestamp(end))
    for h in FORWARD_HORIZONS_DAYS:
        fwd = np.log(daily_close.shift(-h)) - np.log(daily_close)
        sub = pd.DataFrame({"yc": yc_aligned, "fwd": fwd}).loc[block_mask].dropna()
        sub = sub[sub["yc"] != 0]
        signed = (sub["fwd"] * np.sign(sub["yc"])).tolist()
        res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "CONTRADICTS opportunity-cost account" if res.point_estimate > 0 else "CONFIRMS opportunity-cost account"
        print(f"  horizon={h}d: n={len(signed):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    ny = build_ny_session(full)
    daily_close = build_daily_closes(ny)
    yield_change = load_yield_change()

    run_block(daily_close, yield_change, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(daily_close, yield_change, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests the widely-discussed 'real yields vs. gold' opportunity-cost account directly on")
    print("XAU/USD -- built fresh, not assumed to transfer from MNQ's own v22.87 result.")


if __name__ == "__main__":
    main()
