"""XAU/USD track (RESEARCH_RULES.md v22.170+) -- gold futures OPEN INTEREST
week-over-week change (CFTC Disaggregated COT report, COMEX GOLD) as a
predictor of XAU/USD's own forward realized volatility -- a genuinely
different question from the net-positioning DIRECTION tests just closed
(v22.169 Managed Money NULL, v22.170 Commercial NULL): this is about
PARTICIPATION/LIQUIDITY level, not directional conviction, and it is a
Question A (magnitude) claim, mirroring the already-decisively-validated
"activity clustering / near-critical" account (v22.1 intraday volume
Fano factor, v22.148 XAU/USD replication) but using a genuinely different,
weekly-frequency, futures-positioning-based proxy for participation
surge rather than an intraday tick/volume-based one.

Mechanism, named loser (Part II Sec II.6): a large week-over-week surge
in open interest reflects a genuine influx of new capital/participants
taking positions -- plausibly a period of active, still-unresolved
price discovery, predicting ELEVATED forward realized volatility as
those positions get actively managed, hedged, or unwound over the
following days. A contrarian/no-relationship account is tested with
equal seriousness: OI change could equally reflect stable rollover
activity uncorrelated with subsequent volatility.

Explicitly Question A (magnitude) ONLY -- makes no directional claim,
per Part I Sec 6's own standing discipline.

Reuses the already-extended gold COT data (`load_gold_cot`, both files
concatenated 2010-2025, built this session for v22.169) and the already
-established XAU/USD daily-close/NY-session infrastructure. New
construction: causal week-over-week % change in Open_Interest_All,
publish-lag-adjusted identically to v22.169/170, vs. forward-week
realized volatility (std of daily log returns over the following 5
trading days).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC
ledger, 1/60 used). Split-sample discipline (Part I Sec 10): dev
2020-2022, validation 2023-2025.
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
    cot["oi_pct_change"] = cot["Open_Interest_All"].pct_change()
    cot = cot.dropna(subset=["oi_pct_change"]).reset_index(drop=True)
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
            "oi_pct_change": r["oi_pct_change"],
            "fwd_vol": fwd_vol,
        })
    return pd.DataFrame(rows)


def run_block(panel: pd.DataFrame, start: str, end: str, label: str):
    sub = panel[(panel["as_of_date"] >= pd.Timestamp(start)) & (panel["as_of_date"] <= pd.Timestamp(end))]
    print(f"\n  {label}: n={len(sub)}")
    if len(sub) < 10:
        print("    too few obs, skipping")
        return
    r, p = stats.pearsonr(sub["oi_pct_change"].abs(), sub["fwd_vol"])
    sig = "SIGNIFICANT" if p < 0.05 else "not significant"
    lean = "CONFIRMS (OI surge -> elevated fwd vol)" if r > 0 else "CONTRADICTS"
    print(f"    |OI %chg| vs fwd_vol: r={r:+.4f} [{lean}]  p={p:.4f} [{sig}]")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    ny = build_ny_session(full)
    daily_close = build_daily_closes(ny)

    print("Loading gold (COMEX, Disaggregated COT) Open Interest, 2010-2025...")
    cot = load_gold_cot()

    panel = build_panel(cot, daily_close)
    print(f"  Total usable weekly observations (2020-2025): {len(panel)}")

    print(f"\n{'=' * 90}\nGold futures OI week-over-week |%change| -> forward 5-day XAU/USD realized volatility\n{'=' * 90}")
    print("Question A (magnitude) ONLY -- no directional claim (Part I Sec 6).")
    run_block(panel, DEV_START, DEV_END, f"DEVELOPMENT ({DEV_START}..{DEV_END})")
    run_block(panel, VAL_START, VAL_END, f"VALIDATION ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Split-sample discipline (Part I Sec 10): only described as encouraging if BOTH blocks")
    print("independently show the SAME sign and clear significance.")


if __name__ == "__main__":
    main()
