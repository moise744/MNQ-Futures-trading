"""Evidence-gathering (Discovery phase, RESEARCH_RULES.md 0.15/0.20, budget-free,
not a pre-registered hypothesis): Bitcoin's own 24/7-traded daily return
as a leading indicator for MNQ, via a LAGGED (forward-predictive)
construction -- distinct in kind from Hypothesis KKK's own contemporaneous
gold test, and never before tested against MNQ (0.12's non-transfer
principle: BTC was tested once, on the XAU/USD track, H58, unrelated).
Mechanism: BTC trades continuously through MNQ's own closed hours,
plausibly carrying risk-sentiment information not yet reflected in MNQ's
own price by the time its next session opens -- an information-timing
advantage genuinely distinct from every already-tested same-exchange-hours
cross-asset predictor (SP500, Russell 2000, copper, oil, gold).
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
from scipy import stats

from scripts.phase5_hypothesis_nnnnn_dollar_strength_lagged import build_daily_closes
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

BTC_PATH = "data/external_macro/btc_usd_daily_full_history.csv"
DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)


def build_panel(btc: pd.DataFrame, daily_close: pd.Series) -> pd.DataFrame:
    """One row per BTC observation date t: btc_return[t] paired with MNQ's
    own log return realized on the NEXT AVAILABLE trading day strictly
    after t (mirrors Hypothesis NNNNN's own already-verified next-trading-
    day lookup exactly)."""
    b = btc.sort_values("date").reset_index(drop=True)
    b["btc_return"] = np.log(b["btc_close"]) - np.log(b["btc_close"].shift(1))

    dc_dates = daily_close.index
    rows = []
    for _, row in b.iterrows():
        if pd.isna(row["btc_return"]):
            continue
        t = pd.Timestamp(row["date"])
        later = dc_dates[dc_dates > t]
        if len(later) == 0:
            continue
        next_day = later[0]
        prior_close_idx = dc_dates.get_indexer([next_day])[0]
        if prior_close_idx < 1:
            continue
        prior_close = daily_close.iloc[prior_close_idx - 1]
        fwd_close = daily_close.loc[next_day]
        if prior_close <= 0 or fwd_close <= 0:
            continue
        fwd_ret = np.log(fwd_close) - np.log(prior_close)
        rows.append({"date": t, "btc_return": row["btc_return"], "fwd_ret": fwd_ret})
    return pd.DataFrame(rows)


def main():
    print(f"Loading MNQ RTH bars, dev block {DEV_START} -> {DEV_END}...")
    rth = build_rth_bars(DEV_START, DEV_END)
    daily_close = build_daily_closes(rth)

    btc = pd.read_csv(BTC_PATH, parse_dates=["date"])
    btc = btc[(btc["date"] >= pd.Timestamp(DEV_START) - pd.Timedelta(days=5)) &
              (btc["date"] <= pd.Timestamp(DEV_END))]

    panel = build_panel(btc, daily_close)
    panel = panel[(panel["date"] >= pd.Timestamp(DEV_START)) & (panel["date"] <= pd.Timestamp(DEV_END))]
    print(f"n = {len(panel)} qualifying dev-block observations")

    r, p = stats.pearsonr(panel["btc_return"], panel["fwd_ret"])
    print(f"Unconditioned lagged correlation: r={r:+.4f}  p={p:.4f}")

    # Year-by-year, checked up front (per this session's own established discipline)
    panel["year"] = panel["date"].dt.year
    print("\nYear-by-year breakdown:")
    for yr, grp in panel.groupby("year"):
        if len(grp) < 20:
            print(f"  {yr}: n={len(grp)} -- too few")
            continue
        ry, py = stats.pearsonr(grp["btc_return"], grp["fwd_ret"])
        print(f"  {yr}: n={len(grp):4d}  r={ry:+.4f}  p={py:.4f}")

    # Also check extreme-move conditioning (top/bottom decile BTC moves)
    print("\nExtreme-move conditioning (top/bottom decile |btc_return|):")
    threshold = panel["btc_return"].abs().quantile(0.90)
    extreme = panel[panel["btc_return"].abs() >= threshold]
    r2, p2 = stats.pearsonr(extreme["btc_return"], extreme["fwd_ret"])
    print(f"  top-decile |btc_return| (n={len(extreme)}): r={r2:+.4f}  p={p2:.4f}")


if __name__ == "__main__":
    main()
