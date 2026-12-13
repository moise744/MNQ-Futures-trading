# PRE-REGISTRATION v23.78: intraday periodicity (Heston, Korajczyk & Sadka 2010), two-era discovery

Written before any computation (2026-10-02). Novelty: no earlier report or ledger mentions periodicity or same-slot persistence.

**Hypothesis.** The return in a given RTH half-hour slot j (13 slots, 09:30-16:00 NY) is positively predicted by the average return in the SAME slot over the previous 20 sessions (published mechanism: recurring institutional trading at the same time of day). Staleness gate: published 2010, so decay after publication is the default expectation.

**Data.** S3 2012-2019 Dukascopy USATECH CFD (broker quotes, price only) and MNQ 2020-2025 (roll-adjusted OHLCV). Sealed 2026 not loaded. S3 is spent for this family.

**Signal (causal).** For session d and slot j: s = mean of slot-j returns over sessions d-20..d-1 (requires 15 of 20 available). Slot return = close of last minute in slot / close of last minute of the previous slot - 1 (slot 1 uses the RTH open).

**Tests (family of 3).**
- P1: pooled Spearman rho(s, today's slot return) > 0, all slots.
- P2: the same restricted to the first (09:30-10:00) and last (15:30-16:00) slots, where the original paper found the strongest effect.
- P3: trade: in each slot take sign(s), entry at the slot start, exit at the slot end, cost 1.5 MNQ pt (0.942 bp on the CFD) per trade; net bp per trade.

**Pass bar (two-era).** Same sign in all four sub-periods (2012-15, 2016-19, 2020-22, 2023-25) AND pooled p < .05 (Holm over 3) AND, for P3, net > 0 in all four sub-periods. Anything else = NULL (or MARGINAL if gross same-signed in all 4 but net negative = cost floor).
