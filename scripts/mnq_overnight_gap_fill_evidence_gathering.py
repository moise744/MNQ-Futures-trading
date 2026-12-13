"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.25+) --
a genuinely fresh mechanism-inventory candidate: the overnight RTH-to-RTH
GAP, and whether the RTH session tends to FILL it (reversion toward the
prior day's own close) or EXTEND it (continuation in the gap's own
direction). Part I Sec 5 explicitly lists "gap behavior" as its own
technical-analysis family; it has never been tested as its own dedicated
screen in this program -- the closest prior work (v19.21, the Liu & Tse
overnight-return literature replication, MARGINAL) tested whether the
overnight return predicts the first/last RTH half-hour return, a related
but distinct question from whether the specific OPEN-vs-PRIOR-CLOSE gap
itself tends to fill.

Opened deliberately as a new, unrelated angle after the MNQ_CAA1 line of
inquiry (5 conditioning attempts, 2 level-generalization replications)
and the VWAP-deviation screen (v22.25) were both judged sufficiently
explored/closed, per Part I Sec 12's own anti-fishing discipline (no
further cuts of an already-exhausted candidate).

MECHANISM, named loser (Part II Sec II.6): MNQ trades on a
near-continuous Globex session, but overnight/premarket liquidity is
thin relative to RTH. A GAP-FILL (reversion) account: overnight order
flow, occurring in a thinner, less-competitive liquidity environment, may
push price to a level that does not reflect genuine RTH-session
equilibrium value -- once the deeper, more competitive RTH liquidity pool
opens, that overnight move gets partially unwound by informed RTH
participants and arbitrage-style flow, closing the gap. A GAP-AND-GO
(continuation) account is equally plausible: a gap may instead reflect
genuine overnight information (index constituent news, macro data,
overseas market moves for a global-benchmark-tracking index) that RTH
participants continue trading in the same direction as it gets fully
priced in. Both are tested with equal seriousness; neither is assumed.

MARKET STATE -> EVENT -> MICROSTRUCTURE REACTION -> ENTRY -> STOP -> SCALP
-> EXIT (RESEARCH_RULES.md Sec 16): MARKET STATE = a nonzero overnight gap exists
at the RTH open (today's own RTH open vs. yesterday's own RTH close).
EVENT = the RTH session opens away from the prior close. MICROSTRUCTURE
REACTION = tested directly via forward return from the open, signed onto
the gap's own direction: a negative mean signed return = gap-fill
(reversion), a positive one = gap-and-go (continuation). ENTRY = at the
RTH open itself (the earliest possible, i.e. the gap is fully known at
that instant). STOP/SCALP: not derived here -- Stage 1 Discovery only.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no additional variant budget consumed
(MNQ-OHLC ledger, 1/60 used by the already-logged MNQ_CAA1 trial). Split-
sample discipline (Part I Sec 10) applied from this first run: dev
2020-2022, validation 2023-2025. Data scope: pure OHLC only, RTH session
only (Part I Sec 3) -- the gap itself is defined from RTH close to RTH
open, deliberately NOT using the overnight Globex session's own high/low
(a separate, already-tested overnight-LEVEL construction, v21.6/v22.23;
this is about the GAP, a single point-to-point jump, not a range).

One observation per trading day (a gap is a once-daily event by
construction) -- daily-level significance testing uses block_bootstrap_
mean with a block size of 5 (approximately one trading week), matching
this program's own established convention for daily-level series
(e.g. the closing-window screen, v19.13).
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

FORWARD_HORIZONS_MIN = [5, 10, 15, 30, 60]
BLOCK_SIZE = 5  # daily-level series, ~1 trading week
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily_gaps(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    daily = rth.groupby("trade_date").agg(
        rth_open=("open", "first"),
        rth_close=("close", "last"),
        open_ts=("open", lambda s: s.index[0]),
    )
    daily = daily.sort_index()
    daily["prior_close"] = daily["rth_close"].shift(1)
    daily["gap_points"] = daily["rth_open"] - daily["prior_close"]
    daily["gap_direction"] = np.sign(daily["gap_points"])
    return daily.dropna(subset=["prior_close"])


def run_block(daily: pd.DataFrame, rth_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = daily[(daily.index >= pd.Timestamp(start).date()) & (daily.index <= pd.Timestamp(end).date())]
    events = block[block["gap_direction"] != 0].copy()
    print(f"  n trading days with a nonzero gap: {len(events):,} "
          f"({(events['gap_direction'] == 1).sum():,} gap-up, {(events['gap_direction'] == -1).sum():,} gap-down)")
    print(f"  mean |gap| = {events['gap_points'].abs().mean():.2f} points, "
          f"median |gap| = {events['gap_points'].abs().median():.2f} points")

    log_price = np.log(rth_full["close"])
    for h in FORWARD_HORIZONS_MIN:
        fwd_rets = []
        for d, row in events.iterrows():
            open_ts = row["open_ts"]
            try:
                open_log = np.log(rth_full.loc[open_ts, "close"]) if open_ts in rth_full.index else None
            except (KeyError, TypeError):
                open_log = None
            target_ts = open_ts + pd.Timedelta(minutes=h)
            future_slice = log_price.loc[log_price.index.date == d]
            future_slice = future_slice[future_slice.index >= target_ts]
            if open_log is None or future_slice.empty:
                continue
            fwd_ret = future_slice.iloc[0] - np.log(row["rth_open"])
            fwd_rets.append(fwd_ret * row["gap_direction"])
        if len(fwd_rets) < 30:
            print(f"    horizon={h}m: too few observations, skipping")
            continue
        res = block_bootstrap_mean(fwd_rets, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "GAP-FILL/REVERSION" if res.point_estimate < 0 else "GAP-AND-GO/CONTINUATION"
        print(f"    horizon={h}m: n={len(fwd_rets):,}, mean_signed_ret={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean}-leaning)")

    # Descriptive-only (Question A style, not a significance test): does the gap get filled by session end?
    filled = 0
    for d, row in events.iterrows():
        day_slice = rth_full[rth_full.index.date == d]
        if day_slice.empty:
            continue
        if row["gap_direction"] == 1 and day_slice["low"].min() <= row["prior_close"]:
            filled += 1
        elif row["gap_direction"] == -1 and day_slice["high"].max() >= row["prior_close"]:
            filled += 1
    print(f"\n  Descriptive: {filled:,}/{len(events):,} gaps ({100 * filled / len(events):.1f}%) "
          f"fully filled (retraced to prior close) at some point during the RTH session.")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    daily = build_daily_gaps(rth)

    run_block(daily, rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(daily, rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("A genuinely fresh mechanism (the RTH-to-RTH overnight gap), distinct from the already-tested")
    print("overnight-RETURN screen (v19.21) and the overnight-LEVEL screen (v21.6/v22.23). Gap-fill and")
    print("gap-and-go are pre-registered as equally plausible, informative outcomes -- not a directional bet.")


if __name__ == "__main__":
    main()
