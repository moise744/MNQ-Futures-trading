"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.140+) --
a genuinely fresh, independently-motivated data source never tested in
this program: the AAII (American Association of Individual Investors)
weekly sentiment survey (`data/aaii_sentiment/sentiment_raw.xls`,
already owned, full coverage 1987-2026), a classic retail-sentiment
contrarian indicator never applied to MNQ before.

This candidate is being tested on its OWN independent merit ONLY, per
the owner's own standing instruction (2026-09-06) against portfolio-
level overfitting -- chosen because it is a genuinely fresh, well-known,
economically-motivated data source never yet tried on this program's
own active track, not because of any existing candidate's own monthly
P&L. Portfolio-fit, if any, is a strictly separate question asked only
after this candidate clears the ordinary two-gate/cost/MAE-MFE bar on
its own.

Mechanism, named loser (Part II Sec II.6): CONTRARIAN account -- AAII's
own retail-investor respondents are a classic "dumb money" proxy;
extreme BEARISH readings historically cluster near market bottoms
(capitulation, everyone already sold) and extreme BULLISH readings
cluster near tops (euphoria, everyone already bought) -- predicting a
reversal relative to the crowd's own stated position. A MOMENTUM/
INFORMATION account is tested with equal seriousness: retail sentiment
could instead reflect genuine, still-unfolding information the crowd is
correctly reading, favoring continuation in the crowd's own direction.
This is exactly the kind of well-known, decades-old survey the
staleness gate (Part II Sec II.7) expects may already be priced in or
carry no incremental signal by now.

Construction: weekly frequency. Bull-Bear spread = Bullish% - Bearish%,
top/bottom decile (of the FULL available history's own distribution,
1987-2026, consistent with AAII's own well-known long-run calibration)
defines an extreme reading; MNQ's own forward 1/2/4-week return
(nearest-Friday-or-earlier weekly close) signed onto the NEGATIVE of
the spread's own sign (a positive result = confirms contrarian; a
negative result = confirms momentum). A conservative 1-week lag is
applied to the AAII data (published Thursdays, reflecting sentiment
through the prior Tuesday) before use.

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
from mnq_multiday_extreme_move_reversal_evidence_gathering import build_daily_closes

AAII_PATH = Path(__file__).resolve().parent.parent / "data" / "aaii_sentiment" / "sentiment_raw.xls"
EXTREME_DECILE = 0.10
FORWARD_HORIZONS_WEEKS = [1, 2, 4]
BLOCK_SIZE = 4
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def load_aaii_spread() -> pd.Series:
    raw = pd.read_excel(AAII_PATH, sheet_name="SENTIMENT", header=None)
    cols = raw.iloc[3].tolist()
    df = raw.iloc[5:].copy()
    df.columns = cols
    df = df[["Date", "Bullish", "Bearish"]].dropna(subset=["Date"])
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df = df.dropna(subset=["Date", "Bullish", "Bearish"])
    spread = (df["Bullish"].astype(float) - df["Bearish"].astype(float))
    spread.index = df["Date"]
    spread = spread.sort_index()
    return spread.shift(1)  # conservative 1-week lag


def build_weekly_close(daily_close: pd.Series) -> pd.Series:
    weekly = daily_close.resample("W-FRI").last().dropna()
    return weekly


def run_block(weekly_close: pd.Series, aaii_spread: pd.Series, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    idx = weekly_close.index
    aaii_aligned = aaii_spread.reindex(idx, method="ffill")
    block_mask = (idx >= pd.Timestamp(start)) & (idx <= pd.Timestamp(end))
    valid = aaii_aligned.loc[block_mask].dropna()

    full_dist = aaii_spread.dropna()
    lo_thresh, hi_thresh = full_dist.quantile(EXTREME_DECILE), full_dist.quantile(1 - EXTREME_DECILE)
    events = valid[(valid <= lo_thresh) | (valid >= hi_thresh)]
    direction = np.sign(events)
    print(f"  n extreme-sentiment weeks: {len(events):,} (thresholds from full 1987-2026 history: "
          f"<= {lo_thresh:.3f} or >= {hi_thresh:.3f})")

    log_close = np.log(weekly_close)
    for h in FORWARD_HORIZONS_WEEKS:
        fwd = log_close.shift(-h) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        d = direction.reindex(sub_fwd.index)
        signed = sub_fwd * (-d)  # contrarian: fade the crowd's own extreme sentiment
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "CONTRARIAN (confirms)" if res.point_estimate > 0 else "MOMENTUM (confirms crowd)"
        print(f"    horizon={h}w: n={len(signed):,}, mean={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    daily_close = build_daily_closes(rth)
    weekly_close = build_weekly_close(daily_close)
    aaii_spread = load_aaii_spread()

    run_block(weekly_close, aaii_spread, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(weekly_close, aaii_spread, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests the AAII weekly sentiment survey's own contrarian account on MNQ for the first time,")
    print("on independent merit -- portfolio-fit not considered at this stage.")


if __name__ == "__main__":
    main()
