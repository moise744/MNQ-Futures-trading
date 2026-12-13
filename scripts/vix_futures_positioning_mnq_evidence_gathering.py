"""Discovery-phase evidence-gathering (RESEARCH_RULES.md 0.15/0.20, budget-free,
NOT a pre-registered hypothesis): does Leveraged Money's own net
positioning in VIX FUTURES (CFTC contract code 1170E1, CBOE Futures
Exchange -- a genuinely new data TYPE for this project's MNQ track,
speculative positioning in volatility itself, not equity-index futures
positioning) predict MNQ's own forward return?

Genuinely distinct from every already-closed construction:
- H_XXXX (VIX INDEX level -> forward MNQ RTH range, SUPPORTED) uses the
  options market's own implied-volatility LEVEL. This uses VIX FUTURES
  POSITIONING -- how crowded a specific directional bet on volatility
  itself currently is, a structurally different data type (derivatives
  positioning, not an index level).
- H_VVVV/H_WWWW/this session's Leveraged-Money/Asset-Manager/Dealer checks
  on the Nasdaq-100 contracts (209742/209747) all use COT data for
  EQUITY-INDEX futures. This uses COT data for VIX FUTURES specifically.

Mechanism (RESEARCH_RULES.md 0.6): a real, well-documented market phenomenon --
leveraged/speculative funds systematically sell (go short) VIX futures for
carry/yield during calm periods, a crowded "short volatility" trade.  When
realized volatility rises, these positions face margin calls and forced
buy-to-cover, which itself further stresses risk-asset prices and can
spike volatility further -- a reflexive feedback loop (the closest
documented analogue: the February 2018 "Volmageddon" episode, where a
short-volatility unwind coincided with a sharp, fast equity-index
drawdown). Named loser: an equity-index participant who ignores how
crowded the short-volatility trade currently is, assuming index
volatility is a pure function of macro/fundamental news rather than also
being influenced by the unwind risk embedded in a crowded, leveraged
volatility short.

Predicted sign: NEGATIVE -- more extreme NET-SHORT leveraged-fund VIX
futures positioning (a more crowded "sell volatility" trade) predicts a
WORSE (more negative, i.e. higher crash-risk) MNQ forward return, since an
unwind of that positioning is disproportionately associated with sharp
equity drawdowns, not equally-likely up moves.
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
            "fwd_week_move": float(exit_close - entry_open),
        })
    return pd.DataFrame(rows)


def _self_test():
    n = 27
    cot = pd.DataFrame({
        "report_date": pd.date_range("2023-01-03", periods=n, freq="W-TUE"),
        "lev_long": np.full(n, 5000.0),
        "lev_short": np.linspace(8000, 12000, n),
        "open_interest": np.full(n, 400000.0),
    })
    daily = pd.DataFrame({
        "trading_date": pd.date_range("2022-06-01", periods=350, freq="B"),
        "open": np.linspace(100.0, 350.0, 350),
        "close": np.linspace(100.5, 350.5, 350),
    })
    panel = build_panel(cot, daily)
    assert len(panel) > 0, "self-test panel should not be empty"
    for _, r in cot.iterrows():
        avail = next_monday_strictly_after(r["report_date"])
        assert avail.weekday() == 0
        assert avail > r["report_date"] + pd.Timedelta(days=PUBLISH_LAG_DAYS) - pd.Timedelta(days=1)
    print("Self-test passed (publish-lag, z-score, and panel-construction logic verified structurally).")


def main():
    _self_test()

    print("\nLoading VIX futures (CFTC code 1170E1) COT data, full history reused from raw files...")
    cot = pd.read_csv(COT_PATH, parse_dates=["report_date"])

    print(f"\nLoading MNQ 1-minute RTH bars {DEV_START} -> {DEV_END} (DEV BLOCK ONLY -- 2024+ deliberately untouched)...")
    rth = build_rth_bars(DEV_START, DEV_END)
    daily = build_daily_closes(rth)

    panel = build_panel(cot, daily)
    panel["year"] = pd.to_datetime(panel["as_of_date"]).dt.year
    assert panel["year"].max() <= 2023, "leaked into validation block -- aborting"

    print(f"  n = {len(panel)} weekly observations (dev block only)")

    print(f"\n{'='*90}\nUnconditioned (DEV BLOCK ONLY): VIX futures Lev Money net-position z-score -> fwd week move\n{'='*90}")
    r_all, p_all = stats.pearsonr(panel["z"], panel["fwd_week_move"])
    print(f"  r={r_all:+.4f}  p={p_all:.4f}  n={len(panel)}  (predicted sign: NEGATIVE)")

    print(f"\n{'='*90}\nYear-by-year (dev years only)\n{'='*90}")
    for yr, grp in panel.groupby("year"):
        if len(grp) < 10:
            print(f"  {yr}: n={len(grp)} (too few)")
            continue
        r_y, p_y = stats.pearsonr(grp["z"], grp["fwd_week_move"])
        print(f"  {yr}: n={len(grp)}  r={r_y:+.4f}  p={p_y:.4f}")

    print(f"\n{'='*90}\nDev-block materiality check: top tercile |z| (most extreme positioning), aligned move (-sign(z) x fwd_week_move)\n{'='*90}")
    thresh = panel["z"].abs().quantile(2 / 3)
    top = panel[panel["z"].abs() >= thresh].copy()
    top["aligned_move"] = -np.sign(top["z"]) * top["fwd_week_move"]
    t_stat, p_mat = stats.ttest_1samp(top["aligned_move"], 0.0)
    print(f"  threshold(|z|>={thresh:.3f}): n={len(top)}  mean_aligned={top['aligned_move'].mean():+.4f}pt  p={p_mat:.4f}")

    print(f"\n{'='*90}\nExtreme SHORT-only subset (z very negative -- crowded short-vol specifically, the mechanism's own asymmetric prediction)\n{'='*90}")
    short_thresh = panel["z"].quantile(1 / 3)
    extreme_short = panel[panel["z"] <= short_thresh]
    print(f"  threshold(z<={short_thresh:.3f}): n={len(extreme_short)}  mean_fwd_move={extreme_short['fwd_week_move'].mean():+.4f}pt")
    if len(extreme_short) > 5:
        t2, p2 = stats.ttest_1samp(extreme_short["fwd_week_move"], 0.0)
        print(f"  p={p2:.4f} (predicted: mean < 0)")


if __name__ == "__main__":
    main()
