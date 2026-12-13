"""H_S -- point-in-time FUNDAMENTAL risk overlay (owner-directed, 2026-09-23:
"make the risk management also using fundamental data, as we did for FX...
never use the released data, use what we have or are getting as things come").

POINT-IN-TIME DISCIPLINE (the FX-program rule):
  USED  - market-priced macro series never revised after publication
          (FRED DFII10 real yield, DTWEXBGS trade-weighted dollar), each
          lagged one observation so only data published before the signal
          close is used; and the SCHEDULED FOMC meeting calendar (dates are
          published months ahead, so knowable at decision time).
  NOT USED - anything released-then-revised (NFCI, PAYEMS, INDPRO, CFNAI,
          M2, JOLTS...) and actual CPI/NFP VALUES. CPI/NFP calendars end
          2024-12 in the owned data, so they are excluded rather than let
          2025 signals silently read as "no event".

PRE-REGISTERED (three variables, one rule each, no fitted thresholds):
  RY_UP   : 20-obs change in lagged real yield > 0. Mechanism: rising
            discount rates make a value-area breakdown more likely a genuine
            repricing than a reverting overshoot -> predicts WORSE H_S trades.
  USD_UP  : 20-obs % change in lagged trade-weighted dollar > 0 (tightening
            financial conditions) -> predicts worse trades.
  FOMC_WIN: a scheduled FOMC statement date falls in (signal, signal+7d]
            (inside the <=5-trading-day hold) -> event/gap risk.
Flagged trades are compared to unflagged (block-bootstrap difference, dev
2020-2022 / validation 2023-2025). Applying a flag as a skip/size-down overlay
is reported for ALL three regardless of outcome.
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_difference
from scripts.hs_regenerate_monthly_performance import build_corrected_ohlc_profile
from scripts.hs_volatility_regime_risk_management import SAMPLE_START, SAMPLE_END
from scripts.hs_combined_design_audit import build_signals, DEV_END
from scripts.hs_trailing_plus_continuous_sizing import build_trades_trail_plus_sizing
from scripts.hs_calibrated_extreme_skip_hybrid import build_calibrated_hybrid

MACRO = Path(__file__).resolve().parent.parent / "data" / "external_macro"


def lagged_change(path: Path, col: str, n: int = 20, pct: bool = False) -> pd.Series:
    """n-obs change of a daily series, then lagged one observation so the value
    attached to date d only uses data published strictly before d."""
    s = pd.read_csv(path, parse_dates=["observation_date"]).set_index("observation_date")[col]
    s = pd.to_numeric(s, errors="coerce").dropna()
    ch = s.pct_change(n) if pct else s.diff(n)
    return ch.shift(1)


def asof(series: pd.Series, d) -> float:
    idx = series.index[series.index <= pd.Timestamp(d)]
    return float(series.loc[idx[-1]]) if len(idx) else np.nan


def _self_test():
    s = pd.Series([1.0, 2, 3, 4, 5, 6], index=pd.date_range("2020-01-01", periods=6))
    ch = s.diff(2).shift(1)
    # value at day 4 must be diff between day3 and day1 (published before day 4)
    assert ch.iloc[3] == s.iloc[2] - s.iloc[0]
    assert np.isnan(ch.iloc[0])
    print("Self-test passed (lagged change uses only data before the decision date).")


def dd_and_months(t: pd.DataFrame):
    t = t.sort_values("exit_date")
    eq = t["gross_usd"].cumsum()
    dd = float((eq - eq.cummax()).min()) if len(t) else 0.0
    m = t.groupby(t["exit_date"].dt.to_period("M"))["gross_usd"].sum()
    return dd, int((m < 0).sum()), len(m)


def main():
    _self_test()
    print(f"Loading MNQ {SAMPLE_START} -> {SAMPLE_END} ...")
    minute = load_continuous_front_month(start=SAMPLE_START, end=SAMPLE_END)
    profile = build_corrected_ohlc_profile(minute)
    eff, profile = build_signals(profile)
    eff = eff.reset_index(drop=True)

    ry = lagged_change(MACRO / "fred_dfii10.csv", "DFII10", 20)
    usd = lagged_change(MACRO / "fred_dtwexbgs.csv", "DTWEXBGS", 20, pct=True)
    fomc = pd.to_datetime(pd.read_csv(MACRO / "fomc_meeting_dates.csv")["fomc_statement_date"])

    mean_vol = eff["causal_vol"].mean()
    trades = build_trades_trail_plus_sizing(eff, profile, size_fn=lambda b: float(mean_vol / b["causal_vol"]))
    trades["entry_date"] = pd.to_datetime(trades["entry_date"])
    trades["exit_date"] = pd.to_datetime(trades["exit_date"])
    trades["RY_UP"] = [asof(ry, d) > 0 for d in trades["entry_date"]]
    trades["USD_UP"] = [asof(usd, d) > 0 for d in trades["entry_date"]]
    trades["FOMC_WIN"] = [bool(((fomc > d) & (fomc <= d + pd.Timedelta(days=7))).any()) for d in trades["entry_date"]]
    trades.to_csv("reports/hs_fundamental_flags_trade_log.csv", index=False)
    print(f"All-signal population (trail + inverse-vol sizing, 2020-2025): n={len(trades)}, "
          f"total ${trades['gross_usd'].sum():+,.0f}")

    dev_end = pd.Timestamp(DEV_END)
    for flag, story in [("RY_UP", "rising real yield"), ("USD_UP", "strengthening dollar"), ("FOMC_WIN", "FOMC inside hold")]:
        print(f"\n{'='*84}\n{flag}  ({story}) -- prediction: flagged trades WORSE than unflagged\n{'='*84}")
        for name, sub in [("DEV 2020-22", trades[trades["exit_date"] <= dev_end]),
                          ("VAL 2023-25", trades[trades["exit_date"] > dev_end]),
                          ("POOLED", trades)]:
            f, u = sub[sub[flag]], sub[~sub[flag]]
            if len(f) < 5 or len(u) < 5:
                print(f"  {name:12s} flagged n={len(f)} unflagged n={len(u)} -- too few")
                continue
            r = block_bootstrap_difference(f["gross_usd"].tolist(), u["gross_usd"].tolist(), 3, 3)
            print(f"  {name:12s} flagged n={len(f):3d} mean ${f['gross_usd'].mean():+8.1f} win {100*(f['gross_usd']>0).mean():4.1f}% | "
                  f"unflagged n={len(u):3d} mean ${u['gross_usd'].mean():+8.1f} win {100*(u['gross_usd']>0).mean():4.1f}% | "
                  f"diff ${r.point_estimate:+8.1f} p={r.p_value:.3f}")

    print(f"\n{'='*84}\nOVERLAY on the adopted calibrated hybrid (2021-2025) -- skip flagged, ALL reported\n{'='*84}")
    hyb, thr, _ = build_calibrated_hybrid(eff, profile)
    hyb["entry_date"] = pd.to_datetime(hyb["entry_date"])
    hyb["exit_date"] = pd.to_datetime(hyb["exit_date"])
    hyb["RY_UP"] = [asof(ry, d) > 0 for d in hyb["entry_date"]]
    hyb["USD_UP"] = [asof(usd, d) > 0 for d in hyb["entry_date"]]
    hyb["FOMC_WIN"] = [bool(((fomc > d) & (fomc <= d + pd.Timedelta(days=7))).any()) for d in hyb["entry_date"]]
    dd, ml, nm = dd_and_months(hyb)
    print(f"  {'BASE hybrid':22s} n={len(hyb):3d} total ${hyb['gross_usd'].sum():+9,.0f} maxDD ${dd:+8,.0f} losing months {ml}/{nm}")
    for flag in ["RY_UP", "USD_UP", "FOMC_WIN"]:
        kept = hyb[~hyb[flag]]
        dd, ml, nm = dd_and_months(kept)
        print(f"  skip {flag:17s} n={len(kept):3d} total ${kept['gross_usd'].sum():+9,.0f} maxDD ${dd:+8,.0f} losing months {ml}/{nm}")


if __name__ == "__main__":
    main()
