"""D2N day-trading lead -- parameter-robustness sweep (Part I Sec 11's own
threshold-artifact-risk discipline), now that a real out-of-sample result
exists worth protecting from being a fluke of the exact parameters chosen
(`reports/MBO_D2N_2026_OOS_TEST.md`, RESEARCH_RULES.md v22.456).

Sweeps two choices that were arbitrary-looking when the rule was originally
frozen: the CLV threshold (originally 1/3) and the entry bar (originally
the 30th RTH minute bar, ~10:00 ET). Neither the entry signal's own
underlying logic (close < prior VAL) nor H_S's own live mechanics are
touched -- this is diagnostic work on an already-frozen, unregistered,
PROMISING/EXPLORATORY candidate, not a new hypothesis and not a search for
a better cutoff (Part I Sec 12 -- reports every cell regardless of outcome,
does not pick a "best" cell to report or adopt).
"""
from __future__ import annotations

import re
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.adapters.databento_pre import extract_signed_trade_tape, compute_trade_volume_by_instrument
from scripts.hs_regenerate_monthly_performance import build_corrected_ohlc_profile
from scripts.hs_daytrading_family import rth_days
from scripts.hs_combined_design_audit import build_signals
from engine.features.significance import block_bootstrap_mean

MBO_DIR = Path("data/mbo")
ET = "America/New_York"
COST_PTS = 1.5
CLV_THRESHOLDS = [0.25, 0.30, 1 / 3, 0.40, 0.50]
ENTRY_BARS = [19, 29, 39, 59]   # 09:50, 10:00 (original), 10:10, 10:30 ET


def qualifying_rows(profile: pd.DataFrame, clv_thr: float) -> pd.DataFrame:
    p = profile.dropna(subset=["prior_val", "atr"]).copy()
    p["below"] = p["close"] < p["prior_val"]
    rng = p["high"] - p["low"]
    p["clv"] = np.where(rng > 0, (p["close"] - p["low"]) / rng, np.nan)
    return p[p["below"] & (p["clv"] > clv_thr)].copy()


def main():
    print("Loading 2020 (OHLCV) and 2026 (already-cached MBO-reconstructed) profiles...", flush=True)
    minute_2020 = load_continuous_front_month(start=date(2020, 1, 1), end=date(2020, 12, 31))
    profile_2020 = build_corrected_ohlc_profile(minute_2020)
    _, profile_2020 = build_signals(profile_2020)
    days_2020 = rth_days(minute_2020)
    all_dates_2020 = sorted(profile_2020["date_only"].tolist())

    profile_2026 = pd.read_parquet("reports/_mbo_cache/hs_profile_2026.parquet")
    profile_2026_2026only = profile_2026[profile_2026["date_only"] >= date(2026, 1, 1)]
    all_dates_2026 = sorted(profile_2026["date_only"].tolist())

    all_files = {}
    for f in MBO_DIR.iterdir():
        m = re.search(r"(\d{4}-\d{2}-\d{2})", f.name)
        if m:
            all_files[m.group(1)] = f

    _bars_cache_2026: dict = {}

    def rth_bars_2026(d) -> pd.Series | None:
        key = str(d)
        if key in _bars_cache_2026:
            return _bars_cache_2026[key]
        f = all_files.get(key)
        if f is None:
            _bars_cache_2026[key] = None
            return None
        vols = compute_trade_volume_by_instrument(str(f))
        if not vols:
            _bars_cache_2026[key] = None
            return None
        front = max(vols, key=vols.get)
        rows = extract_signed_trade_tape(str(f), instrument_ids={front})
        if not rows:
            _bars_cache_2026[key] = None
            return None
        tdf = pd.DataFrame(rows, columns=["ts", "iid", "price", "size", "signed"])
        tdf["ts"] = pd.to_datetime(tdf["ts"], utc=True).dt.tz_convert(ET)
        tdf = tdf.set_index("ts").sort_index()
        rth = tdf.between_time("09:30", "16:00")
        bars = rth.groupby(pd.Grouper(freq="1min"))["price"].last().dropna() if not rth.empty else None
        _bars_cache_2026[key] = bars
        return bars

    def entry_exit(period: str, next_date, entry_bar: int):
        if period == "2020":
            g = days_2020.get(next_date)
            if g is None or len(g) <= entry_bar:
                return None
            return float(g["close"].iloc[entry_bar]), float(g["close"].iloc[-1])
        else:
            bars = rth_bars_2026(next_date)
            if bars is None or len(bars) <= entry_bar:
                return None
            return float(bars.iloc[entry_bar]), float(bars.iloc[-1])

    results = []
    for clv_thr in CLV_THRESHOLDS:
        cand_2020 = qualifying_rows(profile_2020, clv_thr)
        cand_2026 = qualifying_rows(profile_2026_2026only, clv_thr)
        for entry_bar in ENTRY_BARS:
            for period, cand, all_dates in [("2020", cand_2020, all_dates_2020), ("2026", cand_2026, all_dates_2026)]:
                pts = []
                for _, r in cand.iterrows():
                    later = [d for d in all_dates if d > r["date_only"]]
                    if not later:
                        continue
                    ee = entry_exit(period, later[0], entry_bar)
                    if ee is None:
                        continue
                    entry, exit_ = ee
                    pts.append(exit_ - entry)
                if len(pts) >= 3:
                    arr = np.array(pts)
                    net = arr - COST_PTS
                    p_gross = block_bootstrap_mean(arr.tolist(), min(3, len(arr))).p_value
                    p_net = block_bootstrap_mean(net.tolist(), min(3, len(net))).p_value
                    results.append(dict(clv_thr=clv_thr, entry_bar=entry_bar, period=period, n=len(pts),
                                         gross_mean=arr.mean(), gross_p=p_gross, net_mean=net.mean(), net_p=p_net,
                                         win_rate=np.mean(arr > 0)))
                else:
                    results.append(dict(clv_thr=clv_thr, entry_bar=entry_bar, period=period, n=len(pts),
                                         gross_mean=np.mean(pts) if pts else np.nan, gross_p=np.nan,
                                         net_mean=np.nan, net_p=np.nan, win_rate=np.nan))
                print(f"  clv>{clv_thr:.3f} entry_bar={entry_bar} {period}: n={len(pts)} "
                      f"gross_mean={results[-1]['gross_mean']:+.1f} p={results[-1]['gross_p']}", flush=True)

    df = pd.DataFrame(results)
    df.to_csv("reports/_mbo_cache/d2n_robustness_sweep.csv", index=False)
    print("\n=== FULL GRID ===")
    print(df.to_string())

    print("\n=== Sign consistency check (gross_mean sign, by cell) ===")
    pivot = df.pivot_table(index=["clv_thr", "entry_bar"], columns="period", values="gross_mean")
    print(pivot.to_string())
    same_sign = ((pivot["2020"] > 0) & (pivot["2026"] > 0)) | ((pivot["2020"] < 0) & (pivot["2026"] < 0))
    print(f"\nCells where 2020 and 2026 agree in sign: {same_sign.sum()} / {len(pivot)}")

    print("\nDone. Full grid saved to reports/_mbo_cache/d2n_robustness_sweep.csv")


if __name__ == "__main__":
    main()
