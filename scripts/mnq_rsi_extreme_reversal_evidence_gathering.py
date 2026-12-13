"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.297+) --
Track B, OHLC-native price-structure search (owner redirect 2026-09-10:
"Find new mechanisms ... using OHLC. why are you using macro?").

A genuinely fresh, classical OSCILLATOR-based construction never actually
tested as its own dedicated screen anywhere in this program's revision
history (RSI is mentioned once, purely as a hypothetical example of the
"no significance chasing" discipline in Part I Sec 12 -- never run as an
actual candidate): the Relative Strength Index (Wilder, 1978), one of
the single most widely-taught mean-reversion oscillators in retail
technical analysis. Distinct from every prior construction -- the plain
20-bar SMA rejection screen (v22.277/278, NULL) tested price relative to
a trailing AVERAGE, not a bounded momentum oscillator built from the
ratio of average gains to average losses.

Mechanism, named loser (Part II Sec II.6), staleness gate disclosed up
front -- one of the most famous indicators in existence: REVERSAL
account (an RSI reading crossing into overbought/oversold territory
reflects an overextended, exhausted move that should mean-revert -- the
textbook prediction) vs. CONTINUATION account (a genuine RSI extreme
reflects real, still-unfolding momentum that should persist, not the
textbook-taught fade). Both tested with equal seriousness.

Construction: RTH-only, pure OHLC. Wilder's RSI(14) computed causally
per-day (no cross-day contamination) on 1-minute closes, standard
Wilder smoothing. Event = the first bar where RSI crosses from inside
the neutral zone into OVERBOUGHT (RSI >= 70, having been < 70 the prior
bar) or OVERSOLD (RSI <= 30, having been > 30 the prior bar) territory.
Forward return signed onto the REVERSAL prediction (positive = fade
works), 5/10/15-minute horizons.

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

RSI_WINDOW = 14
OVERBOUGHT, OVERSOLD = 70.0, 30.0
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def compute_rsi(rth: pd.DataFrame) -> pd.Series:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    delta = rth["close"].diff()
    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)

    def per_day(g: pd.DataFrame) -> pd.Series:
        avg_gain = g["gain"].ewm(alpha=1 / RSI_WINDOW, adjust=False, min_periods=RSI_WINDOW).mean()
        avg_loss = g["loss"].ewm(alpha=1 / RSI_WINDOW, adjust=False, min_periods=RSI_WINDOW).mean()
        rs = avg_gain / avg_loss.replace(0, np.nan)
        return 100 - (100 / (1 + rs))

    tmp = pd.DataFrame({"gain": gain, "loss": loss, "trade_date": rth["trade_date"]})
    rsi = tmp.groupby("trade_date", group_keys=False).apply(per_day)
    return rsi


def find_events(rth: pd.DataFrame, rsi: pd.Series) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    rsi_prior = rsi.groupby(rth["trade_date"]).shift(1)

    event_dir = np.zeros(len(rth), dtype=int)
    ob_cross = (rsi >= OVERBOUGHT) & (rsi_prior < OVERBOUGHT)
    os_cross = (rsi <= OVERSOLD) & (rsi_prior > OVERSOLD)
    event_dir[ob_cross.to_numpy(dtype=bool)] = -1  # overbought -> fade DOWN
    event_dir[os_cross.to_numpy(dtype=bool)] = 1   # oversold -> fade UP

    rth["event_dir"] = event_dir
    return rth


def run_block(rth_full: pd.DataFrame, rsi: pd.Series, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = rth_full[(rth_full.index.date >= pd.Timestamp(start).date()) & (rth_full.index.date <= pd.Timestamp(end).date())].copy()
    block_rsi = rsi.reindex(block.index)
    marked = find_events(block, block_rsi)
    events = marked[marked["event_dir"] != 0].copy()
    print(f"  n RSI-extreme events: {len(events):,} ({(events['event_dir']==1).sum():,} oversold, {(events['event_dir']==-1).sum():,} overbought)")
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
        lean = "REVERSAL (fade works)" if res.point_estimate > 0 else "CONTINUATION (fade fails)"
        print(f"    horizon={h_min}m: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rsi = compute_rsi(rth)

    run_block(rth, rsi, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, rsi, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests Wilder's RSI(14) overbought/oversold reversal -- one of the most widely-taught")
    print("mean-reversion oscillators, never before actually run in this program.")


if __name__ == "__main__":
    main()
