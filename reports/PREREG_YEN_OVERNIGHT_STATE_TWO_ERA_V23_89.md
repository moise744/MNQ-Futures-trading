# PRE-REGISTRATION v23.89: overnight yen move (USDJPY) -> next RTH session, two-era

Written 2026-10-02 BEFORE computing. Novelty: no MNQ test used the overnight USDJPY move as a state (only minute-level FX shocks, v22.516, NULL).

**Mechanism (theory-guided):** the yen is the funding currency of carry trades. Overnight yen strength (USDJPY down) signals global de-risking, e.g. August 2024. Hypothesis: risk-off pressure persists into the US session beyond what the index's own overnight gap already shows.

**Data.**
- USDJPY 1-minute Dukascopy BID (broker quotes, owned 2008-2026). y = ln(USDJPY 09:29 ET / USDJPY 15:59 ET of the prior RTH session); z = y / sd of y over the prior 250 sessions (causal).
- Index: S3 2012-19 USATECH CFD (RTH, broker quotes) and MNQ 2020-25. Gap = RTH open / prior RTH close - 1.
- 2026 not loaded. S3 spent for this family.

**Tests.**
- Y1: Spearman rho(z, next RTH return) > 0 (yen weakness -> stronger session).
- Y2: OLS (HAC) RTH ~ z + gap; z coefficient > 0, i.e. incremental to the index's own overnight move.

**Pass (two-era):** same sign in all four sub-periods (2012-15, 2016-19, 2020-22, 2023-25) for both, and pooled one-sided p < .05 after Holm over 2. A pass then gets a trade translation (top/bottom tercile, net of 1.5 pt).
