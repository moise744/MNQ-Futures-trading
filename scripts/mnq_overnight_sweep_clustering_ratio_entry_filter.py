"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.4) --
owner-directed follow-up (2026-09-04, AskUserQuestion: "Use clustering-
ratio as an entry filter"): does restricting the overnight-level sweep-
failure-reclaim candidate (v21.6, MARGINAL, best ACTIVE-list MAE/MFE
ratio, 1.133 pooled) to LOW-clustering-ratio ("ordinary/resilient")
windows, via a genuine FROZEN entry filter, produce a more reliable edge
than the unconditioned candidate?

Why this is a genuinely different test from v22.2's own regime-split
(NULL for the discrimination hypothesis, direction #3), not a re-run of
it under a new name: v22.2 recomputed clustering-ratio TERCILE
boundaries separately within EACH block's own distribution (a within-
block analysis, useful for asking "does the fade edge differ by regime,"
but not directly equivalent to a tradeable rule, since a live trader
deciding whether to take a signal at some future time cannot know that
future period's own CR distribution in advance). This screen instead
FREEZES a single numeric clustering-ratio threshold from the development
block only (median clustering_ratio among development-block reclaim
events) and applies that SAME frozen number, unchanged, to the
validation block -- a genuine out-of-sample application of a decision
rule learned from a different period, structurally identical to how an
entry filter would actually operate live. It is also a two-way (median)
split rather than v22.2's own three-way tercile split, to preserve more
statistical power in an already power-constrained event population
(v22.2's own report flagged ~240 events/tercile/block as a real
constraint; a median split roughly doubles the retained population per
side).

Honest, pre-registered expectation, stated before running: v22.2's own
LOW-clustering tercile (the closest existing analogue to this filter)
already showed an UNFAVORABLE validation-block MAE/MFE ratio (0.887,
below parity) using the recomputed-per-block methodology -- so there is
a real, disclosed possibility this frozen-threshold version replicates
that same unfavorable result. The point of running it regardless is that
a frozen, dev-learned threshold is the more decision-relevant version of
the question, and assuming the answer from a methodologically different
precursor test would itself violate this program's own standing
discipline (Part I Sec 9/Sec 12) of not skipping a genuinely distinct,
already-motivated test.

Budget-free Discovery-phase screen (Part II Sec II.12) -- NOT a
pre-registered formal hypothesis, no variant budget consumed (MNQ-OHLC
ledger, 0/60 used). Split-sample discipline (Part I Sec 10) applies in
its strongest form here: the filter threshold is learned ONLY from
development and never re-fit on validation.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_activity_clustering_ratio_magnitude_evidence_gathering import (
    CR_WINDOW_BARS,
    MIN_WINDOW_BARS,
)
from mnq_overnight_level_sweep_failure_reclaim_evidence_gathering import (
    MAE_MFE_HORIZON_MIN,
    compute_mae_mfe,
    compute_overnight_levels,
    find_sweeps_and_reclaims,
    to_rth,
)

FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def add_clustering_ratio(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    vol = rth["volume"]
    roll_mean = vol.rolling(CR_WINDOW_BARS, min_periods=MIN_WINDOW_BARS).mean().shift(1)
    roll_var = vol.rolling(CR_WINDOW_BARS, min_periods=MIN_WINDOW_BARS).var().shift(1)
    rth["clustering_ratio"] = roll_var / roll_mean
    return rth


def evaluate(rth_full: pd.DataFrame, events: pd.DataFrame, label: str):
    print(f"\n  --- {label}, n={len(events):,} ---")
    if len(events) < 30:
        print("    too few events, skipping")
        return

    log_close = np.log(rth_full["close"])
    for h in FORWARD_HORIZONS_MIN:
        fwd = log_close.shift(-h) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = sub_fwd * (-e["reclaim_dir"])
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sigflag = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"    horizon={h}m: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sigflag}]")

    events_mae_mfe = compute_mae_mfe(rth_full, events).dropna(subset=["mfe_points", "mae_points"])
    if len(events_mae_mfe) == 0:
        return
    mfe_mean, mae_mean = events_mae_mfe["mfe_points"].mean(), events_mae_mfe["mae_points"].mean()
    ratio = mfe_mean / mae_mean if mae_mean > 0 else float("nan")
    print(f"    MAE/MFE ({MAE_MFE_HORIZON_MIN}min, n={len(events_mae_mfe):,}): "
          f"MFE mean={mfe_mean:.3f}, MAE mean={mae_mean:.3f}, ratio={ratio:.3f}")
    favorable = ((events_mae_mfe["mfe_points"] >= 2.0) & (events_mae_mfe["mae_points"] < 1.0)).mean()
    print(f"    Illustrative check: MFE>=2pts AND MAE<1pt within {MAE_MFE_HORIZON_MIN}min: {favorable:.1%}")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (full session, cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)

    print("Computing overnight-session high/low per RTH day...")
    overnight_hi, overnight_lo = compute_overnight_levels(full)

    rth = to_rth(full)
    rth["date_key"] = rth.index.date
    rth["overnight_high"] = rth["date_key"].map(overnight_hi)
    rth["overnight_low"] = rth["date_key"].map(overnight_lo)

    rth = find_sweeps_and_reclaims(rth)
    rth = add_clustering_ratio(rth)

    dev = rth[(rth.index.date >= pd.Timestamp(DEV_START).date()) & (rth.index.date <= pd.Timestamp(DEV_END).date())]
    val = rth[(rth.index.date >= pd.Timestamp(VAL_START).date()) & (rth.index.date <= pd.Timestamp(VAL_END).date())]

    dev_events_all = dev[(dev["reclaim_dir"] != 0)].dropna(subset=["clustering_ratio"])
    val_events_all = val[(val["reclaim_dir"] != 0)].dropna(subset=["clustering_ratio"])

    # FREEZE the filter threshold from development ONLY -- never re-fit on validation.
    threshold = dev_events_all["clustering_ratio"].median()
    print(f"\nFrozen filter threshold (development-block median clustering_ratio among reclaim events): "
          f"{threshold:.2f}")

    dev_filtered = dev_events_all[dev_events_all["clustering_ratio"] < threshold]
    val_filtered = val_events_all[val_events_all["clustering_ratio"] < threshold]

    print(f"\n{'=' * 78}\nDEVELOPMENT block ({DEV_START}..{DEV_END})\n{'=' * 78}")
    print(f"  n reclaim events (all): {len(dev_events_all):,}")
    evaluate(rth, dev_events_all, "UNFILTERED (all reclaim events, for reference -- matches v21.6's own pooled dev result)")
    evaluate(rth, dev_filtered, f"FILTERED (clustering_ratio < {threshold:.2f}, the frozen dev-median threshold)")

    print(f"\n{'=' * 78}\nVALIDATION block ({VAL_START}..{VAL_END})\n{'=' * 78}")
    print(f"  n reclaim events (all): {len(val_events_all):,}")
    evaluate(rth, val_events_all, "UNFILTERED (all reclaim events, for reference -- matches v21.6's own pooled validation result)")
    evaluate(rth, val_filtered, f"FILTERED (clustering_ratio < {threshold:.2f}, SAME frozen threshold, dev-learned only)")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Owner-directed follow-up to the v22.0-v22.4 book-grounded chapter. The filter threshold is frozen")
    print("from development ONLY and applied unchanged to validation -- the strongest form of split-sample")
    print("discipline this program applies (Part I Sec 10). Compare FILTERED vs UNFILTERED within each block")
    print("to see whether the filter genuinely improves the candidate, or merely reproduces v21.6's own")
    print("existing MARGINAL result on a smaller population.")


if __name__ == "__main__":
    main()
