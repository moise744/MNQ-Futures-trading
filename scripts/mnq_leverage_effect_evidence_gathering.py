"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.38+) --
a direct test, on MNQ, of the book's own "leverage effect" finding
(Trades, Quotes and Prices, Ch. 2, cited repeatedly in this program's own
synthesis, `books/trades-quotes-and-prices/TQP_SYNTHESIS_AND_RESEARCH_
DIRECTIONS.md`, Sec 2 point 6 and Sec 3.3): "past returns predict future
volatility (negative returns raise it) but past volatility does not
predict the sign of future returns." The DIRECTION half of that claim
(volatility does not predict return sign) has already been used
repeatedly in this program as a reason NOT to build certain direction
hypotheses (v22.2's own regime split, among others) -- but the MAGNITUDE
half (negative returns specifically, not just large moves generically,
raise future volatility) has never itself been directly tested on MNQ as
its own standalone screen. This closes that gap.

CRITICAL DESIGN POINT, stated before any result is seen: "a large move
precedes higher future volatility" is close to definitionally true
(ordinary volatility clustering/ARCH-type behavior, already established
via the clustering-ratio work, v22.1) and would be a trivial, uninformative
confirmation on its own. The genuinely falsifiable claim in "leverage
effect" is the SIGN asymmetry SPECIFICALLY: for a given MAGNITUDE of past
return, does a NEGATIVE return predict MORE future volatility than an
equally-sized POSITIVE return? This screen controls for magnitude
explicitly (splitting into magnitude terciles first) before comparing
negative- vs positive-signed subsets within each tercile -- isolating the
sign asymmetry from the already-known, uninteresting magnitude-clustering
effect.

This is a QUESTION A (magnitude) screen only, per RESEARCH_RULES.md Sec 6 -- it
makes no claim about return DIRECTION and must never be read as one. A
finding here would not, by itself, be a tradeable directional edge -- it
would be a further piece of mechanism-inventory groundwork (e.g. for
future asymmetric-stop-sizing or volatility-regime-timing work), reported
honestly as such regardless of outcome.

Mechanism, named loser (Part II Sec II.6) -- the book's own account, not
independently re-derived here: financial/leverage-ratio effects (a price
decline mechanically increases a firm's or position's effective leverage,
raising subsequent return volatility) or a volatility-feedback/risk-
premium account (bad news raises perceived risk directly, independent of
leverage) -- both are candidate explanations in the literature for the
same empirical asymmetry; this screen tests whether the asymmetry itself
is present on MNQ, not which of these two accounts is correct.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered formal hypothesis, no additional variant budget consumed
(MNQ-OHLC ledger, 1/60 used by the already-logged MNQ_CAA1 trial). Split-
sample discipline (Part I Sec 10) applied from the first run: dev
2020-2022, validation 2023-2025. Data scope: pure OHLC only, RTH session
only (Part I Sec 3).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_difference, block_bootstrap_mean
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth

PAST_WINDOW_BARS = 30  # trailing window for the "past return," matching the clustering-ratio screen's own convention (v22.1)
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_signal(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    log_close = np.log(rth["close"])
    rth["past_ret"] = log_close.diff(PAST_WINDOW_BARS)  # causal: uses only bars up to and including "now"
    one_min_ret = log_close.diff(1)
    # Forward realized volatility: std of the NEXT h one-minute log returns (bars t+1..t+h) --
    # a purely forward-looking TARGET (not a feature), so no lookahead concern for the past_ret feature itself.
    for h in FORWARD_HORIZONS_MIN:
        fwd_rets = pd.concat({i: one_min_ret.shift(-i) for i in range(1, h + 1)}, axis=1)
        rth[f"fwd_vol_{h}m"] = fwd_rets.std(axis=1)
    return rth


def run_block(rth_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = rth_full[(rth_full.index.date >= pd.Timestamp(start).date()) & (rth_full.index.date <= pd.Timestamp(end).date())]
    valid = block.dropna(subset=["past_ret"])
    abs_ret = valid["past_ret"].abs()
    terciles = pd.qcut(abs_ret, 3, labels=["small", "medium", "large"])
    print(f"  n valid bars: {len(valid):,}")

    for h in FORWARD_HORIZONS_MIN:
        print(f"\n  --- forward horizon = {h}m ---")
        for tercile in ["small", "medium", "large"]:
            mask = terciles == tercile
            sub = valid.loc[mask, ["past_ret", f"fwd_vol_{h}m"]].dropna()
            neg = sub[sub["past_ret"] < 0][f"fwd_vol_{h}m"]
            pos = sub[sub["past_ret"] > 0][f"fwd_vol_{h}m"]
            if len(neg) < 30 or len(pos) < 30:
                print(f"    |magnitude|={tercile}: too few observations, skipping")
                continue
            res_diff = block_bootstrap_difference(neg.tolist(), pos.tolist(), BLOCK_SIZE, BLOCK_SIZE, n_bootstrap=2000, seed=0)
            diff = res_diff.point_estimate
            sig = "SIGNIFICANT" if res_diff.p_value < 0.05 else "not significant"
            lean = "LEVERAGE-EFFECT-CONSISTENT (neg > pos)" if diff > 0 else "OPPOSITE (pos > neg)"
            print(f"    |magnitude|={tercile}: n_neg={len(neg):,}, fwd_vol|neg={neg.mean():.6f}; "
                  f"n_pos={len(pos):,}, fwd_vol|pos={pos.mean():.6f}; diff(neg-pos)={diff:+.6f}, "
                  f"p={res_diff.p_value:.4f} [{sig}] [{lean}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth = build_signal(rth)

    run_block(rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("QUESTION A (magnitude) ONLY -- tests the book's own leverage-effect finding (Ch. 2) directly on")
    print("MNQ, controlling for |past return| magnitude via terciles to isolate the sign asymmetry from")
    print("ordinary volatility clustering. Never treated as directional evidence (RESEARCH_RULES.md Sec 6).")


if __name__ == "__main__":
    main()
