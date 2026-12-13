# PRE-REGISTRATION v24.22: opening absorption — did the opening move push through opposing aggression? (family OAB, MBO)

Written 2026-11-08, before any OAB number. Owner path B (quant-researcher) and §37.

## Counterparty block (§37)
| Question | Answer written before the test |
|---|---|
| Statistical | On days with a large opening move (ODM1 MID+TOP tiers), does the share of aggressive volume that traded *against* the move during 09:30:00-09:34:59 predict the move's continuation from 09:35 to 15:59? |
| Economic | A move that rises while many participants aggressively sell into it means sellers were absorbed by larger passive buying; once those sellers stop (or must cover), nothing resists the move. A move made only by one-sided buying with little opposition can exhaust as soon as that buying stops |
| Counterparty | The **faders of the open**: traders and short-term liquidity takers who sell a strong early rally (buy an early drop) expecting mean reversion. Their constraint: they are now positioned against a move that has already proven stronger than their flow; their stops sit beyond the opening extreme |
| What makes them wrong / vulnerable | Price holds or extends despite their aggression (visible at 09:35 as a high opposing share with a large move). Vulnerability shows when price makes new highs after 09:35 (their stops) |
| Execution | Entry at the 09:35 open (no latency penalty up to 60 s for ODM1, v23.138); the signal is known at 09:35:00 from the trade tape |
| Testable prediction a noise pattern would not make | **Positive** rank correlation between the opposing-aggression share OA and the continuation, *after controlling for the move's size* (dose-response is already known, so OA must add beyond it) |

## Definitions (fixed now)
- Days: sessions with a 1-second MBO panel (`reports/_mbo_cache/sec_panel/`) that are MID or TOP opening-move days (`odm1t_mid_tier.tiers`, causal 1/3 and 2/3 quantiles).
- Direction d = sign(09:34 close − 09:30 open) from the bars.
- OA = (aggressor volume against d) / (total aggressor volume), 09:30:00-09:34:59. For d > 0: sv / (bv + sv); for d < 0: bv / (bv + sv).
- Y = d × (15:59 close − 09:35 open) / 09:35 open × 10⁴ − 1.5 pt cost in bp (ODM1 hold, the cleanest outcome). Secondary (reported, not gated): the ODM1-T trade R.
- Size control: the rank of |opening move| within the day's tier history (the causal percentile used by `tiers`), approximated by the within-sample rank of |move| / ADR20.

## Tests
- **Discovery: 2020** (MBO, inspected for other MBO families but never for this question). Pass bar: partial Spearman ρ(OA, Y | size) > 0 with one-sided p < .05, AND the OA top-tercile mean Y > bottom-tercile mean Y.
- **Sealed one-shot: 2026 Jan-May MBO** (never used for any order-flow family on opening moves; the 2026 panel was used only for trade-price execution checks, v23.157/162/193). Only if discovery passes: the frozen rule "trade only MID+TOP days with OA above the 2020 median", compared with all MID+TOP days; pass = filtered mean Y > unfiltered mean Y and > 0.
- Power disclosed: about 190 days in 2020 and about 70 in 2026, so only a fairly strong effect can show; a fail is UNDERPOWERED, not proof of absence.

## No rescue
No other window, threshold, large-order or sweep variant is tried if this fails. Those would be new families with their own pre-registration.

## Addendum before any result (2026-11-08)
The causal tier thresholds need at least 120 prior sessions, so 2020 MID+TOP days with an MBO panel start in July 2020: **77 discovery days, not about 190** (2026: 74). Power is therefore lower than stated above; the pass bar is unchanged. A code-only fix (a column named `size` clashed with the pandas attribute) was made; no number had been printed.
