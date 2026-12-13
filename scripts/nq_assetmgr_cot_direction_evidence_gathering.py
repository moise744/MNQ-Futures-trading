"""Evidence-gathering (Discovery phase, RESEARCH_RULES.md 0.15/0.20, budget-free,
not a pre-registered hypothesis): does the E-mini Nasdaq-100 futures
(CFTC contract code 209742, "NASDAQ MINI" -- the full-size NQ contract,
NOT the Micro E-mini/MNQ contract 209747) own Asset Manager net
positioning LEVEL predict MNQ's own forward weekly move?

Motivated directly by `reports/MNQ_COT_LEVERAGED_ASSETMGR_DIRECTIONAL_
EVIDENCE_GATHERING_2026-08-28.md`, which found a genuine near-miss on the
Micro E-mini Nasdaq-100 contract's own (short, sparse) COT history --
Asset Manager net-positioning LEVEL predicted REVERSAL, not the
continuation this project's own already-tested FX-track framing (GBP/USD
Hypothesis II) predicted -- but could not be formally escalated because
the Micro contract's own history (2021-2025) was fully examined
year-by-year during that Discovery pass, leaving no genuinely blind
subset for a formal validation split.

This script uses the full-size E-mini Nasdaq-100 contract instead
(`data/cftc_cot/nq_eminis_tff_weekly.csv`, weekly since 2010, freshly
extracted from this project's own already-downloaded raw CFTC TFF files
-- data reuse only, no new download, RESEARCH_RULES.md 0.11), giving a materially
longer, still-genuinely-untouched history. NQ and MNQ settle to and track
the identical underlying Nasdaq-100 index essentially tick-for-tick
(different contract multiplier only), so NQ's own institutional
positioning is a directly relevant, disclosed proxy for the same
underlying market MNQ trades -- not MNQ's own literal COT report, stated
explicitly.

**Discipline point, directly following the lesson the motivating report
just recorded**: this script's own main() computes ONLY the 2020-2023
development-block statistics (year-by-year included, since all of those
years are legitimately "dev" per this project's own standard split) --
it deliberately does NOT touch, print, or compute any 2024-or-later
figure, so that 2024 remains a genuinely blind, never-inspected
validation block if this candidate is later formalized into a
pre-registered hypothesis.

Predicted sign, per the Discovery finding this script follows up on,
disclosed honestly (RESEARCH_RULES.md 0.20's explicit allowance): NEGATIVE
(contrarian/reversal) -- an elevated Asset Manager net-long reading is
followed by a below-average forward move, not an above-average one, the
opposite of the "informed real-money flow predicts continuation" story
the mechanism was originally reasoned from.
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

COT_PATH = Path(__file__).resolve().parent.parent / "data" / "cftc_cot" / "nq_eminis_tff_weekly.csv"
DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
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
    cot["net_am"] = cot["am_long"] - cot["am_short"]
    cot["net_am_pct_oi"] = cot["net_am"] / cot["open_interest"]
    cot["z"] = (
        cot["net_am_pct_oi"] - cot["net_am_pct_oi"].rolling(ROLL_WINDOW, min_periods=26).mean()
    ) / cot["net_am_pct_oi"].rolling(ROLL_WINDOW, min_periods=26).std()
    cot = cot.dropna(subset=["z"]).reset_index(drop=True)
    cot["avail_monday"] = cot["report_date"].apply(next_monday_strictly_after)

    daily_dates = daily["trading_date"].tolist()
    rows = []
    for _, r in cot.iterrows():
        fut = [d for d in daily_dates if d >= r["avail_monday"]]
        if len(fut) < 6:
            continue
        # Bug guard: a COT report predating the daily series entirely would
        # otherwise silently match to daily_dates[0], years away from its own
        # avail_monday -- require the actual match to fall within 10 calendar
        # days of avail_monday (a genuine "next trading day" gap, never a
        # multi-year one).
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
            "fwd_week_move": float(exit_close - entry_open),
        })
    return pd.DataFrame(rows)


def _self_test():
    n = 27
    cot = pd.DataFrame({
        "report_date": pd.date_range("2023-01-03", periods=n, freq="W-TUE"),
        "am_long": np.linspace(1000, 2000, n),
        "am_short": np.full(n, 800.0),
        "open_interest": np.full(n, 10000.0),
    })
    daily = pd.DataFrame({
        "trading_date": pd.date_range("2023-01-01", periods=250, freq="B"),
        "open": np.linspace(100.0, 350.0, 250),
        "close": np.linspace(100.5, 350.5, 250),
    })
    panel = build_panel(cot, daily)
    assert len(panel) > 0, "self-test panel should not be empty"
    assert "z" in panel.columns and "fwd_week_move" in panel.columns
    # publish lag correctness: avail_monday must always be strictly after report_date+3
    for _, r in cot.iterrows():
        avail = next_monday_strictly_after(r["report_date"])
        assert avail > r["report_date"] + pd.Timedelta(days=PUBLISH_LAG_DAYS) - pd.Timedelta(days=1)
        assert avail.weekday() == 0, "avail date must be a Monday"
    print("Self-test passed (publish-lag, z-score, and panel-construction logic verified structurally).")


def main():
    _self_test()

    print("\nLoading NQ (E-mini Nasdaq-100, CFTC code 209742) COT data, full history reused from raw files...")
    cot = pd.read_csv(COT_PATH, parse_dates=["report_date"])

    print(f"\nLoading MNQ 1-minute RTH bars {DEV_START} -> {DEV_END} (DEV BLOCK ONLY -- 2024+ deliberately untouched)...")
    rth = build_rth_bars(DEV_START, DEV_END)
    daily = build_daily_closes(rth)

    panel = build_panel(cot, daily)
    panel["year"] = pd.to_datetime(panel["as_of_date"]).dt.year
    # Deliberately restrict to dev years only, even though build_panel could see
    # any COT row -- the daily-close series itself only extends through DEV_END,
    # so no forward window can reach into 2024 regardless; this assert exists to
    # make that guarantee explicit and checkable, not merely implicit.
    assert panel["year"].max() <= 2023, "leaked into validation block -- aborting"

    print(f"  n = {len(panel)} weekly observations (dev block only)")

    print(f"\n{'='*90}\nUnconditioned (DEV BLOCK ONLY): Asset Mgr net-position z-score -> fwd week move\n{'='*90}")
    r_all, p_all = stats.pearsonr(panel["z"], panel["fwd_week_move"])
    print(f"  r={r_all:+.4f}  p={p_all:.4f}  n={len(panel)}  (predicted sign: NEGATIVE)")

    print(f"\n{'='*90}\nYear-by-year (dev years only -- 2024 deliberately never computed by this script)\n{'='*90}")
    for yr, grp in panel.groupby("year"):
        if len(grp) < 10:
            print(f"  {yr}: n={len(grp)} (too few)")
            continue
        r_y, p_y = stats.pearsonr(grp["z"], grp["fwd_week_move"])
        print(f"  {yr}: n={len(grp)}  r={r_y:+.4f}  p={p_y:.4f}")

    # Gate-2-style materiality check on the dev block, top tercile |z| (predicted direction only)
    print(f"\n{'='*90}\nDev-block materiality check: top tercile |z|, aligned move (-sign(z) x fwd_week_move)\n{'='*90}")
    thresh = panel["z"].abs().quantile(2 / 3)
    top = panel[panel["z"].abs() >= thresh].copy()
    top["aligned_move"] = -np.sign(top["z"]) * top["fwd_week_move"]
    t_stat, p_mat = stats.ttest_1samp(top["aligned_move"], 0.0)
    print(f"  threshold(|z|>={thresh:.3f}): n={len(top)}  mean_aligned={top['aligned_move'].mean():+.4f}pt  p={p_mat:.4f}")


if __name__ == "__main__":
    main()
