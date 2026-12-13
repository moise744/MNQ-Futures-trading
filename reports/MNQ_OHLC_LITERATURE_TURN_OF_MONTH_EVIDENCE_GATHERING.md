# OHLC-Based Technical Edge Discovery Program — Literature-Grounded Screen: Turn-of-the-Month Effect

**RESEARCH_RULES.md v19.28. Discovery-phase screen — NOT a pre-registered hypothesis, no variant budget consumed.**
Pursued at the owner's own explicit direction to continue with "a genuinely different MNQ angle." Grounded in
**Ariel (1987) and Lakonishok & Smidt (1988), "Are Seasonal Anomalies Real? A Ninety-Year Perspective,"
*Review of Financial Studies* 1(4): 403–425** — one of the most extensively replicated calendar anomalies in
finance, confirmed over 109 years of DJIA/CRSP data (1897–2005) and internationally. Genuinely distinct from
every prior screen this session: conditions on position within the **calendar month** (trading-day-of-month
index), a time dimension never touched — Phase C's own earlier day-of-week screen (Monday, MARGINAL)
conditions on a completely different, unrelated 7-day cycle.

## The published finding

The four-trading-day window beginning with the **last trading day of a calendar month** and ending with the
**third trading day of the following month** accounts for essentially all of the positive return to the broad
market — average daily returns of roughly 12 basis points in that window, versus close to zero on every other
day.

## Mechanism, named loser (Part II §II.6), staleness gate applied explicitly (Part II §II.7)

The literature cites institutional cash-flow and portfolio-rebalancing patterns concentrated at month
boundaries (payroll-driven retirement contributions, month-end institutional rebalancing, pension fund flows)
as the plausible driver; participants not positioned for this mechanical, recurring flow are the structurally
slow counterparty. **This is one of the most famous, widely-published calendar anomalies in finance** — any
positive replication is treated with the same explicit skepticism already applied to day-of-week and
round-number screens earlier this session.

## Construction

`scripts/mnq_phaseC_turn_of_month_literature_evidence_gathering.py`. RTH-only, pure OHLC. Trading-day-of-month
index computed from the actual trading calendar (not a naive date count). Turn-of-month window = the last
trading day of each month plus the first three trading days of the next, matching Lakonishok & Smidt's own
exact 4-day definition. Full-session (open-to-close) daily return compared between turn-of-month days and all
other days. Same dev 2020-2022 / validation 2023-2025 split. 288 turn-of-month days across the full sample
(144 per block).

## Result — the exact dev-insignificant/validation-significant shape Part I §10 flags as suspicious

| Block | Window | n | mean daily ret | Lean | p |
|---|---|---|---|---|---|
| Dev (2020-2022) | Turn-of-month | 144 | +0.000332 | positive | 0.7440 |
| Dev (2020-2022) | Rest-of-month | 631 | -0.000019 | negative | 0.9327 |
| Val (2023-2025) | Turn-of-month | 144 | **+0.001375** | positive | **0.0147** |
| Val (2023-2025) | Rest-of-month | 629 | +0.000163 | positive | 0.6860 |

**Development shows no signal** (p=0.744, turn-of-month days barely distinguishable from the rest of the
month); **validation is significant** (p=0.0147) — precisely the asymmetric shape Part I §10 explicitly names
as suspicious rather than encouraging (the same shape as the FX program's own EUR/USD Hypothesis OO, and as
this session's own earlier day-of-week Monday screen). Per that standing rule, this result is **not** treated
as encouraging on the two-block reading alone and is sent directly to year-by-year replication.

## Replication check — year-by-year (Part I §11): validation's own significance traces to 2023 specifically

| Year | n | mean daily ret | Lean | p |
|---|---|---|---|---|
| 2020 | 48 | +0.001646 | positive | 0.1300 |
| 2021 | 48 | -0.001304 | negative | 0.3900 |
| 2022 | 48 | +0.000654 | positive | 0.6220 |
| 2023 | 48 | **+0.001704** | positive | **0.0373** |
| 2024 | 48 | +0.000480 | positive | 0.4047 |
| 2025 | 48 | +0.001941 | positive | 0.0707 |

**Five of six years lean positive** (all except 2021) — a modest, non-trivial sign consistency (a simple
non-overlapping sign test gives roughly p≈0.11 for 5-or-6-of-6, similar in strength to prior instances this
session). **But only 2023 is individually significant** (p=0.0373); the pooled validation-block significance
(p=0.0147) is substantially carried by that one year, with 2024 not close (p=0.40) and 2025 merely near
(p=0.07, itself the second-largest point estimate of any year). **This is the same underlying pattern found
repeatedly this session — a pooled result concentrated in a single year — but with a genuinely new twist: this
is the SECOND candidate this session (after the day-of-week Monday screen) whose own significance traces
specifically to 2023**, not 2020. The two candidates are otherwise structurally unrelated (day-of-week vs.
day-of-month), making this a notable independent corroboration that 2023 itself may carry its own distinct
character worth further attention, separate from the earlier-identified 2020 concentration.

## Classification (Part I §23)

**MARGINAL.** A real, modestly sign-consistent positive turn-of-month tendency exists (5/6 years, matching the
literature's own predicted direction), but the specific evidence produced here does not clear the bar for
SUPPORTED or PROMISING/EXPLORATORY: the two-block result has exactly the shape Part I §10 flags as suspicious,
and the year-by-year replication shows the validation-block significance concentrated in one year (2023) rather
than distributed reliably across the period. Not escalated to a formal hypothesis this session.

## What this adds to the program's own record

A seventh instance this session of the recurring "pooled/2-block significance traces to one unusual year"
pattern, and specifically the second (after the Monday day-of-week screen) to trace to 2023 rather than 2020 —
worth flagging as a genuinely new data point for this program's own standing regime-instability account: it may
not be solely a "2020 was unusual" story, but potentially a broader pattern where **any given multi-year block
in this specific 2020-2025 sample has its own idiosyncratic year that disproportionately drives whatever weak
signal is present**, regardless of which specific year that happens to be. This is a meaningfully different, more
general characterization than the earlier, narrower "2020-2022 window was unusual" framing, and would itself be
worth a dedicated, purpose-built test if this program continues (e.g. explicitly testing whether *any* random
single year drives disproportionate pooled significance across many candidates, a test of the sampling
mechanism itself rather than any one candidate's own economic story).

## Next steps

- This specific construction (Lakonishok & Smidt's own exact 4-day window) is closed for now at MARGINAL.
- The recurring "single unusual year drives pooled significance" pattern, now observed at least seven times
  across genuinely unrelated constructions, is itself the most consistent finding of this entire session and
  arguably deserves a dedicated, purpose-built characterization (e.g., systematically testing many random
  single-year partitions of the existing dev/validation blocks to establish a baseline rate for this pattern
  under a genuine null) before continuing to sample further individual technical candidates.

Sources: [Equity Returns at the Turn of the Month (Purdue)](https://business.purdue.edu/faculty/mcconnell/publications/Equity-Returns-at-the-Turn-of-the-Month.pdf),
[The turn-of-the-month effect still lives (ResearchGate)](https://www.researchgate.net/publication/222659722_The_turn-of-the-month_effect_still_lives_The_international_evidence)
