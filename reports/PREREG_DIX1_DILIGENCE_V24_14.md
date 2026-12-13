# PRE-REGISTRATION v24.14 (hunt loop #2): DIX1 diligence and reconciliation with the v20.5 null

Written 2026-11-05, before any v24.14 number. Rule DIX1 frozen as in v24.13.

**Correction first:** v24.13 said DIX had never been tested here. That was wrong. v20.5 (`reports/MNQ_OHLC_OPTIONS_DIX_DARK_POOL_DIRECTION_EVIDENCE_GATHERING.md`) tested the same prior-day 60-day DIX z against forward 1/3/5-day close-to-close returns on MNQ 2020-25: development r +0.03 / +0.08 / +0.07, validation −0.05 / −0.04 / −0.02, so NULL. The DIX family therefore had 6 earlier cells, and DIX1's discovery-family size is 6 + 2 = 8 (for DSR). DIX1 is downgraded to MECHANISM UNRESOLVED until the contradiction is explained, so the anomaly rule applies (two sealed passes or α ≤ .01).

**D0, reconciliation (decisive):** on DIX1 HIGH days vs other days, report per half the overnight return (prior RTH close → 09:30 open), the RTH return, and close-to-close. If HIGH days have a negative overnight and a positive RTH, DIX1 is an "overnight weakness, then intraday rebound" pattern rather than "buying pressure". Prediction under the buying-pressure reading: overnight ≥ 0 on HIGH days.

**D1, neighbour robustness (pass bar):** z window {40, 60, 90} × quantile {0.6, 2/3, 0.75} = 9 cells (the frozen cell included). Pass = at least 7 of 9 cells have HIGH-minus-other excess > 0 AND HIGH net > 0 in both halves.

**D2, placebo lag (pass bar):** the same rule using the DIX z from 3 sessions earlier (stale information). Pass = the stale version's pooled excess is less than half the frozen rule's.

**D3, overlap (descriptive):** daily P&L correlation with ODM1-T; share of DIX1 days that are also ODM1 signal days.

**D4, path (descriptive):** MAE / MFE of the session long in points; a 1R stop (R = 0.25 × ADR20) and the 12:00 exit, reported only (no selection).

**D5, short side (descriptive):** LOW tercile → short RTH.

**D6, data availability (engineering):** whether the daily DIX file can be obtained before the next open; documented, not tested on returns.

**Overall:** DIX1 stays PROMISING only if D1 and D2 pass and D0 does not show the overnight-weakness pattern. If D0 shows it, the candidate is relabelled as an intraday-rebound state and keeps MECHANISM UNRESOLVED.
