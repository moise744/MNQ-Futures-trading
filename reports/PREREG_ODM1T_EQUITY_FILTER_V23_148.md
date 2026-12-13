# PREREG v23.148: ODM1-T equity-curve filter / performance persistence (overnight loop, angle 9)

**Written 2026-10-18 ~01:21 Kigali, before running.**

**State (causal):** the mean net of the previous 20 ODM1-T trades in the same era.
- **HOT:** that mean is > 0.
- **COLD:** otherwise.

**Prediction (one-sided): HOT > COLD.** Regimes where opening flow continues tend to persist, so a recently working strategy keeps working.

**Pass:** HOT − COLD > 0 in all 4 sub-periods, and one-sided Welch p < .05 (pooled).

**Reporting:** the share of trades HOT; the result of trading only when HOT vs always. Counted in the overnight family. Forward-only if it passes.

**No rescue.**
