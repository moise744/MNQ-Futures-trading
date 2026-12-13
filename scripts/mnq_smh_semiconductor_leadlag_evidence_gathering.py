"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.114+) --
a genuinely fresh cross-asset construction never tested under this
active program: SMH (the semiconductor-sector ETF, already owned,
`data/smh/smh_daily_2020_2023.csv`) as a leading indicator for MNQ.
Distinct from the already-tested QQQE breadth-divergence screen
(v22.112, NULL, which isolates internal cap-weight vs. equal-weight
concentration) -- this tests a specific, well-known SECTOR (semis are a
canary-sector for broader tech/risk sentiment, given their own
cyclicality and heavy weight within the Nasdaq-100).

Disclosed coverage limitation: SMH data covers only 2020-2023 (no
2024-2025) -- a narrower within-window split is used (dev 2020-2021,
validation 2022-2023), matching the already-established VIX9D
precedent (v20.12) for a data source with a similar gap.

Mechanism, named loser (Part II Sec II.6): a LEAD-LAG account --
semiconductors, being highly cyclical and sensitive to global tech
capex/demand signals, may lead broader Nasdaq-100 sentiment by a few
days (semis outperforming = a bullish read-through for MNQ; semis
underperforming = a warning sign) -- both tested with equal seriousness
against a NO-RELATIONSHIP/already-priced-in account (this is a widely
discussed practitioner narrative, exactly the kind the staleness gate,
Part II Sec II.7, expects may carry no genuine incremental signal).

Construction: daily frequency. Causal trailing 5-day relative-strength
spread = cumulative log-return(SMH) minus cumulative log-return(MNQ)
over the trailing 5 trading days (both legs use only already-closed
daily bars); MNQ's own forward 1/3/5-trading-day RTH close-to-close
return as target, signed onto the spread's own direction (a POSITIVE
signed mean = confirms lead-lag/momentum spillover from semis).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
2/60 used). Split-sample discipline (Part I Sec 10) applied from the
first run.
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

SMH_PATH = Path(__file__).resolve().parent.parent / "data" / "smh" / "smh_daily_2020_2023.csv"
SPREAD_WINDOW_DAYS = 5
FORWARD_HORIZONS_DAYS = [1, 3, 5]
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2021-12-31"
VAL_START, VAL_END = "2022-01-01", "2023-12-31"


def build_daily_closes(rth: pd.DataFrame) -> pd.Series:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    closes = rth.groupby("trade_date")["close"].last()
    closes.index = pd.to_datetime(closes.index)
    return closes.sort_index()


def load_smh_close() -> pd.Series:
    df = pd.read_csv(SMH_PATH)
    df["date"] = pd.to_datetime(df["date"], utc=True).dt.tz_localize(None).dt.normalize()
    return df.set_index("date")["smh_close"].dropna().sort_index()


def build_spread(mnq_close: pd.Series, smh_close: pd.Series) -> pd.Series:
    idx = mnq_close.index.intersection(smh_close.index)
    mnq_ret = np.log(mnq_close.reindex(idx)).diff()
    smh_ret = np.log(smh_close.reindex(idx)).diff()
    spread = smh_ret - mnq_ret
    return spread.rolling(SPREAD_WINDOW_DAYS).sum()


def run_block(mnq_close: pd.Series, spread: pd.Series, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    idx = mnq_close.index
    spread_aligned = spread.reindex(idx)

    block_mask = (idx >= pd.Timestamp(start)) & (idx <= pd.Timestamp(end))
    for h in FORWARD_HORIZONS_DAYS:
        fwd = np.log(mnq_close.shift(-h)) - np.log(mnq_close)
        sub = pd.DataFrame({"spread": spread_aligned, "fwd": fwd}).loc[block_mask].dropna()
        sub = sub[sub["spread"] != 0]
        signed = (sub["fwd"] * np.sign(sub["spread"])).tolist()
        res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "CONFIRMS semis-lead account" if res.point_estimate > 0 else "CONTRADICTS semis-lead account"
        print(f"  horizon={h}d: n={len(signed):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    mnq_close = build_daily_closes(rth)
    smh_close = load_smh_close()
    spread = build_spread(mnq_close, smh_close)

    run_block(mnq_close, spread, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(mnq_close, spread, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests semiconductor (SMH) lead-lag as a predictor of MNQ's own forward return. Disclosed")
    print("coverage gap: SMH data covers 2020-2023 only, a narrower within-window split is used.")


if __name__ == "__main__":
    main()
