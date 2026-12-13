# MNQ — Hourly Clock-Time Reversal ("Hour-Mark Stop Hunt")

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.56)
**Status:** Discovery-phase screen with extensive due-diligence follow-up. Budget-free (Part II §II.12) — no additional variant budget consumed (MNQ-OHLC ledger, 1/60 used).
**Scripts:** `scripts/mnq_hourly_mark_reversal_evidence_gathering.py`, `scripts/mnq_hourly_mark_reversal_replication_by_year.py`, `scripts/mnq_hourly_mark_reversal_by_hour.py`

## 1. Motivation

A genuinely creative, never-tested candidate: intraday hourly micro-seasonality. A common trading belief holds that algorithmic execution slicing and stop-loss placement disproportionately reference round clock times, producing a brief burst of activity at each hour mark that subsequently reverses. Distinct from every time-of-day candidate already tested (day-of-week, turn-of-month, opening range, closing window, Initial Balance) — none examined within-day clock-time seasonality at the minute level.

## 2. Mechanism and named loser (Part II §II.6)

**Reversal ("stop hunt") account**: institutional execution algorithms and retail stop placement disproportionately reference round clock times, producing a brief, liquidity-driven burst at the hour mark that overshoots and reverses as that burst's own excess unwinds. **Continuation account**: the hour-mark burst instead reflects substantive re-assessment (many participants simultaneously acting at a natural decision point), which should continue.

## 3. Construction

RTH-only, pure OHLC. Hour-mark bars = the 1-minute bar beginning exactly on the hour (10:00–15:00 ET, excluding the already-separately-studied 09:30 open and 16:00 close). Direction = sign(close−open) of the hour-mark bar. Forward return over 5/10/15 minutes, signed onto direction — tested against a matched comparison population of non-hour-mark bars (systematically subsampled to ~20,000 for tractable computation, order-preserving, not random, to keep the block-bootstrap's own temporal-block structure valid). Standard dev 2020-2022 / validation 2023-2025 split.

## 4. Results — initial two-block test

| Group | Block | n | 5m | 10m | 15m |
|---|---|---|---|---|---|
| Hour-mark | Dev | 4,497 | −0.000046 (**0.0153**) | −0.000053 (**0.0173**) | −0.000077 (**0.0027**) |
| Hour-mark | Val | 4,491 | −0.000015 (0.296) | −0.000049 (**0.0200**) | −0.000031 (0.281) |
| Ordinary (comparison) | Dev | 20,523 | +0.000001 (0.93) | −0.000007 (0.66) | −0.000022 (0.28) |
| Ordinary (comparison) | Val | 20,528–20,529 | −0.000013 (0.13) | −0.000011 (0.36) | −0.000010 (0.46) |

**All three development horizons clear significance simultaneously** — a rare, strong result in this program's own record. Validation clears one horizon (10m) and stays correctly signed at all three. The ordinary-bar comparison population shows no comparable effect in either block, confirming this is specific to hour-mark bars, not a generic single-bar-direction phenomenon.

## 5. Year-by-year replication

| Year | 5m ret (p) | 10m ret (p) | 15m ret (p) |
|---|---|---|---|
| 2020 | −0.000052 (0.158) | −0.000034 (0.372) | −0.000066 (0.147) |
| 2021 | −0.000078 (**0.0020**) | −0.000065 (**0.0260**) | −0.000082 (**0.0170**) |
| 2022 | −0.000008 (0.695) | −0.000061 (0.170) | −0.000085 (0.084) |
| 2023 | −0.000007 (0.798) | −0.000070 (**0.0250**) | −0.000063 (0.129) |
| 2024 | −0.000008 (0.679) | −0.000064 (0.050) | −0.000033 (0.391) |
| 2025 | −0.000030 (0.312) | −0.000012 (0.745) | +0.000001 (0.959) |

**17 of 18 year×horizon cells lean reversal** — the only exception (2025, 15m) is essentially exactly zero, not a genuine opposite signal. This is an exceptionally consistent replication record, comparable to `MNQ_CAA1`'s own famous 6/6-year sign consistency.

## 6. Robustness across individual hour marks

| Hour (ET) | n | mean signed ret | p |
|---|---|---|---|
| 10:00 | 1,534 | −0.000052 | 0.493 |
| 11:00 | 1,523 | −0.000074 | 0.094 |
| 12:00 | 1,515 | −0.000073 | 0.090 |
| 13:00 | 1,481 | −0.000043 | 0.353 |
| 14:00 | 1,473 | −0.000016 | 0.661 |
| 15:00 | 1,462 | −0.000069 | 0.149 |

**All 6 of 6 individual hour marks lean reversal** — no concentration in any single hour, ruling out a scheduled-release-cluster or lunchtime-specific artifact as the explanation. This is a clean pass of the threshold-artifact-risk check (Part I §11) for this construction's own implicit parameter (which hours are pooled).

## 7. The critical caveat: gross economic magnitude

Converting to real point values (not log-returns): mean gross effect per trade is **−0.65 to −1.18 points in development, −0.27 to −0.85 points in validation** across the three horizons. This is **smaller than, or at best comparable to, the 1.5-point round-turn cost assumption used throughout this program's own record** (e.g., `MNQ_CAA1`'s own cost check, v22.10) — in nearly every cell, the gross effect does not clearly exceed the disclosed cost floor. This is a materially more severe economic-materiality concern than has applied to this program's other candidates (`MNQ_CAA1`'s own gross effect, ~4 points, comfortably cleared the same cost floor with room to spare).

## 8. Realistic-cost check (Part I §17) — decisive, and decisively negative

Net of the same disclosed 1.5-point round-turn cost used throughout this program's own record (e.g. `MNQ_CAA1`'s own cost check, v22.10):

| Block | 5m net (p) | 10m net (p) | 15m net (p) |
|---|---|---|---|
| Dev | −2.150pt (**0.0000**) | −2.309pt (**0.0000**) | −2.676pt (**0.0000**) |
| Val | −1.768pt (**0.0000**) | −2.352pt (**0.0000**) | −1.995pt (**0.0013**) |
| Pooled | −1.959pt (**0.0000**) | −2.330pt (**0.0000**) | −2.336pt (**0.0000**) |

**Every single cell is significantly negative net of costs — not merely non-significant, but a clear, decisive loss.** Because the gross effect (0.27–1.18 points) is smaller than the assumed 1.5-point cost in every cell, net expectancy is negative by construction. This is a fundamentally different, more severe outcome than `MNQ_CAA1`'s own cost check (v22.10), which found a real, positive, cost-surviving point estimate that merely lacked individual-block statistical power — here the naive construction is a demonstrable loser once costs are included, with ample statistical power to say so confidently.

## 9. Interpretation

**This is one of the most statistically well-replicated directional findings in this program's entire history** — a two-gate pass with development significant at all three horizons, validation significant at one and correctly signed at all three, a distinctive result versus a matched comparison population, 17/18 year-consistency, and 6/6-hour consistency. On the pure statistical-existence question (Question A/B), this rivals or exceeds `MNQ_CAA1`'s own original discovery-stage evidentiary record.

**But it is definitively not tradable as constructed.** This is exactly the discipline Part I §17 exists to enforce — "an edge is never called tradable merely because its gross statistical result is significant" — demonstrated here in an unusually clean, decisive form: the cleanest statistical pattern is paired with the clearest cost-based rejection. The mean reversion this candidate detects is real and highly consistent, but it is simply too small in magnitude to clear even a standard retail cost floor.

**Classified PROMISING/EXPLORATORY for the statistical existence claim (Question A/B) only — REJECTED as tradable in its current form (Question C).** A materially different entry timing (e.g., entering intrabar as the hour-mark move develops, rather than at the bar's own close, after the move has already happened) is a reasonable but unexplored idea that could in principle capture more of the raw edge — not pursued here, since costs alone (1.5pt) already exceed the entire gross effect (0.27–1.18pt) in every cell, leaving little room for a timing improvement to close the gap without an independently strong reason to expect a large capture improvement.

## 10. Addendum (2026-09-06) — does the reversal scale with the triggering bar's own size? No.

`scripts/mnq_hourly_mark_reversal_by_size.py`. A direct, independently-motivated follow-up: if the mechanism is a genuine liquidity-driven "stop hunt" burst, a bigger burst should plausibly produce a bigger, more mechanically-grounded reversal — a substantive, falsifiable prediction, not a post-hoc search for a cost-surviving cut (the same size-selectivity lever that worked for `MNQ_CAA1`). Hour-mark events split into terciles by the absolute size of the hour-mark bar's own body, pooled 2020–2025, tested at the 15-minute horizon net of the disclosed 1.5-point cost.

| Tercile | n | gross mean | net mean | p |
|---|---|---|---|---|
| Small | 3,175 | −0.473pt | −1.973pt | 0.0000 |
| Medium | 2,892 | −1.152pt | −2.652pt | 0.0000 |
| Large | 2,921 | −0.916pt | −2.416pt | 0.0093 |

**The prediction is not confirmed — the effect does not scale monotonically with burst size.** The medium tercile shows the largest gross effect, not the large tercile; the large tercile is only modestly bigger than small. **All three terciles remain significantly negative net of costs** — even the most favorable cut does not come close to clearing the 1.5-point cost floor (best gross mean, medium tercile, is still less than one point). This closes out the most natural remaining lever for rescuing this candidate's own tradability: neither the unconditional effect nor its most size-selective cut survives realistic costs.

## 11. Addendum (2026-09-06) — does a longer hold rescue tradability? No — the effect decays, not grows

A natural question given `MNQ_CAA1`'s own analogues: could a longer hold let the reversal continue accumulating past the cost floor? Pooled 2020-2025, net of the same 1.5pt cost, extended out to 120 minutes:

| Horizon | Gross | Net | p |
|---|---|---|---|
| 15m | −0.836pt | −2.336pt | 0.0000 |
| 30m | −0.765pt | −2.265pt | 0.0000 |
| 45m | −0.502pt | −2.002pt | 0.0010 |
| 60m | −0.140pt | −1.640pt | 0.0150 |
| 90m | +0.280pt | −1.220pt | 0.253 (ns) |
| 120m | −0.409pt | −1.909pt | 0.089 (ns) |

**The gross effect decays steadily toward zero (and loses significance) as the horizon lengthens — the opposite of the overnight-VWAP-deviation candidate's own strengthening-with-horizon shape.** This is mechanistically sensible: a genuine short-lived, liquidity-driven overreaction should revert quickly and then dissipate, which is exactly what this shape shows — the 15-minute window already used was close to capturing the effect at its own peak, not cutting it off prematurely. **No holding-period extension rescues tradability** — the effect is at its largest, not its smallest, in the window already tested, and that window still doesn't clear costs.

**This candidate is now closed as fully characterized**: real, exceptionally well-replicated statistical existence; economically untradable in every combination of size-selectivity and holding-period tested.

## 12. Addendum (2026-09-06) — does the effect concentrate near round-number price levels? No interaction

A final follow-up: a Phase F-style combination of two independently-established "roundness" mechanisms — round *time* (this candidate) and round *price* (already tested standalone, v19.25/v19.26, MARGINAL for a breakout reaction). Does the hour-mark reversal concentrate specifically where price also sits near a round-100 level, as two forms of algorithmic "roundness"-seeking behavior might plausibly converge? Pooled 2020-2025, 15-minute horizon, net of the disclosed 1.5pt cost.

| Subset | n | gross | net | p |
|---|---|---|---|---|
| Near round-100 (within 10pt) | 1,834 | −0.851pt | −2.351pt | 0.0060 |
| Far from round-100 | 7,154 | −0.832pt | −2.332pt | 0.0000 |

**No interaction at all — the two subsets are essentially identical.** The hour-mark reversal is a pure time-based phenomenon with no price-level dependence; round-number proximity neither strengthens nor weakens it. This candidate is now closed as fully characterized across every combination of size-selectivity, holding-period, and price-level interaction tested.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
