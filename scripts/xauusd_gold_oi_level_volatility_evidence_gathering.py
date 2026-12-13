"""XAU/USD track (Track B, RESEARCH_RULES.md v22.253+, owner-directed "continue
and never stop until you find something") -- gold futures open interest
LEVEL (not week-over-week change, v22.171, NULL) as a forward-realized
-volatility magnitude predictor. Distinct from the already-tested change
version: LEVEL captures the market's own standing participation/crowding,
not the pace of new positioning -- a genuinely different question.

Mechanism, named loser (Part II Sec II.6): an elevated OPEN INTEREST
LEVEL reflects a market with more standing positions to be actively
managed, hedged, or forced to unwind on any given trigger -- plausibly
predicting a persistently more volatile regime, distinct from the
change-based "surge of new capital" account already tested. A contrarian
/no-relationship account (OI level trends slowly with the broader market
cycle and may simply proxy for calendar time, not causally predictive)
is tested with equal seriousness.

Explicitly Question A (magnitude) ONLY -- no directional claim.

Reuses the already-extended gold COT data (`load_gold_cot`) and the
already-established XAU/USD daily-close/NY-session infrastructure
verbatim. New construction: causal OI level, publish-lag-adjusted
identically to v22.169-171, vs. forward-week realized volatility.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- not
a pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC
ledger, 1/60 used). Split-sample discipline: dev 2020-2022, validation
2023-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
from scipy import stats

from engine.xauusd_corpus import load_range
from xauusd_continuation_after_absorption_evidence_gathering import build_ny_session
from xauusd_gold_managed_money_cot_evidence_gathering import (
    build_daily_closes,
    load_gold_cot,
    next_monday_strictly_after,
)

DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"
FWD_DAYS = 5


def build_panel(cot: pd.DataFrame, daily_close: pd.Series) -> pd.DataFrame:
    cot = cot.sort_values("report_date").reset_index(drop=True)
    cot = cot.dropna(subset=["Open_Interest_All"]).reset_index(drop=True)
    cot["avail_monday"] = cot["report_date"].apply(next_monday_strictly_after)

    daily_dates = daily_close.index.tolist()
    daily_ret = np.log(daily_close).diff()
    rows = []
    for _, r in cot.iterrows():
        fut = [d for d in daily_dates if d >= r["avail_monday"]]
        if len(fut) < FWD_DAYS + 1:
            continue
        if (fut[0] - r["avail_monday"]).days > 10:
            continue
        entry_idx = daily_dates.index(fut[0])
        if entry_idx + FWD_DAYS >= len(daily_dates):
            continue
        window_rets = daily_ret.iloc[entry_idx + 1: entry_idx + 1 + FWD_DAYS]
        if window_rets.isna().any() or len(window_rets) < FWD_DAYS:
            continue
        fwd_vol = window_rets.std()
        rows.append({
            "as_of_date": r["report_date"],
            "oi_level": r["Open_Interest_All"],
            "fwd_vol": fwd_vol,
        })
    df = pd.DataFrame(rows)
    return df


def run_block(panel: pd.DataFrame, start: str, end: str, label: str):
    sub = panel[(panel["as_of_date"] >= pd.Timestamp(start)) & (panel["as_of_date"] <= pd.Timestamp(end))]
    print(f"\n  {label}: n={len(sub)}")
    if len(sub) < 10:
        print("    too few obs, skipping")
        return
    # OI level trends over time; z-score against a trailing 26-week (half-year) window,
    # causally shifted, to isolate relative crowding from a long-run secular trend.
    sub = sub.copy().sort_values("as_of_date")
    trailing_mean = sub["oi_level"].shift(1).rolling(26, min_periods=13).mean()
    trailing_std = sub["oi_level"].shift(1).rolling(26, min_periods=13).std()
    sub["oi_z"] = (sub["oi_level"] - trailing_mean) / trailing_std
    sub = sub.dropna(subset=["oi_z"])
    r, p = stats.pearsonr(sub["oi_z"], sub["fwd_vol"])
    sig = "SIGNIFICANT" if p < 0.05 else "not significant"
    lean = "CONFIRMS (elevated OI level -> elevated fwd vol)" if r > 0 else "CONTRADICTS"
    print(f"    n(after trailing-window warmup)={len(sub)}: OI_z vs fwd_vol: r={r:+.4f} [{lean}]  p={p:.4f} [{sig}]")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    ny = build_ny_session(full)
    daily_close = build_daily_closes(ny)

    print("Loading gold (COMEX, Disaggregated COT) Open Interest, 2010-2025...")
    cot = load_gold_cot()

    panel = build_panel(cot, daily_close)
    print(f"  Total usable weekly observations (2020-2025): {len(panel)}")

    print(f"\n{'=' * 90}\nGold futures OI LEVEL (trailing-relative) -> forward 5-day XAU/USD realized volatility\n{'=' * 90}")
    print("Question A (magnitude) ONLY -- no directional claim (Part I Sec 6).")
    run_block(panel, DEV_START, DEV_END, f"DEVELOPMENT ({DEV_START}..{DEV_END})")
    run_block(panel, VAL_START, VAL_END, f"VALIDATION ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Split-sample discipline: only described as encouraging if BOTH blocks independently show")
    print("the SAME sign and clear significance.")


if __name__ == "__main__":
    main()
