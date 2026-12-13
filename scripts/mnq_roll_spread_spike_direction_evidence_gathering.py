"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.301+) --
Track B, OHLC-native price-structure search (owner redirect 2026-09-10:
"Find new mechanisms ... using OHLC. why are you using macro?"), continuing
the pivot back to genuine market-structure/microstructure constructions
flagged after the classical-indicator sweep (RSI/MACD/Stochastic/ADX,
v22.298-301, all NULL).

A genuinely fresh combination: Roll's (1984) implied bid-ask spread
(already validated twice as a magnitude/volatility classifier on MNQ and
XAU/USD, v22.290-291, and tested as a LEVEL-regime direction predictor,
v22.292, NULL) used here as a SPIKE/CHANGE-POINT event, mirroring
XAU/USD's own real-bid/ask-spread-spike-direction construction
(v22.156) -- but MNQ has no real spread data, so Roll's OHLC-only
implied estimator is the natural, purely-price-derived analogue. This is
NOT a re-test of v22.292 (which conditioned on the spread's own LEVEL
being in the top decile/tercile of a static distribution) -- a SPIKE is
a genuinely different event: a sudden jump relative to the estimator's
own recent trailing behavior, i.e. a change-point/shock, not merely "the
level happens to be high right now."

Mechanism, named loser (Part II Sec II.6), both tested equally: a sudden
spike in Roll's implied spread reflects a moment of acute, transient
illiquidity/uncertainty (mechanical bid-ask bounce intensifies) -- either
(a) CONTINUATION: the very price action generating the spike reflects a
genuine, still-unfolding directional shock that continues once the
bounce itself is priced in, or (b) REVERSION: the spike is a symptom of
transient microstructure noise (bounce, not information), and price
reverts once normal, tighter conditions return -- the same two-sided
account already used for XAU/USD's own real-spread-spike screen.

Construction: RTH-only, pure OHLC (no volume needed at any stage). Roll
spread estimate reused verbatim from v22.290 (trailing 20-bar rolling
covariance of consecutive price changes, causal, shifted, per-day).
Causal z-score of the roll_spread series itself against a trailing
500-bar rolling distribution (shifted by 1 bar, no lookahead) --
identifies a SPIKE (sudden jump), not a level regime. Top-decile z-score
defines the spike event; direction = sign of that bar's own
(close-open); forward 5/10/15-minute return signed onto that direction
(positive = continuation).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Split-sample discipline (Part I Sec 10) applied from the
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

ROLL_WINDOW = 20
ZSCORE_WINDOW = 500
EXTREME_DECILE = 0.90
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_signal(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    dP = rth["close"].diff()
    dP_prior = dP.shift(1)

    def roll_cov(g: pd.DataFrame) -> pd.Series:
        a = g["dP"]
        b = g["dP_prior"]
        cov = a.rolling(ROLL_WINDOW, min_periods=ROLL_WINDOW).cov(b)
        return cov.shift(1)  # strictly-prior-bars-only, no lookahead

    tmp = pd.DataFrame({"dP": dP, "dP_prior": dP_prior, "trade_date": rth["trade_date"]})
    cov_by_day = tmp.groupby("trade_date", group_keys=False).apply(roll_cov)
    roll_spread = 2 * np.sqrt(np.clip(-cov_by_day, 0, None))

    # causal z-score of the spread ESTIMATE itself -- a SPIKE (sudden jump),
    # not a level regime (already tested, v22.292, NULL).
    # BUG FIX: roll_spread has ~20 NaN bars/day (each day's own ROLL_WINDOW
    # warm-up); a raw rolling(500, min_periods=500) window over the full
    # index almost always straddles at least one such gap, so min_periods
    # is essentially never met and z-scores come out NaN nearly everywhere
    # (0 events). Fixed by rolling over the compact non-NaN roll_spread
    # series, then reindexing back -- purely causal, same convention
    # already used elsewhere in this program for gapped series (v22.114/245).
    valid_spread = roll_spread.dropna()
    trailing_mean = valid_spread.rolling(ZSCORE_WINDOW, min_periods=ZSCORE_WINDOW).mean().shift(1)
    trailing_std = valid_spread.rolling(ZSCORE_WINDOW, min_periods=ZSCORE_WINDOW).std().shift(1)
    spike_z_valid = (valid_spread - trailing_mean) / trailing_std
    spread_spike_z = spike_z_valid.reindex(rth.index)

    rth["spread_spike_z"] = spread_spike_z
    rth["bar_dir"] = np.sign(rth["close"] - rth["open"])
    return rth


def run_block(rth: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = rth[(rth.index.date >= pd.Timestamp(start).date()) & (rth.index.date <= pd.Timestamp(end).date())]
    valid = block.dropna(subset=["spread_spike_z"])
    threshold = valid["spread_spike_z"].quantile(EXTREME_DECILE)
    events = valid[(valid["spread_spike_z"] >= threshold) & (valid["bar_dir"] != 0)]
    print(f"  n roll-spread-spike events: {len(events):,}")

    log_close = np.log(block["close"])
    for h in FORWARD_HORIZONS_MIN:
        fwd = log_close.shift(-h) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = sub_fwd * e["bar_dir"]
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSION"
        print(f"    horizon={h}m: n={len(signed):,}, mean={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean}-leaning)")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth = build_signal(rth)

    run_block(rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Tests a SPIKE (sudden jump) in Roll's OHLC-only implied spread estimator as a")
    print("directional predictor -- genuinely distinct from v22.292's own LEVEL-regime test (NULL).")


if __name__ == "__main__":
    main()
