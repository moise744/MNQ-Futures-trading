"""XAU/USD track (RESEARCH_RULES.md v22.92+) -- the ADR-consumption morning-
exhaustion construction just tested on MNQ (v22.92, NULL), applied to
XAU/USD's own NY session. Built fresh, no assumption the MNQ null
transfers (Part I Sec 2/22).

Mechanism and construction identical in spirit to the MNQ version:
ADR = trailing 20-day average NY-session range (causal); consumption at
a fixed clock time midway through the NY session = range-so-far / ADR;
top-decile-consumption days eligible; forward return from that clock
time to NY-session close, signed onto the morning's own net direction.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC
ledger, 0/60 used). Split-sample discipline (Part I Sec 10): dev
2020-2022, validation 2023-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range
from xauusd_continuation_after_absorption_evidence_gathering import build_ny_session

ADR_WINDOW = 20
CONSUMPTION_HOUR = 12  # midway through the 08:00-16:59 NY session used by build_ny_session
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily_events(ny: pd.DataFrame) -> pd.DataFrame:
    daily_range = ny.groupby("trade_date").agg(high=("high", "max"), low=("low", "min"))
    daily_range.index = pd.to_datetime(daily_range.index)
    daily_range["range"] = daily_range["high"] - daily_range["low"]
    daily_range["adr"] = daily_range["range"].shift(1).rolling(ADR_WINDOW).mean()

    ny_local_hour = ny.index.tz_convert("America/New_York").hour

    rows = []
    for day, g in ny.groupby("trade_date"):
        g = g.sort_index()
        hours = g.index.tz_convert("America/New_York").hour
        morning = g[hours < CONSUMPTION_HOUR]
        if len(morning) < 30:
            continue
        morning_hi = morning["high"].max()
        morning_lo = morning["low"].min()
        morning_range = morning_hi - morning_lo
        morning_net = np.log(morning["close"].iloc[-1]) - np.log(morning["open"].iloc[0])
        afternoon = g[hours >= CONSUMPTION_HOUR]
        if len(afternoon) < 10:
            continue
        afternoon_ret = np.log(afternoon["close"].iloc[-1]) - np.log(morning["close"].iloc[-1])
        d = pd.Timestamp(day)
        adr = daily_range.loc[d, "adr"] if d in daily_range.index else np.nan
        rows.append({"trade_date": d, "morning_range": morning_range, "adr": adr,
                     "morning_net": morning_net, "afternoon_ret": afternoon_ret})

    df = pd.DataFrame(rows).set_index("trade_date").dropna()
    df["consumption"] = df["morning_range"] / df["adr"]
    return df.sort_index()


def run_block(events: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = events[(events.index >= pd.Timestamp(start)) & (events.index <= pd.Timestamp(end))].copy()
    threshold = block["consumption"].quantile(0.90)
    extended = block[(block["consumption"] >= threshold) & (block["morning_net"] != 0)]
    print(f"  n days: {len(block):,}, top-decile-consumption threshold: {threshold:.3f}, n eligible: {len(extended):,}")

    signed = (extended["afternoon_ret"] * np.sign(extended["morning_net"])).tolist()
    res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    lean = "CONTINUATION (trend day)" if res.point_estimate > 0 else "REVERSAL (exhaustion)"
    print(f"  afternoon return signed onto morning's own direction: mean={res.point_estimate:+.6f}, "
          f"p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    ny = build_ny_session(full)
    events = build_daily_events(ny)

    run_block(events, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(events, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests the ADR-consumption exhaustion construction on XAU/USD (already NULL on MNQ, v22.92) --")
    print("built independently.")


if __name__ == "__main__":
    main()
