"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.119+) --
a genuinely fresh candlestick construction never tested in this program:
the classical "Three White Soldiers" / "Three Black Crows" pattern --
distinct from every prior streak construction (which required only same
-direction CLOSES, e.g. v19.2's own streak-length screen and the
already-closed streak+body-shape family) because this additionally
requires each bar's own CLOSE LOCATION within its own range to be
extreme (a "strong close," genuine conviction sustained through to the
close of each individual bar, not merely net direction).

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: CONTINUATION account -- three consecutive bars each
closing strongly near their own extreme reflects genuine, sustained
buying/selling pressure that persists into the next bars, favoring
continuation; EXHAUSTION/CLIMAX account -- three consecutive
strong-conviction closes in the same direction is a classical technical
"climax" signal (the pattern is traditionally read as a reversal warning
by some practitioners specifically because it signals an overextended,
soon-to-reverse move), favoring reversal. This is exactly the kind of
well-known, decades-old classical TA pattern the staleness gate
(Part II Sec II.7) expects may carry no genuine incremental signal.

Construction: RTH-only, pure OHLC. A streak of exactly 3 consecutive
bars qualifies when: each bar's own close is on the same side of its
own open (all bullish or all bearish), AND each bar's own close sits in
the outer quartile of its own high-low range (top 25% for bullish,
bottom 25% for bearish) -- a "strong close" on every bar, not just the
last one. Event fires at the 3rd (final) bar of the pattern -- this
requires only bars already observed (i-2, i-1, i), no future
information, genuinely causal by construction (distinct from the
already-shelved MNQ_SMBR1's own retrospective-final-bar flaw, since
here "final" means the pattern is complete AS OF this bar, not that a
longer streak failed to continue afterward). Forward return signed onto
the pattern's own direction.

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

STRONG_CLOSE_QUANTILE = 0.25
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def find_patterns(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    o, h, l, c = df["open"].to_numpy(), df["high"].to_numpy(), df["low"].to_numpy(), df["close"].to_numpy()
    rng = h - l
    close_dir = np.sign(c - o)
    # close_loc: 0 = at the low, 1 = at the high
    with np.errstate(divide="ignore", invalid="ignore"):
        close_loc = np.where(rng > 0, (c - l) / rng, 0.5)

    n = len(df)
    pattern_dir = np.zeros(n, dtype=int)
    for i in range(2, n):
        window_dir = close_dir[i - 2:i + 1]
        window_loc = close_loc[i - 2:i + 1]
        if np.all(window_dir == 1) and np.all(window_loc >= 1 - STRONG_CLOSE_QUANTILE):
            pattern_dir[i] = 1  # three white soldiers
        elif np.all(window_dir == -1) and np.all(window_loc <= STRONG_CLOSE_QUANTILE):
            pattern_dir[i] = -1  # three black crows

    df["pattern_dir"] = pattern_dir
    return df


def run_block(rth_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = rth_full[(rth_full.index >= pd.Timestamp(start, tz=rth_full.index.tz)) &
                      (rth_full.index <= pd.Timestamp(end, tz=rth_full.index.tz))]
    marked = find_patterns(block)
    events = marked[marked["pattern_dir"] != 0]
    print(f"  n patterns: {len(events):,} (white soldiers: {(events['pattern_dir']==1).sum():,}, "
          f"black crows: {(events['pattern_dir']==-1).sum():,})")

    log_close = np.log(marked["close"])
    for h in FORWARD_HORIZONS_MIN:
        fwd = log_close.shift(-h) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = sub_fwd * e["pattern_dir"]
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL/EXHAUSTION"
        print(f"    horizon={h}m: n={len(signed):,}, mean={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean}-leaning)")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    run_block(rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Tests the classical 'Three White Soldiers/Black Crows' pattern (strong-close streaks) --")
    print("genuinely distinct from generic direction-only streaks already tested on this program.")


if __name__ == "__main__":
    main()
