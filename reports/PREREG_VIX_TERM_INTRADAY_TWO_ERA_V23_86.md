# PRE-REGISTRATION v23.86: VIX term-structure inversion -> next MNQ RTH session (intraday translation of V3), two-era

Written 2026-10-02 BEFORE joining the series to returns. V3 (v22.441: VIX/VIX3M >= 1 -> long MNQ, multi-day exit) is MARGINAL and multi-day. Its S2 (2026) was opened by the v22 retests, so this family cannot use S2. The intraday RTH translation has never been tested in 2012-2019.

**Data.** CBOE VIX and VIX3M daily closes (free, cdn.cboe.com). First-known 16:15 ET -> used from the next session. Outcomes: S3 2012-19 Dukascopy USATECH CFD (broker quotes) and MNQ 2020-25. 2026 not loaded. S3 spent for this family.

**Tests.**
- T1 (primary): on sessions after VIX/VIX3M >= 1.00 (prior close), long RTH open -> 15:59 close, net of costs (1.5 MNQ pt; 0.942 bp CFD). Prediction > 0 (fear-premium rebound).
- T2: Spearman rho(prior VIX/VIX3M ratio, next RTH return) over all sessions. Prediction > 0.

**Pass (two-era).** T1 net > 0 in all four sub-periods (2012-15, 2016-19, 2020-22, 2023-25; a sub-period with < 5 events is reported, not counted) and pooled p < .05 after Holm over 2.

**Overlap check:** correlation of the ratio with the COR3M z (ICOR family) is reported. If they overlap heavily, this is not an independent edge.
