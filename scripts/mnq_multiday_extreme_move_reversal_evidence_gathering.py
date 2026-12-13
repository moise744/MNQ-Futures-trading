"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.127+) --
a genuinely fresh MULTI-DAY-timeframe construction never tested in this
program: does an extreme 3-DAY cumulative return (a "mini capitulation
or blow-off," top/bottom decile) predict a reversal over the following
3-5 trading days? Directly motivated by the current search's own
accumulated lesson (v22.121-127): several intraday candidates showed
real statistical sign-consistency but failed once real costs were
applied, because their own gross per-trade magnitude was too small. A
multi-day construction, like the already-tested (and NULL) weekly
Monday-range screen, should mechanically produce much larger raw point/
percent moves -- this time using a magnitude-based (not level-based)
event definition, closer in spirit to the intraday extreme-move-
reversal family (v19.1, MARGINAL) that has shown the program's own most
consistent (if small) directional lean, but operationalized at daily
resolution instead of 5-minute bars.

Genuinely distinct from the already-tested Monday-range weekly
breakout (v22.127, NULL, a LEVEL-break construction, once/week) and
from every intraday extreme-move screen (5-minute bars): this is a
MAGNITUDE-based event (a z-scored 3-day cumulative return, not a level
break) at DAILY resolution, firing far more often than the once-weekly
Monday construction while still capturing a materially larger price
move than any intraday screen.

Mechanism, named loser (Part II Sec II.6): a sharp, unusually large
3-day move plausibly reflects a combination of forced liquidation/
capitulation selling (or euphoric, unsustainable buying) that
overshoots genuine fair value in the short term, correcting over the
following days as forced flow exhausts and valuation-sensitive buyers/
sellers step in (REVERSAL account) -- or the move reflects a genuine,
still-unfolding repricing that continues (CONTINUATION account,
momentum/trend-following). Both tested with equal seriousness.

Construction: RTH-only, pure OHLC. Daily close-to-close return summed
over a trailing, non-overlapping 3-trading-day window; z-scored against
a causal trailing 60-trading-day rolling std of the SAME 3-day-sum
series (shifted, so today's own still-forming window never normalizes
itself); top/bottom decile of |z| defines an extreme event; forward
3-day and 5-day cumulative return from the event's own day, signed onto
the extreme move's own direction.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
2/60 used). Split-sample discipline (Part I Sec 10) applied from the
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

WINDOW_DAYS = 3
ZSCORE_TRAILING_DAYS = 60
EXTREME_DECILE = 0.10
FORWARD_HORIZONS_DAYS = [3, 5]
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily_closes(rth: pd.DataFrame) -> pd.Series:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    closes = rth.groupby("trade_date")["close"].last()
    closes.index = pd.to_datetime(closes.index)
    return closes.sort_index()


def build_signal(daily_close: pd.Series) -> pd.DataFrame:
    log_ret = np.log(daily_close).diff()
    window_sum = log_ret.rolling(WINDOW_DAYS).sum()
    trailing_std = window_sum.rolling(ZSCORE_TRAILING_DAYS, min_periods=ZSCORE_TRAILING_DAYS).std().shift(1)
    z = window_sum / trailing_std
    return pd.DataFrame({"close": daily_close, "window_sum": window_sum, "z": z})


def run_block(df: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block_mask = (df.index >= pd.Timestamp(start)) & (df.index <= pd.Timestamp(end))
    valid = df.loc[block_mask].dropna(subset=["z"])
    lo = valid["z"].quantile(EXTREME_DECILE)
    hi = valid["z"].quantile(1 - EXTREME_DECILE)
    events = valid[(valid["z"] <= lo) | (valid["z"] >= hi)].copy()
    events["direction"] = np.sign(events["z"])
    print(f"  n extreme 3-day moves: {len(events):,} ({(events['direction']==1).sum():,} up, "
          f"{(events['direction']==-1).sum():,} down)")

    log_close = np.log(df["close"])
    for h in FORWARD_HORIZONS_DAYS:
        fwd = log_close.shift(-h) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = sub_fwd * e["direction"]
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL"
        print(f"    horizon={h}d: n={len(signed):,}, mean={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean}-leaning)")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    daily_close = build_daily_closes(rth)
    signal = build_signal(daily_close)

    run_block(signal, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(signal, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests a multi-day (3-day-window) extreme-move reversal on MNQ -- motivated by the search for")
    print("a larger-magnitude, more cost-resistant candidate than the intraday screens tried so far.")


if __name__ == "__main__":
    main()
