"""H_S day-trade lead D2N -- genuine out-of-sample test on 2026 data, made
possible for the first time by this session's own MBO reconstruction work.

Context: this project's own research record already has a FROZEN,
pre-registered day-trading lead from H_S's own intraday-decomposition study
(scripts/hs_daytrading_stage5_decompose.py, RESEARCH_RULES.md v22.433):

  D2N: close < prior day's value-area low (VAL, ANY breakdown day, not just
       the MIN_GAP=5-spaced ones H_S's own multi-day version trades) AND
       that same breakdown day's own close-location-value CLV =
       (close-low)/(high-low) is ABOVE 1/3 (i.e. NOT deep in the bottom of
       its own range) -> go LONG at 10:00 ET the NEXT RTH session, exit
       flat at that session's own RTH close.

At the time it was found (2026-09), this was explicitly frozen and marked
"to be tested once MNQ data past 2025-12 exists" -- v22.433's own words --
because the OHLCV-1m corpus stopped at 2025-12-31 and no genuine
out-of-sample check was possible. This session's own MBO reconstruction of
Jan-May 2026 (built for the separate H_S overlay experiment) is the first
time that data has existed. This script runs the EXACT frozen rule,
unmodified, on that new window -- a real out-of-sample test, not a new
hypothesis.

2020 is included too, purely as an exact-reproduction sanity check against
the already-published Stage 5 numbers (same data, same rule, run through
the OHLCV-1m path already validated) -- not itself new evidence.

Inputs:
  - reports/_mbo_cache/hs_profile_2026.parquet (from
    mbo_hs_overlay_evidence_gathering.py's own Step 2 -- date_only, val,
    close, high, low, atr, causal_vol, prior_val, for the full Oct-2025
    seed through May-2026 window)
  - MBO trade tape for the specific next-RTH-session dates needed (a small
    number of files -- entry/exit prices only, via the already-verified
    fast extract_signed_trade_tape)

No cost is applied in the primary read (matching Stage 5's own
"descriptive, nothing adopted" framing); a realistic-cost check (the
project's own standing 1.5pt round-turn convention) is reported alongside,
since this IS now being evaluated as a candidate, not purely descriptive.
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
COST_PTS = 1.5   # this project's own standing disclosed MNQ round-turn cost convention


def d2n_rows_from_profile(profile: pd.DataFrame, entry_exit_fn) -> pd.DataFrame:
    """profile must already have val/close/high/low/atr/prior_val (i.e. the
    second return value of build_signals). entry_exit_fn(next_trading_date)
    -> (entry_price, exit_price) or None if unavailable."""
    p = profile.dropna(subset=["prior_val", "atr"]).copy()
    p["below"] = p["close"] < p["prior_val"]
    rng = p["high"] - p["low"]
    p["clv"] = np.where(rng > 0, (p["close"] - p["low"]) / rng, np.nan)
    p["lowclv"] = p["clv"] <= 1 / 3
    cand = p[p["below"] & ~p["lowclv"]].copy()  # D2N: below VAL AND NOT low-CLV
    all_dates = sorted(profile["date_only"].tolist())
    rows = []
    for _, r in cand.iterrows():
        later = [d for d in all_dates if d > r["date_only"]]
        if not later:
            continue
        nxt = later[0]
        ee = entry_exit_fn(nxt)
        if ee is None:
            continue
        entry, exit_ = ee
        rows.append({"breakdown_date": r["date_only"], "entry_date": nxt, "clv": r["clv"],
                     "entry": entry, "exit": exit_, "gross_pts": exit_ - entry})
    return pd.DataFrame(rows)


def analyze(df: pd.DataFrame, label: str):
    if df.empty:
        print(f"{label}: n=0, no qualifying signals")
        return
    v = df["gross_pts"].to_numpy()
    net = v - COST_PTS
    print(f"\n{label}: n={len(df)}")
    print(df[["breakdown_date", "entry_date", "clv", "gross_pts"]].to_string())
    if len(v) >= 3:
        res_gross = block_bootstrap_mean(v.tolist(), min(3, len(v)))
        res_net = block_bootstrap_mean(net.tolist(), min(3, len(net)))
        print(f"  gross: mean={v.mean():+.1f}pt  win={100*np.mean(v>0):.0f}%  p={res_gross.p_value:.3f}")
        print(f"  net (-{COST_PTS}pt/trade): mean={net.mean():+.1f}pt  win={100*np.mean(net>0):.0f}%  p={res_net.p_value:.3f}")
    else:
        print(f"  gross: mean={v.mean():+.1f}pt  win={100*np.mean(v>0):.0f}%  (n<3, no test)")
        print(f"  net: mean={net.mean():+.1f}pt  win={100*np.mean(net>0):.0f}%  (n<3, no test)")


def main():
    print("=" * 90)
    print("D2N sanity check on 2020 (OHLCV path -- should reproduce Stage 5's own published shape)")
    print("=" * 90)
    minute_2020 = load_continuous_front_month(start=date(2020, 1, 1), end=date(2020, 12, 31))
    profile_2020 = build_corrected_ohlc_profile(minute_2020)
    _, profile_2020 = build_signals(profile_2020)
    days_2020 = rth_days(minute_2020)

    def entry_exit_2020(d):
        g = days_2020.get(d)
        if g is None or len(g) < 30:
            return None
        return float(g["close"].iloc[29]), float(g["close"].iloc[-1])

    d2n_2020 = d2n_rows_from_profile(profile_2020, entry_exit_2020)
    analyze(d2n_2020, "D2N 2020 (sanity check)")

    print("\n" + "=" * 90)
    print("D2N GENUINE OUT-OF-SAMPLE TEST: Jan-May 2026 (MBO-reconstructed, first time this rule has ever seen this data)")
    print("=" * 90)
    profile_2026 = pd.read_parquet("reports/_mbo_cache/hs_profile_2026.parquet")
    profile_2026_signals = profile_2026[profile_2026["date_only"] >= date(2026, 1, 1)]
    n_below_2026 = int((profile_2026_signals["close"] < profile_2026_signals["prior_val"]).sum())
    print(f"  2026 Jan-May: {len(profile_2026_signals)} trading days, {n_below_2026} raw below-VAL days (any spacing)")

    all_files = {}
    for f in MBO_DIR.iterdir():
        m = re.search(r"(\d{4}-\d{2}-\d{2})", f.name)
        if m:
            all_files[m.group(1)] = f

    _entry_exit_cache: dict = {}

    def entry_exit_2026(d):
        if d in _entry_exit_cache:
            return _entry_exit_cache[d]
        f = all_files.get(str(d))
        if f is None:
            _entry_exit_cache[d] = None
            return None
        vols = compute_trade_volume_by_instrument(str(f))
        if not vols:
            _entry_exit_cache[d] = None
            return None
        front = max(vols, key=vols.get)
        rows = extract_signed_trade_tape(str(f), instrument_ids={front})
        if not rows:
            _entry_exit_cache[d] = None
            return None
        tdf = pd.DataFrame(rows, columns=["ts", "iid", "price", "size", "signed"])
        tdf["ts"] = pd.to_datetime(tdf["ts"], utc=True).dt.tz_convert(ET)
        tdf = tdf.set_index("ts").sort_index()
        rth = tdf.between_time("09:30", "16:00")
        if rth.empty:
            _entry_exit_cache[d] = None
            return None
        bars = rth.groupby(pd.Grouper(freq="1min"))["price"].last().dropna()
        if len(bars) < 30:
            _entry_exit_cache[d] = None
            return None
        result = (float(bars.iloc[29]), float(bars.iloc[-1]))
        _entry_exit_cache[d] = result
        return result

    d2n_2026 = d2n_rows_from_profile(profile_2026, entry_exit_2026)
    analyze(d2n_2026, "D2N 2026 Jan-May (GENUINE OUT-OF-SAMPLE)")

    print("\n" + "=" * 90)
    print("COMBINED (both genuinely available periods, still small-n, reported honestly)")
    print("=" * 90)
    combined = pd.concat([d2n_2020.assign(period="2020"), d2n_2026.assign(period="2026")], ignore_index=True)
    analyze(combined, "D2N combined 2020+2026")

    combined.to_csv("reports/_mbo_cache/d2n_2020_2026_oos_test.csv", index=False)
    print("\nSaved -> reports/_mbo_cache/d2n_2020_2026_oos_test.csv")


if __name__ == "__main__":
    main()
