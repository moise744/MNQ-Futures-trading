"""XAUUSD_ARLB1 GC futures pilot check -- NOT a validation, NOT a hypothesis
test, explicitly labeled as a limited exploratory sanity check.

CONTEXT: Earn2Trade's deployment deep-check (RESEARCH_RULES.md v22.158) found
XAUUSD_ARLB1 (Asian-range/London-breakout fade, PROMISING/EXPLORATORY on
spot XAU/USD) cannot be deployed as-is because Earn2Trade trades COMEX
gold FUTURES (GC/MGC) only, never spot/forex. A genuine, rigorous re-
validation on GC/MGC futures (matching this program's own two-gate,
multi-year-replication standard) would need historical intraday futures
data via Databento -- but NO DATABENTO CREDENTIALS ARE AVAILABLE in this
environment (a disclosed, standing limitation throughout this project's
own history, e.g. the MBO coverage-gap notes in RESEARCH_RULES.md Sec 3/21.2).

What IS available, with no credentials needed: Yahoo Finance's public
chart API serves GC=F (COMEX Gold futures, continuous front-month,
verified via its own response metadata: symbol=GC=F, exchange=COMEX,
instrumentType=FUTURE) at 5-minute resolution for only the trailing
~60 calendar days (~45 trading days, 16,691 bars, 2026-06-28 to
2026-09-04 as of this pull) -- an order of magnitude too short for a
real two-gate test (the original XAUUSD_ARLB1 study used 982-952 events
per 3-year block; this pilot will have on the order of 40-60 events
total).

THIS IS A ONE-TIME, HONESTLY-LABELED PILOT, NOT A REPLICATION: applies
the identical frozen Asian-range/London-breakout-fade construction
(v22.67-69) to this small real-futures sample, purely to see whether the
sign and rough magnitude are even directionally consistent with the
spot-XAU/USD finding before committing to a full re-validation whenever
better data access becomes available. A null or wrong-signed result here
is NOT strong evidence against the mechanism (the sample is far too
small) -- and a correctly-signed result is NOT evidence the mechanism is
validated on futures (same reason). Data: `data/gold/gc_f_pilot_5m_raw.json`.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

RAW_PATH = Path(__file__).resolve().parent.parent / "data" / "gold" / "gc_f_pilot_5m_raw.json"
FORWARD_HORIZONS_MIN = [15, 30, 60]


def load_gc_bars() -> pd.DataFrame:
    with open(RAW_PATH) as f:
        raw = json.load(f)
    res = raw["chart"]["result"][0]
    q = res["indicators"]["quote"][0]
    df = pd.DataFrame({
        "timestamp": pd.to_datetime(res["timestamp"], unit="s", utc=True),
        "open": q["open"], "high": q["high"], "low": q["low"], "close": q["close"], "volume": q["volume"],
    }).dropna(subset=["close"]).set_index("timestamp")
    return df


def to_london_time(df: pd.DataFrame) -> pd.Series:
    return df.index.tz_convert("Europe/London")


def build_labeled(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    london = to_london_time(df)
    df["local_time"] = london.time
    df["local_date"] = london.date
    # Asian/Tokyo session: 00:00-08:00 London local (matches the convention already
    # established for XAUUSD_ARLB1, engine/features/xauusd_sessions.py's own boundaries).
    df["is_asian"] = (df["local_time"] >= pd.Timestamp("00:00").time()) & \
                      (df["local_time"] < pd.Timestamp("08:00").time())
    # London session (for the breakout window): 08:00-16:00 London local.
    df["is_london"] = (df["local_time"] >= pd.Timestamp("08:00").time()) & \
                       (df["local_time"] < pd.Timestamp("16:00").time())
    return df


def find_breakouts(df: pd.DataFrame) -> pd.DataFrame:
    asian_hi = df.loc[df["is_asian"]].groupby("local_date")["high"].max()
    asian_lo = df.loc[df["is_asian"]].groupby("local_date")["low"].min()
    df = df.copy()
    df["asian_hi"] = df["local_date"].map(asian_hi)
    df["asian_lo"] = df["local_date"].map(asian_lo)

    london = df[df["is_london"]].copy()
    closes = london["close"].to_numpy()
    hi, lo = london["asian_hi"].to_numpy(), london["asian_lo"].to_numpy()
    dates = london["local_date"].to_numpy()
    broke_up, broke_down = set(), set()
    direction = np.zeros(len(london), dtype=int)
    for i in range(len(london)):
        if np.isnan(hi[i]):
            continue
        d = dates[i]
        if closes[i] > hi[i] and d not in broke_up:
            direction[i] = 1
            broke_up.add(d)
        if closes[i] < lo[i] and d not in broke_down:
            direction[i] = -1
            broke_down.add(d)
    london["break_dir"] = direction
    return london


def main():
    print("Loading GC=F pilot 5-minute bars (Yahoo Finance, ~60 days, no Databento needed)...")
    df = load_gc_bars()
    print(f"  {len(df):,} bars, {df.index.min()} to {df.index.max()}")
    labeled = build_labeled(df)
    marked = find_breakouts(labeled)
    events = marked[marked["break_dir"] != 0]
    print(f"  n breakout events: {len(events)} ({(events['break_dir']==1).sum()} up, "
          f"{(events['break_dir']==-1).sum()} down)")

    if len(events) < 10:
        print("  Too few events even for a pilot read -- stopping.")
        return

    full_close = df["close"]
    log_close = np.log(full_close)
    for h in FORWARD_HORIZONS_MIN:
        h_bars = max(1, h // 5)
        fwd = log_close.shift(-h_bars) - log_close
        matched = fwd.reindex(events.index).dropna()
        e = events.loc[matched.index]
        signed = matched * (-e["break_dir"])  # ARLB1 mechanism: FADE the breakout direction
        n = len(signed)
        mean = signed.mean()
        # Plain t-test, appropriate given the tiny sample -- no block-bootstrap machinery
        # pretends this has the power for a real significance claim either way.
        from scipy import stats
        t, p = stats.ttest_1samp(signed, 0) if n > 1 else (float("nan"), float("nan"))
        lean = "FADE WINS (matches spot finding)" if mean < 0 else "FADE LOSES (opposite of spot finding)"
        print(f"    horizon={h}m: n={n}, mean_fade_return={mean:+.6f}, p={p:.4f} ({lean})")

    print("\nReminder: this is a small, honestly-labeled PILOT (n~40-60), not a validation.")
    print("A null or wrong-signed result here does not reject the mechanism; a matching result")
    print("does not confirm it -- both require a real multi-year test once data access allows.")


if __name__ == "__main__":
    main()
