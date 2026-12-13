"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.285+) --
Track B, OHLC-native price-structure search (owner redirect 2026-09-10:
"Find new mechanisms ... using OHLC. why are you using macro?").

A genuinely fresh, independently-motivated split of the already-tested
overnight-level sweep-failure-reclaim candidate (v21.6, MARGINAL, best
MAE/MFE ratio among ACTIVE-list mechanisms): does the fade edge differ
between UP-SWEEPS (faded short) and DOWN-SWEEPS (faded long)? Not a
rescue of the pooled MARGINAL result (Part I Sec 12) -- a directional
asymmetry is independently motivated by MNQ's own well-documented long-
term upward drift (the Nasdaq-100): a downside sweep plausibly triggers
more forced, leveraged-long liquidation (a stronger, more mechanical
stop-hunt-reversal dynamic) than an upside sweep, which is more likely
to reflect newly-informed buying that persists rather than reverses.
Both directions tested with equal seriousness, no asymmetry assumed in
advance beyond the stated mechanism.

Construction: reuses v21.6's own `compute_overnight_levels`, `to_rth`,
and `find_sweeps_and_reclaims` verbatim -- only the analysis step
changes (split by `reclaim_dir` sign: +1 = up-sweep faded short, -1 =
down-sweep faded long).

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

from engine.features.significance import block_bootstrap_mean
from mnq_overnight_level_sweep_failure_reclaim_evidence_gathering import (
    compute_overnight_levels, to_rth, find_sweeps_and_reclaims,
    compute_mae_mfe, FORWARD_HORIZONS_MIN, BLOCK_SIZE, MAE_MFE_HORIZON_MIN,
)
from engine.corpus import load_continuous_front_month

DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def run_block(rth_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = rth_full[(rth_full.index.date >= pd.Timestamp(start).date()) & (rth_full.index.date <= pd.Timestamp(end).date())]
    log_close = np.log(rth_full["close"])

    for name, dir_val in [("UP-SWEEP (faded SHORT)", 1), ("DOWN-SWEEP (faded LONG)", -1)]:
        events = block[block["reclaim_dir"] == dir_val].copy()
        print(f"\n  -- {name}: n={len(events):,} --")
        if len(events) < 30:
            print("    too few events, skipping")
            continue
        for h in FORWARD_HORIZONS_MIN:
            fwd = log_close.shift(-h) - log_close
            sub_fwd = fwd.reindex(events.index).dropna()
            e = events.loc[sub_fwd.index]
            signed = sub_fwd * (-e["reclaim_dir"])
            res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            print(f"    horizon={h}m: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}]")

        events_mae_mfe = compute_mae_mfe(rth_full, events).dropna(subset=["mfe_points", "mae_points"])
        if len(events_mae_mfe):
            mfe_mean, mae_mean = events_mae_mfe["mfe_points"].mean(), events_mae_mfe["mae_points"].mean()
            ratio = mfe_mean / mae_mean if mae_mean > 0 else float("nan")
            print(f"    MFE/MAE ({MAE_MFE_HORIZON_MIN}min, n={len(events_mae_mfe):,}): mfe={mfe_mean:.3f} mae={mae_mean:.3f} ratio={ratio:.3f}")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (full session, cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    overnight_hi, overnight_lo = compute_overnight_levels(full)
    rth = to_rth(full)
    rth["date_key"] = rth.index.date
    rth["overnight_high"] = rth["date_key"].map(overnight_hi)
    rth["overnight_low"] = rth["date_key"].map(overnight_lo)
    marked = find_sweeps_and_reclaims(rth)

    run_block(marked, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(marked, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests directional asymmetry (up-sweep vs down-sweep) in the already-MARGINAL")
    print("overnight-level sweep-failure-reclaim candidate (v21.6).")


if __name__ == "__main__":
    main()
