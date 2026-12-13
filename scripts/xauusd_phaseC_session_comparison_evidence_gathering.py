"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v20.0+) --
XAU/USD track, fifth Discovery-phase screen, first Phase C (time/session)
construction. Per Part I Sec 19's own explicit instruction ("investigate
the Asian, London, New York... sessions... do not assume any one session
is best without testing it"), this applies the track's own first screen's
IDENTICAL, unmodified construction (extreme-move z-score reversal/
continuation, MARGINAL on the New York session -- decisive development
significance, complete validation fade) to the Tokyo (Asian) and London
sessions, to test whether that result is NY-specific or a more general
property of XAU/USD's own price behavior across sessions.

This is a genuinely distinct question from screens 1-4 (which all varied
the CONSTRUCTION on a fixed session): here the construction is held fixed
and the SESSION varies -- directly testing Part I Sec 19's own explicit
requirement not to assume any one session is representative.

Reuses `build_signal`/`run_block` verbatim from the track's own first
screen (Part II Sec II.8) -- only the session filter changes.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC
ledger, 0/60 used). Split-sample discipline (Part I Sec 10) applied: dev
2020-2022, validation 2023-2025, for EACH session independently.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.xauusd_corpus import load_range, resample
from engine.features.xauusd_sessions import session_label
from scripts.xauusd_phaseA_extreme_move_reversal_evidence_gathering import (
    build_signal, run_block, DEV_START, DEV_END, VAL_START, VAL_END,
)


def build_session_5min(df: pd.DataFrame, session_name: str) -> pd.DataFrame:
    bars5 = resample(df, "5min")
    label = session_label(bars5["timestamp"])
    sess = bars5[label == session_name].reset_index(drop=True)
    sess["log_close"] = np.log(sess["close"])
    sess["ret_5m"] = sess["log_close"].diff()
    return sess


def main():
    print("Loading XAU/USD 1-minute Dukascopy corpus 2020-2025...")
    df = load_range(DEV_START, VAL_END)
    print(f"  {len(df):,} 1-minute bars loaded")

    for session_name in ["tokyo", "london", "new_york"]:
        sess = build_session_5min(df, session_name)
        print(f"\n{'#' * 78}\nSESSION: {session_name.upper()} ({len(sess):,} 5-minute bars)\n{'#' * 78}")

        sig = build_signal(sess)
        dev = sig[(sig["timestamp"] >= pd.Timestamp(DEV_START, tz="UTC")) & (sig["timestamp"] <= pd.Timestamp(DEV_END, tz="UTC") + pd.Timedelta(days=1))]
        val = sig[(sig["timestamp"] >= pd.Timestamp(VAL_START, tz="UTC")) & (sig["timestamp"] <= pd.Timestamp(VAL_END, tz="UTC") + pd.Timedelta(days=1))]

        run_block(dev, f"{session_name.upper()} -- DEVELOPMENT block ({DEV_START}..{DEV_END})")
        run_block(val, f"{session_name.upper()} -- VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("XAU/USD track, fifth screen (first Phase C/session construction). Tests whether the track's own")
    print("first screen's NY-session MARGINAL result (Part I Sec 10) is session-specific or general.")
    print("Tokyo and London reported here for the first time; New York reproduces screen 1's own result")
    print("as a consistency check (identical construction, identical data).")


if __name__ == "__main__":
    main()
