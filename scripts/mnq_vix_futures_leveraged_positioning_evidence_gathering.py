"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v20.0+) --
tests whether Leveraged Money's own net positioning in VIX FUTURES (CFTC
code 1170E1, CBOE Futures Exchange) predicts MNQ's own forward weekly
return -- a genuinely distinct data TYPE from every other screen this
cycle: speculative positioning in volatility itself, not equity-index
futures positioning (COT screen, v20.4) or an options-market-derived
gamma/buying-pressure measure (GEX/DIX, v20.3/v20.5).

Context (Part VI, reasonable hypothesis / prior context only, NOT
evidence): the archived program's own `vix_futures_positioning_mnq_
evidence_gathering.py` (pre-v18, frozen ledger) ran a dev-block-only
(2020-2023) pass and deliberately held back 2024+ for a later validation
that was never formally pursued. This script is a genuinely new
Discovery-phase screen under the current active program, reusing only the
already-debugged, self-tested publish-lag/panel-construction logic
verbatim (Part II Sec II.8) -- computing this session's own standard
2020-2022/2023-2025 two-gate split openly from the start.

Mechanism, named loser (Part II Sec II.6): leveraged/speculative funds
systematically sell (go short) VIX futures for carry/yield during calm
periods -- a crowded "short volatility" trade. When realized volatility
rises, these positions face margin calls and forced buy-to-cover, which
itself further stresses risk-asset prices -- a reflexive feedback loop
(the documented analogue: the February 2018 "Volmageddon" episode, a
short-volatility unwind coinciding with a sharp equity-index drawdown).
Predicted sign: NEGATIVE -- more extreme net-short leveraged-fund VIX
futures positioning (a more crowded "sell volatility" trade) predicts a
WORSE (more negative) MNQ forward return, since an unwind is
disproportionately associated with sharp drawdowns, not equally-likely up
moves. An equity-index participant ignoring how crowded the short-vol
trade currently is (assuming volatility is a pure function of
macro/fundamental news) is the structurally exposed counterparty.

Data: `data/cftc_cot/vix_futures_leveraged_weekly.csv`, weekly since 2010
-- already owned, no new download. Explicitly labeled OHLC+options-adjacent
per Part I Sec 3.
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
from scipy import stats

from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

COT_PATH = Path(__file__).resolve().parent.parent / "data" / "cftc_cot" / "vix_futures_leveraged_weekly.csv"
FULL_START, FULL_END = date(2020, 1, 1), date(2025, 12, 31)
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"
PUBLISH_LAG_DAYS = 3
ROLL_WINDOW = 52


def next_monday_strictly_after(d: pd.Timestamp) -> pd.Timestamp:
    d2 = d + pd.Timedelta(days=PUBLISH_LAG_DAYS)
    days_ahead = (7 - d2.weekday()) % 7
    if days_ahead == 0:
        days_ahead = 7
    return d2 + pd.Timedelta(days=days_ahead)


def build_daily_closes(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trading_date"] = pd.to_datetime(rth["trading_date"])
    daily = rth.groupby("trading_date").agg(open=("open", "first"), close=("close", "last"))
    return daily.sort_index().reset_index()


def build_panel(cot: pd.DataFrame, daily: pd.DataFrame) -> pd.DataFrame:
    cot = cot.sort_values("report_date").reset_index(drop=True)
    cot["net_lev"] = cot["lev_long"] - cot["lev_short"]
    cot["net_lev_pct_oi"] = cot["net_lev"] / cot["open_interest"]
    cot["z"] = (
        cot["net_lev_pct_oi"] - cot["net_lev_pct_oi"].rolling(ROLL_WINDOW, min_periods=26).mean()
    ) / cot["net_lev_pct_oi"].rolling(ROLL_WINDOW, min_periods=26).std()
    cot = cot.dropna(subset=["z"]).reset_index(drop=True)
    cot["avail_monday"] = cot["report_date"].apply(next_monday_strictly_after)

    daily_dates = daily["trading_date"].tolist()
    rows = []
    for _, r in cot.iterrows():
        fut = [d for d in daily_dates if d >= r["avail_monday"]]
        if len(fut) < 6:
            continue
        if (fut[0] - r["avail_monday"]).days > 10:
            continue
        entry_idx = daily_dates.index(fut[0])
        if entry_idx + 4 >= len(daily_dates):
            continue
        entry_open = daily.iloc[entry_idx]["open"]
        exit_close = daily.iloc[entry_idx + 4]["close"]
        rows.append({
            "as_of_date": r["report_date"],
            "z": r["z"],
            "fwd_week_ret": np.log(exit_close / entry_open),
        })
    return pd.DataFrame(rows)


def run_block(panel: pd.DataFrame, start: str, end: str, label: str):
    sub = panel[(panel["as_of_date"] >= pd.Timestamp(start)) & (panel["as_of_date"] <= pd.Timestamp(end))]
    if len(sub) < 10:
        print(f"  {label}: too few obs (n={len(sub)}), skipping")
        return
    r, p = stats.pearsonr(sub["z"], sub["fwd_week_ret"])
    interp = "matches predicted NEGATIVE (crowded short-vol -> worse fwd return)" if r < 0 else "CONTRADICTS predicted sign"
    sig = "SIGNIFICANT" if p < 0.05 else "not significant"
    print(f"  {label} (unconditioned): n={len(sub)}  r={r:+.4f} [{interp}]  p={p:.4f} [{sig}]")

    # Asymmetric prediction check: the mechanism specifically predicts crowded SHORT (very negative
    # z), not crowded long, so the extreme-short-only subset is the mechanism's own sharper test.
    short_thresh = sub["z"].quantile(1 / 3)
    extreme_short = sub[sub["z"] <= short_thresh]
    if len(extreme_short) > 5:
        t2, p2 = stats.ttest_1samp(extreme_short["fwd_week_ret"], 0.0)
        sig2 = "SIGNIFICANT" if p2 < 0.05 else "not significant"
        print(f"  {label} (extreme-short-only, z<={short_thresh:.2f}): n={len(extreme_short)}  "
              f"mean_fwd_ret={extreme_short['fwd_week_ret'].mean():+.5f}  p={p2:.4f} [{sig2}] (predicted: mean < 0)")


def main():
    print("Loading MNQ RTH bars 2020-2025...")
    rth = build_rth_bars(FULL_START, FULL_END)
    daily = build_daily_closes(rth)

    print("Loading VIX futures (CFTC code 1170E1) Leveraged Money COT data...")
    cot = pd.read_csv(COT_PATH, parse_dates=["report_date"])

    panel = build_panel(cot, daily)
    print(f"  Total weekly observations (2020-2025): {len(panel)}")

    print(f"\n{'=' * 90}\nDEVELOPMENT ({DEV_START}..{DEV_END})\n{'=' * 90}")
    run_block(panel, DEV_START, DEV_END, "DEV")

    print(f"\n{'=' * 90}\nVALIDATION ({VAL_START}..{VAL_END})\n{'=' * 90}")
    run_block(panel, VAL_START, VAL_END, "VAL")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("OHLC+options-adjacent (VIX futures COT positioning) screen (Part I Sec 3). Split-sample")
    print("discipline (Part I Sec 10): only described as encouraging if BOTH blocks independently show")
    print("the SAME (predicted negative) sign and clear significance.")


if __name__ == "__main__":
    main()
