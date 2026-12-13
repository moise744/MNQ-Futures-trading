"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.337+)
-- Track B, a genuinely fresh BASE mechanism: the session's own causal
cumulative VWAP SLOPE (rate of change), not its LEVEL or DEVIATION --
distinct from every prior VWAP screen this program has run (deviation
from VWAP, v22.25/49-50, MARGINAL/NULL; rejection wick at VWAP, v22.113,
NULL; VWAP band absorption, v22.244, NULL; open vs. prior VWAP, v22.214,
NULL; VWAP-TWAP spread, v22.284, NULL) -- all of those use VWAP as a
LEVEL or reference point; this uses VWAP as a smoothed TREND-FOLLOWING
indicator and asks whether its own slope reversing sign marks a genuine
turning point.

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: CONTINUATION account -- a VWAP slope flip reflects a
genuine shift in the session's own volume-weighted center of gravity,
plausibly driven by a real change in participant behavior (e.g. large
institutional VWAP-benchmarked orders now flowing the other way), and
should continue once established; late holders of the prior trend are
the losing counterparty. REVERSAL/WHIPSAW account -- a VWAP slope flip
this early (confirmed only 1 bar after the actual sign change) is noisy
and mean-reverting, with the "flip" itself often marking an over-
extension that promptly reverses back toward the VWAP's own longer trend;
traders chasing the fresh flip are the losing counterparty.

Construction: RTH-only, OHLC+volume. Causal within-day cumulative VWAP
(typical price x volume, resets daily, no lookahead). Slope = VWAP[t] -
VWAP[t-5] (a 5-bar rate of change). A flip event fires at the bar
immediately AFTER the slope's own sign change, once that new sign is
confirmed to hold for one additional bar (a genuinely causal, real-time-
observable confirmation, not a forward-looking one -- the event fires at
the confirming bar's own close, using only that bar and prior bars).
Forward return signed onto CONTINUATION (matching the new slope's own
sign) and REVERSAL (against it, i.e. back toward the OLD slope's sign).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Split-sample discipline (Part I Sec 10): dev 2020-2022,
validation 2023-2025.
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

SLOPE_WINDOW_BARS = 5
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_signal(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    typical = (rth["high"] + rth["low"] + rth["close"]) / 3.0
    pv = typical * rth["volume"]
    cum_pv = pv.groupby(rth["trade_date"]).cumsum()
    cum_v = rth["volume"].groupby(rth["trade_date"]).cumsum()
    rth["vwap"] = cum_pv / cum_v.replace(0, np.nan)

    slope = rth.groupby("trade_date")["vwap"].diff(SLOPE_WINDOW_BARS)
    rth["slope"] = slope
    rth["slope_sign"] = np.sign(slope)

    n = len(rth)
    dates = rth["trade_date"].to_numpy()
    sign_arr = rth["slope_sign"].to_numpy()
    fires = np.zeros(n, dtype=bool)
    new_sign = np.zeros(n, dtype=int)
    for i in range(2, n):
        if dates[i] != dates[i - 1] or dates[i] != dates[i - 2]:
            continue
        s0, s1, s2 = sign_arr[i - 2], sign_arr[i - 1], sign_arr[i]
        if np.isnan(s0) or np.isnan(s1) or np.isnan(s2) or s0 == 0 or s1 == 0 or s2 == 0:
            continue
        # a flip occurred between bar i-2 and i-1 (s1 differs from s0), and the new sign s1
        # is confirmed still holding at bar i (s2 == s1) -- fires at bar i, using only
        # information through bar i, genuinely causal, no forward lookahead.
        if s1 != s0 and s2 == s1:
            fires[i] = True
            new_sign[i] = int(s1)

    rth["flip_fire"] = fires
    rth["flip_new_sign"] = new_sign
    log_close = np.log(rth["close"])
    for h in FORWARD_HORIZONS_MIN:
        rth[f"fwd_ret_{h}m"] = log_close.shift(-h) - log_close
    return rth


def run_block(df: pd.DataFrame, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    events = df[df["flip_fire"] & (df["flip_new_sign"] != 0)]
    print(f"  n VWAP-slope-flip events: {len(events):,}")
    if len(events) < 30:
        print("  too few events, skipping")
        return

    for name, sign in [("CONTINUATION (matches new slope sign)", 1), ("REVERSAL (back toward old slope sign)", -1)]:
        print(f"  -- {name} --")
        for h in FORWARD_HORIZONS_MIN:
            col = f"fwd_ret_{h}m"
            sub = events.dropna(subset=[col])
            if len(sub) < 15:
                print(f"    horizon={h}m: too few obs, skipping")
                continue
            signed = (sub[col] * sub["flip_new_sign"] * sign).to_numpy()
            res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            print(f"    horizon={h}m: n={len(signed):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building causal VWAP slope-flip signal...")
    sig = build_signal(rth)
    n_events = int(sig["flip_fire"].sum())
    print(f"Total VWAP-slope-flip events (2020-2025): {n_events:,}")

    dev = sig[(sig.index.date >= pd.Timestamp(DEV_START).date()) & (sig.index.date <= pd.Timestamp(DEV_END).date())]
    val = sig[(sig.index.date >= pd.Timestamp(VAL_START).date()) & (sig.index.date <= pd.Timestamp(VAL_END).date())]

    run_block(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("A genuinely fresh use of VWAP -- as a smoothed trend-following slope, not a level")
    print("or deviation reference, never before tested in this program.")


if __name__ == "__main__":
    main()
