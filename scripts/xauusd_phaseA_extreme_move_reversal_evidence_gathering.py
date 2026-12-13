"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v20.0+) --
the XAU/USD track's own FIRST Discovery-phase screen under the current
active program. Per Part I Sec 25's own independent XAU/USD research order
("short-term momentum and reversal" first) and Part I Sec 2's explicit
independence requirement (XAU/USD must not inherit MNQ's own parameters,
thresholds, or assumptions), this mirrors the SHAPE of MNQ's own first
Phase A screen (extreme-move z-score -> reversal/continuation,
MNQ_OHLC_PHASEA_EXTREME_MOVE_REVERSAL_EVIDENCE_GATHERING.md, RESEARCH_RULES.md
v19.1) but is constructed, parameterized, and tested entirely fresh on
XAU/USD's own data -- nothing assumed to transfer (Part II Sec II.11).

This is NOT a resumption of the archived, frozen FX/gold macro-causal-model
track (pre-v18/v18, ledger 65/65 used) -- that ledger's own specific,
already-closed hypotheses are not reopened. This is a genuinely new
Discovery-phase screen under the CURRENT active program, reusing only
already-verified DATA INFRASTRUCTURE (`engine/xauusd_corpus.py`,
`engine/features/xauusd_sessions.py`, both from the Phase 2/3 XAU/USD
track) per Part II Sec II.8's reuse discipline -- not any hypothesis,
construction, or result from that archived ledger.

Data (Part I Sec 3): XAU/USD 1-minute Dukascopy corpus, BID-close-based
OHLC with a real spread column (Part I Sec 3's own price-construction
disclosure requirement) -- resampled to 5-minute bars. Pure OHLC/time only,
no volume (this feed's own "volume" column is exchange-reported zero for
this vendor, not a genuine tick-volume proxy -- verified before use,
not assumed).

Session choice (Part I Sec 19): the New York session specifically, as the
most directly comparable window to MNQ's own RTH-hour framing, using the
already-built `session_label` function (a stated, documented convention,
not a validated finding in itself). Other sessions (Asian, London,
overlap) are natural follow-up screens, not run here.

Construction: 5-minute log return, z-scored against a trailing ROLLING
BAR-COUNT window of the same NY-session 5-minute return series (2000 bars
~= several weeks of NY-session bars) rather than a "trailing N calendar
days" measure -- a deliberate, disclosed adaptation for a near-continuous-
session instrument, avoiding the day-boundary ambiguity a calendar-day
measure would introduce for gold (unlike MNQ's own single daily RTH
session). Top/bottom decile = "extreme move." Forward 5/10/15-minute
return as target (matching this program's own established short-horizon
convention, Part I Sec 7).

Mechanism, named loser (Part II Sec II.6): same two competing stories
tested on every extreme-move screen this program has run -- REVERSAL
(overextension/exhaustion, late momentum-chasers as the losing side) vs.
CONTINUATION (informed flow persisting, contrarian fade-traders as the
losing side). Neither assumed.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC
ledger, Part III, 0/60 used). Split-sample discipline (Part I Sec 10)
applied from the very first test, exactly as MNQ's own first screen did:
dev 2020-2022, validation 2023-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.xauusd_corpus import load_range, resample
from engine.features.xauusd_sessions import session_label
from engine.features.significance import block_bootstrap_correlation

FORWARD_HORIZONS_BARS = [1, 2, 3]  # on 5-minute bars: 5/10/15-minute forward horizons
VOL_WINDOW_BARS = 2000
EXTREME_DECILE = 0.10
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_ny_5min(df: pd.DataFrame) -> pd.DataFrame:
    bars5 = resample(df, "5min")
    label = session_label(bars5["timestamp"])
    ny = bars5[label == "new_york"].reset_index(drop=True)
    ny["log_close"] = np.log(ny["close"])
    ny["ret_5m"] = ny["log_close"].diff()
    return ny


def build_signal(ny: pd.DataFrame) -> pd.DataFrame:
    ny = ny.copy()
    roll_mean = ny["ret_5m"].rolling(VOL_WINDOW_BARS, min_periods=200).mean()
    roll_std = ny["ret_5m"].rolling(VOL_WINDOW_BARS, min_periods=200).std()
    ny["z"] = (ny["ret_5m"] - roll_mean) / roll_std
    for h in FORWARD_HORIZONS_BARS:
        ny[f"fwd_ret_{h}"] = ny["log_close"].shift(-h) - ny["log_close"]
    return ny


def run_block(ny: pd.DataFrame, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    valid = ny.dropna(subset=["z"])
    lo_thresh = valid["z"].quantile(EXTREME_DECILE)
    hi_thresh = valid["z"].quantile(1 - EXTREME_DECILE)
    extreme = valid[(valid["z"] <= lo_thresh) | (valid["z"] >= hi_thresh)].copy()
    extreme["move_dir"] = np.sign(extreme["z"])
    print(f"  n NY-session 5-min bars total: {len(valid):,}; extreme-decile bars: {len(extreme):,}")

    for h in FORWARD_HORIZONS_BARS:
        col = f"fwd_ret_{h}"
        sub = extreme.dropna(subset=[col])
        if len(sub) < 100:
            print(f"    horizon={h * 5}m: too few obs (n={len(sub)}), skipping")
            continue
        signed_fwd = sub["move_dir"] * sub[col]
        res = block_bootstrap_correlation(sub["move_dir"].tolist(), sub[col].tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        mean_signed = signed_fwd.mean()
        interp = "CONTINUATION" if mean_signed > 0 else "REVERSAL"
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"    horizon={h*5}m: n={len(sub):,}, r={res.point_estimate:+.4f}, mean_signed_ret={mean_signed:+.6f} "
              f"[{interp}], p={res.p_value:.4f} [{sig}], CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}]")


def main():
    print("Loading XAU/USD 1-minute Dukascopy corpus 2020-2025 (dev+validation range)...")
    df = load_range(DEV_START, VAL_END)
    print(f"  {len(df):,} 1-minute bars loaded, {df['timestamp'].min()} .. {df['timestamp'].max()}")

    print("Resampling to 5-minute bars, restricting to New York session (session_label, reused)...")
    ny = build_ny_5min(df)
    print(f"  {len(ny):,} NY-session 5-minute bars")

    sig = build_signal(ny)
    sig["date"] = sig["timestamp"].dt.date

    dev = sig[(sig["timestamp"] >= pd.Timestamp(DEV_START, tz="UTC")) & (sig["timestamp"] <= pd.Timestamp(DEV_END, tz="UTC") + pd.Timedelta(days=1))]
    val = sig[(sig["timestamp"] >= pd.Timestamp(VAL_START, tz="UTC")) & (sig["timestamp"] <= pd.Timestamp(VAL_END, tz="UTC") + pd.Timedelta(days=1))]

    run_block(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("XAU/USD track's own first screen under the current program (Part I Sec 25). Split-sample")
    print("discipline (Part I Sec 10): a result is only described as encouraging if BOTH development and")
    print("validation independently show the same sign and clear significance -- applied from this very")
    print("first test, exactly as MNQ's own first screen did.")


if __name__ == "__main__":
    main()
