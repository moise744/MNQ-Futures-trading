"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.86+) --
a genuinely fresh, fundamentally-grounded conditioning variable never
tested as a direct MNQ predictor in this program: the day-over-day
CHANGE in the 10-year TIPS-implied real yield (FRED DFII10) -- already
owned data (`data/external_macro/fred_dfii10.csv`), never used on this
active program's own MNQ track before (distinct from every options/
volatility-surface series already tested: GEX, DIX, VIX9D, VIX-futures
positioning, and distinct from the nominal-yield-adjacent credit-spread
series used only for the archived FX/gold program).

Mechanism, named loser (Part II Sec II.6): the widely-discussed "real
yields vs. growth stocks" discount-rate account -- a RISING real yield
mechanically raises the discount rate applied to long-duration growth
companies' own future cash flows (the Nasdaq-100/MNQ is long-duration-
growth-heavy relative to the broad market), pressuring valuations;
FALLING real yields ease that pressure. Widely cited as a driver of
2022's own equity selloff specifically. A CONTRARIAN/already-priced-in
account (yield changes are already efficiently incorporated by the time
MNQ can react) is tested with equal seriousness -- this is exactly the
kind of well-known, widely-discussed relationship the staleness gate
(Part II Sec II.7) warns is likely to already be arbitraged into prices.

Construction: daily frequency. DFII10's own day-over-day change (using a
1-business-day-lagged value, avoiding same-day lookahead, a
conservative choice given no confirmed real-time publish-time
verification was done for this series) as the predictor; MNQ's own
forward 1/3/5-trading-day RTH close-to-close return as the target,
signed onto the yield change's own direction (a NEGATIVE result =
confirms the discount-rate account; POSITIVE = contradicts it).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
1/60 used). Split-sample discipline (Part I Sec 10) applied from the
first run: dev 2020-2022, validation 2023-2025.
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

DFII10_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "fred_dfii10.csv"
FORWARD_HORIZONS_DAYS = [1, 3, 5]
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def load_yield_change() -> pd.Series:
    df = pd.read_csv(DFII10_PATH, parse_dates=["observation_date"])
    df = df.set_index("observation_date")["DFII10"].dropna().sort_index()
    change = df.diff()
    # Lag by 1 business day: at MNQ's own RTH close on day D, only day D-1's own printed
    # DFII10 change (D-2 -> D-1) is safely known-and-usable, a conservative choice.
    return change.shift(1)


def build_daily_closes(rth: pd.DataFrame) -> pd.Series:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    closes = rth.groupby("trade_date")["close"].last()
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
        lean = "CONTRADICTS discount-rate account" if res.point_estimate > 0 else "CONFIRMS discount-rate account"
        print(f"  horizon={h}d: n={len(signed):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    daily_close = build_daily_closes(rth)
    yield_change = load_yield_change()

    run_block(daily_close, yield_change, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(daily_close, yield_change, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests the 'real yields vs. growth stocks' discount-rate account directly on MNQ, using")
    print("already-owned FRED DFII10 data, never used as a direct predictor on this track before.")


if __name__ == "__main__":
    main()
