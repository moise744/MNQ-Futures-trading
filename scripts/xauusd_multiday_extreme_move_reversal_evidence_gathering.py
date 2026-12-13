"""XAU/USD track (RESEARCH_RULES.md v22.129+) -- the multi-day (3-day-window)
extreme-move reversal construction just tested on MNQ (v22.128,
MARGINAL but the largest gross magnitude this session found, then
v22.129's own sobering MAE/MFE correction: adverse excursion nearly as
large as favorable, no viable stop size), applied fresh to XAU/USD --
built independently, not assumed to transfer, per Part I Sec 2/22's own
cross-asset-independence requirement. Tests whether gold's own
different daily volatility dynamics produce a more favorable MAE/MFE
shape for the same underlying mechanism.

Construction: identical to the MNQ version. NY-session daily closes;
causal trailing 3-day cumulative return, z-scored against a trailing
60-day rolling std of the same series; top/bottom decile defines an
extreme event; forward 3-day and 5-day cumulative return signed onto
direction.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis. Split-sample discipline (Part I Sec 10)
applied from the first run: dev 2020-2022, validation 2023-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range
from mnq_multiday_extreme_move_reversal_evidence_gathering import (
    WINDOW_DAYS, ZSCORE_TRAILING_DAYS, EXTREME_DECILE, FORWARD_HORIZONS_DAYS, BLOCK_SIZE, build_signal,
)
from xauusd_continuation_after_absorption_evidence_gathering import build_ny_session

DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily_closes(ny: pd.DataFrame) -> pd.Series:
    closes = ny.groupby("trade_date")["close"].last()
    closes.index = pd.to_datetime(closes.index)
    return closes.sort_index()


def run_block(df: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block_mask = (df.index >= pd.Timestamp(start)) & (df.index <= pd.Timestamp(end))
    valid = df.loc[block_mask].dropna(subset=["z"])
    lo = valid["z"].quantile(EXTREME_DECILE)
    hi = valid["z"].quantile(1 - EXTREME_DECILE)
    events = valid[(valid["z"] <= lo) | (valid["z"] >= hi)].copy()
    events["direction"] = np.sign(events["z"])
    print(f"  n extreme 3-day moves: {len(events):,} ({(events['direction']==1).sum():,} up, "
          f"{(events['direction']==-1).sum():,} down)")

    log_close = np.log(df["close"])
    for h in FORWARD_HORIZONS_DAYS:
        fwd = log_close.shift(-h) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = sub_fwd * e["direction"]
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL"
        mean_price = df.loc[block_mask, "close"].mean()
        print(f"    horizon={h}d: n={len(signed):,}, mean={res.point_estimate:+.6f} "
              f"(~{res.point_estimate*mean_price:+.1f} price units), p={res.p_value:.4f} [{sig}] ({lean}-leaning)")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    ny = build_ny_session(full)
    daily_close = build_daily_closes(ny)
    signal = build_signal(daily_close)

    run_block(signal, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(signal, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests the multi-day extreme-move reversal on XAU/USD -- built fresh, not assumed to transfer")
    print("from MNQ's own MARGINAL (but MAE/MFE-unfavorable) result.")


if __name__ == "__main__":
    main()
