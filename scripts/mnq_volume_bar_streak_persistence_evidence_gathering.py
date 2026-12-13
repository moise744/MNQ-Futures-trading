"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.306+) --
Alternative-sampling directional discovery track for MNQ (owner-directed,
2026-09-10). Screen #1: does sampling by VOLUME rather than clock time
reveal a directional-persistence effect that fixed 1-minute bars hide or
dilute?

Named loser, market-behavior mechanism (Part I Sec 13): on a volume bar,
each bar represents a constant amount of trading activity. A streak of N
consecutive same-direction volume bars therefore reflects genuinely
sustained one-sided pressure PER UNIT OF PARTICIPATION -- unlike a
fixed-time-bar streak, which mixes bars from busy and quiet periods of
equal duration but wildly different information content (the exact
critique Lopez de Prado raises against clock-time sampling, AFML Ch. 2).
CONTINUATION account: the streak reflects a genuine, still-unfolding
directional imbalance that should persist over the next few volume
bars. REVERSAL/EXHAUSTION account: a streak this activity-dense reflects
a climactic push that is more likely near its own end. Both tested with
equal seriousness -- neither assumed.

Causal-by-design (learned directly from MNQ_SMBR1's own confirmed
retrospective-lookahead flaw, v22.100, and reapplied proactively per
v22.258's own standing discipline): fires at the volume bar that FIRST
completes a streak of length >= MIN_STREAK, using only that bar and
prior bars -- never requiring knowledge of whether the streak continues
or breaks afterward. Forward return is measured in VOLUME-BAR units
(1/3/5 bars forward), not clock-time minutes -- a genuine, disclosed
feature of this representation, not an oversight; a volume-bar horizon
corresponds to a variable, activity-dependent amount of real time.

Data scope: OHLC+volume only (Part I Sec 3), no macro/cross-asset/MBO/
options data, per the owner's own standing Track-B redirect. Volume
bars built via engine.features.alt_bars.build_volume_bars (already
boundary-case validated), threshold causal (trailing 20-day average
daily volume / 60 target bars/day), no cross-day bars.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Split-sample discipline (Part I Sec 10): dev 2020-2022,
validation 2023-2025, split on the alt-bar's own END timestamp.
MNQ_CAA1/XAUUSD_ARLB1 are entirely untouched by this work.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.alt_bars import build_volume_bars
from engine.features.significance import block_bootstrap_mean
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth

MIN_STREAK = 3
FORWARD_HORIZONS_BARS = [1, 3, 5]
BLOCK_SIZE = 30  # in units of "bets" (non-overlapping event count), matching program convention
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_signal(bars: pd.DataFrame) -> pd.DataFrame:
    bars = bars.copy()
    bars["direction"] = np.sign(bars["close"] - bars["open"])
    # streak length so far, ending at (and including) this bar, using only
    # this bar and prior bars -- fires the FIRST time streak reaches MIN_STREAK
    d = bars["direction"].to_numpy()
    streak = np.zeros(len(d), dtype=int)
    for i in range(len(d)):
        if d[i] == 0:
            streak[i] = 0
        elif i > 0 and d[i] == d[i - 1] and streak[i - 1] > 0:
            streak[i] = streak[i - 1] + 1
        else:
            streak[i] = 1
    bars["streak"] = streak
    # event = the bar where streak FIRST reaches MIN_STREAK (not every bar
    # thereafter -- avoids overlapping/redundant events from one long run)
    is_event = (streak == MIN_STREAK)
    bars["is_event"] = is_event

    log_close = np.log(bars["close"])
    for h in FORWARD_HORIZONS_BARS:
        bars[f"fwd_ret_{h}b"] = log_close.shift(-h) - log_close
    return bars


def run_block(bars: pd.DataFrame, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    events = bars[bars["is_event"]].copy()
    print(f"  n streak-completion events (>= {MIN_STREAK} consecutive same-direction volume bars): {len(events):,}")
    if len(events) < 30:
        print("  too few events, skipping")
        return

    for h in FORWARD_HORIZONS_BARS:
        col = f"fwd_ret_{h}b"
        sub = events.dropna(subset=[col])
        signed = sub[col] * sub["direction"]
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL"
        print(f"    horizon={h} volume-bar(s): n={len(sub):,}, mean_signed_ret={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean}-leaning)")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building causal volume bars over the full 2020-2025 RTH corpus (target 60 bars/day)...")
    vbars = build_volume_bars(rth, window_days=20, target_bars_per_day=60)
    print(f"Total volume bars constructed: {len(vbars):,}")

    sig = build_signal(vbars)

    dev = sig[(sig.index.date >= pd.Timestamp(DEV_START).date()) & (sig.index.date <= pd.Timestamp(DEV_END).date())]
    val = sig[(sig.index.date >= pd.Timestamp(VAL_START).date()) & (sig.index.date <= pd.Timestamp(VAL_END).date())]

    run_block(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Tests directional-streak persistence sampled in VOLUME-BAR (activity) time rather than")
    print("clock time -- a genuinely fresh representation, distinct from every prior 1-minute-bar streak screen.")


if __name__ == "__main__":
    main()
