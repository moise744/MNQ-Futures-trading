"""Discovery-phase evidence-gathering: round-number psychological price
barriers (real, well-established academic literature -- Donaldson & Kim
found DJIA levels at multiples of 100 act as support/resistance; Osler
found analogous round-number clustering/barrier effects in FX; the broader
price-clustering literature extends this to index futures). Genuinely new
to this project -- never tested this session or in any prior report
(confirmed via grep).

Mechanism (0.6): round price levels (multiples of 100, and secondarily 50,
index points for MNQ) act as reference points where limit orders cluster
(profit-taking, stop-placement, and psychological anchoring all concentrate
at round numbers), creating genuine liquidity walls that can either repel
price (a barrier/support-resistance effect, the classic Donaldson & Kim
story) or attract it (a magnet effect, analogous to options strike-price
pinning). BOTH directions are plausible a priori and tested honestly via
correlation sign, not assumed. Named loser: participants trading through a
round level without pricing in the concentrated liquidity/psychological
anchoring documented to exist there.

**CRITICAL DATA-CONSTRUCTION NOTE (0.4, and this project's own established
`feedback_roll_adjust_for_absolute_levels` lesson from the futures-cash-
basis candidate)**: round-number psychological levels are meaningful only
against the ACTUAL traded price level a participant sees on screen for the
live front-month contract -- NOT this project's back-adjusted continuous
series, where a "round number" in the adjusted series does not correspond
to a round number in real trading. `load_continuous_front_month` is called
here with `roll_adjust=False` explicitly, unlike most of this session's
other candidates (which correctly used the back-adjusted series for RETURN
calculations, where roll-adjustment is appropriate).

Data: MNQ 1-minute OHLCV, 2020-2023 development block, roll_adjust=False.
Not a pre-registered hypothesis test. Block-bootstrap significance
throughout. No decision rule. Not logged against the variant budget
(RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd
from scipy import stats

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation, block_bootstrap_mean

ROUND_LEVELS = [50, 100]  # index points -- tests two granularities, per Donaldson & Kim's own multi-
                          # granularity approach (they tested multiples of 10/50/100 for the DJIA).
PROXIMITY_BAND = 10.0     # points -- "near" a round level. Not fitted; a round, sensible fraction of
                          # MNQ's typical daily range.
HORIZONS = {"5m": 5, "15m": 15, "30m": 30, "60m": 60}
N_BOOTSTRAP = 5000


def main():
    print("Loading 1-minute continuous front-month series, 2020-2023, roll_adjust=False (REQUIRED for "
          "round-number levels to be meaningful against real traded prices)...")
    df = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31), roll_adjust=False)
    close = df["close"]
    print(f"  {len(close):,} bars, price range {close.min():.2f}-{close.max():.2f}")

    close_arr = close.to_numpy()
    for grid in ROUND_LEVELS:
        print(f"\n{'='*70}\nRound-number grid: multiples of {grid} points, proximity band ±{PROXIMITY_BAND}pt\n{'='*70}")
        round_level = np.round(close_arr / grid) * grid
        distance = close_arr - round_level  # signed: negative = below nearest round level, positive = above
        near = np.abs(distance) <= PROXIMITY_BAND
        print(f"  {near.sum():,} bars ({100*near.mean():.1f}%) within the proximity band")

        for label, h in HORIZONS.items():
            if h >= len(close_arr):
                continue
            fwd_ret = np.r_[close_arr[h:] - close_arr[:-h], [np.nan] * h]
            mask = near & ~np.isnan(fwd_ret)
            dist_near = distance[mask]
            fwd_near = fwd_ret[mask]
            if len(dist_near) < 100:
                continue
            res = block_bootstrap_correlation(list(dist_near), list(fwd_near), block_size=h,
                                                n_bootstrap=N_BOOTSTRAP, seed=0)
            direction = ("REPULSION/barrier (price moves away from level)" if res.point_estimate > 0
                         else "MAGNET (price moves toward/through level)" if res.point_estimate < 0 else "flat")
            print(f"  {label}: n={len(dist_near):,}, r(distance, fwd_ret)={res.point_estimate:+.4f}, "
                  f"p={res.p_value:.4f} [{direction}]")

        # Baseline sanity check: unconditional correlation should be ~zero (distance from an arbitrary
        # grid has no reason to predict forward returns EXCEPT via the barrier/magnet mechanism itself).
        fwd_ret_30 = np.r_[close_arr[30:] - close_arr[:-30], [np.nan] * 30]
        valid_all = ~np.isnan(fwd_ret_30)
        res_base = block_bootstrap_correlation(list(distance[valid_all]), list(fwd_ret_30[valid_all]),
                                                 block_size=30, n_bootstrap=2000, seed=0)
        print(f"  [Baseline, ALL bars not just near-level, 30m horizon]: r={res_base.point_estimate:+.4f}, "
              f"p={res_base.p_value:.4f} (sanity check -- should be near zero if the near-level effect, "
              f"if any, is specific to proximity, not a generic distance-from-grid artifact)")

    print(f"\n{'='*70}\nFollow-up: is the 100-point grid's significant result SPECIFIC to round-level "
          f"proximity, or just a generic property of price dynamics present everywhere? Direct near-vs-far "
          f"comparison, 30m horizon (the cleanest significant result above).\n{'='*70}")
    grid = 100
    round_level = np.round(close_arr / grid) * grid
    distance = close_arr - round_level
    fwd_ret_30 = np.r_[close_arr[30:] - close_arr[:-30], [np.nan] * 30]
    valid = ~np.isnan(fwd_ret_30)

    near_mask = valid & (np.abs(distance) <= PROXIMITY_BAND)
    # "Far" band: comfortably away from both the round level itself AND the wrap-around boundary at
    # +/-grid/2=50 (so 30-45 avoids contaminating either edge case).
    far_mask = valid & (np.abs(distance) >= 30) & (np.abs(distance) <= 45)

    res_near = block_bootstrap_correlation(list(distance[near_mask]), list(fwd_ret_30[near_mask]),
                                            block_size=30, n_bootstrap=N_BOOTSTRAP, seed=0)
    res_far = block_bootstrap_correlation(list(distance[far_mask]), list(fwd_ret_30[far_mask]),
                                           block_size=30, n_bootstrap=N_BOOTSTRAP, seed=0)
    print(f"  NEAR round level (|d|<={PROXIMITY_BAND}): n={near_mask.sum():,}, "
          f"r={res_near.point_estimate:+.4f}, p={res_near.p_value:.4f}")
    print(f"  FAR from round level (30<=|d|<=45):        n={far_mask.sum():,}, "
          f"r={res_far.point_estimate:+.4f}, p={res_far.p_value:.4f}")
    print(f"  If FAR shows a similar-strength effect, the NEAR result is likely a generic property of "
          f"price dynamics (or of the distance-transform itself), not a round-number-specific phenomenon.")

    print(f"\n{'='*70}\nEconomic-significance check: trading rule betting IN the magnet direction "
          f"(side = -sign(distance), i.e. toward the round level), near-subset, 30m horizon, against this "
          f"project's standard cost tiers (LOW/MEDIUM/HIGH = 0.5/1.0/2.0pt RT).\n{'='*70}")
    side = -np.sign(distance[near_mask])
    pnl_gross = side * fwd_ret_30[near_mask]
    for label, cost_pts in [("Gross", 0.0), ("LOW (0.5pt RT)", 0.5), ("MEDIUM (1.0pt RT)", 1.0),
                             ("HIGH (2.0pt RT)", 2.0)]:
        net = pnl_gross - cost_pts
        res_c = block_bootstrap_mean(list(net), block_size=30, n_bootstrap=2000, seed=0)
        print(f"  {label:20s}: mean={res_c.point_estimate:+.4f}pt/trade, p={res_c.p_value:.4f}")

    print("\nAll checks are exploratory/descriptive (Discovery phase). No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
