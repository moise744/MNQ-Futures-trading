"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.1) --
book-grounded ACTIVE-list direction #3 (Part I Sec 25), the most
theoretically load-bearing of the four: a **mean-reversion-vs-trend-
acceleration regime split**, using the activity-clustering-ratio
classifier (v22.1, `reports/MNQ_ACTIVITY_CLUSTERING_RATIO_MAGNITUDE_
EVIDENCE_GATHERING.md`, PROMISING/EXPLORATORY for magnitude) to condition
an already-characterized fade mechanism -- the overnight-level
sweep-failure-reclaim (v21.6, MARGINAL, the best MAE/MFE ratio found on
the ACTIVE list, 1.133).

Book grounding (`books/trades-quotes-and-prices/TQP_SYNTHESIS_AND_RESEARCH_
DIRECTIONS.md`, Sec 2 items 4 and 7; Sec 3.3): Bouchaud/Bonart/Donier/Gould
describe two qualitatively OPPOSITE liquidity-provision regimes. In the
ordinary regime, "asymmetric dynamical liquidity" makes the market's own
most-expected outcome carry the smallest impact -- a tit-for-tat dance
that favors FADE/mean-reversion of a sweep, since liquidity providers
absorb and buffer the move. In a "market-maker panic" regime (Ch. 22), a
run of same-direction moves instead makes liquidity providers on the
OPPOSING side withdraw from fear of adverse selection, thinning the book
further and ACCELERATING the very move that spooked them -- the
structural opposite mechanism, favoring CONTINUATION. The book states
outright that which regime a given moment belongs to is one of the
field's own genuinely open questions, with no known static discriminator.
This screen tests a specific, falsifiable candidate discriminator: the
v22.1 activity-clustering-ratio classifier (Var(volume)/Mean(volume),
the OHLC+volume-native proxy for the book's own Hawkes near-criticality
finding), evaluated AT THE SWEEP-EVENT ITSELF.

PRE-REGISTERED HYPOTHESIS, stated before any result is seen (Part II Sec
II.12): the overnight-level sweep-failure-reclaim's own fade edge (MAE/
MFE ratio, forward-return significance) should be MORE favorable in the
LOW clustering-ratio tercile (an "ordinary/resilient" regime reading at
the time of the sweep) than in the HIGH clustering-ratio tercile (an
"elevated/near-critical" regime reading), where the same nominal fade
trade may instead be fighting a self-reinforcing continuation. All three
terciles are reported in full regardless of outcome (Part I Sec 12's own
anti-cherry-picking discipline) -- this is not a rescue of v21.6's own
already-reported pooled MARGINAL result, which stands unchanged; it asks
a genuinely new, independently-motivated question about which SUBSET of
the same event population carries the more reliable edge.

Construction: reuses v21.6's own overnight-level/sweep/reclaim/MAE-MFE
machinery verbatim (Part II Sec II.8's reuse discipline) and v22.1's own
causal clustering-ratio classifier verbatim, combining them for the first
time. Each reclaim event is tagged with the clustering_ratio value at its
own entry bar (already causal by construction in the parent classifier
screen); tercile boundaries are computed from the reclaim-event population
itself, separately within each dev/validation block.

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
N_TERCILES = 3
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def add_clustering_ratio(rth: pd.DataFrame) -> pd.DataFrame:
    """Verbatim reconstruction of v22.1's own causal clustering-ratio classifier, computed on the
    RTH bar series directly (v22.1 also restricted to RTH before computing it)."""
    rth = rth.copy()
    vol = rth["volume"]
    roll_mean = vol.rolling(CR_WINDOW_BARS, min_periods=MIN_WINDOW_BARS).mean().shift(1)
    roll_var = vol.rolling(CR_WINDOW_BARS, min_periods=MIN_WINDOW_BARS).var().shift(1)
    rth["clustering_ratio"] = roll_var / roll_mean
    return rth


def run_regime_split(rth_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = rth_full[(rth_full.index.date >= pd.Timestamp(start).date()) & (rth_full.index.date <= pd.Timestamp(end).date())]
    events = block[(block["reclaim_dir"] != 0)].dropna(subset=["clustering_ratio"]).copy()
    print(f"  n reclaim events with valid clustering_ratio: {len(events):,}")
    if len(events) < 60:
        print("  too few events for a 3-way split, skipping")
        return

    events["cr_tercile"] = pd.qcut(events["clustering_ratio"], N_TERCILES, labels=False, duplicates="drop")
    tercile_names = {0: "LOW (ordinary/resilient)", 1: "MID", 2: "HIGH (elevated/near-critical)"}

    log_close = np.log(rth_full["close"])

    for t in sorted(events["cr_tercile"].dropna().unique()):
        sub_events = events[events["cr_tercile"] == t]
        name = tercile_names.get(int(t), f"tercile {t}")
        print(f"\n  --- CR tercile {int(t)}: {name}, n={len(sub_events):,} ---")
        if len(sub_events) < 30:
            print("    too few events, skipping")
            continue

        for h in FORWARD_HORIZONS_MIN:
            fwd = log_close.shift(-h) - log_close
            sub_fwd = fwd.reindex(sub_events.index).dropna()
            e = sub_events.loc[sub_fwd.index]
            signed = sub_fwd * (-e["reclaim_dir"])  # fade direction, same sign convention as v21.6
            res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            sigflag = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            print(f"    horizon={h}m: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
                  f"p={res.p_value:.4f} [{sigflag}]")

        events_mae_mfe = compute_mae_mfe(rth_full, sub_events).dropna(subset=["mfe_points", "mae_points"])
        if len(events_mae_mfe) == 0:
            continue
        mfe_mean, mae_mean = events_mae_mfe["mfe_points"].mean(), events_mae_mfe["mae_points"].mean()
        ratio = mfe_mean / mae_mean if mae_mean > 0 else float("nan")
        print(f"    MAE/MFE ({MAE_MFE_HORIZON_MIN}min, n={len(events_mae_mfe):,}): "
              f"MFE mean={mfe_mean:.3f}, MAE mean={mae_mean:.3f}, ratio={ratio:.3f}")
        favorable = ((events_mae_mfe["mfe_points"] >= 2.0) & (events_mae_mfe["mae_points"] < 1.0)).mean()
        print(f"    Illustrative check: MFE>=2pts AND MAE<1pt within {MAE_MFE_HORIZON_MIN}min: {favorable:.1%}")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (full session, cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    print(f"Full corpus: {len(full):,} bars, {full.index.min()} .. {full.index.max()}")

    print("Computing overnight-session high/low per RTH day...")
    overnight_hi, overnight_lo = compute_overnight_levels(full)

    rth = to_rth(full)
    rth["date_key"] = rth.index.date
    rth["overnight_high"] = rth["date_key"].map(overnight_hi)
    rth["overnight_low"] = rth["date_key"].map(overnight_lo)
    print(f"RTH bars: {len(rth):,}")

    rth = find_sweeps_and_reclaims(rth)
    n_reclaim = (rth["reclaim_dir"] != 0).sum()
    print(f"Reclaim events (all, pre clustering-ratio filter): {n_reclaim:,}")

    rth = add_clustering_ratio(rth)

    run_regime_split(rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_regime_split(rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Book-grounded ACTIVE direction #3. Pre-registered expectation: fade edge stronger in LOW")
    print("clustering-ratio (ordinary/resilient) tercile than in HIGH (elevated/near-critical) tercile.")
    print("All terciles reported regardless of outcome (Part I Sec 12). Not a re-test of v21.6's own")
    print("pooled result, which stands unchanged -- this asks which SUBSET carries the more reliable edge.")


if __name__ == "__main__":
    main()
