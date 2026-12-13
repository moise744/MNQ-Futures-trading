"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.326+)
-- systematically applying the one filter recipe that has already
sharpened TWO frozen candidates (the "reference-level activity-regime"
principle, v22.206-210: condition on the activity/range regime of the
SAME window a mechanism's own trigger is built on, not a generic
external regime) to a MARGINAL directional candidate that has never
received it: the intraday-only-hold multi-day-extreme-move reversal
(v22.236-237, MARGINAL -- "the most economically promising Track B lead
by magnitude," cost-net real, CPCV-clean, but statistically underpowered
at ~150 events/block, per v22.237's own honest synthesis).

The accompanying-volume tercile split was already proven decisive on
this candidate's own MULTI-DAY-HOLD sibling (v22.133-135: HIGH-volume
subset became this program's own strongest MARGINAL lead, MFE/MAE 1.51/
1.48, cost-net significant in development, real in validation) -- but
was NEVER applied to the newer, more PRACTICAL intraday-only-hold
adaptation (v22.236-237), which uses the identical trigger population
but a materially different, no-overnight-exposure execution shape. This
is a genuinely new combination, not a re-run: same trigger, same
volume-conditioning IDEA, but a different (and more deployable) hold.

Mechanism: HIGH accompanying 3-day volume marks genuine capitulation/
blow-off (finite, forced flow, favoring a cleaner, faster same-day
reversal) vs. LOW volume marking low-conviction drift (more likely to
continue or be noise) -- both tested equally, mirroring the sibling
candidate's own pre-registered hypothesis exactly.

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
from mnq_multiday_extreme_intraday_reversal_evidence_gathering import build_daily_panel, EXTREME_DECILE, BLOCK_SIZE
from mnq_multiday_extreme_move_volume_conditioning_evidence_gathering import build_daily_volume, build_volume_zscore

DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def run_block(daily: pd.DataFrame, vol_z: pd.Series, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = daily[(daily.index >= pd.Timestamp(start)) & (daily.index <= pd.Timestamp(end))].copy()
    lo = block["trigger_z"].quantile(EXTREME_DECILE)
    hi = block["trigger_z"].quantile(1 - EXTREME_DECILE)
    extreme = block[(block["trigger_z"] <= lo) | (block["trigger_z"] >= hi)].copy()
    extreme["vol_z"] = vol_z.reindex(extreme.index)
    extreme = extreme.dropna(subset=["vol_z"])
    print(f"  n extreme-trigger days with valid volume z: {len(extreme):,}")

    vol_lo = extreme["vol_z"].quantile(1 / 3)
    vol_hi = extreme["vol_z"].quantile(2 / 3)

    for name, mask in [("LOW volume", extreme["vol_z"] <= vol_lo),
                        ("MID volume", (extreme["vol_z"] > vol_lo) & (extreme["vol_z"] < vol_hi)),
                        ("HIGH volume", extreme["vol_z"] >= vol_hi)]:
        sub = extreme.loc[mask]
        if len(sub) < 10:
            print(f"  {name}: n={len(sub)} (too few, skipped)")
            continue
        # REVERSAL bet: today's own RTH return signed against the trigger's own direction
        signed = (sub["today_ret"] * -np.sign(sub["trigger_z"])).to_numpy()
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        win_rate = (signed > 0).mean()
        print(f"  {name}: n={len(sub)}, mean_ret={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}], "
              f"win_rate={win_rate:.1%}")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building multi-day-extreme-trigger / intraday-only-hold panel + accompanying-volume z-score...")
    daily = build_daily_panel(rth)
    daily_volume = build_daily_volume(rth)
    vol_z = build_volume_zscore(daily_volume)

    run_block(daily, vol_z, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(daily, vol_z, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Applies the already-proven accompanying-volume tercile split (v22.133, the MULTI-DAY-HOLD")
    print("sibling's own strongest lever) to the INTRADAY-only-hold adaptation for the first time.")


if __name__ == "__main__":
    main()
