"""XAU/USD track (RESEARCH_RULES.md v22.279+) -- the two-sided-rejection-bar
breakout construction just tested on MNQ (v22.279, NULL -- decisively),
applied fresh to XAU/USD's own NY session. Built and parameterized
entirely independently, per Part I Sec 2/22's own cross-asset-
independence requirement -- no assumption the MNQ null transfers.

Mechanism, both tested equally: CONTINUATION (whichever side eventually
breaks does so because that side's own resting liquidity was already
partially consumed by the bar's own two-sided test) vs. REVERSAL (the
eventual breakout is itself a fakeout on the same bar's own already-
exhausted liquidity).

Construction: NY-session-only, pure OHLC. Two-sided rejection bar: upper
-wick ratio >= 0.30 AND lower-wick ratio >= 0.30. Breakout = first
subsequent bar (same day) closing beyond that bar's own high/low.
Forward return signed onto breakout direction.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC
ledger, 1/60 used). Split-sample discipline (Part I Sec 10): dev
2020-2022, validation 2023-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range
from xauusd_continuation_after_absorption_evidence_gathering import build_ny_session

WICK_RATIO_MIN = 0.30
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def find_breakout_events(ny: pd.DataFrame) -> pd.DataFrame:
    o = ny["open"].to_numpy()
    h = ny["high"].to_numpy()
    l = ny["low"].to_numpy()
    c = ny["close"].to_numpy()
    dates = ny["trade_date"].to_numpy()
    rng = h - l
    body_hi = np.maximum(o, c)
    body_lo = np.minimum(o, c)
    with np.errstate(divide="ignore", invalid="ignore"):
        upper_wick = np.where(rng > 0, (h - body_hi) / rng, 0.0)
        lower_wick = np.where(rng > 0, (body_lo - l) / rng, 0.0)
    is_two_sided = (upper_wick >= WICK_RATIO_MIN) & (lower_wick >= WICK_RATIO_MIN)

    n = len(ny)
    direction = np.zeros(n, dtype=int)
    for i in range(n - 1):
        if not is_two_sided[i]:
            continue
        day = dates[i]
        bar_hi, bar_lo = h[i], l[i]
        k = i + 1
        while k < n and dates[k] == day:
            if c[k] > bar_hi:
                direction[k] = 1
                break
            if c[k] < bar_lo:
                direction[k] = -1
                break
            k += 1

    ny = ny.copy()
    ny["break_dir"] = direction
    return ny


def run_block(ny_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = ny_full[(ny_full["trade_date"] >= pd.Timestamp(start).date()) & (ny_full["trade_date"] <= pd.Timestamp(end).date())].copy()
    marked = find_breakout_events(block)
    events = marked[marked["break_dir"] != 0].copy()
    print(f"  n two-sided-rejection-breakout events: {len(events):,} ({(events['break_dir']==1).sum():,} up, {(events['break_dir']==-1).sum():,} down)")
    if len(events) < 30:
        print("  too few events, skipping")
        return

    log_close = np.log(marked["close"])
    for h_min in FORWARD_HORIZONS_MIN:
        fwd = log_close.shift(-h_min) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = sub_fwd * e["break_dir"]
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL/FADE"
        print(f"    horizon={h_min}m: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean}-leaning)")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    ny = build_ny_session(full)

    run_block(ny, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(ny, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests the two-sided-rejection-breakout construction on XAU/USD (MNQ v22.279, NULL) -- built independently.")


if __name__ == "__main__":
    main()
