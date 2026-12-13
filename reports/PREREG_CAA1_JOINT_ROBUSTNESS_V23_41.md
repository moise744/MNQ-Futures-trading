# CAA1-filtered joint parameter-robustness grid (pre-registered 2026-10-02, before computing; inspected 2020-2025, descriptive)

**Why:** §19 asks us to test the idea, not one number. Earlier grids varied one or two parameters at a time: tolerance × volume (unfiltered, v22.9, 12/12) and the overnight cut-off (v22.207, 8/8). A **joint** grid over all four, with the filter on, has never been run.

**Grid (3^4 = 81 cells), through the causal engine (`engine/live_signals.py` functions, constants varied):**
- tolerance fraction {0.05, **0.10**, 0.15};
- volume quantile {0.60, **0.667**, 0.75};
- overnight-range filter cut {0.25, **0.333**, 0.40};
- hold {10, **15**, 20} bars.
- The registered cell is in bold. Cost 1.5 pt (market).

**Reported per cell:** n and mean net per trade, in 2020-22 and 2023-25.

**Pass (pre-registered):**
- ≥ 80% of cells net-positive in BOTH halves;
- the registered cell is not the single best cell (no isolated peak);
- the median cell keeps ≥ 50% of the registered cell's mean.

**Fail →** CAA1 is flagged "parameter-fragile" in the Candidate Ledger. This does not touch the frozen rule.


## RESULT (2026-10-02, `scripts/caa1_joint_robustness.py`; grid in `reports/caa1_joint_robustness_grid.csv`): PASS (with a calibration caveat)
- 81 cells. **88% net-positive in both halves** (bar 80%).
- Registered cell: n=449, +5.18 pt (H1 +3.97, H2 +6.26), **rank 3/81** (not the single best).
- Median cell +3.04 (59% of registered; bar 50%). Range -0.85 .. +5.43.
- Per-dimension means:
  - tolerance 0.05 / 0.10 / 0.15: +1.66 / +4.01 / +2.97;
  - volume quantile: about +2.9 flat;
  - overnight cut 0.25 / 0.333 / 0.40: +2.37 / +3.60 / +2.67;
  - hold 10 / 15 / 20: +2.72 / +3.60 / +2.32.
- **Caveat:** the registered values sit at the per-dimension peaks (tolerance, overnight cut, hold), consistent with their selection on this same history. A realistic out-of-sample expectation is nearer the **median cell (~+3 pt/trade net) than +5**.
- The volume quantile is flat, which is good: the result does not hinge on the exact volume threshold.
- CAA1 is not parameter-fragile (a stable positive region). Status unchanged: Level 1, VALIDATION PENDING.
