"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.397+)
-- Track B, continuing under the v22.385 conditional-directional-
probability objective: the DIRECTIONAL companion to the now-established
overnight MAGNITUDE-persistence chain (overnight range persists night-
to-night, v22.382, PROMISING/EXPLORATORY; overnight swing density
persists night-to-night, v22.381, PROMISING/EXPLORATORY -- both decisive
two-gate passes, 6/6-year replication, zero dissent). This screen asks
the natural companion Question B: does the overnight session's own NET
DIRECTION (open-to-close sign) itself persist from one night to the
next, or is direction -- unlike magnitude -- memoryless at this
timescale?

Directly mirrors the already-closed intraday analogue at a coarser
granularity: v22.390 tested whether a 30-minute RTH block's own
direction predicts the immediately following RTH block's own direction
(a decisive, well-powered NULL, P(continuation) essentially exactly
0.50 in both blocks and every individual year) -- this is the identical
question asked one level up, at the overnight-session scale instead of
the 30-minute intraday scale. Genuinely distinct from v19.21 (overnight
RETURN predicting the FOLLOWING RTH session's reaction, a different
target entirely) and from the gap-streak/gap-fill family (v22.26/43,
v22.221 -- those test the RTH-to-RTH gap itself, a single point-to-point
jump, not the overnight session's own internal open-to-close return).

Construction: reuses the already-verified `build_daily()` overnight-
session infrastructure from
mnq_overnight_swing_count_rth_evidence_gathering.py verbatim (the K=3
fractal-swing overnight-window slicer, 16:00 ET prior close through
09:30 ET RTH open) -- only `overnight_ret` is used here, `swing_count`
is ignored. Primary output per Part I Sec 25's own v22.385 refinement:
the conditional directional PROBABILITY (P(overnight_ret on night t+1
has the same sign as overnight_ret on night t) vs. null 0.5), with mean
signed forward return reported alongside as effect-size context, not
the primary test. Standard dev 2020-2022/validation 2023-2025 split.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). MNQ_CAA1/MNQ_SMBR1/MNQ_MDEHV1/XAUUSD_ARLB1 entirely
untouched.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_overnight_swing_count_rth_evidence_gathering import build_daily

DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"
BLOCK_SIZE = 5


def build_signal(daily: pd.DataFrame) -> pd.DataFrame:
    daily = daily.sort_index().copy()
    daily = daily[daily["overnight_ret"] != 0]  # drop degenerate zero-return nights
    daily["prior_dir"] = np.sign(daily["overnight_ret"])
    daily["next_ret"] = daily["overnight_ret"].shift(-1)
    daily["next_dir"] = np.sign(daily["next_ret"])
    daily["match"] = (daily["next_dir"] == daily["prior_dir"]).astype(float)
    daily["signed_next_ret"] = daily["next_ret"] * daily["prior_dir"]
    return daily.dropna(subset=["next_ret"])


def run_block(sub: pd.DataFrame, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    n = len(sub)
    if n < 30:
        print("  too few observations, skipping")
        return None
    prob_res = block_bootstrap_mean(sub["match"].tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, null_value=0.5)
    ret_res = block_bootstrap_mean((sub["signed_next_ret"] * 10000).tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000)
    print(f"  n={n}")
    print(f"  P(continuation)={prob_res.point_estimate:.4f} (95% CI [{prob_res.ci_low:.4f}, {prob_res.ci_high:.4f}]), p={prob_res.p_value:.4f}")
    print(f"  mean signed next-night return={ret_res.point_estimate:+.4f}bp, p={ret_res.p_value:.4f}")
    return {"n": n, "prob": prob_res.point_estimate, "prob_p": prob_res.p_value,
            "ret": ret_res.point_estimate, "ret_p": ret_res.p_value}


def run_year(sub: pd.DataFrame, year: int):
    yr = sub[[d.year == year for d in sub.index]]
    if len(yr) < 20:
        print(f"  {year}: too few obs ({len(yr)}), skipping")
        return
    prob_res = block_bootstrap_mean(yr["match"].tolist(), block_size=3, n_bootstrap=2000, null_value=0.5)
    sig = "SIG" if prob_res.p_value < 0.05 else "ns"
    print(f"  {year}: n={len(yr)} P(cont)={prob_res.point_estimate:.4f} p={prob_res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    print("Building overnight-session daily panel (reusing verified build_daily())...")
    daily = build_daily(full)
    sig = build_signal(daily)
    print(f"Total usable overnight-pairs: {len(sig):,}")

    dev = sig[(pd.DatetimeIndex(sig.index) >= DEV_START) & (pd.DatetimeIndex(sig.index) <= DEV_END)]
    val = sig[(pd.DatetimeIndex(sig.index) >= VAL_START) & (pd.DatetimeIndex(sig.index) <= VAL_END)]

    run_block(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nYear-by-year replication\n{'=' * 90}")
    for year in range(2020, 2026):
        run_year(sig, year)

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Overnight-session direction persistence night-to-night -- the Question B companion to the")
    print("already-validated overnight range/swing-density MAGNITUDE persistence classifiers (v22.381/382).")


if __name__ == "__main__":
    main()
