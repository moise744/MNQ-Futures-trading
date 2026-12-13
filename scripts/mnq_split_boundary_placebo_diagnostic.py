"""Technical & Microstructure Edge Discovery Program -- a placebo/null-
baseline diagnostic, directly pursuing the v20.7 synthesis's own flagged
open question (`MNQ_OHLC_MBO_OPTIONS_V20_SYNTHESIS.md`): is this entire
program's own recurring "real-looking development-block result, fades or
flips in validation" pattern (now observed across BOTH the pure-OHLC cycle
and the OHLC+MBO/options cycle, on structurally unrelated constructions,
and even on the XAU/USD track's own very first test) evidence of a genuine
regime difference specifically at the 2020-2022/2023-2025 boundary this
program has used throughout -- or a more generic property of how this kind
of correlation test behaves when a large, autocorrelated financial time
series is split into two halves, regardless of where the split falls?

This directly extends the earlier `mnq_placebo_single_year_concentration_
diagnostic.py` (RESEARCH_RULES.md v19.30), which tested a related but distinct
question (single-YEAR concentration within a pooled block) and found it
was "substantially, though not entirely, a multiple-testing artifact."
That diagnostic never tested the more fundamental TWO-BLOCK split itself,
which is what this program's entire two-gate methodology depends on
throughout every single screen run so far.

Method: MNQ Phase A screen 1's own exact, unmodified construction
(`mnq_phaseA_extreme_move_reversal_evidence_gathering.py`'s own
`build_signal` -- reused verbatim, Part II Sec II.8, chosen as the
flagship, most-thoroughly-documented case of this exact pattern: dev
p=0.0000 at all 3 horizons, validation p=0.48-0.83) is computed on the
FULL 2020-2025 sample. Instead of the real chronological dev/validation
boundary, an ECONOMICALLY MEANINGLESS partition (ISO calendar-week-number
parity, the same convention as the earlier placebo diagnostic, tested at
multiple offsets) is used to split the SAME observations into two groups
of comparable size. If a similarly strong "one group significant, other
not" asymmetry appears under this meaningless split, that is direct
evidence the real dev/validation asymmetry is not specifically diagnostic
of a 2020-2022-vs-2023-2025 regime difference -- it would be expected
merely from splitting this kind of data into any two halves.

Budget-free Discovery-phase / methodology diagnostic (RESEARCH_RULES.md Part II
Sec II.12) -- no variant budget consumed, no market hypothesis tested here.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation
from scripts.mnq_phaseA_extreme_move_reversal_evidence_gathering import (
    to_rth, build_signal, EXTREME_PERCENTILE, FORWARD_HORIZONS, BLOCK_SIZE,
    DEV_START, DEV_END, VAL_START, VAL_END,
)

N_PLACEBO_PARTITIONS = 5


def run_group(df: pd.DataFrame, label: str) -> dict:
    valid = df.dropna(subset=["ret_5m_z"])
    if len(valid) < 200:
        print(f"  {label}: too few obs (n={len(valid)}), skipping")
        return {}
    hi = valid["ret_5m_z"].quantile(EXTREME_PERCENTILE)
    lo = valid["ret_5m_z"].quantile(1 - EXTREME_PERCENTILE)
    extreme = valid[(valid["ret_5m_z"] >= hi) | (valid["ret_5m_z"] <= lo)]
    out = {}
    for h in FORWARD_HORIZONS:
        sub = extreme.dropna(subset=[f"fwd_ret_{h}m"])
        if len(sub) < 30:
            continue
        res = block_bootstrap_correlation(sub["ret_5m_z"].tolist(), sub[f"fwd_ret_{h}m"].tolist(),
                                           block_size=BLOCK_SIZE, n_bootstrap=2000, seed=0)
        out[h] = (len(sub), res.point_estimate, res.p_value)
    sig_horizons = sum(1 for h, (n, pe, p) in out.items() if p < 0.05)
    print(f"  {label}: n_extreme={len(extreme):,}, horizons significant: {sig_horizons}/{len(out)}")
    for h, (n, pe, p) in out.items():
        sig = "SIGNIFICANT" if p < 0.05 else "not significant"
        print(f"    horizon={h}m: n={n:,}, r={pe:+.4f}, p={p:.4f} [{sig}]")
    return out


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    sig = build_signal(rth)
    print(f"RTH bars: {len(sig):,}, {sig.index.min()} .. {sig.index.max()}")

    print(f"\n{'=' * 78}\nREAL CHRONOLOGICAL SPLIT (for reference, reproducing the original result)")
    print("=" * 78)
    dev = sig[(sig.index.date >= pd.Timestamp(DEV_START).date()) & (sig.index.date <= pd.Timestamp(DEV_END).date())]
    val = sig[(sig.index.date >= pd.Timestamp(VAL_START).date()) & (sig.index.date <= pd.Timestamp(VAL_END).date())]
    dev_res = run_group(dev, f"DEV ({DEV_START}..{DEV_END})")
    val_res = run_group(val, f"VAL ({VAL_START}..{VAL_END})")
    real_dev_sig = sum(1 for h, (n, pe, p) in dev_res.items() if p < 0.05)
    real_val_sig = sum(1 for h, (n, pe, p) in val_res.items() if p < 0.05)
    real_asymmetry = abs(real_dev_sig - real_val_sig)

    print(f"\n{'=' * 78}\nPLACEBO SPLITS (genuinely distinct economically-meaningless partitions)")
    print("=" * 78)
    # Genuinely distinct partition schemes -- NOT linear offsets of the same base quantity, which
    # the earlier v19.30 diagnostic found collapses to only 2 distinct groupings regardless of how
    # many offsets are tried ((week+offset)%2 depends only on offset%2). Each scheme below is a
    # structurally different way to split the same data in half, with no shared dependency.
    iso_week = sig.index.isocalendar().week.to_numpy()
    day_of_month = sig.index.day.to_numpy()
    month = sig.index.month.to_numpy()
    trading_day_rank = pd.Series(sig.index.date, index=sig.index).astype("category").cat.codes.to_numpy()
    hour = sig.index.hour.to_numpy()

    partitions = {
        "ISO week parity": (iso_week % 2) == 0,
        "day-of-month parity": (day_of_month % 2) == 0,
        "month parity (Jan/Mar/../Nov vs Feb/Apr/../Dec)": (month % 2) == 0,
        "trading-day-index parity (alternating whole days)": (trading_day_rank % 2) == 0,
        "morning vs afternoon (hour < 12 vs >= 12)": hour < 12,
    }
    placebo_asymmetries = []
    for name, is_group_a in partitions.items():
        group_a = sig[is_group_a]
        group_b = sig[~is_group_a]
        print(f"\n  --- Placebo partition: {name} ---")
        a_res = run_group(group_a, f"Group A (n_total={len(group_a):,})")
        b_res = run_group(group_b, f"Group B (n_total={len(group_b):,})")
        a_sig = sum(1 for h, (n, pe, p) in a_res.items() if p < 0.05)
        b_sig = sum(1 for h, (n, pe, p) in b_res.items() if p < 0.05)
        asymmetry = abs(a_sig - b_sig)
        placebo_asymmetries.append(asymmetry)
        print(f"    asymmetry this partition: |{a_sig} - {b_sig}| = {asymmetry} (out of {len(FORWARD_HORIZONS)} horizons)")

    print(f"\n{'=' * 78}\nDiagnostic conclusion")
    print("=" * 78)
    print(f"Real chronological split asymmetry: |{real_dev_sig} - {real_val_sig}| = {real_asymmetry} "
          f"(out of {len(FORWARD_HORIZONS)} horizons)")
    print(f"Placebo split asymmetries across {len(placebo_asymmetries)} genuinely distinct meaningless partitions: {placebo_asymmetries}")
    mean_placebo_asymmetry = np.mean(placebo_asymmetries)
    print(f"Mean placebo asymmetry: {mean_placebo_asymmetry:.2f}")
    if mean_placebo_asymmetry >= real_asymmetry - 0.5:
        print("Placebo asymmetry is comparable to the real split's own asymmetry -- evidence the")
        print("dev/validation asymmetry pattern is NOT specific to the 2020-2022/2023-2025 boundary,")
        print("but a more general property of splitting this kind of data into two halves at all.")
    else:
        print("Placebo asymmetry is materially SMALLER than the real split's own asymmetry -- the real")
        print("chronological boundary shows a stronger asymmetry than meaningless splits produce,")
        print("weak evidence the 2020-2022/2023-2025 boundary itself carries some genuine information.")


if __name__ == "__main__":
    main()
