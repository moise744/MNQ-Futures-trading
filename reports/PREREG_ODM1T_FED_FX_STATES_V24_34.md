# PRE-REGISTRATION v24.34: ODM1-T conditioned on FX-programme knowledge — Fed event days and overnight fear moves (2026-11-21)

**Owner request (2026-11-21):** "connect what we've found [in FX] to what we've found on MNQ". The ODM1-T rule is frozen; this tests **conditions only** (no combined strategy book, owner rule v23.136). Written before any ODM1-T × Fed/FX-state statistic has been computed.

**Data:**
- **MNQ:** Databento only (§3): the 444 ODM1-T trades 2020-2025 from the frozen engine (`odm1t_levers.sim`, `odm1t_mid_tier.tiers`; boundary: mean +0.1355 R).
- **States**, from the FX programme (`../FX-Majors-trading`):
  - FOMC decisions (`data/items/cb_decisions.parquet`, 14:00 ET);
  - Fed Chair speeches with times (`data/text/fed_speeches/index*.parquet`, rank = Chair);
  - Dukascopy gold and 7 FX pairs (the FX corpus; used here only as a state variable, not as an FX outcome).

**Sample designation:** MNQ 2020-2025 is inspected for the ODM1 family, so this is **discovery**; no clean historical sealed set exists. A pass → the S1 forward record only. 2026 Jan-May is reported descriptively (touched by the ODM1 family earlier).

## §37 counterparty block

| Question | Answer |
|---|---|
| Statistical | Does ODM1-T's R per trade differ on (a) FOMC decision days, (b) days with a Fed Chair speech during the trade (09:35-15:59 ET), (c) days after an overnight "fear" move in gold or the yen? |
| Economic | (a, b): a large scheduled information shock **in the middle** of the trade (the FX work measured +76% movement after Chair speeches; FOMC days 17-27×) can whipsaw a 1R-trailed trend trade (earlier: ODM1 weaker on CPI/NFP/OPEX mornings, v23.105). (c): overnight risk-off flows may carry into the US open |
| Counterparty | (a, b) traders repositioning on policy news, who reverse the morning's opening-auction imbalance. (c) de-risking funds still selling at the open |
| What makes the ODM1 counterparty wrong / right | The opening-move continuation needs an undisturbed session; a policy shock replaces the morning's information |
| Prediction a noise pattern would not make | (a, b) ODM1-T R lower on event days than on other ODM1 days, in both halves (2020-22, 2023-25) |
| Execution | Unchanged (ODM1-T rule card) |

## Definitions (frozen)

- **(a) FOMC day:** a scheduled FOMC decision date (ET).
- **(b) Chair day:** a Fed Chair speech with first_known time in [09:35, 15:59] ET. Testimony entries are included only if present in the speech index (disclosed limit).
- **(c) Fear night:** from 17:00 ET the prior day to 09:29 ET, the gold return z ≥ 1.5 **or** the JPY-index return z ≥ 1.5. Each z is the move / the sd of the same overnight window over the prior 60 days.

## Tests (Holm across 3)

- **T1 (one-sided):** mean R on FOMC days < other ODM1-T days (Welch).
- **T2 (one-sided):** mean R on Chair days < other days.
- **T3 (two-sided):** fear-night days ≠ other days.

**A pass (any test):**
- Holm p < .05;
- the same sign in both halves 2020-22 and 2023-25.

**Reported:**
- counts;
- per half;
- the 2026 descriptive figure;
- "what if ODM1-T skipped these days" (R per year, trades kept).

**Power, disclosed: low for T1/T2.** FOMC days with an ODM1 signal ≈ 15-20 (8 meetings a year × about 1/3 signal rate × 6 years). Chair in-window days ≈ 20-40. A fail on T1/T2 is "not shown at this n". T3 has more cases (about 15-20% of days).

## No rescue

Thresholds and windows are frozen. No other Fed official, release type or window is added after the results.
