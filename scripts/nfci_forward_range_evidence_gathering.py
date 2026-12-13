"""Evidence-gathering (Discovery phase, RESEARCH_RULES.md 0.15/0.20, budget-free,
not a pre-registered hypothesis): does the Chicago Fed National Financial
Conditions Index (NFCI) -- a genuinely new predictor and mechanism TYPE
for this track, a broad, weekly-updated composite financial-stress/
tightness index (money markets, debt/equity markets, banking system, ~105
individual indicators) -- predict MNQ's own forward RTH range, mirroring
this session's own already-SUPPORTED GEX (RRRRRR) and VXN (AAAAAAA/
BBBBBBB) magnitude-forecasting findings?

Genuinely distinct from every already-tested series: CFNAI/INDPRO/RSAFS
(real-economy ACTIVITY, not financial-system conditions); VIX/VXN/GEX
(options-market-specific implied volatility/dealer positioning, not a
broad cross-market financial-stress composite); the yield-curve-slope
family (a single rate relationship, not a composite index). Boundary-
checked against the 2008 GFC (peak +3.08, a massive genuine spike) and
the March 2020 COVID crash (peak +0.305, real but far more modest --
consistent with the Fed's own unusually fast, large 2020 intervention
preventing financial conditions from tightening nearly as much as in
2008, despite an equally severe equity crash) -- both patterns confirm
legitimate data.

Mechanism (0.6): tightening financial conditions (rising NFCI) reflect
genuine cross-market stress -- widening credit spreads, falling equity
valuations, elevated funding costs -- that plausibly precedes or
coincides with elevated realized volatility in risk assets generally,
including MNQ specifically. Named loser: a trader sizing a position
uniformly regardless of the broader financial-system stress level, when
that level itself carries real forward information about how large the
next session's own price swings are likely to be.
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd

from engine.features.significance import block_bootstrap_correlation
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.phase5_hypothesis_vvvv_cot_concentration_rth_range import build_daily_rth_range

NFCI_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "fred_nfci.csv"

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)


def load_nfci() -> pd.Series:
    df = pd.read_csv(NFCI_PATH)
    df["observation_date"] = pd.to_datetime(df["observation_date"])
    df = df.dropna(subset=["NFCI"]).sort_values("observation_date").reset_index(drop=True)
    return df.set_index("observation_date")["NFCI"]


def build_panel(nfci: pd.Series, daily_range: pd.Series) -> pd.DataFrame:
    """Pairs NFCI's own most recent published reading, STRICTLY BEFORE
    each MNQ trading day, with that day's own forward RTH range -- never
    same-day or later."""
    dr = daily_range.sort_index()
    dr_dates = pd.to_datetime(dr.index)
    rows = []
    for t in dr_dates:
        nfci_before = nfci.index[nfci.index < t]
        if len(nfci_before) == 0:
            continue
        rows.append({"date": t, "nfci": nfci.loc[nfci_before[-1]], "mnq_range": dr.loc[t.date()]})
    return pd.DataFrame(rows)


def _self_test() -> None:
    nfci = pd.Series([1.0, 2.0, 3.0], index=pd.to_datetime(["2024-01-02", "2024-01-09", "2024-01-16"]))
    t = pd.Timestamp("2024-01-11")
    before = nfci.index[nfci.index < t]
    assert nfci.loc[before[-1]] == 2.0, "expected the Jan-9 reading, the most recent strictly before Jan-11"
    print("Self-test passed.")


def main() -> None:
    _self_test()

    print("Loading NFCI...")
    nfci = load_nfci()
    print(f"  {len(nfci)} weekly observations, {nfci.index.min().date()} -> {nfci.index.max().date()}")

    print(f"\nLoading MNQ RTH bars, dev block {DEV_START} -> {DEV_END}...")
    rth = build_rth_bars(DEV_START, DEV_END)
    daily_range = build_daily_rth_range(rth)
    panel = build_panel(nfci, daily_range)
    print(f"  n={len(panel)} paired dev-block days")

    res = block_bootstrap_correlation(panel["nfci"].tolist(), panel["mnq_range"].tolist(), block_size=5, n_bootstrap=5000, seed=0)
    print(f"\nNFCI level vs. forward RTH range: r={res.point_estimate:+.4f}  p={res.p_value:.4f}  n={len(panel)}")

    print("\nYear-by-year:")
    panel["year"] = pd.to_datetime(panel["date"]).dt.year
    for yr, grp in panel.groupby("year"):
        if len(grp) < 20:
            continue
        yr_res = block_bootstrap_correlation(grp["nfci"].tolist(), grp["mnq_range"].tolist(), block_size=5, n_bootstrap=2000, seed=0)
        print(f"  {yr}: n={len(grp)} r={yr_res.point_estimate:+.4f} p={yr_res.p_value:.4f}")

    print("\n" + "=" * 70)
    print("Secondary check: NFCI's own WEEK-OVER-WEEK CHANGE (not level) vs. forward RTH range")
    print("=" * 70)
    nfci_chg = nfci.diff().dropna()
    panel_chg = build_panel(nfci_chg, daily_range)
    res_chg = block_bootstrap_correlation(panel_chg["nfci"].tolist(), panel_chg["mnq_range"].tolist(), block_size=5, n_bootstrap=5000, seed=0)
    print(f"NFCI change vs. forward RTH range: r={res_chg.point_estimate:+.4f}  p={res_chg.p_value:.4f}  n={len(panel_chg)}")


if __name__ == "__main__":
    main()
