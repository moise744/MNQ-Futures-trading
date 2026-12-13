# Monthly OPEX-week cycle, two-era (pre-registered 2026-10-02, before computing)

**Claim:** index RTH returns are higher in the week containing the 3rd-Friday monthly expiry (OPEX week) and lower in the following week (gamma-hedging unwind). Staleness flagged.

**Definition:** OPEX week = the Monday-Friday containing the 3rd Friday; the week after = the next Monday-Friday. Calendar rule only, known in advance.

**Outcome:** RTH open → close per session, bp (CFD 2012-19; MNQ 2020-25).

**Test:** OPEX-week mean minus week-after mean > 0 in all 4 sub-periods; pooled Welch p < .05.
- Trade: long RTH on OPEX-week days, net of cost, positive in all 4.


## RESULT (2026-10-02, `scripts/opex_week_two_era.py`): NULL (reversed after 2019)
- OPEX week by sub-period +7.7 / +4.6 / -5.7 / -3.3 bp; the week after +4.1 / +0.6 / +16.8 / +3.0.
- OPEX minus after: +3.6 / +3.9 / **-22.5 / -6.3** (p .45).
- The pre-2020 OPEX-week strength (consistent with the published claim) REVERSED in 2020-25 (the 0DTE/retail-options era). Not era-consistent.
