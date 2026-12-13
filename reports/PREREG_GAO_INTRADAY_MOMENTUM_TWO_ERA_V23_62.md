# Gao-Han-Li-Zhou intraday momentum, two-era (pre-registered 2026-10-02, before computing)

**Hypothesis (literature, 2018 JFE):** the first half-hour return (previous close → 10:00) predicts the last half-hour return (15:30 → 15:59).
- The earlier tests (v19, v22.508, v22.512) were MNQ 2020-25 only, and NULL there. Two-era is new: S3 (CFD 2012-19), which overlaps the paper's own late sample.
- Staleness flagged.

**Variables:**
- R1 = previous RTH close → close(10:00), in bp; includes the overnight move, as in the paper.
- R2 = close(15:30) → close(15:59).
- Trade: sign(R1) on R2, net 0.942 bp (CFD) / 1.5 pt (MNQ).

**Tests per era:** Spearman(R1, R2); trade mean net.
- Secondary: high-volatility days only (prior 20-day realized range in the top tercile, CAUSAL, cut-off from the prior 250 days), the paper's strongest subset.

**Bar (two-era):**
- same sign in all 4 sub-periods (2012-15, 2016-19, 2020-22, 2023-25);
- trade net > 0 in all 4;
- pooled p < .05.


## RESULT (2026-10-02, `scripts/gao_momentum_two_era.py`): NULL (decayed)
- All days: rho by sub-period +0.09 (2012-15) / +0.01 / -0.04 / -0.05; trade net +0.25 / -0.67 / -2.57 / -1.54 bp; pooled net -0.98 bp (p .044, NEGATIVE).
- High-vol days (causal): rho +0.06 / +0.08 / +0.08 / -0.09; net +0.7 / +1.2 / -0.1 / -2.0 bp.
- Reading: the published first-half-hour -> last-half-hour momentum was present in 2012-15 (the paper's own sample era) and has decayed to zero or slightly negative since about the 2018 publication. A textbook post-publication decay; it confirms the staleness gate. Not a candidate.
