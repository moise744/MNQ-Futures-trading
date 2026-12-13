"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.2) --
book-grounded ACTIVE-list direction #1 (Part I Sec 25): a **surprise-
conditioned re-test of an already-tested event class** -- Phase A screen
1's own extreme-move-reversal construction (v19.1, MARGINAL: real,
decisive development-block reversal that faded to non-significance, still
correctly signed, in validation), split by a causal, pre-event
"expectedness" proxy.

Book grounding (`books/trades-quotes-and-prices/TQP_SYNTHESIS_AND_RESEARCH_
DIRECTIONS.md`, Sec 2 item 4, Sec 3.2): "asymmetric dynamical liquidity"
means the market's own most-EXPECTED next outcome carries the SMALLEST
impact; a genuine surprise carries more. This motivates testing whether an
extreme move's own forward reversal tendency is concentrated in the
subset where the move was a genuine surprise relative to the market's own
recently-revealed local direction (against the preceding trend), rather
than the subset where the move merely extended/confirmed an already-
established local trend (an outcome the market's own recent order flow
had already partly signalled was likely, per the book's own account).

Deliberately NOT the same conditioning variable as v19.14 (Phase D,
volatility-REGIME conditioning of this identical base mechanism, already
MARGINAL) -- that screen split by the LEVEL of trailing realized
volatility. This screen instead splits by DIRECTIONAL consistency with
the immediately preceding local trend, a genuinely distinct dimension
(magnitude-of-recent-activity vs. direction-of-recent-price-action), to
avoid re-running already-closed work under a new name (Part I Sec 12).

PRE-REGISTERED HYPOTHESIS, stated before any result is seen (Part II Sec
II.12): the reversal tendency should be MORE pronounced/replicable in the
AGAINST-TREND subset (the extreme move contradicts the preceding 30-
minute local trend -- a genuine surprise) than in the CONFIRMS-TREND
subset (the extreme move extends the preceding local trend -- an outcome
already partly anticipated by recent order flow, and thus, per the
book's own account, one that should carry LESS forward information).
Both subsets reported in full regardless of outcome (Part I Sec 12).
Explicitly not a rescue of v19.1's own already-reported result, which
stands unchanged -- this asks which SUBSET carries the more reliable
edge.

Construction: reuses v19.1's own `to_rth`/`build_signal` verbatim (Part
II Sec II.8 reuse discipline). Adds a causal trend-context variable: the
sign of the cumulative return over the 30 minutes immediately preceding
the extreme move's own 5-minute measurement window (non-overlapping with
it by construction -- t-35 to t-5, vs. the extreme move's own t-5 to t).
An extreme move CONFIRMS the trend if its own sign matches this preceding
context; it goes AGAINST the trend otherwise.

Budget-free Discovery-phase screen (Part II Sec II.12) -- NOT a
pre-registered formal hypothesis, no variant budget consumed (MNQ-OHLC
ledger, 0/60 used). Split-sample discipline (Part I Sec 10): dev
2020-2022, validation 2023-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation
from mnq_phaseA_extreme_move_reversal_evidence_gathering import (
    BLOCK_SIZE,
    EXTREME_PERCENTILE,
    FORWARD_HORIZONS,
    build_signal,
    to_rth,
)

TREND_CONTEXT_LAG_START = 35  # minutes back: start of the trend-context window
TREND_CONTEXT_LAG_END = 5     # minutes back: end of the trend-context window (matches ret_5m's own start)
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def add_trend_context(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    # Cumulative return over [t-35, t-5], i.e. the 30 minutes immediately preceding the extreme
    # move's own [t-5, t] measurement window -- causal, non-overlapping with ret_5m by construction.
    df["trend_context_ret"] = df["log_close"].shift(TREND_CONTEXT_LAG_END) - df["log_close"].shift(TREND_CONTEXT_LAG_START)
    return df


def run_block(df: pd.DataFrame, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    valid = df.dropna(subset=["ret_5m_z", "trend_context_ret"])
    hi = valid["ret_5m_z"].quantile(EXTREME_PERCENTILE)
    lo = valid["ret_5m_z"].quantile(1 - EXTREME_PERCENTILE)
    extreme = valid[(valid["ret_5m_z"] >= hi) | (valid["ret_5m_z"] <= lo)].copy()
    print(f"  extreme-move bars: {len(extreme):,}")

    move_sign = np.sign(extreme["ret_5m"])
    trend_sign = np.sign(extreme["trend_context_ret"])
    confirms = (move_sign == trend_sign) & (trend_sign != 0)
    against = (move_sign != trend_sign) & (trend_sign != 0)

    for subset_name, mask in [("CONFIRMS preceding trend", confirms), ("AGAINST preceding trend (surprise)", against)]:
        sub = extreme[mask]
        print(f"\n  --- {subset_name}, n={len(sub):,} ---")
        if len(sub) < 100:
            print("    too few events, skipping")
            continue
        for h in FORWARD_HORIZONS:
            s = sub.dropna(subset=[f"fwd_ret_{h}m"])
            if len(s) < 100:
                print(f"    horizon={h}m: too few obs, skipping")
                continue
            xs = s["ret_5m_z"].to_numpy()
            ys = s[f"fwd_ret_{h}m"].to_numpy()
            res = block_bootstrap_correlation(xs.tolist(), ys.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            interp = "REVERSAL-leaning" if res.point_estimate < 0 else "CONTINUATION-leaning"
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            print(f"    horizon={h}m: n={len(s):,}, r={res.point_estimate:+.4f} [{interp}], p={res.p_value:.4f} "
                  f"[{sig}], CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    print(f"RTH bars loaded: {len(rth):,}, {rth.index.min()} .. {rth.index.max()}")

    sig = build_signal(rth)
    sig = add_trend_context(sig)

    dev = sig[(sig.index.date >= pd.Timestamp(DEV_START).date()) & (sig.index.date <= pd.Timestamp(DEV_END).date())]
    val = sig[(sig.index.date >= pd.Timestamp(VAL_START).date()) & (sig.index.date <= pd.Timestamp(VAL_END).date())]

    run_block(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Book-grounded ACTIVE direction #1. Pre-registered expectation: reversal more pronounced in the")
    print("AGAINST-TREND (surprise) subset than the CONFIRMS-TREND subset. Both subsets reported regardless")
    print("of outcome (Part I Sec 12). Not a rescue of v19.1's own pooled result, which stands unchanged.")


if __name__ == "__main__":
    main()
