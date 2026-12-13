"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.352+)
-- Track B, a fourteenth fresh BASE mechanism this segment: the first
break of the PRIOR CALENDAR WEEK's own high/low -- a genuinely fresh
weekly-level construction, distinct from the already-tested Monday
Range Week Breakout (v22.127, NULL, which uses MONDAY'S OWN single-day
range as the reference, not the full prior week's own high/low) and
from every daily/overnight/swing-point level already tested (v19.5,
v21.3, v21.6, v22.13, all much shorter-horizon reference windows).

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: CONTINUATION account -- a genuine break of an entire
week's own established range reflects a real regime/sentiment shift
carrying real informational weight, likely to continue through the
new week. REVERSAL account -- the prior week's own high/low is a
widely-watched level (common among swing/position traders who mark
weekly levels), and its initial break is a stop-run/liquidity-sweep
that the market fades once triggered orders are absorbed.

Construction: daily resolution (RTH full-session bars). Prior-week
high/low = max(high)/min(low) of all RTH trading days in the
immediately preceding ISO calendar week (Monday-Friday), always fully
known before the current week begins -- no lookahead. Event = the first
trading day in the current week whose own RTH session closes beyond
that level, first per direction per week. Forward return from the
breakout day's own close at 1/3/5 trading days, signed onto the
break's own implied direction; one observation per breakout event,
block-bootstrap significance with block_size=5 (matching this
program's own established daily-series convention, e.g. v22.127).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Split-sample discipline (Part I Sec 10): dev 2020-2022,
validation 2023-2025. MNQ_CAA1/XAUUSD_ARLB1 entirely untouched.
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

FORWARD_HORIZONS_DAYS = [1, 3, 5]
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily(rth: pd.DataFrame) -> pd.DataFrame:
    daily = rth.groupby(rth.index.date).agg(
        open=("open", "first"), high=("high", "max"), low=("low", "min"), close=("close", "last")
    )
    daily.index = pd.to_datetime(daily.index)
    daily["iso_year"] = daily.index.isocalendar().year.to_numpy()
    daily["iso_week"] = daily.index.isocalendar().week.to_numpy()
    return daily


def build_events(daily: pd.DataFrame) -> pd.DataFrame:
    daily = daily.copy()
    week_key = daily["iso_year"].astype(str) + "-" + daily["iso_week"].astype(str).str.zfill(2)
    daily["week_key"] = week_key.to_numpy()

    week_high = daily.groupby("week_key")["high"].max()
    week_low = daily.groupby("week_key")["low"].min()
    week_keys_sorted = sorted(week_high.index, key=lambda k: (int(k.split("-")[0]), int(k.split("-")[1])))
    prior_week_high = {week_keys_sorted[i]: week_high[week_keys_sorted[i - 1]] for i in range(1, len(week_keys_sorted))}
    prior_week_low = {week_keys_sorted[i]: week_low[week_keys_sorted[i - 1]] for i in range(1, len(week_keys_sorted))}

    daily["prior_week_high"] = daily["week_key"].map(prior_week_high)
    daily["prior_week_low"] = daily["week_key"].map(prior_week_low)

    close = daily["close"].to_numpy()
    pwh = daily["prior_week_high"].to_numpy()
    pwl = daily["prior_week_low"].to_numpy()
    wk = daily["week_key"].to_numpy()
    n = len(daily)

    fires = np.zeros(n, dtype=bool)
    direction = np.zeros(n, dtype=int)
    seen_up = set()
    seen_down = set()
    for i in range(n):
        if np.isnan(pwh[i]) or np.isnan(pwl[i]):
            continue
        if close[i] > pwh[i] and wk[i] not in seen_up:
            fires[i] = True
            direction[i] = 1
            seen_up.add(wk[i])
        elif close[i] < pwl[i] and wk[i] not in seen_down:
            fires[i] = True
            direction[i] = -1
            seen_down.add(wk[i])

    daily["fire"] = fires
    daily["direction"] = direction
    log_close = np.log(daily["close"])
    for h in FORWARD_HORIZONS_DAYS:
        daily[f"fwd_ret_{h}d"] = log_close.shift(-h) - log_close
    return daily


def run_block(df: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = df[(df.index.date >= pd.Timestamp(start).date()) & (df.index.date <= pd.Timestamp(end).date())]
    events = block[block["fire"] & (block["direction"] != 0)]
    n_up = int((events["direction"] == 1).sum())
    n_down = int((events["direction"] == -1).sum())
    print(f"  n up-breaks: {n_up:,}  n down-breaks: {n_down:,}  total: {len(events):,}")
    if len(events) < 30:
        print("  too few events, skipping")
        return

    for name, sign in [("CONTINUATION (with break direction)", 1), ("REVERSAL (against it)", -1)]:
        print(f"  -- {name} --")
        for h in FORWARD_HORIZONS_DAYS:
            col = f"fwd_ret_{h}d"
            sub = events.dropna(subset=[col])
            if len(sub) < 15:
                print(f"    horizon={h}d: too few obs, skipping")
                continue
            signed = (sub[col] * sub["direction"] * sign).to_numpy()
            res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            print(f"    horizon={h}d: n={len(signed):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building daily bars and prior-week-level breakout signal...")
    daily = build_daily(rth)
    sig = build_events(daily)
    n_events = int(sig["fire"].sum())
    print(f"Total prior-week-level breakout events (2020-2025): {n_events:,}")

    run_block(sig, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(sig, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("First break of the prior calendar week's own high/low -- never before tested in this")
    print("program -- distinct from the already-tested Monday-own-range weekly breakout (v22.127, NULL).")


if __name__ == "__main__":
    main()
