"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.271+) --
Track B, OHLC-native price-structure search (owner redirect 2026-09-10:
"Find new mechanisms ... using OHLC. why are you using macro?").

A genuinely fresh construction, motivated by the book's own asymmetric-
dynamical-liquidity account (books/trades-quotes-and-prices, distilled
into RESEARCH_RULES.md Sec 25's own book-grounded directions, v22.0-v22.4): the
market's own most EXPECTED outcome carries the SMALLEST impact, while a
genuine SURPRISE carries more. Applied here to a genuinely new dimension
never tested: DROUGHT LENGTH -- how long (in bars) has it been since the
market last made a fresh N-bar high (or low)? A new extreme following a
LONG drought (the market has gone unusually long without breaking out)
is plausibly a bigger "surprise" than one following a SHORT drought
(the market has been making fresh extremes routinely, in a fast trend).
Distinct from every prior "surprise-conditioning" screen this program
has tried (v22.3, conditioned an extreme MOVE's own MAGNITUDE by
preceding-trend agreement; this conditions a fresh LEVEL BREAK's own
FREQUENCY/RECENCY, a genuinely different axis) and from the level-
fatigue screen (v22.109/110, NULL, which conditioned on same-day TOUCH
COUNT of a fixed prior-day level, not on time-since-last-break of a
rolling window).

MARKET STATE -> EVENT -> MICROSTRUCTURE REACTION (RESEARCH_RULES.md Sec 16):
MARKET STATE = a rolling 60-bar high/low exists (computed causally,
per-day, over the STRICTLY PRIOR 60 bars, so the current bar's own value
never contaminates its own reference window). EVENT = the current bar
sets a fresh extreme beyond that prior 60-bar range. DROUGHT = bars
elapsed since the immediately preceding same-direction fresh-extreme
event (a plain bar count over the full RTH sequence, not reset daily --
the event stream itself, not the underlying rolling window, drives this).
MICROSTRUCTURE REACTION, both tested equally: SURPRISE-CONTINUATION
account (a long-drought break reflects a genuine, still-unpriced shift
that should carry MORE follow-through than a routine, already-anticipated
break) vs. SURPRISE-EXHAUSTION account (a long-awaited breakout tends to
overextend on pent-up, one-sided positioning and snap back once that
initial burst is absorbed, while a routine break in an already-fast
trend has more genuine momentum behind it).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Split-sample discipline (Part I Sec 10): dev 2020-2022,
validation 2023-2025. Pure OHLC only (Part I Sec 3).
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

WINDOW_BARS = 60  # ~1 hour, matching the already-established A/D-line-divergence convention (v22.29)
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_events(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date

    def prior_roll(series: pd.Series, how: str) -> pd.Series:
        shifted = series.shift(1)
        grouped = shifted.groupby(rth["trade_date"])
        if how == "max":
            return grouped.transform(lambda s: s.rolling(WINDOW_BARS, min_periods=WINDOW_BARS).max())
        return grouped.transform(lambda s: s.rolling(WINDOW_BARS, min_periods=WINDOW_BARS).min())

    prior_high = prior_roll(rth["high"], "max")
    prior_low = prior_roll(rth["low"], "min")

    new_high = (rth["high"] > prior_high).to_numpy()
    new_low = (rth["low"] < prior_low).to_numpy()
    valid = ~(prior_high.isna().to_numpy())

    direction = np.zeros(len(rth), dtype=int)
    direction[new_high & valid] = 1
    direction[new_low & valid] = -1

    # drought = bars since the previous same-direction event (plain bar count
    # over the full RTH sequence; the event stream itself carries the signal,
    # not the underlying per-day rolling window)
    drought = np.full(len(rth), np.nan)
    last_up_idx = None
    last_dn_idx = None
    for i in range(len(rth)):
        if direction[i] == 1:
            drought[i] = (i - last_up_idx) if last_up_idx is not None else np.nan
            last_up_idx = i
        elif direction[i] == -1:
            drought[i] = (i - last_dn_idx) if last_dn_idx is not None else np.nan
            last_dn_idx = i

    rth["event_dir"] = direction
    rth["drought"] = drought
    return rth


def run_block(rth_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = rth_full[(rth_full.index.date >= pd.Timestamp(start).date()) & (rth_full.index.date <= pd.Timestamp(end).date())].copy()
    marked = build_events(block)
    events = marked[(marked["event_dir"] != 0) & marked["drought"].notna()].copy()
    print(f"  n new-extreme events: {len(events):,} ({(events['event_dir']==1).sum():,} new-high, {(events['event_dir']==-1).sum():,} new-low)")
    if len(events) < 60:
        print("  too few events, skipping")
        return

    # Rank-based tercile split (robust to a heavily-skewed, duplicate-value
    # drought distribution -- a plain pd.qcut on the raw values degenerates
    # when many events share drought=1, which happens often since a shorter
    # window would fire new-extreme events very frequently during a fast trend).
    ranks = events["drought"].rank(method="first")
    terciles = pd.cut(ranks, 3, labels=["SHORT", "MEDIUM", "LONG"])
    events["drought_tercile"] = terciles
    print(f"  drought tercile boundaries (bars since last same-direction extreme): "
          f"{events['drought'].quantile([0.0, 0.333, 0.667, 1.0]).round(1).tolist()}")

    log_close = np.log(marked["close"])
    for tercile in ["SHORT", "MEDIUM", "LONG"]:
        sub = events[events["drought_tercile"] == tercile]
        print(f"\n  -- {tercile}-drought subset (n={len(sub):,}) --")
        for h in FORWARD_HORIZONS_MIN:
            fwd = log_close.shift(-h) - log_close
            sub_fwd = fwd.reindex(sub.index).dropna()
            e = sub.loc[sub_fwd.index]
            signed = sub_fwd * e["event_dir"]
            if len(signed) < 30:
                print(f"    horizon={h}m: too few observations, skipping")
                continue
            res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL/EXHAUSTION"
            print(f"    horizon={h}m: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
                  f"p={res.p_value:.4f} [{sig}] ({lean}-leaning)")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    run_block(rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests whether drought length (surprise) since the last fresh 60-bar extreme")
    print("discriminates the forward-return reaction to a new one -- both accounts tested equally.")


if __name__ == "__main__":
    main()
