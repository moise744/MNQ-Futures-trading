"""V3 (VIX/VIX3M backwardation -> long MNQ) -- retest of the genuine 2026
out-of-sample question using real MBO-reconstructed MNQ prices, replacing
the approximate Yahoo NQ=F proxy the first attempt had to use.

Context: V3 (`scripts/mnq_vix_spike_reversion.py`, RESEARCH_RULES.md v22.441) is a
frozen, MARGINAL, "frozen for OOS" lead: VIX/VIX3M >= 1.0 (term-structure
backwardation, acute stress) -> long MNQ next day's close, H_S's own exit
machinery (2xATR stop, arm/trail 1.0xATR, hold 5), MIN_GAP=5. A first OOS
attempt (v22.444/448) used Yahoo NQ=F daily bars because no genuine MNQ
data existed past 2025-12 -- explicitly disclosed as an approximation
(correlation with the real MNQ corpus only 0.88) and found to FAIL its
first OOS check (n=5, negative). This session's own MBO reconstruction of
2026 (`reports/_mbo_cache/hs_profile_2026.parquet`) is the first time
GENUINE MNQ price data exists for 2026 -- this is a materially higher-
quality retest of the same already-frozen rule, not a new hypothesis.

The rule itself is unmodified: identical signal (VIX/VIX3M>=1.0), identical
entry (next trading day's close), identical exit mechanics (2xATR stop,
arm/trail 1.0xATR, hold 5), identical MIN_GAP=5 spacing, identical 1.5pt
cost. VIX and VIX3M (VXV) data already extended through 2026-09 (v22.430's
own data refresh), no new data pull needed.

Sanity check: the 2020-2025 portion is reproduced from the ORIGINAL
_va_common-based sim() reimplemented here to operate over an EXTENDED
array (VIX/VXV data itself is unaffected either way) -- its own result is
compared directly against the already-published `mnq_vix_spike_reversion.py`
figures before trusting anything about the new 2026 portion.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from scripts import _va_common as vc
from scripts.hs_fundamental_broad_overlay import fred

COST = 1.5


def sim(hi, lo, cl, atr, n, i0, side):
    """Identical logic to _va_common.sim(), parametrized over explicit
    arrays so it can run on the 2020-2026 EXTENDED series (the original
    is closed over its own module-level 2020-2025-only globals)."""
    ec = cl[i0]
    a = atr[i0]
    stop = ec - side * 2 * a
    peak = ec
    armed = False
    for off in range(1, 6):
        i = i0 + off
        if i >= n:
            return None
        if (side == 1 and lo[i] <= stop) or (side == -1 and hi[i] >= stop):
            return side * (stop - ec), off
        peak = max(peak, hi[i]) if side == 1 else min(peak, lo[i])
        if not armed and side * (peak - ec) >= a:
            armed = True
        if armed:
            stop = max(stop, ec, peak - a) if side == 1 else min(stop, ec, peak + a)
    i = i0 + 5
    return (side * (cl[i] - ec), 5) if i < n else None


def main():
    # --- build the extended 2020-2026 series ---
    prof_2026 = pd.read_parquet("reports/_mbo_cache/hs_profile_2026.parquet")
    new_2026 = prof_2026[prof_2026["date_only"] >= pd.Timestamp("2026-01-01").date()].reset_index(drop=True)
    print(f"Appending {len(new_2026)} genuinely new 2026 trading days (MBO-reconstructed) "
          f"to the existing {vc.n} 2020-2025 days.", flush=True)

    hi = np.concatenate([vc.hi, new_2026["high"].to_numpy()])
    lo = np.concatenate([vc.lo, new_2026["low"].to_numpy()])
    cl = np.concatenate([vc.cl, new_2026["close"].to_numpy()])
    atr = np.concatenate([vc.atr, new_2026["atr"].to_numpy()])
    dates = np.concatenate([vc.dates, pd.to_datetime(new_2026["date_only"]).to_numpy()])
    n = len(cl)
    n_2020_2025 = vc.n

    # --- SANITY CHECK: reproduce the already-published 2020-2025-only V3 result ---
    vix = fred("fred_vixcls.csv", "VIXCLS")
    vxv = fred("fred_vxvcls.csv", "VXVCLS")
    d = pd.DatetimeIndex(dates)
    V = vix.reindex(d).ffill()
    X = vxv.reindex(d).ffill()
    sig = ((V / X) >= 1.0).fillna(False).to_numpy()

    def run(lo_i, hi_i, hi_arr, lo_arr, cl_arr, atr_arr, n_arr, label):
        out, last = [], -99
        for i in range(max(141, lo_i), min(hi_i, n_arr - 7)):
            if sig[i] and i - last >= 5:
                last = i
                r = sim(hi_arr, lo_arr, cl_arr, atr_arr, n_arr, i + 1, 1)
                if r:
                    out.append(dict(entry=pd.Timestamp(dates[i + 1]),
                                     exit=pd.Timestamp(dates[i + 1 + r[1]]),
                                     pts=r[0] - COST))
        t = pd.DataFrame(out)
        print(f"\n{label}: n={len(t)}")
        if len(t):
            print(t.to_string())
            res = block_bootstrap_mean(t.pts.tolist(), 3)
            print(f"  mean={t.pts.mean():+.1f}  win={100 * (t.pts > 0).mean():.1f}%  p={res.p_value:.3f}")
        return t

    sanity = run(0, n_2020_2025, hi, lo, cl, atr, n, "SANITY CHECK: 2020-2025 only, extended-array reimplementation")
    # this should match mnq_vix_spike_reversion.py's own already-published V3 pooled result (n=23, gross mean ~similar order)
    print("\n(compare the above n and mean against the already-published V3 pooled figures before trusting anything below)")

    oos_2026 = run(n_2020_2025 - 5, n, hi, lo, cl, atr, n, "GENUINE 2026 OOS (MBO-reconstructed MNQ prices, real VIX/VIX3M)")

    full = run(0, n, hi, lo, cl, atr, n, "COMBINED 2020-2026 (both periods, never treated as a two-gate pair)")

    for label, t in [("sanity_2020_2025", sanity), ("oos_2026", oos_2026), ("combined", full)]:
        t.to_csv(f"reports/_mbo_cache/v3_mbo_retest_{label}.csv", index=False)
    print("\nDone.")


if __name__ == "__main__":
    main()
