"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.247+)

Track B (owner-directed 2026-09-08/09, standing "continue and never stop
until we found things" instruction): a genuinely fresh, already-owned
options/volatility-surface data source never before tested as a direct
DIRECTIONAL predictor under the current program -- the CBOE Gold
Volatility Index (GVZ, FRED GVZCLS), gold's own direct implied
-volatility gauge (`data/external_macro/fred_gvzcls.csv`, full 2008
-2026 coverage, no gap). Named generically in RESEARCH_RULES.md Sec 3/Part III's
own data-source list as an owned series, but never appears as its own
dedicated hypothesis screen in this program's own revision log --
genuinely untested here. Distinct from every other volatility-surface
series already tested on XAU/USD (spread-level->volatility magnitude,
v22.188-190; the activity-clustering classifier, v22.148) -- GVZ is a
genuine forward-looking OPTIONS-IMPLIED measure, not a realized-price
-based proxy.

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: RISING GVZ reflects rising options-hedging demand/fear
specifically in gold, plausibly coinciding with a strengthening safe
-haven bid (the classic "fear index" account, already used for VIX on
MNQ) -- CONFIRMS a positive GVZ-change/XAU-USD-return relationship. A
CONTRARIAN/already-priced-in account (implied-vol changes are
professionally, continuously monitored, the staleness gate's own
expectation) is disclosed with equal seriousness.

Construction: daily frequency, reuses the already-verified DFII10/HY
-credit-spread screens' own lag/reindex/signed-correlation pattern
verbatim. GVZCLS's own day-over-day change, using a 1-business-day
-lagged value (avoiding same-day lookahead); XAU/USD's own forward 1/3/5
-trading-day NY-session close-to-close return, signed onto the GVZ
change's own direction.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- not
a pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC
ledger, 1/60 used). Split-sample discipline applied from the first run:
dev 2020-2022, validation 2023-2025.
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

GVZ_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "fred_gvzcls.csv"
FORWARD_HORIZONS_DAYS = [1, 3, 5]
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def load_gvz_change() -> pd.Series:
    df = pd.read_csv(GVZ_PATH, parse_dates=["observation_date"])
    df = df.set_index("observation_date")["GVZCLS"].dropna().sort_index()
    change = df.diff()
    return change.shift(1)


def build_daily_closes(ny: pd.DataFrame) -> pd.Series:
    closes = ny.groupby("trade_date")["close"].last()
    closes.index = pd.to_datetime(closes.index)
    return closes.sort_index()


def run_block(daily_close: pd.Series, gvz_change: pd.Series, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    idx = daily_close.index
    gc_aligned = gvz_change.reindex(idx, method="ffill")

    block_mask = (idx >= pd.Timestamp(start)) & (idx <= pd.Timestamp(end))
    for h in FORWARD_HORIZONS_DAYS:
        fwd = np.log(daily_close.shift(-h)) - np.log(daily_close)
        sub = pd.DataFrame({"gc": gc_aligned, "fwd": fwd}).loc[block_mask].dropna()
        sub = sub[sub["gc"] != 0]
        signed = (sub["fwd"] * np.sign(sub["gc"])).tolist()
        res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "CONFIRMS fear-index account" if res.point_estimate > 0 else "CONTRADICTS fear-index account"
        print(f"  horizon={h}d: n={len(signed):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading XAU/USD Dukascopy corpus...")
    full = load_range("2019-12-01", "2026-01-01")
    ny = build_ny_session(full)
    daily_close = build_daily_closes(ny)
    gvz_change = load_gvz_change()

    run_block(daily_close, gvz_change, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(daily_close, gvz_change, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Tests GVZ (gold's own VIX) day-over-day change as a direct XAU/USD directional")
    print("predictor -- an already-owned series never before tested as its own dedicated screen.")


if __name__ == "__main__":
    main()
