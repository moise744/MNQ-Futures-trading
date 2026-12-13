# PRE-REGISTRATION v23.80: CBOE implied correlation (COR3M) state -> Nasdaq sessions, two-era discovery

Written 2026-10-02 after downloading the series but BEFORE joining it to any return. Novelty: no earlier test used stock-correlation (implied or realised) as a state.

**Data.** CBOE COR3M (S&P 500 3-month implied correlation, daily close, 2006-2026; free cdn.cboe.com). First-known = 16:15 ET of its date -> used from the next session. **PIT caveat (disclosed):** the index launch date is not verified here; early history is probably back-calculated from then-available option prices (deterministic, no future information, but not published live). Labelled as such; a robustness split by sub-period is the only check. Outcomes: S3 2012-2019 USATECH CFD (broker quotes) and MNQ 2020-2025. 2026 not loaded. S3 spent for this family.

**State.** z = (COR3M_{d-1} - mean of the prior 250 values) / sd of those values (causal).

**Family (3 tests, theory-guided).**
- C1 (Pollet & Wilson 2010: high average correlation -> higher subsequent index returns): rho(z, next RTH open->close) > 0.
- C2 (macro-regime momentum): in the causal top tercile of z, morning (09:30->11:59) -> afternoon (11:59->15:59) continuation net > 0 and greater than in the bottom tercile.
- C3 (overnight, natural-horizon check): rho(z, prior close -> RTH open) > 0. Objective-incompatible as a trade, recorded as state information.

**Costs.** 1.5 MNQ pt per trade; 0.942 bp on the CFD. **Pass (two-era):** same sign in all four sub-periods (2012-15, 2016-19, 2020-22, 2023-25) and pooled p < .05 after Holm over 3. Trade versions are judged on net returns.
