"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.204+)
-- a fresh MAGNITUDE (Question A) question using the already-owned CBOE
SKEW index data (`data/skew/skew_daily_2020_2025.csv`): does the SKEW
index's own LEVEL (not its day-over-day change, already tested in
v22.107, NULL) predict forward realized volatility in MNQ? SKEW measures
the relative price of deep out-of-the-money S&P 500 puts vs. at-the
-money options -- a "tail-risk pricing" gauge, genuinely distinct from
VIX/VXN's own general implied-volatility level (already used, e.g. in
the archived program's own GEX/VXN work) and from every already-tested
CHANGE-based construction.

Mechanism (Question A only -- no directional claim, RESEARCH_RULES.md Sec 6):
elevated SKEW reflects the options market's own genuine, real-time
pricing of tail risk -- plausibly a leading indicator of actually
elevated forward realized volatility, distinct from (and testable
alongside) VIX's own at-the-money volatility level.

Construction: daily frequency. SKEW's own level (1-business-day lagged,
causal), terciled within each block; target = MNQ's own forward 5-day
realized volatility (std of daily RTH returns over the following 5
trading days).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Split-sample discipline (Part I Sec 10) applied from the
first run: dev 2020-2022, validation 2023-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_difference
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth

SKEW_PATH = Path(__file__).resolve().parent.parent / "data" / "skew" / "skew_daily_2020_2025.csv"
FWD_DAYS = 5
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def load_skew_level() -> pd.Series:
    df = pd.read_csv(SKEW_PATH)
    df["date"] = pd.to_datetime(df["date"], utc=True).dt.tz_localize(None).dt.normalize()
    s = df.set_index("date")["skew_close"].dropna().sort_index()
    return s.shift(1)  # causal: yesterday's own close, no same-day lookahead


def build_daily_closes(rth: pd.DataFrame) -> pd.Series:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    closes = rth.groupby("trade_date")["close"].last()
    closes.index = pd.to_datetime(closes.index)
    return closes.sort_index()


def run_block(daily_close: pd.Series, skew_level: pd.Series, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    idx = daily_close.index
    skew_aligned = skew_level.reindex(idx, method="ffill")

    daily_ret = np.log(daily_close).diff()
    fwd_vol = daily_ret.rolling(FWD_DAYS).std().shift(-FWD_DAYS)

    block_mask = (idx >= pd.Timestamp(start)) & (idx <= pd.Timestamp(end))
    sub = pd.DataFrame({"skew": skew_aligned, "fwd_vol": fwd_vol}).loc[block_mask].dropna()

    threshold_lo = sub["skew"].quantile(1 / 3)
    threshold_hi = sub["skew"].quantile(2 / 3)
    low = sub[sub["skew"] <= threshold_lo]
    high = sub[sub["skew"] >= threshold_hi]
    print(f"  n days: {len(sub):,}, low-SKEW n={len(low):,}, high-SKEW n={len(high):,}")
    print(f"  low-SKEW mean fwd vol: {low['fwd_vol'].mean():.6f}")
    print(f"  high-SKEW mean fwd vol: {high['fwd_vol'].mean():.6f}")

    diff = block_bootstrap_difference(high["fwd_vol"].tolist(), low["fwd_vol"].tolist(),
                                       block_size_a=BLOCK_SIZE, block_size_b=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if diff.p_value < 0.05 else "not significant"
    lean = "HIGH SKEW -> LARGER fwd vol (confirms)" if diff.point_estimate > 0 else "HIGH SKEW -> SMALLER fwd vol"
    print(f"  diff (high - low): {diff.point_estimate:+.6f}, p={diff.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    daily_close = build_daily_closes(rth)
    skew_level = load_skew_level()

    run_block(daily_close, skew_level, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(daily_close, skew_level, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (Question A/magnitude only, not a formal hypothesis)")
    print("=" * 78)
    print("CBOE SKEW LEVEL (not change, v22.107) as a forward-volatility predictor -- Question A only.")


if __name__ == "__main__":
    main()
