"""XAU/USD track (RESEARCH_RULES.md v22.143+) -- a genuinely fresh, independently-
motivated cross-commodity construction never tested in this program:
copper's own day-over-day change (already-owned data, `data/copper/
copper_daily_2020_2023.csv`) as a predictor of XAU/USD's own forward
return -- "Dr. Copper" is a classic industrial-demand/growth bellwether,
genuinely distinct from every prior XAU/USD predictor tested (real/
nominal yields, dollar index, SKEW, SPX drawdowns).

This candidate is being tested on its OWN independent merit ONLY, per
the owner's own standing instruction (2026-09-06) against portfolio-
level overfitting -- chosen for being a genuinely fresh, well-owned,
economically-motivated data source never yet tried, not because of any
existing candidate's own monthly P&L.

Disclosed coverage limitation: copper data covers 2020-2023 only -- a
narrower within-window split is used (dev 2020-2021, validation
2022-2023), matching the established VIX9D/SMH precedent.

Mechanism, named loser (Part II Sec II.6): a RISK-ON/SUBSTITUTION
account -- rising copper reflects strengthening industrial demand and
growth optimism, which typically coincides with reduced safe-haven
demand for gold (predicting a NEGATIVE relationship, copper up -> gold
down). A COMMODITY-SUPERCYCLE/INFLATION account is equally plausible
and tested with equal seriousness: both are real, inflation-sensitive
assets that can rise together during a genuine broad commodity
upswing or currency-debasement environment (predicting a POSITIVE
relationship).

Construction: daily frequency. Causal 1-day-lagged day-over-day change
in copper; XAU/USD's own forward 1/3/5-trading-day NY-session close-to-
close return, signed onto the copper change's own direction (a
POSITIVE signed mean = confirms commodity-supercycle account; NEGATIVE
= confirms risk-on/substitution account).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC
ledger, 1/60 used). Split-sample discipline (Part I Sec 10) applied
from the first run.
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

COPPER_PATH = Path(__file__).resolve().parent.parent / "data" / "copper" / "copper_daily_2020_2023.csv"
FORWARD_HORIZONS_DAYS = [1, 3, 5]
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2021-12-31"
VAL_START, VAL_END = "2022-01-01", "2023-12-31"


def load_copper_change() -> pd.Series:
    df = pd.read_csv(COPPER_PATH)
    df["date"] = pd.to_datetime(df["date"], utc=True).dt.tz_localize(None).dt.normalize()
    s = df.set_index("date")["copper_close"].dropna().sort_index()
    return s.diff().shift(1)  # conservative 1-day lag


def build_daily_closes(ny: pd.DataFrame) -> pd.Series:
    closes = ny.groupby("trade_date")["close"].last()
    closes.index = pd.to_datetime(closes.index)
    return closes.sort_index()


def run_block(daily_close: pd.Series, copper_change: pd.Series, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    idx = daily_close.index
    cc_aligned = copper_change.reindex(idx, method="ffill")
    block_mask = (idx >= pd.Timestamp(start)) & (idx <= pd.Timestamp(end))

    for h in FORWARD_HORIZONS_DAYS:
        fwd = np.log(daily_close.shift(-h)) - np.log(daily_close)
        sub = pd.DataFrame({"cc": cc_aligned, "fwd": fwd}).loc[block_mask].dropna()
        sub = sub[sub["cc"] != 0]
        signed = (sub["fwd"] * np.sign(sub["cc"])).tolist()
        res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "CONFIRMS commodity-supercycle" if res.point_estimate > 0 else "CONFIRMS risk-on/substitution"
        print(f"  horizon={h}d: n={len(signed):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2023)...")
    full = load_range("2020-01-01", "2023-12-31")
    ny = build_ny_session(full)
    daily_close = build_daily_closes(ny)
    copper_change = load_copper_change()

    run_block(daily_close, copper_change, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(daily_close, copper_change, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests copper's own day-over-day change as a direct XAU/USD predictor, genuinely fresh, never")
    print("tried before -- 'Dr. Copper' growth bellwether vs. gold's own safe-haven role.")


if __name__ == "__main__":
    main()
