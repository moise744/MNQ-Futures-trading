"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.118+) --
a fresh conditioning of an already-tested but UNSTABLE candidate: the
sign-only lag-1 return autocorrelation (v19.20) showed a decisive
CONTINUATION signal in development (p=0.0000 on a huge sample) that
fully REVERSED to significant REVERSAL in validation -- a genuine,
well-powered sign flip, not merely a fade. This screen asks whether that
instability is itself explained by the market's own activity-clustering
regime (the already-validated Fano-factor classifier, v22.1, PROMISING/
EXPLORATORY for magnitude): does lag-1 autocorrelation behave
differently in calm (LOW clustering-ratio) vs. bursty (HIGH
clustering-ratio) conditions? Never tested before -- v22.2's own
regime-split screen used this classifier on a structurally different
candidate (the overnight-level sweep, not lag-1 autocorrelation itself).

Motivation for the current search (owner-directed, 2026-09-06): a
genuinely high-frequency (every RTH bar is a candidate event),
small-edge-per-trade mechanism, if it exists and is regime-stable, would
naturally produce a SMOOTHER monthly P&L than the project's own existing
lower-frequency candidates (MNQ_CAA1, XAUUSD_ARLB1), per the owner's own
new monthly-consistency deployment bar ([[feedback_require_monthly_consistency]]).
Lag-1 autocorrelation, tested at the highest frequency this program has
ever used (essentially every 1-minute bar), is a natural place to look
for that shape -- IF it can be made regime-stable.

Mechanism, named loser (Part II Sec II.6), motivated by the book's own
theoretical account (Bouchaud et al., synthesized v22.0): tit-for-tat
resilient liquidity provision (favoring reversal/mean-reversion) is the
market's own default state; a bursty, near-critical/self-reinforcing
regime (elevated clustering ratio) is specifically where the book's own
"market-maker panic" account predicts liquidity WITHDRAWAL and
self-reinforcing continuation instead -- giving a concrete, falsifiable
prediction: LOW-clustering bars should lean reversal, HIGH-clustering
bars should lean continuation (or at least less reversal), pre-
registered in that direction before this result was seen.

Construction: RTH-only. sign(bar_k's own return) x (bar_{k+1}'s own
return), split by bar_k's own causal clustering-ratio tercile (reused
verbatim from v22.1). Budget-free Discovery-phase screen (RESEARCH_RULES.md
Part II Sec II.12) -- NOT a pre-registered hypothesis, no variant budget
consumed (MNQ-OHLC ledger, 2/60 used). Split-sample discipline (Part I
Sec 10) applied from the first run: dev 2020-2022, validation 2023-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_activity_clustering_ratio_magnitude_evidence_gathering import build_signal
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth

BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def run_block(rth_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = rth_full[(rth_full.index >= pd.Timestamp(start, tz=rth_full.index.tz)) &
                      (rth_full.index <= pd.Timestamp(end, tz=rth_full.index.tz))].copy()
    signed = build_signal(block)
    signed["fwd_ret"] = signed["ret_1m"].shift(-1)
    signed["lag1_signal"] = np.sign(signed["ret_1m"]) * signed["fwd_ret"]
    valid = signed.dropna(subset=["clustering_ratio", "lag1_signal"])
    valid = valid[np.sign(valid["ret_1m"]) != 0]

    lo_thresh = valid["clustering_ratio"].quantile(1 / 3)
    hi_thresh = valid["clustering_ratio"].quantile(2 / 3)
    print(f"  n valid bars: {len(valid):,}  (tercile cuts: {lo_thresh:.1f} / {hi_thresh:.1f})")

    for name, mask in [
        ("LOW clustering (calm)", valid["clustering_ratio"] <= lo_thresh),
        ("MID clustering", (valid["clustering_ratio"] > lo_thresh) & (valid["clustering_ratio"] < hi_thresh)),
        ("HIGH clustering (bursty)", valid["clustering_ratio"] >= hi_thresh),
    ]:
        sub = valid.loc[mask, "lag1_signal"]
        res = block_bootstrap_mean(sub.tolist(), block_size=BLOCK_SIZE, n_bootstrap=2000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL"
        print(f"    {name:>26}: n={len(sub):,}, mean={res.point_estimate:+.8f}, p={res.p_value:.4f} "
              f"[{sig}] ({lean}-leaning)")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    run_block(rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Tests whether the market's own activity-clustering regime (v22.1) explains the already-")
    print("documented sign instability of the lag-1 return autocorrelation (v19.20).")


if __name__ == "__main__":
    main()
