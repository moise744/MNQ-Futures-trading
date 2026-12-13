# Dealer gamma x morning momentum, two-era (pre-registered 2026-10-02, before computing)

**Mechanism:** when dealers are short gamma (low GEX), their hedging pushes with the move, so the morning direction continues into the afternoon. When they are long gamma, it does not.

**State:** prior-day SqueezeMetrics GEX (first-known after the close; used the next session).
- LOW = below the causal 1/3 quantile of the prior 250 days; HIGH = above the 2/3 quantile.

**Trade:** sign(09:30 → 11:59) applied to 11:59 → 15:59, net 0.942 bp (CFD 2012-19) / 1.5 pt (MNQ 2020-25).

**Test:** LOW-gamma trade mean > 0 AND LOW minus HIGH > 0, in all 4 sub-periods; pooled p < .05.


## RESULT (2026-10-02, `scripts/gamma_morning_momentum_two_era.py`): NULL
- LOW gamma: +2.95 bp (p .35); by sub-period -3.7 / +1.4 / +4.1 / +18.9 (2023-25 dominates).
- HIGH gamma: -1.06 bp.
- LOW minus HIGH: -1.1 / +2.4 / +1.8 / +20.7. Fails in 2012-15.
- The short-gamma momentum idea is directionally plausible but carried by 2023-25. Not era-consistent.
