"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.112+) --
a genuinely novel combination never tested in this program: a REJECTION
WICK specifically at the session's own causal VWAP, combining two
components each already tested individually and found NULL in their
own generic forms -- VWAP as a reference level (only tested as an
extreme-DEVIATION construction so far, v22.25, NULL) and rejection-
candle geometry (only tested with NO specific reference level, v19.3,
NULL). The combination is motivated independently: VWAP is a widely
watched intraday "fair value" anchor, and a rejection specifically AT
that anchor may carry more information than either a generic wick or a
deviation extreme with no anchor-testing behavior.

MARKET STATE -> EVENT -> MICROSTRUCTURE REACTION (Sec 16): MARKET STATE
= the session's own causal cumulative VWAP (reused verbatim from
v22.25). EVENT = a bar's own low crosses below VWAP but its own close
recovers back above it (bullish rejection), or the mirror (bearish
rejection) -- i.e. VWAP is tested and rejected within a single bar.
MICROSTRUCTURE REACTION = forward return signed onto the rejection's
own implied (closing) direction.

Mechanism, named loser (Part II Sec II.6): VWAP-anchored participants
(VWAP-benchmarked execution algorithms, informed value-based buyers/
sellers) defend the level -- a brief intrabar breach that fails to hold
plausibly reflects that defense, wrong-footing the aggressor who
briefly pushed through. A NO-EFFECT/pure-noise account (rejection-candle
geometry showed nothing generically, v19.3) is tested with equal
seriousness -- the staleness/generic-null precedent for BOTH components
individually is disclosed up front as a real reason to expect this may
simply replicate those nulls.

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
from mnq_vwap_deviation_evidence_gathering import compute_causal_vwap

FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def find_rejections(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    low, high, close, vwap = rth["low"].to_numpy(), rth["high"].to_numpy(), rth["close"].to_numpy(), rth["vwap"].to_numpy()
    n = len(rth)
    rej_dir = np.zeros(n, dtype=int)
    for i in range(n):
        v = vwap[i]
        if np.isnan(v):
            continue
        if low[i] < v <= close[i]:
            rej_dir[i] = 1
        elif high[i] > v >= close[i]:
            rej_dir[i] = -1
    rth["rej_dir"] = rej_dir
    return rth


def run_block(rth_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = rth_full[(rth_full.index >= pd.Timestamp(start, tz=rth_full.index.tz)) &
                      (rth_full.index <= pd.Timestamp(end, tz=rth_full.index.tz))]
    marked = find_rejections(block)
    events = marked[marked["rej_dir"] != 0]
    print(f"  n rejections: {len(events):,} ({(events['rej_dir']==1).sum():,} bullish, "
          f"{(events['rej_dir']==-1).sum():,} bearish)")

    log_close = np.log(marked["close"])
    for h in FORWARD_HORIZONS_MIN:
        fwd = log_close.shift(-h) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = sub_fwd * e["rej_dir"]
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "CONTINUATION (confirms rejection)" if res.point_estimate > 0 else "REVERSAL (contradicts rejection)"
        print(f"    horizon={h}m: n={len(signed):,}, mean={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth = compute_causal_vwap(rth)

    run_block(rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests a single-bar rejection wick specifically at the session's own causal VWAP -- a novel")
    print("combination of two individually-already-NULL components (VWAP deviation, generic rejection candle).")


if __name__ == "__main__":
    main()
