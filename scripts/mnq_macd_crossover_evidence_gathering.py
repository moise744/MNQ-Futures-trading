"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.298+) --
Track B, OHLC-native price-structure search (owner redirect 2026-09-10:
"Find new mechanisms ... using OHLC. why are you using macro?").

A genuinely fresh, classical oscillator/trend-following indicator never
before tested in this program: MACD (Moving Average Convergence
Divergence, Appel, 1979) -- alongside RSI (v22.298, NULL) one of the
two most widely-taught technical indicators in existence, yet never
previously run as an actual candidate. Distinct from RSI (a bounded
momentum oscillator) and from the plain SMA rejection screen (v22.277/
278, a single trailing average used as a support/resistance level, not
a convergence/divergence signal between two averages).

Mechanism, named loser (Part II Sec II.6), staleness gate disclosed up
front -- one of the most famous indicators in existence: the textbook
account is CONTINUATION/TREND-CONFIRMATION -- a MACD line crossing above
its own signal line reflects accelerating upward momentum that should
persist (the standard "buy signal" reading), and symmetrically for a
downward cross. A REVERSAL/EXHAUSTION account (the crossover instead
marks a late-stage, already-priced-in move that reverses) is tested with
equal seriousness.

Construction: RTH-only, pure OHLC. MACD line = EMA(12) - EMA(26) of
1-minute closes; signal line = EMA(9) of the MACD line; both computed
causally per-day (no cross-day contamination). Event = the first bar
where the MACD line crosses its own signal line (bullish: MACD > signal,
having been <= the prior bar; bearish: the mirror). Forward return
signed onto the crossover's own direction (positive = continuation/
trend-confirmation), 5/10/15-minute horizons.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Split-sample discipline (Part I Sec 10): dev 2020-2022,
validation 2023-2025.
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

FAST, SLOW, SIGNAL = 12, 26, 9
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def compute_macd(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date

    def per_day(g: pd.Series) -> pd.DataFrame:
        ema_fast = g.ewm(span=FAST, adjust=False, min_periods=SLOW).mean()
        ema_slow = g.ewm(span=SLOW, adjust=False, min_periods=SLOW).mean()
        macd = ema_fast - ema_slow
        signal = macd.ewm(span=SIGNAL, adjust=False, min_periods=SIGNAL).mean()
        return pd.DataFrame({"macd": macd, "signal": signal})

    grouped = rth["close"].groupby(rth["trade_date"], group_keys=False).apply(per_day)
    return grouped


def find_events(rth: pd.DataFrame, macd_df: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    diff = macd_df["macd"] - macd_df["signal"]
    diff_prior = diff.groupby(rth["trade_date"]).shift(1)

    event_dir = np.zeros(len(rth), dtype=int)
    bull_cross = (diff > 0) & (diff_prior <= 0)
    bear_cross = (diff < 0) & (diff_prior >= 0)
    event_dir[bull_cross.fillna(False).to_numpy(dtype=bool)] = 1
    event_dir[bear_cross.fillna(False).to_numpy(dtype=bool)] = -1

    rth["event_dir"] = event_dir
    return rth


def run_block(rth_full: pd.DataFrame, macd_df: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = rth_full[(rth_full.index.date >= pd.Timestamp(start).date()) & (rth_full.index.date <= pd.Timestamp(end).date())].copy()
    block_macd = macd_df.reindex(block.index)
    marked = find_events(block, block_macd)
    events = marked[marked["event_dir"] != 0].copy()
    print(f"  n MACD-crossover events: {len(events):,} ({(events['event_dir']==1).sum():,} bullish, {(events['event_dir']==-1).sum():,} bearish)")
    if len(events) < 30:
        print("  too few events, skipping")
        return

    log_close = np.log(marked["close"])
    for h_min in FORWARD_HORIZONS_MIN:
        fwd = log_close.shift(-h_min) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = sub_fwd * e["event_dir"]
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "CONTINUATION (trend confirms)" if res.point_estimate > 0 else "REVERSAL (exhaustion)"
        print(f"    horizon={h_min}m: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    macd_df = compute_macd(rth)

    run_block(rth, macd_df, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, macd_df, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests MACD-signal-line crossover -- one of the two most widely-taught indicators in")
    print("existence, alongside RSI (v22.298, NULL), never before run in this program.")


if __name__ == "__main__":
    main()
