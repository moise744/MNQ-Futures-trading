# OHLC-Based Technical Edge Discovery Program — MNQ Phase C, Second Screen: Day-of-Week Effects

**RESEARCH_RULES.md v19.11, Part I §25 Phase C (time — day-of-week effects). Discovery-phase screen — NOT a
pre-registered hypothesis, no variant budget consumed.** Genuinely distinct from the first Phase C screen
(opening-range breakout, an intraday event): this tests whether the full RTH-session return differs
systematically by calendar day of week, with no intraday conditioning at all — a single daily observation per
trading day.

## Mechanism, named loser (Part II §II.6), staleness gate applied (Part II §II.7)

Day-of-week effects have a long history in equity-index research (weekend/Monday-effect literature).
**Relevant precedent, cited as context only, never as evidence for this program (Part VI)**: this project's own
archived MNQ track (MBO-era, a genuinely different data regime) separately validated a real Monday-RTH effect
(strategies/README.md, `strategies/monday_rth`). **Weekend-information-accumulation** (Monday reflects two
non-trading days of accumulated information) vs. **no structural reason** (daily seasonality should not persist
absent a genuine cause), both tested, neither assumed. Staleness risk applies as with any calendar effect.

## Construction

`scripts/mnq_phaseC_day_of_week_evidence_gathering.py`. RTH-only, pure OHLC. Full-session return (RTH open to
RTH close) computed once per trading day — a single daily observation, no forward-return leakage. Grouped by
day of week, each day's own mean tested against zero via block bootstrap. Same dev 2020-2022 / validation
2023-2025 split. 1,548 total RTH trading days (~155 per weekday per block).

## Result — Monday leans positive in both blocks, but the shape is exactly what Part I §10 flags as suspicious

| Block | Day | n | mean daily ret | Lean | p |
|---|---|---|---|---|---|
| Dev | Monday | 155 | +0.001342 | positive | 0.0933 |
| Dev | Tuesday | 156 | -0.001151 | negative | 0.0860 |
| Dev | Wednesday | 156 | +0.000091 | positive | 0.9060 |
| Dev | Thursday | 157 | +0.000575 | positive | 0.5220 |
| Dev | Friday | 151 | -0.000644 | negative | 0.4167 |
| Val | Monday | 154 | +0.001796 | positive | **0.0033** |
| Val | Tuesday | 157 | +0.000641 | positive | 0.3293 |
| Val | Wednesday | 155 | +0.000484 | positive | 0.5567 |
| Val | Thursday | 154 | -0.001628 | negative | 0.0733 |
| Val | Friday | 153 | +0.000648 | positive | 0.4253 |

Every day of week is tested; only Monday shows anything resembling a pattern worth pursuing further — same
positive sign in both blocks, and validation clears significance (p=0.0033) while development does not
(p=0.0933, though close and same-signed). **This is precisely the shape Part I §10 explicitly names as
suspicious rather than encouraging**: "if development is insignificant and validation is significant, that
pattern is suspicious, not encouraging" — the same asymmetry as the FX Macro Nowcasting program's own EUR/USD
Hypothesis OO (validation passed p=0.016, development failed p=0.111, ruled NOT SUPPORTED on that basis alone).
Per that standing rule, this result is explicitly **not** reported as encouraging on the two-block reading
alone, regardless of the archived precedent — and is instead sent directly to a year-by-year replication check.

## Replication check — year-by-year (Part I §11): validation's own significance is substantially a single year

`scripts/mnq_phaseC_day_of_week_replication_by_year.py`. The identical frozen construction, unmodified, split
by individual calendar year for Monday specifically.

| Year | n | mean daily ret | Lean | p |
|---|---|---|---|---|
| 2020 | 52 | +0.003223 | positive | 0.0513 |
| 2021 | 52 | +0.000321 | positive | 0.5427 |
| 2022 | 51 | +0.000466 | positive | 0.8207 |
| 2023 | 50 | +0.002858 | positive | **0.0000** |
| 2024 | 52 | +0.000949 | positive | 0.4347 |
| 2025 | 52 | +0.001622 | positive | 0.1847 |

**All 6 years lean positive on Monday — a genuinely consistent sign, matching the same 6/6 shape found on the
Phase B swing-structure candidate.** A simple non-overlapping sign test (6/6 same sign under a null coin-flip)
again gives p ≈ 0.016 — modest but real evidence of *something* directional. **But the pooled validation-block
significance (p=0.0033) is substantially carried by 2023 alone**, which shows an extremely strong individual
effect (p=0.0000); every other year, including 2024 and 2025 (the other two years inside the validation block),
is individually far from significant (p=0.43 and p=0.18). This is the same underlying pattern already found on
the swing-structure candidate: a pooled block-level result that looks encouraging is, once split further,
substantially a single unusual year's own contribution, not a broadly reproducible year-over-year effect.

## Classification (Part I §23)

**MARGINAL.** A real, small, remarkably sign-consistent positive Monday tendency exists (6/6 years, matching a
previously-validated finding on this project's own archived MBO-era track under different data and
methodology — worth noting as encouraging *context*, not evidence, per Part VI), but the specific evidence this
screen produced does not clear the bar for SUPPORTED or even PROMISING/EXPLORATORY: the two-block result has
exactly the shape Part I §10 flags as suspicious (validation significant, development not), and the year-by-
year replication shows that validation-block significance concentrated substantially in one year (2023) rather
than distributed reliably across the period. Not escalated to a formal hypothesis this session.

## What this adds to the program's own record

A second within-program instance, after the Phase B swing-structure candidate, of a promising-looking pooled
result being checked against a finer split and found to be substantially concentrated in one unusual year
rather than broadly present — reinforcing that this is not a one-off finding but a recurring shape worth
continued vigilance for (see updated [[feedback_check_split_sample_before_trusting_pooled_result]] —
propagated to memory). It is also a clean, direct, in-session demonstration of Part I §10's own explicit
"validation-significant/development-insignificant is suspicious" rule catching exactly the pattern it was
written to catch, on the program's very next opportunity to do so after being stated.

## Next steps

- The day-of-week construction, and the Monday sub-finding specifically, are closed for now at MARGINAL — not
  re-tested with a different day-grouping or additional years in this same session.
- Continue Phase C with a further distinct time-of-day candidate (e.g. closing-window behavior) or move to
  Phase D (volatility regimes) per the program's own research order if Phase C is judged sufficiently sampled.
