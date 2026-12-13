# MNQ_MDEHV1 - causal-threshold live-implementability check

**2026-09-26** · `scripts/mnq_mdehv1_causal_threshold_verification.py` (analogue of the CAA1 check, v22.227). The registered research construction uses two whole-block quantiles that are not knowable in real time: the z-score decile cut-offs (per dev/validation block) and the HIGH-volume tercile cut-off (among all events of the block). A live implementation needs causal versions: extremes = z beyond the expanding 10th/90th percentile of z through t-1 (min 250 days); HIGH volume = vol_z at or above the 2/3-quantile of vol_z among PAST causal events only (min 15). Same trade: fade the 3-day move at the RTH close, exit at the third following close, net of 1.5pt.

| Version | dev 2020-22 | val 2023-25 | pooled |
|---|---|---|---|
| Original (block quantiles; reproduces v22.165 exactly) | n=48, +165.5pt, 65% win, p<.001 | n=52, +97.9pt, 60%, p .21 | n=100, +130.3pt, 62%, p .004 |
| **Causal (expanding)** | n=28, +168.1pt, 64%, p .034 | n=73, +62.9pt, 55%, p .34 | **n=101, +92.1pt, 57%, p .090** |

Causal per-year mean net points: 2021 +281 (n 12), 2022 +84 (16), **2023 -10 (18)**, 2024 +69 (24), 2025 +101 (31); 2020 absent (the expanding rule needs 250 days of history first).

**Reading.** The edge survives translation into a real-time-implementable rule, and keeps its sign in every year except 2023, but it is **weaker**: pooled mean +92 vs +130 points per trade (-29%), win rate 57% vs 62%, pooled p .09 instead of .004; validation is not individually significant in either version. The original figures were partly flattered by the look-ahead in both thresholds, exactly as the CAA1 check found for its own threshold. `MNQ_MDEHV1`'s classification (PROMISING/EXPLORATORY, Gate 2 underpowered) is unchanged, but any dollar expectation for the live version should use the causal figure, about 70% of the reported per-trade average. Not logged against any variant budget.
