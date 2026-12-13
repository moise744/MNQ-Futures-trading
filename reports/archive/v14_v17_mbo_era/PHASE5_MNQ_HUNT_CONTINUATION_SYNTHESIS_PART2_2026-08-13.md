# MNQ Hunt Continuation — Part 2 Synthesis (Hypotheses NN–RR), 2026-08-13

**Purpose**: consolidate the second batch of this continuation (5 trials: NN, OO, PP, QQ, RR — following the
first synthesis after CC–JJ, `PHASE5_MNQ_HUNT_CONTINUATION_SYNTHESIS_2026-08-13.md`) into one reference, and
give an honest, complete picture before deciding how to spend the now-critically-scarce remaining budget
(6 of 75 trials left after this batch).

## 1. Full continuation roster so far (16 trials, CC–RR)

| # | Hypothesis | Mechanism | n | Result | Note |
|---|---|---|---|---|---|
| 1 | CC | Weekly VA breakdown → 1-day reversion | 45 | NOT SUPPORTED (p=0.51) | Clean null |
| 2 | DD | Cross-asset correlation regime → 5-day momentum | 73 | NOT SUPPORTED (p=0.20) | Weakened by extension (II) |
| 3 | EE | FOMC statement sentiment | 29 | NOT SUPPORTED (p=0.12) | Correctly signed, good lexicon face validity |
| 4 | FF | MNQ quarterly roll-date reversal | 16 | NOT SUPPORTED (p=0.86) | Clean null; found/fixed a contained infra bug |
| 5 | GG | Mega-cap earnings PEAD continuation (2 names) | 21 | Near-miss (p=0.075) | **Dissolved by extension (HH)** |
| 6 | HH | GG extended to 5 constituents | 23 | NOT SUPPORTED (p=0.94) | Retracted GG |
| 7 | II | DD extended to 5-asset basket | 73 | NOT SUPPORTED (p=0.50) | Weakened DD (didn't reverse) |
| 8 | JJ | FOMC minutes sentiment (EE's lexicon) | 31 | NOT SUPPORTED (p=0.77) | Clean null |
| 9 | KK | H_S same-day intraday harvesting | 632 | NOT SUPPORTED (p=0.24) | Well-powered; 2022 replicated weak |
| 10 | LL | KK, RTH-only variant | 556 | NOT SUPPORTED (p=0.78) | Weaker than KK; thread closed |
| 11 | MM | MBO passive-exit cost model | 136 | NOT SUPPORTED | 3rd execution-method failure, same real signal |
| 12 | NN | Overnight gap-fill reversion | 1,030 | NOT SUPPORTED (p=0.38) | Best-powered clean null |
| 13 | OO | Turn-of-month effect | 47 | NOT SUPPORTED (p=0.39) | Sign-flips by year |
| 14 | PP | Monday effect (negative direction) | 205 | NOT SUPPORTED (wrong sign) | **Surfaced reverse pattern, p=0.026** |
| 15 | QQ | Reverse Monday effect, 2024 OOS | 52 | NOT SUPPORTED, borderline (p=0.077) | Replicates directionally, grows in size |
| 16 | RR | Monday effect decomposed (gap vs. session) | 205 | Session component SUPPORTED (dev, p=0.0084); softens on re-slice (p=0.147) | **Strongest single p-value this continuation** |

**Zero trials cleared this project's own α=0.05 bar on genuinely independent, previously-unseen data.** One
trial (RR's session component) cleared it on the same data that generated the original observation, which is
explicitly not the same evidentiary standard.

## 2. The one thread worth naming explicitly: PP → QQ → RR (the Monday-session effect)

This is the strongest, most carefully-tested pattern this entire continuation produced, and the only one where
each successive test *sharpened* rather than weakened or dissolved the finding (contrast with GG→HH, which
reversed sign entirely, and DD→II, which faded). Summary of its evidentiary trail:

1. **PP** (dev block, 2020–2023): total Monday return +29.37pt, p=0.026 — found as an unregistered opposite-sign
   observation while testing the classic (negative) weekend effect; explicitly *not* elevated to a finding on
   the same look.
2. **QQ** (2024 validation, genuinely fresh): +36.70pt, p=0.077 — directionally replicates, grows in magnitude,
   misses α=0.05 by a modest margin. Closed "NOT SUPPORTED, borderline," same standard as Hypothesis T.
3. **RR** (decomposition): the effect is not a weekend-gap phenomenon (gap component wrong-signed on dev,
   sign-flips on validation — noise) — it is concentrated entirely in the Monday **trading session** itself
   (reopen → Monday close). On dev data this component alone reaches p=0.0084, the strongest result of the
   continuation, but re-slicing the already-once-used 2024 data softens rather than confirms (p=0.147).

**Honest overall status**: a real, materially large, mechanism-sharpened Discovery-phase pattern — genuinely
RTH/session-scale (relevant to RESEARCH_RULES.md 0.23's intraday-deployment requirement, unlike a weekend-gap-driven
effect would be) — that has been tested three separate, honest ways and has **not yet independently cleared
α=0.05 on data not already used by an earlier test in this same chain.** This is not "probably nothing" (GG/DD's
own eventual disposition) and it is not "validated" (H_S's own, higher, bar) — it sits in a genuine middle zone,
disclosed as such rather than forced to either side.

**Why no further trial was spent chasing it further right now**: every one of PP/QQ/RR's own sample slices
(2020–2023 dev, 2024 validation) has now been examined at least once, several twice. A fourth test on the same
~4.5 years of data would not be independent evidence — it would be exactly the kind of degree-of-freedom erosion
RESEARCH_RULES.md 0.19 exists to flag. Any further test of this pattern needs either a genuinely fresh angle (a different
sub-period definition not yet examined, e.g. isolating Monday morning vs. afternoon) or waits for the eventual
2025 one-shot holdout — which RESEARCH_RULES.md 0.8 reserves for an actual validated candidate, not a fourth exploratory
look at something still short of that bar.

## 3. What the rest of this batch (NN, OO, MM) adds

Three more honest, well-motivated nulls, none of them underpowered or ambiguous: overnight gap-fill (n=1,030,
the best-powered test this continuation, p=0.38 — a genuine null, not a power problem), turn-of-month (n=47, the
mechanism's own natural ceiling, sign-flips across years — a weaker "real but underpowered" case than the
Monday thread), and the MBO passive-exit cost model (the third and final execution-method failure for an
already-real, already-replicated microstructure signal — that specific thread is now closed per 0.21).

## 4. Recommendation for the remaining 6 trials

Not a decision — the owner's own call, per the standing pattern this continuation has followed at every similar
juncture. Three honest options, none of them "the right answer":

- **Bank the Monday-session finding as Discovery-phase research of record, disclosed with its honest caveat
  (same treatment as H_S), and use the last 6 trials on genuinely fresh mechanism territory** — this continuation
  has now covered cross-asset correlation, FOMC content, earnings PEAD, roll-dates, H_S intraday harvesting, MBO
  execution, overnight gaps, and calendar effects; remaining unexplored territory includes things like
  index-reconstitution price pressure (thin sample, ~4 events/4yrs, likely not worth a trial), Treasury-auction
  spillover (would need a new external data fetch, triggering RESEARCH_RULES.md 0.18's blocked-access disclosure
  protocol if paywalled), or intermarket lead-lag at unconventional timeframes (RESEARCH_RULES.md 0.16's own
  illustrative list: 7m/13m/22m/37m/47m, not yet tried).
- **Spend 1–2 more trials on a genuinely new angle on the Monday-session pattern specifically** (not a re-slice
  of already-used data) — e.g., testing whether the effect is concentrated in the first N minutes of the Monday
  session specifically (which would matter directly for eventual entry/exit design) — while preserving the rest
  of the budget for fresh territory.
- **Stop MNQ hunting here and consolidate/preserve budget** — 16 trials without an independently-OOS-significant
  hit is a real, honestly-reported data point about how thin this specific vein has become; RESEARCH_RULES.md 0.21's
  deprioritization principle (not impossibility) would support shifting remaining effort toward XAU/USD or
  Stage-2 groundwork instead.
