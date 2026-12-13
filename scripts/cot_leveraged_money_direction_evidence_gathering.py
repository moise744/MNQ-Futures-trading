"""Evidence-gathering (Discovery phase, RESEARCH_RULES.md 0.15/0.20, budget-free,
not a pre-registered hypothesis): does the WEEK-OVER-WEEK CHANGE in
Leveraged Money's own net (long-minus-short) MNQ futures positioning (CFTC
COT, already-owned primary-source data) predict the FOLLOWING tradable
week's own net directional move?

Genuinely distinct from every already-closed construction: H_VVVV and
H_WWWW both used this same already-owned COT corpus, but for SHORT-SIDE
CONCENTRATION and short-side %OI LEVEL predicting forward RTH RANGE
(magnitude), never net positioning CHANGE predicting DIRECTION. This is
the first COT-based DIRECTIONAL test on the MNQ track this session.
Reuses H_VVVV's own already-verified, causally-clean publish-lag
construction (`next_monday_strictly_after`, PUBLISH_LAG_DAYS=3) verbatim
(RESEARCH_RULES.md 0.11) -- no re-derivation of the lag logic that was already
carefully fixed once for a genuine look-ahead risk in that prior work.

Mechanism (0.6): a genuine build-up in leveraged-fund net positioning
(hedge funds and similar, the CFTC's own "Lev_Money" classification)
reflects real, informed directional conviction actively accumulating --
plausibly predicting continuation into the following week as that
conviction expresses itself in price. The alternative, contrarian reading
(a large net positioning change reflects crowding/exhaustion, predicting
reversal) is equally plausible a priori and not assumed in either
direction -- the empirical sign is determined by the data, not chosen in
advance, per this project's own established discipline for this specific
predictor family (the FX & XAU/USD track's own extensive COT work found
genuinely mixed contrarian/momentum results depending on pair and
construction, never a single universal sign). Named loser: a participant
ignoring a genuine, already-visible shift in professional/leveraged-fund
positioning revealed with a public, if lagged, primary-source disclosure.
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
from scripts.phase5_hypothesis_vvvv_cot_concentration_rth_range import next_monday_strictly_after

COT_PATH = "data/cot/mnq_cot_2020_2025.csv"
SAMPLE_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)  # dev block only for Discovery -- 2024 not touched
PUBLISH_LAG_DAYS = 3  # Tuesday as-of -> Friday public release, matching H_VVVV's own already-verified fix


def build_daily_closes(rth: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for d, day_bars in rth.groupby("trading_date"):
        day_bars = day_bars.sort_index()
        rows.append({"date": d, "open": day_bars["open"].iloc[0], "close": day_bars["close"].iloc[-1]})
    return pd.DataFrame(rows).sort_values("date").reset_index(drop=True)


def build_panel(cot: pd.DataFrame, daily: pd.DataFrame) -> pd.DataFrame:
    daily = daily.sort_values("date").reset_index(drop=True)
    dates = pd.to_datetime(daily["date"])
    rows = []
    for _, row in cot.iterrows():
        as_of = pd.Timestamp(row["Report_Date_as_YYYY-MM-DD"])
        publish = as_of + pd.Timedelta(days=PUBLISH_LAG_DAYS)
        week_start = next_monday_strictly_after(publish)
        week_end = week_start + pd.Timedelta(days=4)

        mask = (dates >= week_start) & (dates <= week_end)
        week_days = daily[mask.to_numpy()]
        if len(week_days) < 3:
            continue

        rows.append({
            "as_of_date": as_of,
            "net_lev_money": row["Lev_Money_Positions_Long_All"] - row["Lev_Money_Positions_Short_All"],
            "fwd_week_move": float(week_days["close"].iloc[-1] - week_days["open"].iloc[0]),
        })
    panel = pd.DataFrame(rows).sort_values("as_of_date").reset_index(drop=True)
    panel["net_lev_money_change"] = panel["net_lev_money"].diff()
    return panel.dropna(subset=["net_lev_money_change"]).reset_index(drop=True)


def _self_test():
    cot = pd.DataFrame({
        "Report_Date_as_YYYY-MM-DD": pd.to_datetime(["2023-01-03", "2023-01-10", "2023-01-17"]),
        "Lev_Money_Positions_Long_All": [1000, 1500, 1200],
        "Lev_Money_Positions_Short_All": [800, 800, 900],
    })
    # Publish lag 3 days -> as_of 1/3 (Tue) publishes 1/6 (Fri) -> next Monday strictly after = 1/9
    daily = pd.DataFrame({
        "date": pd.date_range("2023-01-09", periods=25, freq="B").date,
        "open": np.linspace(100.0, 124.0, 25),
        "close": np.linspace(100.5, 124.5, 25),
    })
    panel = build_panel(cot, daily)
    assert len(panel) == 2, panel  # first COT row has no prior for the diff, correctly dropped
    row = panel.iloc[0]
    # net_lev_money for 1/10: 1500-800=700; for 1/3: 1000-800=200 -> change = +500
    assert abs(row["net_lev_money_change"] - 500.0) < 1e-9, row["net_lev_money_change"]

    print("Self-test passed (COT publish-lag reuse and net-positioning-change construction verified structurally).")


def main():
    _self_test()

    print("\nLoading MNQ COT data (already-owned CFTC primary source, reused from H_VVVV/H_WWWW)...")
    cot = pd.read_csv(COT_PATH, parse_dates=["Report_Date_as_YYYY-MM-DD"])
    cot = cot[(cot["Report_Date_as_YYYY-MM-DD"] >= pd.Timestamp(SAMPLE_START)) &
              (cot["Report_Date_as_YYYY-MM-DD"] <= pd.Timestamp(DEV_END))]

    print(f"\nLoading MNQ 1-minute RTH bars {SAMPLE_START} -> {DEV_END} (dev block only, Discovery phase)...")
    rth = build_rth_bars(SAMPLE_START, DEV_END)
    daily = build_daily_closes(rth)

    panel = build_panel(cot, daily)
    print(f"  n = {len(panel)} weekly observations")

    print(f"\n{'='*90}\nUnconditioned (FULL SAMPLE): net_lev_money_change -> fwd_week_move\n{'='*90}")
    r_all, p_all = stats.pearsonr(panel["net_lev_money_change"], panel["fwd_week_move"])
    print(f"  r={r_all:+.4f}  p={p_all:.4f}  n={len(panel)}")

    print(f"\n{'='*90}\nYear-by-year robustness check (learned from H_WWWWW -- checking BEFORE any decision to pre-register)\n{'='*90}")
    panel2 = panel.copy()
    panel2["year"] = pd.to_datetime(panel2["as_of_date"]).dt.year
    for yr, grp in panel2.groupby("year"):
        if len(grp) < 10:
            print(f"  {yr}: n={len(grp)} (too few)")
            continue
        r_y, p_y = stats.pearsonr(grp["net_lev_money_change"], grp["fwd_week_move"])
        print(f"  {yr}: n={len(grp)}  r={r_y:+.4f}  p={p_y:.4f}")


if __name__ == "__main__":
    main()
