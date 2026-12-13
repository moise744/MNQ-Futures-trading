"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.111+) --
a genuinely fresh cross-asset construction never tested in this program:
MARKET BREADTH DIVERGENCE, using QQQE (the equal-weight NASDAQ-100 ETF,
already owned, `data/qqqe/qqqe_daily_full_history.csv`, full coverage
2012-2026) against MNQ's own cap-weighted NDX-tracking return.

Genuinely distinct from the already-tested MNQ-vs-SPX relative-strength
screen (v22.44, NULL) -- that compared NDX to the BROAD market; this
compares NDX's own cap-weighted return to its own equal-weight
counterpart, isolating INTERNAL breadth/concentration (mega-cap
leadership) rather than sector-vs-market rotation.

Mechanism, named loser (Part II Sec II.6): a widely-discussed "narrow
breadth" account -- when cap-weighted NDX persistently outperforms its
own equal-weight counterpart (a handful of mega-caps driving the index
while the median constituent lags), this is often cited by market
commentators as a fragility/concentration-risk warning, predicting
eventual mean-reversion/underperformance once the narrow leadership
falters (REVERSAL account). An equally plausible MOMENTUM/QUALITY
account holds that persistent mega-cap outperformance reflects genuine,
still-unfolding earnings/quality differentiation that continues
(CONTINUATION account) -- both tested with equal seriousness; this is
exactly the kind of well-known, widely-discussed market-commentary
relationship the staleness gate (Part II Sec II.7) warns is likely
already priced in, or to be pure narrative with no genuine predictive
content.

Construction: daily frequency. Causal trailing 5-day breadth spread =
cumulative log-return(MNQ) minus cumulative log-return(QQQE) over the
trailing 5 trading days (both legs use only already-closed daily bars,
fully known at the spread's own day of computation); MNQ's own forward
1/3/5-trading-day RTH close-to-close return as target, signed onto the
spread's own direction (a POSITIVE signed mean = confirms momentum;
NEGATIVE = confirms reversal/mean-reversion of narrow breadth).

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

QQQE_PATH = Path(__file__).resolve().parent.parent / "data" / "qqqe" / "qqqe_daily_full_history.csv"
BREADTH_WINDOW_DAYS = 5
FORWARD_HORIZONS_DAYS = [1, 3, 5]
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily_closes(rth: pd.DataFrame) -> pd.Series:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    closes = rth.groupby("trade_date")["close"].last()
    closes.index = pd.to_datetime(closes.index)
    return closes.sort_index()


def load_qqqe_close() -> pd.Series:
    df = pd.read_csv(QQQE_PATH, parse_dates=["date"])
    df["date"] = df["date"].dt.tz_localize(None)
    return df.set_index("date")["qqqe_close"].dropna().sort_index()


def build_breadth_spread(mnq_close: pd.Series, qqqe_close: pd.Series) -> pd.Series:
    idx = mnq_close.index.intersection(qqqe_close.index)
    mnq_ret = np.log(mnq_close.reindex(idx)).diff()
    qqqe_ret = np.log(qqqe_close.reindex(idx)).diff()
    spread = mnq_ret - qqqe_ret
    breadth = spread.rolling(BREADTH_WINDOW_DAYS).sum()
    return breadth  # fully known at close of the day it's indexed on -- causal for forward returns starting THAT close


def run_block(mnq_close: pd.Series, breadth: pd.Series, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    idx = mnq_close.index
    breadth_aligned = breadth.reindex(idx)

    block_mask = (idx >= pd.Timestamp(start)) & (idx <= pd.Timestamp(end))
    for h in FORWARD_HORIZONS_DAYS:
        fwd = np.log(mnq_close.shift(-h)) - np.log(mnq_close)
        sub = pd.DataFrame({"breadth": breadth_aligned, "fwd": fwd}).loc[block_mask].dropna()
        sub = sub[sub["breadth"] != 0]
        signed = (sub["fwd"] * np.sign(sub["breadth"])).tolist()
        res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "MOMENTUM (confirms narrow-leadership continuation)" if res.point_estimate > 0 else "REVERSAL (confirms narrow-breadth mean-reversion)"
        print(f"  horizon={h}d: n={len(signed):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    mnq_close = build_daily_closes(rth)
    qqqe_close = load_qqqe_close()
    breadth = build_breadth_spread(mnq_close, qqqe_close)

    run_block(mnq_close, breadth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(mnq_close, breadth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests the 'narrow breadth' market-commentary account directly on MNQ, using MNQ's own return")
    print("vs. QQQE (equal-weight NASDAQ-100) as the internal breadth/concentration measure.")


if __name__ == "__main__":
    main()
