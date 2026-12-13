# Capitulation Candidate: CFTC COT Evidence Closes the Participant-Composition Gap, With a Refinement

**Continuation of `reports/MARKET_EDGE_MECHANISM_RESEARCH_MAP.md` §2** and
`reports/CAPITULATION_THRESHOLD_POWER_ANALYSIS.md`. Owner authorized checking CFTC Commitment of Traders
(COT) data to test whether MNQ's participant composition genuinely differs from NQ/ES — the one gap the
power analysis could not address using owned data alone. **This document reports that check's findings and
updates the candidate's status. No pre-registration is written here; that remains a distinct next step.**

## 1. What was checked, and against what standard

CFTC's Traders in Financial Futures (TFF) report breaks CME index-futures open interest into Dealer/
Intermediary, Asset Manager/Institutional, Leveraged Funds, Other Reportables, and **Nonreportable
Positions** — the standard, publicly available proxy for small/retail-trader share (all positions below
CFTC's reporting threshold). Pulled two independent snapshots: the current report, and one from **June 14,
2022 — inside this project's own 2020–2023 development block**, specifically to check the finding isn't a
recent artifact unrelated to the period this project's own research actually covers.

## 2. The finding — confirmed, historically consistent, and larger than expected

| Market | Report date | Nonreportable LONG share | Nonreportable SHORT share |
|---|---|---|---|
| Micro E-mini Nasdaq-100 (MNQ) | Current | **40.7%** | 9.0% |
| Micro E-mini Nasdaq-100 (MNQ) | 2022-06-14 | **55.8%** | 23.8% |
| E-mini Nasdaq-100 (NQ) | Current | 14.3% | 10.9% |
| E-mini Nasdaq-100 (NQ) | 2022-06-14 | 14.9% | 17.4% |
| E-mini S&P 500 (ES) | Current | 13.0% | 7.3% |
| E-mini S&P 500 (ES) | 2022-06-14 | 10.4% | 10.6% |

**MNQ's nonreportable long share is 3–5x NQ's and ES's, at both time points, including squarely inside this
project's own research window.** This is real, public, verifiable evidence — not an assumption — that MNQ's
participant composition is structurally different from its full-size sibling and from the broader
S&P-500-linked contract. **Gap 1 from the research map is substantively closed.**

## 3. An unexpected, useful refinement: the skew is asymmetric, not general

**MNQ's retail concentration is specifically on the LONG side.** The short side is dominated by Leveraged
Funds (64.5%–85.2% across the two snapshots) — a very different, more sophisticated population. This
sharpens the mechanism's own falsifiable prediction, stated too broadly in the original research map: the
capitulation story is about small, price-insensitive **long** positions forced to flatten on a large adverse
(**downward**) move — not a symmetric "big move in either direction" trigger as originally scoped. The
correct test conditions on downside excursions specifically.

## 4. Power, recomputed for the corrected, asymmetric trigger

Re-running `CAPITULATION_THRESHOLD_POWER_ANALYSIS.md`'s occurrence count using **downside-only** excursion
from the session open (matching the refined, theoretically-correct direction):

| Threshold (downside points) | Sessions | % of days | ~Occurrences/year |
|---|---|---|---|
| 200 | 269 | 23.0% | 67.2 |
| 250 | 183 | 15.6% | 45.8 |
| 300 | 122 | 10.4% | 30.5 |
| 330 | 105 | 9.0% | 26.2 |

**Still well-powered** — the 250–330 point range retains 105–183 occurrences even restricted to the
theoretically-correct single direction, comfortably above Hypothesis F's already-demonstrated 31-event power
ceiling.

## 5. What this evidence does and does not establish — stated honestly, not oversold

**Establishes**: MNQ's participant base is real, publicly verifiable, and consistently (across two points in
time, including inside this project's own research window) far more retail/small-trader-dominated than NQ or
ES, specifically on the long side — the necessary precondition for the proposed mechanism to make sense at
all.

**Does not establish**: that this retail population specifically uses tight, daily-loss-limit-style risk
management that triggers synchronized capitulation on a single bad day (COT's "nonreportable" category
includes long-term buy-and-hold retail holders indifferent to daily moves, not only active day-traders), nor
that the specific price-action signature (exhaustion/reversion) the hypothesis predicts actually occurs. Both
remain exactly what a pre-registered price-action test would need to determine — this evidence removes the
weakest link in the mechanism's plausibility, it does not substitute for the test itself.

## 6. Updated status

**Both gaps named in the original research map are now substantively addressed**: participant-composition
evidence is real and historically consistent (§2), and the power-vs-plausibility tension has a concrete,
economically-motivated resolution, now correctly refined to the asymmetric (downside-only) direction the COT
evidence itself revealed (§4). **This candidate has moved from "not yet ready" to a state where a formal
pre-registration is the appropriate next step**, should the owner want to proceed — not started here, since
committing a pre-registration and variant-budget trial is its own decision point, distinct from evidence-
gathering.

## Sources

- [CFTC Commitments of Traders — Financial Futures (current)](https://www.cftc.gov/dea/futures/financial_lf.htm)
- [CFTC Historical Viewable COT reports index](https://www.cftc.gov/MarketReports/CommitmentsofTraders/HistoricalViewable/index.htm)
- [CFTC TFF Long Format, June 14 2022](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2022/futures/financial_lf061422.htm)
