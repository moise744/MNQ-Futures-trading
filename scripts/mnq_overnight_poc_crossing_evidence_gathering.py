"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.321+) --
a genuinely fresh combination: the OVERNIGHT session's own Point of
Control (POC, the volume-weighted "consensus fair value" level, reusing
the coarse volume-profile binning already established for the RTH-day
POC screen, v22.47, NULL) computed over the OVERNIGHT window instead of
the prior RTH day -- distinct from every prior overnight-level
construction (overnight high/low, v21.6, MARGINAL; overnight VWAP, a
single volume-weighted AVERAGE, v22.49/50, MARGINAL) and from the
already-tested prior-RTH-day POC (v22.47, NULL) and Value Area (v22.75,
NULL). POC and VWAP are genuinely different summary statistics of the
same session -- VWAP is a linear average, POC is the SINGLE most-traded
price bucket, which can sit anywhere in the range and is not pulled
toward outliers the way a mean is.

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: MAGNET/REVERSION -- the overnight POC is the price at which
the broadest overnight participation occurred; RTH's own deeper
liquidity should pull price back toward that consensus once RTH opens if
the open itself displaced away from it. CONTINUATION -- a genuine RTH
break away from the overnight consensus reflects new information (the
RTH session's own price discovery), and participants still anchored to
the stale overnight consensus are the losing side.

Construction: overnight window = prior RTH close (16:00 ET) through
today's RTH open (09:30 ET), reusing the efficient binary-search .loc
slicing pattern from the overnight-VWAP screen (v22.49) verbatim; POC =
the 5-point volume-profile bucket (typical price, volume-weighted) with
the most cumulative volume in that window, reusing the RTH-POC screen's
own binning logic (v22.47) verbatim. The FIRST RTH bar whose own range
crosses that level (relative to the RTH open's own side of it) defines
the event -- mirrors the established prior-day-level and RTH-POC
crossing convention exactly.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Split-sample discipline (Part I Sec 10): dev 2020-2022,
validation 2023-2025. Data scope: OHLC+volume (Part I Sec 3).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth

RTH_START, RTH_END = "09:30", "16:00"
BIN_SIZE_POINTS = 5.0
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def compute_overnight_poc(full: pd.DataFrame) -> dict:
    """For each RTH trading date, the coarse volume-profile POC of the overnight session
    immediately preceding it (prior RTH close 16:00 ET through this RTH day's own open 09:30 ET).
    Reuses the efficient binary-search .loc slicing pattern from v22.49 verbatim."""
    idx_ny = full.index.tz_convert("America/New_York")
    full = full.copy()
    full.index = idx_ny
    full["date"] = full.index.date
    full["time"] = full.index.time
    full = full.sort_index()

    trading_dates = sorted(set(full.loc[(full["time"] >= pd.Timestamp(RTH_START).time()) & (full["time"] <= pd.Timestamp(RTH_END).time()), "date"]))
    overnight_poc = {}
    for i in range(1, len(trading_dates)):
        today = trading_dates[i]
        prior_day = trading_dates[i - 1]
        start_ts = pd.Timestamp.combine(prior_day, pd.Timestamp(RTH_END).time()).tz_localize("America/New_York")
        end_ts = pd.Timestamp.combine(today, pd.Timestamp(RTH_START).time()).tz_localize("America/New_York")
        window = full.loc[start_ts:end_ts]
        window = window[(window.index > start_ts) & (window.index < end_ts)]
        if len(window) == 0 or window["volume"].sum() <= 0:
            continue
        typical_price = (window["high"] + window["low"] + window["close"]) / 3.0
        bucket = (typical_price / BIN_SIZE_POINTS).round() * BIN_SIZE_POINTS
        vol_by_bucket = pd.Series(window["volume"].to_numpy(), index=bucket.to_numpy()).groupby(level=0).sum()
        overnight_poc[today] = float(vol_by_bucket.idxmax())
    return overnight_poc


def build_crossings(rth: pd.DataFrame, poc_by_day: dict) -> pd.DataFrame:
    rth = rth.copy()
    rth["overnight_poc"] = rth["trade_date"].map(poc_by_day)

    highs = rth["high"].to_numpy()
    lows = rth["low"].to_numpy()
    opens = rth["open"].to_numpy()
    poc = rth["overnight_poc"].to_numpy()
    dates = rth["trade_date"].to_numpy()

    crossed_today = set()
    direction = np.zeros(len(rth), dtype=int)
    day_open_side = {}
    for i in range(len(rth)):
        d = dates[i]
        if d not in day_open_side and not np.isnan(poc[i]):
            day_open_side[d] = 1 if opens[i] < poc[i] else -1
        if np.isnan(poc[i]) or d in crossed_today:
            continue
        side = day_open_side.get(d, 0)
        if side == 1 and highs[i] >= poc[i]:
            direction[i] = 1
            crossed_today.add(d)
        elif side == -1 and lows[i] <= poc[i]:
            direction[i] = -1
            crossed_today.add(d)

    rth["poc_cross_dir"] = direction
    return rth


def run_block(rth_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = rth_full[(rth_full.index.date >= pd.Timestamp(start).date()) & (rth_full.index.date <= pd.Timestamp(end).date())]
    events = block[block["poc_cross_dir"] != 0].copy()
    print(f"  n overnight-POC-crossing events: {len(events):,} "
          f"({(events['poc_cross_dir'] == 1).sum():,} upward, {(events['poc_cross_dir'] == -1).sum():,} downward)")
    if len(events) < 30:
        print("  too few events, skipping")
        return

    log_close = np.log(rth_full["close"])
    for h in FORWARD_HORIZONS_MIN:
        fwd = log_close.shift(-h) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = sub_fwd * e["poc_cross_dir"]
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSION/MAGNET"
        print(f"    horizon={h}m: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean}-leaning)")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth["trade_date"] = rth.index.date

    print("Computing overnight-session Point of Control (coarse volume-profile approximation)...")
    poc_by_day = compute_overnight_poc(full)
    rth = build_crossings(rth, poc_by_day)

    run_block(rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Overnight session's own volume-weighted consensus level (POC, not VWAP), genuinely distinct")
    print("from the overnight high/low, overnight VWAP, and prior-RTH-day POC already tested.")


if __name__ == "__main__":
    main()
