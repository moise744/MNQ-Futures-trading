"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.56+) --
another genuinely creative, never-tested candidate: intraday HOURLY
micro-seasonality. A common trading belief holds that algorithmic
rebalancing, scheduled institutional execution slices, and retail stop
placement cluster disproportionately at round intraday times (the top of
each hour), producing a brief burst of aggressive, often overextended
activity right at the hour mark that subsequently reverses -- a "stop
hunt" account. This is genuinely distinct from every time-of-day
candidate already tested (day-of-week, turn-of-month, opening-range,
closing-window, Initial Balance) -- none of those examined WITHIN-DAY
clock-time seasonality at the minute level.

Mechanism, named loser (Part II Sec II.6): if institutional execution
algorithms and retail stop-loss placement disproportionately reference
round clock times (a documented practice -- e.g. VWAP/TWAP slicing
often triggers on round-minute boundaries), the resulting concentrated
activity at the hour mark could reflect a genuine, if brief, liquidity
imbalance that participants entering INTO that burst (chasing the
apparent move) are structurally likely to have entered poorly, with the
subsequent reversal as the burst's own liquidity-driven excess unwinds.
The competing CONTINUATION account: the hour-mark burst instead reflects
a substantive re-assessment (many participants simultaneously acting on
newly-crossed technical levels or completed analysis at a natural
decision point), which should continue rather than reverse. Both tested.

Construction: RTH-only, pure OHLC. "Hour-mark" bars = the 1-minute bar
beginning exactly on the hour (10:00, 11:00, 12:00, 13:00, 14:00, 15:00
ET -- excluding 09:30 open and 16:00 close, both already separately and
extensively studied). Direction = sign(close-open) of the hour-mark bar
itself. Forward return over the following 5/10/15 minutes, signed onto
that direction -- tested against a matched comparison population of
NON-hour-mark bars (same construction, all other RTH minutes), to
isolate whether hour-mark bars behave differently from an ordinary bar,
not merely whether "some bar's own direction predicts something."

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no additional variant budget consumed
(MNQ-OHLC ledger, 1/60 used). Split-sample discipline (Part I Sec 10)
applied from the first run: dev 2020-2022, validation 2023-2025.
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

HOUR_MARKS = {10, 11, 12, 13, 14, 15}  # RTH hour marks, excluding the 09:30 open and 16:00 close
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"
# `block_bootstrap_mean`'s own block-resampling loop is O(n_bootstrap * n/block_size) per call --
# fine at the scale this program's own events normally run (hundreds to low thousands), but
# prohibitively slow on the full ~287k-observation "ordinary bars" comparison population (a run
# stalled for 10+ minutes on it). That population exists only for descriptive CONTEXT (is the
# hour-mark effect distinctive, not just "any single bar's own direction predicts something") --
# a large, fixed random subsample gives an adequately precise comparison without the cost.
ORDINARY_BAR_SUBSAMPLE = 20000
SUBSAMPLE_SEED = 0


def build_signal(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    is_hour_mark = (rth.index.minute == 0) & (rth.index.hour.isin(HOUR_MARKS))
    rth["is_hour_mark"] = is_hour_mark
    rth["direction"] = np.sign(rth["close"] - rth["open"])
    return rth


def run_block(rth_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = rth_full[(rth_full.index.date >= pd.Timestamp(start).date()) & (rth_full.index.date <= pd.Timestamp(end).date())]
    log_close = np.log(rth_full["close"])

    for group_name, mask in [("HOUR-MARK bars", block["is_hour_mark"]), ("ordinary (non-hour-mark) bars", ~block["is_hour_mark"])]:
        events = block[mask & (block["direction"] != 0)]
        subsample_note = ""
        if len(events) > ORDINARY_BAR_SUBSAMPLE:
            # Systematic (every-Nth), NOT random, sampling -- preserves chronological order and
            # roughly even time-spacing, which a random sample would destroy (block_bootstrap_mean
            # assumes a time-ordered series so its own block resampling can capture autocorrelation
            # between temporally nearby observations; shuffling the order would make that meaningless).
            step = len(events) // ORDINARY_BAR_SUBSAMPLE
            events = events.iloc[::step]
            subsample_note = f" (systematic every-{step}th subsample, order-preserving, for tractable bootstrap cost)"
        print(f"\n  --- {group_name} (n={len(events):,}{subsample_note}) ---")
        for h in FORWARD_HORIZONS_MIN:
            fwd = log_close.shift(-h) - log_close
            sub_fwd = fwd.reindex(events.index).dropna()
            e = events.loc[sub_fwd.index]
            signed = sub_fwd * e["direction"]
            res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL (stop-hunt)"
            print(f"    horizon={h}m: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
                  f"p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth = build_signal(rth)

    run_block(rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests the popular 'hour-mark stop hunt' belief: do bars exactly on the hour show a distinct")
    print("reversal/continuation tendency vs. an ordinary bar? A matched comparison population isolates")
    print("hour-mark-SPECIFIC behavior from any generic single-bar-direction effect.")


if __name__ == "__main__":
    main()
