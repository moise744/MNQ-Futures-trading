"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.348+)
-- Track B, an eleventh fresh BASE mechanism this segment: the classical
"Tweezer Top" / "Tweezer Bottom" candlestick pattern -- two consecutive
bars whose own highs (or lows) closely match -- genuinely distinct from
every other level-matching construction already tested this program:
double-top/bottom neckline (v22.184, NULL, uses two CONFIRMED SWING
points, potentially bars apart, not two immediately ADJACENT bars) and
level fatigue/repeated tests (v22.109/318, which bucket touches of an
already-established multi-bar level, not a fresh two-bar match).

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: REVERSAL account (the classical Nison-literature reading)
-- two consecutive bars failing to extend beyond a just-set extreme
signals fresh, immediate rejection at that exact price, the losing
counterparty being whoever pressed for a third consecutive extension
that did not materialize. CONTINUATION account -- staleness gate
(Part II Sec II.7): a widely-taught pattern; if genuinely priced in,
the brief pause is consolidation before the shared extreme is broken
and price continues through it.

Construction: RTH-only, pure OHLC. Tolerance = 0.10x a causal, trailing
20-bar average bar range (a locally-adaptive scale, not a fixed price
distance). Tweezer-top event: bar i and bar i-1 both have their own
high within tolerance of each other (matched highs); tweezer-bottom
event: matched lows. Fires at bar i's own close -- fully causal, no
forward confirmation needed. Forward return measured from bar i's own
close, signed onto REVERSAL (fade the matched extreme: down for a
tweezer top, up for a tweezer bottom) and CONTINUATION (through it).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Split-sample discipline (Part I Sec 10): dev 2020-2022,
validation 2023-2025. MNQ_CAA1/XAUUSD_ARLB1 entirely untouched.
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

TOLERANCE_FRAC = 0.10
AVG_RANGE_WINDOW_BARS = 20
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_signal(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    high = rth["high"].to_numpy()
    low = rth["low"].to_numpy()
    close = rth["close"].to_numpy()
    dates = rth["trade_date"].to_numpy()
    n = len(rth)
    rng = high - low

    # causal trailing 20-bar average range (own instrument's local scale),
    # shifted so bar i's own tolerance never uses bar i's own range.
    avg_range = pd.Series(rng).rolling(AVG_RANGE_WINDOW_BARS, min_periods=AVG_RANGE_WINDOW_BARS).mean().shift(1).to_numpy()

    fires = np.zeros(n, dtype=bool)
    event_dir = np.zeros(n, dtype=int)  # +1 = tweezer bottom (fade = up), -1 = tweezer top (fade = down)

    for i in range(1, n):
        if dates[i] != dates[i - 1]:
            continue
        if np.isnan(avg_range[i]) or avg_range[i] <= 0:
            continue
        tol = TOLERANCE_FRAC * avg_range[i]
        top_match = abs(high[i] - high[i - 1]) <= tol
        bot_match = abs(low[i] - low[i - 1]) <= tol
        if top_match and not bot_match:
            fires[i] = True
            event_dir[i] = -1
        elif bot_match and not top_match:
            fires[i] = True
            event_dir[i] = 1
        # if both match (a fully flat pair), skip -- ambiguous, not a genuine tweezer

    rth["tweezer_fire"] = fires
    rth["event_dir"] = event_dir
    log_close = np.log(rth["close"])
    for h in FORWARD_HORIZONS_MIN:
        rth[f"fwd_ret_{h}m"] = log_close.shift(-h) - log_close
    return rth


def run_block(df: pd.DataFrame, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    events = df[df["tweezer_fire"] & (df["event_dir"] != 0)]
    n_top = int((events["event_dir"] == -1).sum())
    n_bot = int((events["event_dir"] == 1).sum())
    print(f"  n tweezer-top events: {n_top:,}  n tweezer-bottom events: {n_bot:,}  total: {len(events):,}")
    if len(events) < 30:
        print("  too few events, skipping")
        return

    for name, sign in [("REVERSAL (fade the matched extreme)", 1), ("CONTINUATION (through it)", -1)]:
        print(f"  -- {name} --")
        for h in FORWARD_HORIZONS_MIN:
            col = f"fwd_ret_{h}m"
            sub = events.dropna(subset=[col])
            if len(sub) < 15:
                print(f"    horizon={h}m: too few obs, skipping")
                continue
            signed = (sub[col] * sub["event_dir"] * sign).to_numpy()
            res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            print(f"    horizon={h}m: n={len(signed):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building Tweezer Top/Bottom signal...")
    sig = build_signal(rth)
    n_events = int(sig["tweezer_fire"].sum())
    print(f"Total tweezer events (2020-2025): {n_events:,}")

    dev = sig[(sig.index.date >= pd.Timestamp(DEV_START).date()) & (sig.index.date <= pd.Timestamp(DEV_END).date())]
    val = sig[(sig.index.date >= pd.Timestamp(VAL_START).date()) & (sig.index.date <= pd.Timestamp(VAL_END).date())]

    run_block(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("The classical Tweezer Top/Bottom pattern (matched adjacent-bar extremes) -- never before")
    print("tested in this program -- distinct from double-top/bottom's own confirmed-swing-point levels.")


if __name__ == "__main__":
    main()
