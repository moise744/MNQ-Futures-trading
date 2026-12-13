# Follow-Up: Resolving the Power-vs-Plausibility Gap for the Capitulation Candidate

**Continuation of `reports/MARKET_EDGE_MECHANISM_RESEARCH_MAP.md` §2.7**, which named two unresolved gaps
before the participant-composition-specific forced-capitulation candidate could be responsibly
pre-registered: (1) evidence MNQ's participant mix actually differs from NQ/ES, and (2) an explicit
power-vs-plausibility resolution using real numbers instead of assumption. **This document addresses gap (2)
only, using data already owned** — no new data, no infrastructure, no hypothesis test executed. Gap (1)
remains open and is restated as a decision point in §4.

## 1. What was computed, and why

Using the owned 2020–2023 1-minute OHLCV corpus (1,170 sessions), computed each session's worst intraday
adverse excursion from the session open — `max(open − session_low, session_high − open)` — as a proxy for
"how large a move occurred that day, in either direction," independent of which side a hypothetical
capitulating trader was on. This directly answers the concrete, numerical question the research map left
open: for any candidate capitulation threshold, how many occurrences would a pre-registered test actually
have to work with in this project's own corpus?

## 2. The real numbers

| Threshold (points) | Sessions clearing it | % of all sessions | Approx. occurrences/year |
|---|---|---|---|
| 25 | 1,126 of 1,170 | 96.2% | ~282 |
| 50 | 1,051 | 89.8% | ~263 |
| 100 | 897 | 76.7% | ~224 |
| 150 | 673 | 57.5% | ~168 |
| 200 | 474 | 40.5% | ~119 |
| 250 | 320 | 27.4% | ~80 |
| 330 | 174 | 14.9% | ~44 |
| 400 | 99 | 8.5% | ~25 |
| 500 | 33 | 2.8% | ~8 |
| 550 (≈ GAU50's $1,100 daily loss limit) | 22 | 1.9% | ~5.5 |

Median session excursion: 172 points. Mean: 197 points.

## 3. Resolving the tension — a threshold range, not a single arbitrary point

**The prop-firm-scale threshold (550 points, GAU50's own daily loss limit) is unusable — only 22 occurrences
in four years, a smaller sample than Hypothesis F's already-power-limited 31 FOMC events.** A design at this
occurrence count would very likely reproduce the same underpowered, inconclusive result this project's own
power analysis already demonstrated for F and H, not because the mechanism is false, but because there isn't
enough data to tell.

**A meaningfully smaller threshold is both more defensible and better powered, for a reason specific to this
mechanism, not just a power-driven concession**: the claimed population is not GAU50-scale funded accounts —
it is small **personal** accounts, for which this project's own §0.1 risk framework is the relevant example
(3%-of-equity per trade on a $400–$5,000 account implies a daily capacity far smaller than $1,100). A session
large enough to exhaust a small personal account's realistic daily risk tolerance is a much smaller point
move than one large enough to hit a $50,000 funded account's limit. This means the *economically correct*
threshold for the *bulk* of the claimed retail population is plausibly well below 550 points — closer to the
**250–330 point range**, which also happens to coincide with this project's own already-established, 2-sigma
daily-volatility threshold (`barrier_vol`, used unchanged in ML1/ML2) — a threshold derived independently,
for an unrelated reason, that turns out to sit exactly at the point where occurrence count (80–174 sessions)
is strong enough to avoid F/H's power problem, while still representing a session meaningfully larger than
the 172-point median (not just an ordinary day).

**The more rigorous version of this design, noted for the record rather than adopted here**: test a small
family of thresholds (e.g., 200, 250, 330, 400 points) for a dose-response pattern — if the mechanism is
real, the exhaustion/reversion signature should strengthen monotonically as more of the underlying
population's thresholds are crossed, not merely appear-or-not at one arbitrarily chosen cutoff. This would
also partially mitigate (not eliminate) RESEARCH_RULES.md §0.7's threshold-artifact concern.

## 4. What this does and does not resolve

**Resolves**: the power side of the tension has a concrete, defensible answer — a threshold in the
250–330 point range (or a multi-threshold dose-response design spanning it) is both well-powered and
economically motivated by this project's own personal-account risk framework, not merely chosen to maximize
sample size.

**Does not resolve**: gap (1) from the research map is untouched by this analysis. Nothing here establishes
that MNQ's actual participant composition differs from NQ/ES in the way the mechanism requires — that
remains an unverified assumption, and the natural check (CFTC Commitment of Traders reports, comparing
non-reportable/small-trader position shares across MNQ, NQ, and ES) requires a data source this project does
not currently own. Whether to authorize using it — a small, free, public dataset, but still a scope
addition beyond the currently-owned OHLCV/MBO corpus — is an explicit decision point for the owner, not
assumed here.

## 5. Status

The capitulation candidate now has one of its two named gaps substantively addressed with real numbers, not
assumption. **It is still not ready for a pre-registration** — gap (1) (participant-composition evidence)
remains open and requires an owner decision on data scope before this candidate could responsibly proceed.
This document does not authorize or recommend acquiring new data on its own; it narrows what such an
authorization would need to support (a comparison across MNQ/NQ/ES using COT-reported trader categories) if
the owner chooses to pursue it.
