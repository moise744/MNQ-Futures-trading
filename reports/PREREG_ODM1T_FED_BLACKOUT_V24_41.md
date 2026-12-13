# PRE-REGISTRATION v24.41: is ODM1-T stronger during the Fed's pre-meeting quiet period ("blackout")? (2026-11-28)

**Why:**
- v24.34 found ODM1-T weak on days with a Fed Chair speech during the trade (n 9, −0.33 R) and on FOMC days (n 15, −0.20 R): not significant.
- The mirror prediction, with far more cases: in the blackout period (no Fed speakers), mid-session policy shocks are absent, so the opening-move trend should run more cleanly.

MNQ Databento 2020-2025 is inspected for ODM1, so this is discovery (a pass → S1 forward only). 2026 Jan-May descriptive. Written before any ODM1-T × blackout statistic has been computed.

## §37 counterparty block

| Question | Answer |
|---|---|
| Statistical | Is ODM1-T's R per trade higher on blackout days than on other days? |
| Economic | Fed speeches inject policy news mid-session that can reverse the morning's opening-auction imbalance; in the blackout that source of reversal is switched off |
| Counterparty | Faders of the open, who are helped by mid-session news shocks and hurt when none come |
| Prediction a noise pattern would not make | (i) blackout days have markedly fewer dated Fed speeches (sanity check); (ii) ODM1-T R is higher in the blackout in **both** halves 2020-22 and 2023-25 |
| Execution | Unchanged (ODM1-T rule card) |

## Definitions (frozen)

**Blackout:** from the second Saturday before each scheduled FOMC decision day through the day before the decision day.
- The decision day itself and the day after are **excluded** from both groups, because v24.34 already covered FOMC days and the decision is a known shock.
- FOMC dates come from `../FX-Majors-trading/data/items/cb_decisions.parquet`.

**Others:** every other ODM1-T trade day (excluding FOMC days and the day after).

## Test

- **T1:** mean R (blackout) > mean R (others), one-sided Welch, p < .05.
- Same sign in both halves.
- **Sanity check (reported, required for interpretation):** Fed speeches per day in blackout vs others, from the speech index.

**Reported:**
- counts;
- per half and per year;
- R/yr if ODM1-T traded only blackout days, and if it skipped them;
- $ at $15 risk;
- 2026 Jan-May descriptive.

**Power, disclosed:** blackout ≈ 8 meetings × 9 sessions ≈ 70 of 250 sessions/yr ≈ 28% of ODM1-T trades (≈ 120). An R difference of +0.2 gives t ≈ 1.5: underpowered for small effects.

## No rescue

The window definition is frozen; no other window length is tried.
