"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.300+) --
Track B, OHLC-native price-structure search (owner redirect 2026-09-10:
"Find new mechanisms ... using OHLC. why are you using macro?").

A genuinely fresh, classical Wilder (1978) indicator never before tested
in this program: ADX (Average Directional Index), the companion
indicator to RSI (v22.298, NULL, also Wilder's own) and ATR -- but
measuring TREND STRENGTH specifically (how directional the market is),
not a bounded oscillator or a moving-average relationship. Genuinely
distinct from every prior construction: RSI/MACD/Stochastic (v22.298-
300, all NULL) test whether an extreme OSCILLATOR reading predicts
reversal or continuation; ADX instead asks whether a rising trend
-STRENGTH regime (regardless of oscillator extremity) predicts
persistence of the CURRENT directional bias (+DI vs -DI).

Mechanism, named loser (Part II Sec II.6), staleness gate disclosed up
front: CONTINUATION account (the textbook prediction -- ADX crossing
above 25, the classical "trending market" threshold, while +DI/-DI
already shows a clear directional lean, reflects a genuine, strengthening
trend that should persist) vs. REVERSAL/EXHAUSTION account (a newly
-crossed high-ADX reading instead marks a climactic, late-stage
directional extreme that reverses). Both tested with equal seriousness.

Construction: RTH-only, pure OHLC. Standard Wilder Directional Movement
System: +DM/-DM from consecutive high/low differences, True Range,
Wilder-smoothed (alpha=1/14) +DI/-DI, DX = 100*|+DI--DI|/(+DI+-DI),
ADX = Wilder-smoothed DX. All computed causally per-day (no cross-day
contamination). Event = the first bar where ADX crosses above 25 (having
been <=25 the prior bar); direction = sign(+DI - -DI) at that bar.
Forward return signed onto that direction (positive = continuation),
5/10/15-minute horizons.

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

ADX_WINDOW = 14
ADX_THRESHOLD = 25.0
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def compute_adx(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date

    def per_day(g: pd.DataFrame) -> pd.DataFrame:
        high, low, close = g["high"], g["low"], g["close"]
        up_move = high.diff()
        down_move = -low.diff()
        plus_dm = np.where((up_move > down_move) & (up_move > 0), up_move, 0.0)
        minus_dm = np.where((down_move > up_move) & (down_move > 0), down_move, 0.0)
        prev_close = close.shift(1)
        tr = pd.concat([high - low, (high - prev_close).abs(), (low - prev_close).abs()], axis=1).max(axis=1)

        alpha = 1 / ADX_WINDOW
        atr = tr.ewm(alpha=alpha, adjust=False, min_periods=ADX_WINDOW).mean()
        plus_dm_s = pd.Series(plus_dm, index=g.index).ewm(alpha=alpha, adjust=False, min_periods=ADX_WINDOW).mean()
        minus_dm_s = pd.Series(minus_dm, index=g.index).ewm(alpha=alpha, adjust=False, min_periods=ADX_WINDOW).mean()

        plus_di = 100 * plus_dm_s / atr.replace(0, np.nan)
        minus_di = 100 * minus_dm_s / atr.replace(0, np.nan)
        dx = 100 * (plus_di - minus_di).abs() / (plus_di + minus_di).replace(0, np.nan)
        adx = dx.ewm(alpha=alpha, adjust=False, min_periods=ADX_WINDOW).mean()
        return pd.DataFrame({"plus_di": plus_di, "minus_di": minus_di, "adx": adx})

    grouped = rth.groupby("trade_date", group_keys=False).apply(per_day)
    return grouped


def find_events(rth: pd.DataFrame, adx_df: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    adx_prior = adx_df["adx"].groupby(rth["trade_date"]).shift(1)

    cross = (adx_df["adx"] > ADX_THRESHOLD) & (adx_prior <= ADX_THRESHOLD)
    direction = np.sign(adx_df["plus_di"] - adx_df["minus_di"])

    event_dir = np.zeros(len(rth), dtype=int)
    valid = cross.fillna(False).to_numpy(dtype=bool)
    event_dir[valid] = direction.to_numpy()[valid].astype(int)

    rth["event_dir"] = event_dir
    return rth


def run_block(rth_full: pd.DataFrame, adx_df: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = rth_full[(rth_full.index.date >= pd.Timestamp(start).date()) & (rth_full.index.date <= pd.Timestamp(end).date())].copy()
    block_adx = adx_df.reindex(block.index)
    marked = find_events(block, block_adx)
    events = marked[marked["event_dir"] != 0].copy()
    print(f"  n ADX-cross-25 events: {len(events):,} ({(events['event_dir']==1).sum():,} up-trend, {(events['event_dir']==-1).sum():,} down-trend)")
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
        lean = "CONTINUATION (trend persists)" if res.point_estimate > 0 else "REVERSAL (exhaustion)"
        print(f"    horizon={h_min}m: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    adx_df = compute_adx(rth)

    run_block(rth, adx_df, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, adx_df, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests Wilder's ADX trend-strength crossover (>25) -- a trend-STRENGTH measure, genuinely")
    print("distinct from RSI/MACD/Stochastic's own oscillator-extreme framing.")


if __name__ == "__main__":
    main()
