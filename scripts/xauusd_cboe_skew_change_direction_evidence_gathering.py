"""XAU/USD track (RESEARCH_RULES.md v22.107+) -- the CBOE SKEW index day-over-day
change construction just tested on MNQ (v22.107, NULL), applied to
XAU/USD directly, built fresh per Part I Sec 2/22's own cross-asset-
independence requirement -- NOT assumed to transfer.

Distinct mechanism, named loser (Part II Sec II.6): SAFE-HAVEN FLOW
account -- a rising SKEW (growing equity-tail-risk/crash-hedging
demand) plausibly coincides with or precedes flight-to-safety flow into
gold, a genuinely different causal story from MNQ's own discount-rate/
equity-specific account (which does not apply to gold at all). A
NULL/NOISE account (SKEW spikes are largely event-driven and reverting,
per MNQ's own already-tested result) is tested with equal seriousness.

Construction: daily frequency, mirrors MNQ's own construction exactly
except the target series. SKEW's own day-over-day change (1-business-
day lagged) as predictor; XAU/USD's own forward 1/3/5-trading-day
NY-session close-to-close return as target, signed onto the change's
own direction (POSITIVE signed mean = confirms safe-haven account).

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
from xauusd_continuation_after_absorption_evidence_gathering import build_ny_session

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
    return change.shift(1)


def build_daily_closes(ny: pd.DataFrame) -> pd.Series:
    closes = ny.groupby("trade_date")["close"].last()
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
        lean = "CONFIRMS safe-haven account" if res.point_estimate > 0 else "CONTRADICTS safe-haven account"
        print(f"  horizon={h}d: n={len(signed):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    ny = build_ny_session(full)
    daily_close = build_daily_closes(ny)
    skew_change = load_skew_change()

    run_block(daily_close, skew_change, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(daily_close, skew_change, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests the CBOE SKEW index's own day-over-day change as a safe-haven-flow predictor of")
    print("XAU/USD direction -- built fresh, not assumed to transfer from MNQ's own already-NULL result.")


if __name__ == "__main__":
    main()
