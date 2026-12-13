# Capital-Constraint Removal: Systematic Impact Review of Prior Conclusions

**Owner-directed, part of the v16.0 framework revision** (RESEARCH_RULES.md's $400/3%-equity stop-affordability gate
is removed as a Stage 1 accept/reject filter — see RESEARCH_RULES.md's v16.0 revision-log entry for the full change).
This document is the specific, requested deliverable: **"identify which previous conclusions need wording
changes because they were influenced by the removed capital constraint."** Every report citing "$400,"
"affordability," or the "6.0-point ceiling" was checked directly (not from memory) via a full-text search
across `reports/`, then read in context to determine whether the constraint was the *operative reason* for a
rejection/deprioritization, merely a *disclosure* alongside an independent rejection, or a *design input* that
did not itself determine the outcome.

## 1. Method

`grep`-searched `reports/*.md` for `$400`, `affordability`, `6.0-point`/`6.0 point`, `categorically
undeployable`, and `329.7` (ML1/ML2's own flagged stop distance). Each hit was read in its surrounding context
to classify it into one of three categories below. Revision-log/documentation-only mentions and Phase 1
book/video-transcript reading notes that merely *quote* RESEARCH_RULES.md's own $400 text while summarizing the
framework (not making a research decision) are excluded as not applicable.

## 2. Category A — Rejected/disqualified independent of capital (no wording change needed to the disposition, only to any capital-specific side-commentary)

**All nineteen closed MNQ-only Phase 5 hypotheses (A–Q, ML1, ML2, M)** were falsified on their own
pre-registered statistical decision rules — significance, materiality, or mechanism-consistency criteria that
have nothing to do with $400 or stop affordability. Checked specifically: none of A, B, C, D, E, F, G, H, I,
J, K, L, N, O, P, Q was ever rejected *because* of an affordability finding; each failed its own
significance/materiality test on its own terms. **No disposition changes.**

## 3. Category B — Capital constraint cited as an *additional, independently-decisive* finding on top of an already-failed statistical test (wording needs correction, disposition unchanged)

**Hypotheses ML1 and ML2** (`PHASE5_HYPOTHESIS_ML1_RESULTS.md` §8, `PHASE5_HYPOTHESIS_ML2_RESULTS.md` §8,
`PHASE5_PROGRAM_CLOSING_REPORT.md` §Tier-2, `PHASE5_ML3_INTRADAY_NATIVE_EVALUATION.md` §4) both failed their
own DSR test first (0.57–0.60 and 0.61–0.67, both well below the 0.95 bar) — an independent, capital-agnostic
falsification. Both results docs *additionally* reported the mechanism's own implied stop distance (median
329.7 points, mean 354.6) against the $400/6.0-point affordability ceiling, finding 0.0% of the 1,149-day
sample would have been affordable, and stated this was **"independently decisive... even had this mechanism
cleared its statistical bar, it would have been categorically undeployable at current account size."**

**This specific phrase — "categorically undeployable... even if statistically validated" — is now an
inaccurate characterization under v16.0** and should be read as corrected, not retracted: under the new
philosophy, a 329.7-point stop is not "categorically undeployable" at all — it is a mechanism that would
simply require substantially more capital (or fewer/no MNQ contracts at 1-lot minimum) than $400 provides, a
fact to be handled at Stage 2 (capital estimation), not a reason to declare it undeployable in the abstract.
**This does not reopen ML1 or ML2** — both remain closed on their own independent, unaffected DSR failure —
but any future reference to this "categorically undeployable" finding should describe it as *"this
mechanism's stop distance would additionally have required far more capital than $400 provides — not
evidence against the mechanism's deployability in the abstract, merely evidence about what capital it would
need,"* not as a second independent disqualification. `PHASE5_HYPOTHESIS_ML1_RESULTS.md` §8/9 and
`PHASE5_HYPOTHESIS_ML2_RESULTS.md` §8 are flagged for this wording correction; not rewritten retroactively
here (per this project's own append-only-history discipline for closed results — corrected forward, in any
future citation, not edited in place).

## 4. Category C — Capital context informed design choice, not disposition (no correction needed)

**Hypothesis M's threshold selection** (`CAPITULATION_THRESHOLD_POWER_ANALYSIS.md`, lines 44–54) used the
$400–$5,000 personal-account risk-tolerance framing as *one of two independent arguments* (the other being
the already-established, unrelated 2-sigma daily-volatility threshold, `barrier_vol`) for why a 250–330-point
capitulation-trigger threshold was more economically meaningful than a GAU50-scale 550-point one. **This is a
design input, not a rejection reason** — Hypothesis M was ultimately tested and falsified on its own
pre-registered decision rule (the post-capitulation bounce was not distinguishable from generic mean
reversion, §5 of `PHASE5_HYPOTHESIS_M_CAPITULATION_REVERSION_RESULTS.md`), independent of how the threshold
was originally chosen. No wording change needed — the threshold-selection reasoning remains valid on its own,
non-capital-dependent grounds (the 2-sigma volatility argument) even with the $400 framing removed.

## 5. Category D — Cross-instrument candidates: capital-cited, but independently blocked by unchanged scope (removal reopens none of them)

`ACCESSIBLE_TRADING_EDGE_RESEARCH_MAP.md` explicitly cited "$400 starting capital" in three of its six
candidates' own rejection reasoning:

- **FX carry (§4.4)**: "a poor fit given accessibility constraints specific to this project's stated $400
  starting capital" — but the candidate independently requires trading FX currency pairs, not MNQ, which
  remains out of scope under RESEARCH_RULES.md's unchanged §0.12/§1 MNQ-only restriction regardless of capital.
- **Time-series momentum/trend-following (§4.5)**: "a $400 account cannot hold meaningful, appropriately-
  sized positions across even a modest basket of futures markets simultaneously" — independently requires
  **multi-market diversification** (the strategy's own risk-control logic, not merely a capital-scale
  artifact), which is a scope violation at any capital level within MNQ-only research.
- **VIX term-structure roll yield (§4.6)**: "additionally disqualified on risk-suitability grounds for a
  small account" — independently rejected on **crowding/competition grounds** ("real but competed away,"
  the 2018 Volmageddon precedent) and requires VIX futures, not MNQ, again out of scope regardless of capital.

**Removing the capital constraint reopens none of these three.** Each has an independent, still-fully-
applicable disqualifying reason (out-of-scope instrument, in two cases; crowding, in the third) that v16.0
does not touch. This is stated explicitly, per the task's own request, rather than left as an ambiguous
"maybe worth revisiting."

## 6. Category E — Broker research and deployment-path framing (updated directly in RESEARCH_RULES.md, not here)

RESEARCH_RULES.md §0.9's broker-research task and §0.14's Stage 3 capital-vehicle discussion both referenced $400 as
the account size broker candidates should be checked against. These are corrected directly in RESEARCH_RULES.md's own
v16.0 text (§0.9, §0.14) rather than requiring a separate report-level correction, since they are framework
instructions, not research conclusions about a specific mechanism.

## 7. Bottom line

**No currently-closed hypothesis is reopened by this review.** The systematic search found exactly one
genuine wording-correction case (ML1/ML2's "categorically undeployable" framing, §3 above) and confirmed,
rather than merely assumed, that the three cross-instrument candidates citing $400 (§5) remain blocked for
independent, unrelated reasons. This is the concrete evidentiary basis for RESEARCH_RULES.md v16.0 §0.22's new sixth
reopening reason ("capital-constraint removal") stating plainly that it currently has zero qualifying
candidates — a fact established by checking, not assumed.
