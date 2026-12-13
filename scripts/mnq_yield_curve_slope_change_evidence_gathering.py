"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.141+) --
a genuinely fresh construction never tested in this program: the yield
CURVE'S OWN SHAPE (10-year minus 3-month, TNX-IRX, the classic
recession-predictor "curve inversion" spread), as opposed to any single
rate's own level or change (DGS10, DGS2, DFII10 changes already tested,
all NULL/MARGINAL, v22.87-91) -- genuinely distinct, since curve slope
captures the RELATIVE positioning of short vs. long rates, a separate
economic signal (growth/recession expectations) from either rate's own
absolute level.

This candidate is being tested on its OWN independent merit ONLY, per
the owner's own standing instruction (2026-09-06) against portfolio-
level overfitting -- chosen because it is a genuinely fresh, well-known,
economically-motivated construction never yet tried, not because of any
existing candidate's own monthly P&L.

Disclosed coverage limitation: `data/yield_curve/irx_daily_2020_2023.csv`
and `tnx_daily_2020_2023.csv` cover 2020-2023 only (no 2024-2025) -- a
narrower within-window split is used (dev 2020-2021, validation
2022-2023), matching the already-established VIX9D/SMH precedent for a
data source with a similar gap.

Mechanism, named loser (Part II Sec II.6): a FLATTENING/INVERTING curve
(short rates rising relative to long, TNX-IRX falling) reflects
building recession-risk pricing by the bond market -- a genuine,
still-unfolding macro signal that could predict MNQ WEAKNESS with a
lag, as equity markets catch up to what bond markets are already
pricing (an INFORMATION-TRANSMISSION account). A CONTRARIAN/ALREADY-
PRICED-IN account (the curve's own signal is too well-known and too
slow-moving to carry incremental short-term information for equity
index futures) is tested with equal seriousness -- this is exactly the
kind of famous, widely-discussed macro relationship the staleness gate
(Part II Sec II.7) expects may carry no genuine incremental signal at
short/medium horizons.

Construction: daily frequency. Causal day-over-day change in TNX-IRX
(1-day lag, conservative); MNQ's own forward 1/3/5-trading-day RTH
close-to-close return, signed onto the change's own direction (a
POSITIVE signed mean = confirms the flattening-predicts-weakness
account, since a NEGATIVE curve-change is signed to predict a NEGATIVE
MNQ return in that account -- see code for the exact sign convention).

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

IRX_PATH = Path(__file__).resolve().parent.parent / "data" / "yield_curve" / "irx_daily_2020_2023.csv"
TNX_PATH = Path(__file__).resolve().parent.parent / "data" / "yield_curve" / "tnx_daily_2020_2023.csv"
FORWARD_HORIZONS_DAYS = [1, 3, 5]
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2021-12-31"
VAL_START, VAL_END = "2022-01-01", "2023-12-31"


def load_curve_change() -> pd.Series:
    irx = pd.read_csv(IRX_PATH)
    tnx = pd.read_csv(TNX_PATH)
    irx["date"] = pd.to_datetime(irx["date"], utc=True).dt.tz_localize(None).dt.normalize()
    tnx["date"] = pd.to_datetime(tnx["date"], utc=True).dt.tz_localize(None).dt.normalize()
    irx_s = irx.set_index("date")["irx_close"]
    tnx_s = tnx.set_index("date")["tnx_close"]
    curve = (tnx_s - irx_s).dropna().sort_index()
    change = curve.diff()
    return change.shift(1)  # conservative 1-day lag


def build_daily_closes(rth: pd.DataFrame) -> pd.Series:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    closes = rth.groupby("trade_date")["close"].last()
    closes.index = pd.to_datetime(closes.index)
    return closes.sort_index()


def run_block(daily_close: pd.Series, curve_change: pd.Series, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    idx = daily_close.index
    cc_aligned = curve_change.reindex(idx, method="ffill")
    block_mask = (idx >= pd.Timestamp(start)) & (idx <= pd.Timestamp(end))

    for h in FORWARD_HORIZONS_DAYS:
        fwd = np.log(daily_close.shift(-h)) - np.log(daily_close)
        sub = pd.DataFrame({"cc": cc_aligned, "fwd": fwd}).loc[block_mask].dropna()
        sub = sub[sub["cc"] != 0]
        signed = (sub["fwd"] * np.sign(sub["cc"])).tolist()
        res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "CONFIRMS info-transmission" if res.point_estimate > 0 else "CONTRADICTS info-transmission"
        print(f"  horizon={h}d: n={len(signed):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    daily_close = build_daily_closes(rth)
    curve_change = load_curve_change()

    run_block(daily_close, curve_change, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(daily_close, curve_change, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests the yield curve's own SHAPE (TNX-IRX slope change) as a direct MNQ predictor, genuinely")
    print("distinct from any single rate's own level or change already tested.")


if __name__ == "__main__":
    main()
