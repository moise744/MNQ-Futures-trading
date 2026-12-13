"""MBO Microstructure Track -- Intraday Range-Exhaustion Overlay Experiment
(owner directive, 2026-09-24): "does MBO distinguish genuine order-flow
exhaustion/absorption from a temporary pause before continuation... this
is an investigation, not an assumption." Distinct from the H_S-specific
overlay experiments (Parts 1/2, v22.455/457) -- this is the OTHER overlay
experiment named explicitly in the original directive, applied generally
to any extreme intraday move, not specifically to H_S's own value-area
breakdowns.

Reuses the already-cached 5-minute bin data from Hypothesis Family #1
(`reports/_mbo_cache/absorption_bins_2020.parquet` / `_2026.parquet`,
40 sampled RTH days per period, real aggressor-signed flow) -- no new MBO
file loading needed.

Construction, fully causal (each classification uses only bar i and i+1,
already-completed data; forward return measured only from bar i+1 onward):
  1. An "extreme move" bar i: top-decile |signed_flow| within its own
     period's pooled population (same convention as Hypothesis Family #1).
  2. A "pause" bar i+1 immediately following it: |bar_return| in the
     bottom tercile of the period's own pooled |bar_return| distribution
     -- price visibly stalled.
  3. Among PAUSE bars, split by bar i+1's own order-flow INTENSITY
     (|signed_flow|, not direction): HIGH tercile = "FALSE PAUSE" (flow
     never actually stopped even though price did -- a coiled/still-
     pressured candidate); LOW tercile = "TRUE EXHAUSTION" (flow itself
     also tapered off -- a genuine quieting candidate).
  4. Forward return at 5/15/30-minute horizons from bar i+1's own close,
     signed onto the ORIGINAL extreme move's own direction (bar i) --
     positive means the pause eventually resolves as CONTINUATION of the
     original move; negative means REVERSAL or no follow-through.

Pre-registered, both accounts stated with equal seriousness:
  FALSE PAUSE (still-elevated flow during a price stall) -> CONTINUATION
    predicted (the move isn't over, price just caught its breath).
  TRUE EXHAUSTION (flow itself tapered) -> REVERSAL/NO-FOLLOW-THROUGH
    predicted (the move genuinely ran out of participants).
Both reported regardless of outcome.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean

HORIZONS = {"5m": 1, "15m": 3, "30m": 6}


def _self_test():
    """Synthetic 6-bar sequence within one day: bar0 EXTREME (signed_flow
    huge, +1000), bar1 PAUSE+FALSE (small |return|, but flow still large,
    +900 -- same sign as bar0), bar2..bar5 subsequent bars with known
    closes so the 5m/15m forward returns from bar1 are hand-checkable.
    Expect: direction=+1 (bar0's own sign); 5m fwd return (bar2-bar1 close)
    and 15m fwd return (bar4-bar1 close, i.e. offset 3) computed correctly
    and signed by direction."""
    closes = [100.0, 100.5, 101.0, 103.0, 99.0, 98.0]
    signed_flow = [1000.0, 900.0, 10.0, 5.0, 5.0, 5.0]
    bar_return = [np.nan, 0.5, 0.5, 2.0, -4.0, -1.0]
    df = pd.DataFrame({"close": closes, "signed_flow": signed_flow, "bar_return": bar_return})

    i, j = 0, 1   # extreme bar, pause bar
    direction = np.sign(df["signed_flow"].iloc[i])
    assert direction == 1
    fwd_5m = direction * (df["close"].iloc[j + 1] - df["close"].iloc[j])
    fwd_15m = direction * (df["close"].iloc[j + 3] - df["close"].iloc[j])
    # fwd_5m = close[2]-close[1] = 101.0-100.5 = 0.5; fwd_15m = close[4]-close[1] = 99.0-100.5 = -1.5
    assert abs(fwd_5m - 0.5) < 1e-9, f"expected 0.5, got {fwd_5m}"
    assert abs(fwd_15m - (-1.5)) < 1e-9, f"expected -1.5, got {fwd_15m}"
    print("Self-test passed (extreme-move-direction sign convention and forward-return offset arithmetic correct).")


def run_period(bins: pd.DataFrame, label: str):
    bins = bins.copy()
    flow_thr = bins["signed_flow"].abs().quantile(0.90)
    ret_lo = bins["bar_return"].abs().quantile(1 / 3)
    intensity_lo, intensity_hi = bins["signed_flow"].abs().quantile([1 / 3, 2 / 3])

    rows = []
    for day, g in bins.groupby("date"):
        g = g.reset_index(drop=True)
        n = len(g)
        for i in range(n - 1):
            if abs(g["signed_flow"].iloc[i]) < flow_thr:
                continue
            j = i + 1
            if abs(g["bar_return"].iloc[j]) > ret_lo:
                continue   # not a pause -- price kept moving
            direction = np.sign(g["signed_flow"].iloc[i])
            if direction == 0:
                continue
            intensity = abs(g["signed_flow"].iloc[j])
            if intensity >= intensity_hi:
                bucket = "FALSE_PAUSE"
            elif intensity <= intensity_lo:
                bucket = "TRUE_EXHAUSTION"
            else:
                continue
            for h_label, h in HORIZONS.items():
                k = j + h
                if k >= n:
                    continue
                fwd = direction * (g["close"].iloc[k] - g["close"].iloc[j])
                rows.append({"bucket": bucket, "horizon": h_label, "signed_fwd": fwd})
    out = pd.DataFrame(rows)
    print(f"\n[{label}] total qualifying (extreme -> pause) events, both buckets combined: "
          f"{out[out.horizon=='5m'].shape[0] if len(out) else 0}", flush=True)
    results = []
    for bucket in ["FALSE_PAUSE", "TRUE_EXHAUSTION"]:
        for h in HORIZONS:
            sub = out[(out.bucket == bucket) & (out.horizon == h)]["signed_fwd"].dropna().values
            if len(sub) >= 8:
                res = block_bootstrap_mean(sub, 5)
                results.append((label, bucket, h, len(sub), sub.mean(), res.p_value))
            else:
                results.append((label, bucket, h, len(sub), np.mean(sub) if len(sub) else np.nan, np.nan))
            r = results[-1]
            print(f"  {r[0]:6s} {r[1]:16s} {r[2]:4s} n={r[3]:4d} mean={r[4]:+8.3f} "
                  f"p={'n/a' if np.isnan(r[5]) else f'{r[5]:.3f}'}", flush=True)
    return results


def main():
    _self_test()
    all_results = []
    for period, path in [("2020", "reports/_mbo_cache/absorption_bins_2020.parquet"),
                          ("2026", "reports/_mbo_cache/absorption_bins_2026.parquet")]:
        bins = pd.read_parquet(path)
        all_results += run_period(bins, period)

    df = pd.DataFrame(all_results, columns=["period", "bucket", "horizon", "n", "mean", "p"])
    df.to_csv("reports/_mbo_cache/range_exhaustion_overlay_results.csv", index=False)
    print("\n=== SUMMARY ===")
    print(df.to_string())
    print("\nDone.")


if __name__ == "__main__":
    main()
