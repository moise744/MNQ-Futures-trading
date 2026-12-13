"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.106+) --
a genuinely fresh options/volatility-surface variable never tested in
this program: the CBOE SKEW index's own day-over-day change
(`data/skew/skew_daily_2020_2025.csv`, already owned, full 2020-2025
coverage, no gap). Distinct from every other options series already
tested (VIX/VXN level and term structure, GEX, DIX, VIX-futures
positioning) -- SKEW measures the RELATIVE price of deep out-of-the-
money S&P 500 puts vs. at-the-money options (perceived "tail"/crash-
hedging demand), not the general level of implied volatility.

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: (1) INFORMATION account -- a rising SKEW reflects genuine,
growing tail-risk hedging demand from informed participants, predicting
continued weakness (CONFIRMS); (2) NULL/NOISE account -- SKEW is
empirically well-documented (CBOE's own methodology papers, various
practitioner commentary) to spike around one-off event-driven hedging
(e.g. ahead of FOMC) that reverts without predicting anything, and high
SKEW readings have historically coincided with calm, not crash-prone,
markets -- a widely-discussed reason to expect no reliable directional
signal at this frequency (the staleness gate, Part II Sec II.7, applies
here in the "well-known non-signal" direction rather than the usual
"well-known signal already arbitraged" direction).

Construction: daily frequency, mirrors the already-established
real-yield/nominal-yield/dollar-index change-construction pattern.
SKEW's own day-over-day change (1-business-day lagged, conservative,
avoiding same-day lookahead) as predictor; MNQ's own forward 1/3/5-
trading-day RTH close-to-close return as target, signed onto the
change's own direction (a NEGATIVE signed mean = confirms the
information account; POSITIVE = contradicts it).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
2/60 used). Split-sample discipline (Part I Sec 10) applied from the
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

SKEW_PATH = Path(__file__).resolve().parent.parent / "data" / "skew" / "skew_daily_2020_2025.csv"
FORWARD_HORIZONS_DAYS = [1, 3, 5]
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def load_skew_change() -> pd.Series:
    df = pd.read_csv(SKEW_PATH)
    df["date"] = pd.to_datetime(df["date"], utc=True).dt.tz_localize(None).dt.normalize()
    s = df.set_index("date")["skew_close"].dropna().sort_index()
    change = s.diff()
    # Conservative 1-business-day lag: at MNQ's own RTH close on day D, only day D-1's own
    # printed SKEW change (D-2 -> D-1) is safely known-and-usable.
    return change.shift(1)


def build_daily_closes(rth: pd.DataFrame) -> pd.Series:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    closes = rth.groupby("trade_date")["close"].last()
    closes.index = pd.to_datetime(closes.index)
    return closes.sort_index()


def run_block(daily_close: pd.Series, skew_change: pd.Series, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    idx = daily_close.index
    sc_aligned = skew_change.reindex(idx, method="ffill")

    block_mask = (idx >= pd.Timestamp(start)) & (idx <= pd.Timestamp(end))
    for h in FORWARD_HORIZONS_DAYS:
        fwd = np.log(daily_close.shift(-h)) - np.log(daily_close)
        sub = pd.DataFrame({"sc": sc_aligned, "fwd": fwd}).loc[block_mask].dropna()
        sub = sub[sub["sc"] != 0]
        signed = (sub["fwd"] * np.sign(sub["sc"])).tolist()
        res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "CONTRADICTS information account" if res.point_estimate > 0 else "CONFIRMS information account"
        print(f"  horizon={h}d: n={len(signed):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    daily_close = build_daily_closes(rth)
    skew_change = load_skew_change()

    run_block(daily_close, skew_change, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(daily_close, skew_change, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests the CBOE SKEW index's own day-over-day change as a direct MNQ predictor, using")
    print("already-owned data, never used on this active program before.")


if __name__ == "__main__":
    main()
