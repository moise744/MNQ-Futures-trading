"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.91+) --
a genuinely fresh intraday exhaustion/continuation construction: does
the morning session's own price move, once it has already consumed a
large fraction of the day's own TYPICAL range (a trailing 20-day Average
Daily Range, ADR), predict afternoon REVERSAL (exhaustion/mean-
reversion) or CONTINUATION (a genuine "trend day")? Distinct from every
prior compression/extreme-move screen: this uses a DIFFERENT reference
frame -- % of the day's own typical range already consumed by a fixed
clock time (11:00 ET) -- rather than a rolling z-score, a swing-point
level, or a fixed lookback window's own percentile.

Mechanism, named loser (Part II Sec II.6): a REVERSAL/exhaustion account
-- once a day's own move already exceeds its typical full-day range by
late morning, the move has plausibly exhausted the available near-term
liquidity/participation for that direction, favoring afternoon mean-
reversion, with late trend-followers extrapolating the morning move the
losing side. A CONTINUATION/"trend day" account (classical Market
Profile terminology) -- an unusually large morning move reflects a
genuine, still-unfolding informational or positioning shift that
continues through the afternoon, wrong-footing counter-trend faders
instead. Both tested with equal seriousness.

Construction: RTH-only, pure OHLC. ADR = trailing 20-day average of
(daily RTH high - daily RTH low), causal (shifted, no lookahead). At
11:00 ET each day, "consumption" = (cumulative range from RTH open
through 11:00) / ADR. Top-decile-consumption days (per block) are the
eligible "already extended" days; forward return from 11:00 to RTH
close, signed onto the morning's own net direction (09:30-11:00 close
change).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
1/60 used). Split-sample discipline (Part I Sec 10) applied from the
first run: dev 2020-2022, validation 2023-2025.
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

ADR_WINDOW = 20
CONSUMPTION_TIME = "11:00"
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily_events(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    daily_range = rth.groupby("trade_date").agg(high=("high", "max"), low=("low", "min"))
    daily_range.index = pd.to_datetime(daily_range.index)
    daily_range["range"] = daily_range["high"] - daily_range["low"]
    daily_range["adr"] = daily_range["range"].shift(1).rolling(ADR_WINDOW).mean()

    rows = []
    for day, g in rth.groupby("trade_date"):
        g = g.sort_index()
        morning = g[g.index.time <= pd.Timestamp(CONSUMPTION_TIME).time()]
        if len(morning) < 30:
            continue
        morning_hi = morning["high"].max()
        morning_lo = morning["low"].min()
        morning_range = morning_hi - morning_lo
        morning_net = np.log(morning["close"].iloc[-1]) - np.log(morning["open"].iloc[0])
        afternoon = g[g.index.time > pd.Timestamp(CONSUMPTION_TIME).time()]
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
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    events = build_daily_events(rth)

    run_block(events, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(events, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests whether an already-ADR-extended morning move predicts afternoon exhaustion or a genuine")
    print("trend day -- a fresh reference frame (%% of typical daily range consumed by a fixed clock time).")


if __name__ == "__main__":
    main()
