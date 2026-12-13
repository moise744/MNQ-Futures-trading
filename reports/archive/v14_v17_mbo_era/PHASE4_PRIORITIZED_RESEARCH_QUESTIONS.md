# Phase 4 — Prioritized Research Questions

**Purpose**: triage the ~70-item Phase 4/5+ hypothesis-generation catalog from `PHASE1_SYNTHESIS.md` §6
into a ranked, evidence-grounded research agenda, before any Phase 5 hypothesis testing begins. Per
RESEARCH_RULES.md §0.6, no candidate is tested without a stated, falsifiable mechanism and a named structurally-
likely loser — this document is where that requirement is applied to the catalog as a whole, not
per-hypothesis pre-registration (that happens individually, immediately before each Phase 5 test).

**Why this precedes further Phase 3 infrastructure work**: RESEARCH_RULES.md §4 lists Phase 3 before Phase 4, but
building a generic feature library before knowing which mechanisms will actually be tested risks building
infrastructure shaped for the wrong hypotheses — exactly the premature-complexity failure mode RESEARCH_RULES.md
§0.13 and this session's instructions warn against. This document's output determines what Phase 3
infrastructure is actually necessary.

## 1. Prioritization rubric (stated before ranking, not fitted to a preferred outcome)

Every candidate is scored against these criteria, applied uniformly:

1. **Mechanism clarity (gate, not a score)** — does a stated, falsifiable "name the loser" story (§0.6)
   already exist, or can one be honestly articulated now? Candidates with no mechanism and no plausible one
   are excluded until a mechanism exists — not tested "to see what happens."
2. **Affordability compatibility** — is the mechanism's natural stop distance plausibly near or within the
   current $400/6-point ceiling (§0.1)? Mechanisms structurally implying wide, multi-day-swing stops are
   deprioritized now, not rejected forever (§0.1's ceiling eases as the account compounds).
3. **Staleness risk** — well-known, heavily-published patterns get a lower prior and extra scrutiny (§0.7);
   less crowded, more MNQ/index-specific mechanisms get a higher prior.
4. **Immediate testability** — can it be tested on the already-audited OHLCV corpus alone (§0.3's default),
   without new data or unresolved infrastructure? OHLCV-only candidates are prioritized over MBO-dependent
   or unresolved-encoding-scheme-dependent ones (e.g., entropy features, per the still-open Q18.2).
5. **Independent corroboration** — a mechanism or filter type found useful by more than one independent
   Phase 1 source outranks a single-source idea.

Regime/volatility-conditioning candidates (GARCH #87, Bayesian SV #81, HMM #94, trend-gate #125) are
**not scored as standalone Phase 5 entry mechanisms** — they are Phase 6 material (RESEARCH_RULES.md §4: "regime/
condition discovery... when does a validated mechanism actually work") and require a base entry mechanism
to condition, per criterion 1's mechanism-clarity gate (a filter is not itself a "loser").

## 2. Tier 1 — ready or near-ready for Phase 5 pre-registration

### A. Range expansion vs. range contraction as a breakout precondition (candidates #8, #41, #140) — TESTED, CLOSED

**The catalog itself is internally inconsistent**: Entry #8 proposes range *expansion* (yesterday's range >
two-days-ago's range) as a favorable breakout precondition; Entry #41 proposes range *contraction* (the
opposite) for the same purpose. Neither source reconciles this. **Two independently statable mechanisms,
testable head-to-head**:
- Expansion-favors-breakout: genuine new information is still being absorbed; participants who react slowly
  to the information (the named loser) underreact initially, producing continuation once a threshold move
  triggers a breakout signal.
- Contraction-favors-breakout: a volatility-compression/"coiled spring" setup; participants positioned for
  continued low volatility (the named loser, e.g. short-volatility/range-bound positioning) are forced to
  unwind once volatility actually expands.
Both mechanisms are falsifiable and mutually exclusive on the same data — a clean, well-motivated test, and
resolving it either way (including "neither holds on MNQ") is a valuable, reportable result. **OHLCV-only,
immediately testable, no infrastructure gap.**

**RESULT (2026-08-02): both mechanisms falsified.** Pre-registered and tested at daily resolution, N=20-day
close breakout, 2020-2023 development block: all 12 arm×horizon combinations (baseline/expansion/contraction
× 1d/5d/10d/20d) were non-significant, lowest p=0.301 — a clean null, not a near-miss. This specific
mechanism (this N, this bar frequency, this range definition) is **closed**, not queued for parameter
refinement, per the staleness-gate reasoning and the explicit prohibition on re-testing after seeing results.
Full detail: `reports/PHASE5_HYPOTHESIS_A_PREREGISTRATION.md`, `reports/PHASE5_HYPOTHESIS_A_RESULTS.md`.

### B. Structural-break "slow regime recognizer" (candidate #47, AFML Ch.17) — TESTED, CLOSED

**Mechanism, already stated in Phase 1**: traders slow to recognize a genuine regime transition (e.g.,
mean-reversion giving way to momentum) act irrationally — hold or add to losing positions in denial — and
are eventually forced to stop out, producing a detectable price/flow signature around the transition. The
named loser is the slow-to-adjust participant; the mechanism is falsifiable (a stated transition-detection
rule, a stated expected post-transition price behavior). **Directly reuses already-built, validated Phase 2
infrastructure** (`engine/features/structural_breaks.py`'s CUSUM filter and rolling-ADF diagnostic,
validated against the real corpus in `PHASE2_FFD_CORWINSCHULTZ_REGIME.md`) — no new infrastructure needed
to detect candidate transition points; the Phase 5 work is defining and testing the post-transition entry
rule itself.

**RESULT (2026-08-02): falsified — no evidence of continuation.** Pre-registered and tested at daily
resolution, CUSUM-detected shocks (threshold = 2 std of the 2020-2023 window's own daily log returns), 207
events, 2020-2023 development block: zero of 4 horizons met the decision rule's requirements. **A distinct,
unplanned, un-adopted observation**: the 1-day horizon showed a nominally significant (p=0.047) result in
the *reversal* direction (opposite of what H_B predicted) — logged below (§4 New candidates) as a new,
untested idea requiring its own mechanism and pre-registration, explicitly not promoted or treated as
confirmed. Full detail: `reports/PHASE5_HYPOTHESIS_B_PREREGISTRATION.md`,
`reports/PHASE5_HYPOTHESIS_B_RESULTS.md`.

## 3. Tier 2 — high interest, mechanism work required before pre-registration

### C. Time-of-day-conditional breakout signals (candidate #133, Entry #7) — MECHANISM DEVELOPED, TESTED, CLOSED

Directly relevant to this project's own 1-minute-bar granularity, but the book's own time windows (energies,
stocks) don't transfer to MNQ without independent rediscovery, and no mechanism is given beyond "certain
windows are more meaningful." **Mechanism developed (2026-08-02)**: the US cash-equity open (9:30 ET) is a
genuine, mechanical information-concentration event for a Nasdaq-100-linked instrument; the named loser is
participants slow to react to that concentrated information (overnight/Asian-session holders, schedule-
driven systematic strategies). Full mechanism statement and staleness-gate discussion:
`reports/PHASE5_HYPOTHESIS_C_PREREGISTRATION.md`.

**RESULT: falsified — clean negative.** 1,008 opening-range-breakout signals (30-minute range, standard
convention), 2020-2023 development block: no horizon (15/30/60/120 min) came close to significant (lowest
p=0.292), and the excess over a same-window baseline flipped sign across horizons with no consistent pattern
— noise, not a decaying or building effect. Consistent with, not contradicting, the staleness-gate
expectation stated in the pre-registration before this result was seen (opening-range breakout is one of the
most well-known, heavily-traded intraday techniques that exists). **Closed at this specification.** Full
detail: `reports/PHASE5_HYPOTHESIS_C_RESULTS.md`.

### D. Entry #37's reversed momentum-confirmation entry, targeted at stock indices (candidate #138) — MECHANISM DEVELOPED, TESTED, CLOSED

The single most source-specific hint in the whole Phase 1 catalog — the author explicitly names "stocks and
stock indices" as where the reversed version of this idea might work, but gives no mechanism at all. **Mechanism
developed (2026-08-02)**: equity indices are unusually heavily targeted by systematic trend-following
strategies using structurally similar momentum-confirmation signals as their own entry trigger, producing a
crowded, correlated positioning extreme (the named loser) specifically at the moment such a signal fires —
directly engaging the source's own instrument-class distinction rather than restating generic "fade
extremes." Full statement: `reports/PHASE5_HYPOTHESIS_E_PREREGISTRATION.md`.

**RESULT: falsified — clean negative.** 336 fade signals (10-day high/low + 3 consecutive same-direction
closes), 2020-2023 development block: no horizon (1/5/10/20d) came close to significant (lowest p=0.204).
Even this project's most source-specific hint did not survive contact with MNQ's own data — a concrete
reminder that specificity of a practitioner tip carries no special evidentiary weight (RESEARCH_RULES.md §0.12) until
independently tested. Closed. Full detail: `reports/PHASE5_HYPOTHESIS_E_RESULTS.md`.

## 4. Deprioritized for now, and why (not rejected — logged, revisit if Tier 1/2 are exhausted)

- **Day-of-week seasonality (#131)** — Entry #9's own explicit caution (the single most methodologically
  important passage in that book) insists on a stated causal reason before testing, not discovery via
  scanning weekdays for the best performer. No such reason has been articulated for MNQ. Deprioritized until
  one is found, exactly per the source's own discipline.
- **Entropy-momentum conditioning (#50), max-entropy/black-swan (#51)** — require resolving the still-open
  encoding-scheme question (Q18.2) first; higher infrastructure cost for currently-unclear payoff relative
  to Tier 1/2.
- **MA-stretch mean reversion (#120), Bollinger-Band/z-score mean reversion (#106)** — both well-known
  (§0.7 staleness gate) and, in Cheat Codes' own data, net-negative on average even as the "best of 10"
  tested; a weak prior. Cheap to test later as a baseline/sanity check, not a priority now.
- **Breakout timing conditioned on low ADX/trend-strength (#132, Entry #4) — MECHANISM DEVELOPED, TESTED,
  CLOSED (2026-08-02).** Independent mechanism developed (range-bound-positioning unwind, distinct from the
  source's own unsourced statistic — `PHASE5_HYPOTHESIS_D_PREREGISTRATION.md`), reusing Hypothesis A's exact
  N=20-day breakout and its already-logged baseline. **Result: falsified, but the least clean of the four
  results so far** — all 4 horizons showed a positive (correct-direction) excess over baseline, closest at
  10d (p=0.087, just above the 0.05 bar), but none met the full pre-registered decision rule and the small
  filtered sample (n=159) left the test underpowered. Closed at this specification, not retried with a
  relaxed threshold. Full detail: `reports/PHASE5_HYPOTHESIS_D_RESULTS.md`.
- **Regime/volatility-filter candidates (GARCH #87, Bayesian SV #81, HMM #94, trend-gate #125)** — Phase 6
  material (conditioning layers), not standalone Phase 5 candidates; revisit once a Tier 1/2 base mechanism
  is validated and needs a regime filter applied to it.
- **Risk-management overlays (asymmetric re-entry delay #135, rolling-drawdown circuit breaker #145, ATR
  floor/ceiling stop sizing #142)** — apply only once a base entry mechanism exists to manage; not
  standalone research questions.
- **MNQ calendar-spread cointegration (#92)** — explicitly requires its own separate future validation and
  owner approval per Q_HM12.1's carve-out; not a near-term priority.
- **Bar-shape clustering + follow-on matrix (#100)** — explicitly flagged by its own source as lacking a
  stated mechanism (in-sample-only demonstration); excluded per §0.6 until one exists.
- **Calendar-segment breakouts (#137)** — logged at low confidence, no mechanism.

### New, unplanned candidate surfaced during Phase 5 testing (not in the original Phase 1 catalog) — MECHANISM DEVELOPED, TESTED, CLOSED

- **#147 — MECHANISM DEVELOPED, TESTED, CLOSED (2026-08-02).** Surfaced as an incidental byproduct of
  Hypothesis B's daily-bar test (nominally significant, p=0.047, in the direction opposite to what B
  predicted) but explicitly not adopted at the time, per RESEARCH_RULES.md §1's "adapt by logging a new candidate,
  not by reinterpreting a falsified trial as a success." Held back for two full hypothesis cycles (D, E, F)
  for independent distance, then developed and tested as **Hypothesis G**, redesigned at intraday (1-minute)
  resolution rather than daily — informed directly by `PHASE5_POWER_ANALYSIS.md`'s finding that daily-bar
  tests are underpowered, and because the proposed mechanism (transient liquidity-provision price-impact
  reversion) is itself a minutes-scale microstructure phenomenon, arguably mistested at daily resolution in
  the first place. Mechanism: liquidity providers absorbing a sudden order-flow shock require compensation,
  reflected in a temporary price overshoot that reverts as pressure subsides — named loser: participants who
  transacted urgently during the shock. **Result: falsified, via a different failure mode than any prior
  test** — with an enormous sample (170,600 events), one horizon was nominally significant (p=0.024) but its
  effect size (~0.07 MNQ points, roughly a quarter of one tick) was two orders of magnitude below the 2.0-
  point materiality floor — a clean, direct illustration of why this project's decision rules always require
  both statistical significance and economic materiality, not either alone. Full detail: `reports/PHASE5_
  HYPOTHESIS_G_PREREGISTRATION.md`, `reports/PHASE5_HYPOTHESIS_G_RESULTS.md`.

## 5. What happens next

**Candidate A (range expansion vs. contraction) is recommended as the first Phase 5 pre-registration**: it
has two complete, stated, mutually-exclusive mechanisms, needs no new infrastructure beyond a continuous
front-month series (Phase 2's front-month resolver + roll adjustment already provide this), and its
resolution — either direction, or neither — is informative regardless of outcome. **Candidate B (structural-
break regime recognizer)** is a close second, equally ready, and could run in parallel or immediately after.
Both are OHLCV-only, MNQ-native, and require no dataset or methodology decision left unresolved by Phase 2.

This sets the actual scope for the remaining Phase 3 infrastructure: a canonical continuous front-month
series loader (needed by both A and B, currently duplicated ad hoc across three Phase 2 scripts — real,
justified technical debt to consolidate now) and a markout/forward-return testing utility (needed for any
Phase 5 test regardless of which mechanism, since Phase 7's execution-method research hasn't happened yet
and a full realistic-fill backtest can't be built before it). Nothing else is built speculatively.

**Status (2026-08-02): this minimal Phase 3 infrastructure is now built and validated.**
`engine/corpus.py` (canonical continuous front-month loader, consolidating three ad hoc Phase 2 copies) and
`engine/features/bar_markout.py` (OHLCV-bar-native forward-return computation, deliberately shaped to reuse
`engine/features/significance.py`'s existing block-bootstrap testing rather than duplicate it) were built and
validated end-to-end via a random-entry control (`scripts/validate_phase3_infrastructure.py`, candidate #129's
methodology): across 20 random seeds and 4 horizons, false-positive rates were 5%/0%/10%/10% — consistent with
a correctly-calibrated pipeline (PASS). Nothing beyond this was built — no hypothesis-specific features exist
yet. Candidate A or B (§2) is the next task: draft and pre-register the specific evaluation criteria for one
of them, then run the first real Phase 5 test using this now-validated pipeline.

## 6. Reflection after three consecutive negative results (2026-08-02)

Hypotheses A (breakout + range filter), B (CUSUM continuation), and C (opening-range breakout) are all now
tested and falsified. **This is not, on its own, evidence the search should stop or that the methodology is
wrong** — three tests out of ~70 logged candidates is early, and RESEARCH_RULES.md §1 explicitly treats a rigorous
null as a legitimate, reportable outcome, not a setback. But it is worth being honest about a pattern rather
than treating each test as isolated: **all three tested ideas share a common trait — each is among the most
well-known, heavily-traded formulations in its category** (a plain N-day breakout; momentum continuation
after a detected shock; the textbook opening-range breakout). The staleness gate (§0.7) predicted, before
any of these were run, that well-known effects should be expected to show nothing — three clean nulls in a
row is consistent with that prediction holding, not a surprise requiring a methodology audit.

**This motivates re-ranking, not re-testing**: among the remaining untested catalog (Tier 2's Entry #37 hint
#138, new candidate #147, and the deprioritized bucket in §4), candidates with a *more distinctive,
less-obviously-crowded* mechanism deserve relatively more weight going forward than further "textbook"
variants would. **Candidate #132 (breakout timing conditioned on LOW ADX/trend-strength, Entry #4)** stands
out on this basis — Phase 1's own notes flagged it as "a genuinely distinctive, falsifiable mechanism ...
not seen elsewhere in the corpus," structurally different from (indeed counter-intuitive relative to) the
three ideas just tested. It was previously deprioritized only for lacking an independently-checked
justification beyond the source's own unsourced statistic — the same mechanism-development work already
done for Candidate C should be applied to it next, before the more Tier-2/#147 candidates, which still carry
elevated staleness risk of their own (calendar effects, reversal-after-shock). This is a legitimate update to
*prioritization order*, not a change to any hypothesis's own evaluation criteria or a re-litigation of A/B/C's
results.

## 7. Update after Hypothesis D (2026-08-02): four for four, and a genuine open question about power

Candidate #132 was tested as Hypothesis D and also falsified (`PHASE5_HYPOTHESIS_D_RESULTS.md`) — but less
cleanly than A or C: all four horizons showed a directionally-consistent, non-trivial positive excess over
baseline, closest at 10 days (p=0.087), without meeting the pre-registered bar. The honest interpretation
given in that report is **not** "almost confirmed" — it's "inconclusive, and underpowered" (n=159 filtered
signals, wide confidence intervals). This is not grounds to retry D with a looser threshold now.

**What this means for what comes next**: four for four falsified is still not evidence to stop (RESEARCH_RULES.md
§1) — but the emerging texture across all four tests is worth naming plainly: two clean nulls (A, C) on the
most crowded ideas, and two inconclusive-but-not-clean results (B's wrong-direction hit, D's underpowered
directional consistency) on the two more distinctive ideas. **A real, honestly-stated uncertainty going
forward**: is daily-bar, single-signal-per-mechanism testing on a ~1,000-day development block simply
underpowered to detect a real but modest MNQ edge, or is there genuinely nothing here at the scale tested so
far? This project cannot resolve that by loosening any one hypothesis's bar after the fact — the correct
response is to keep testing independently-motivated candidates and let the aggregate picture (eventually
including deflated-Sharpe/PBO treatment across all logged trials, per RESEARCH_RULES.md §0.5 v15.2) answer it, not to
declare either conclusion prematurely from four trials. **Next candidate**: Tier 2's Entry #37 reversed-
momentum hint (#138) or new candidate #147 (short-horizon reversal) — both still require their own mechanism
development before pre-registration, the same discipline just applied twice.

## 8. Candidates E and F (2026-08-02): five and six tested, a new category tried

**Candidate #138 (Entry #37, tested as Hypothesis E)**: mechanism developed (index-specific systematic-
trend-follower crowding), tested, **clean negative** (lowest p=0.204) — see §3's Candidate D subsection
above for full detail. Even this project's most source-specific hint did not survive testing.

**New candidate #147 was deliberately deferred**, not tested next — reversal-after-a-large-move is one of
the most heavily studied anomalies in quantitative finance, and testing it immediately after Hypothesis B
produced a tempting p=0.047 in that direction risked looking like a delayed pursuit of that result under a
new label. Instead, **Hypothesis F (pre-FOMC announcement drift) was developed and tested** — not from the
original 146-item catalog, but directly motivated by Entry #9's own methodological caution (a calendar
effect needs a stated, scheduled, causal reason, not a scan for the best day). Mechanism: compensation for
event-risk exposure ahead of scheduled Fed policy communication (Lucca & Moench 2015). FOMC dates were
independently verified against the Federal Reserve's own published calendars before any design work, not
recalled from memory. **Result: falsified, but the most suggestive-looking point estimate of any test so
far** — a +71.8-point excess at the 1-day horizon, concentrated exactly as the mechanism predicted (not
dwarfed by later horizons) — but not statistically significant (p=0.121), with only 31 events in the entire
development block leaving the test explicitly, pre-declared underpowered. Not re-tested with a relaxed
threshold or extended sample. Full detail: `reports/PHASE5_HYPOTHESIS_F_PREREGISTRATION.md`,
`reports/PHASE5_HYPOTHESIS_F_RESULTS.md`.

**Six hypotheses tested, six falsified.** Updated pattern (`PHASE5_HYPOTHESIS_F_RESULTS.md` §6): the two
cleanest nulls (A, C) were the most crowded ideas; three of the remaining four (B, D, F) showed some
directionally-suggestive-but-not-significant signal, while only E was both distinctive and cleanly null.
The open power question from §7 remains open, now with two more data points but no resolution — still not
something to resolve by loosening any hypothesis's bar. **Candidate #147 remains the next flagged item**,
now with even more independent distance from Hypothesis B's result than before.

## 9. The open power question, answered quantitatively (2026-08-02)

Rather than testing a seventh hypothesis and adding an eighth data point to an already-three-times-flagged
question, ran a bounded statistical power analysis (`reports/PHASE5_POWER_ANALYSIS.md`) using real,
already-collected markout data from Hypotheses A/D/F as the noise reference — not a new trading claim, a
diagnostic about this project's own testing methodology. **Caught and fixed a real bug before trusting any
number**: the first run silently tested against each noise pool's own non-zero historical mean instead of a
true null, inflating apparent "power" at effect=0 to 15–64% instead of the expected ~5%; fixed by demeaning
the pools first, confirmed by the corrected effect=0 rows landing close to 5%.

**Answer: this project's daily-bar Phase 5 tests are genuinely, substantially underpowered.** Even a true
effect of 20–30 MNQ points (10–15× the 2.0-point materiality floor used throughout) is detected only 10–30%
of the time at the sample sizes A/D/F actually produced (31–352 signals), because MNQ's own realized
10–20-day markout dispersion (std ≈ 250–500 points across the real pools tested) is large relative to those
sample sizes. **This does not reopen or reverse any of the six closed hypotheses** — each remains correctly
falsified against its own pre-registered rule, per this project's explicit prohibition on revisiting a
result without genuinely new evidence about *that specific test*. What changes is the evidentiary weight
assigned to a null from this specific test design going forward: a daily-bar, ~150–350-signal null is weak
evidence of absence, not strong evidence, and should be read that way consistently (RESEARCH_RULES.md §6's honesty
standard already required this distinction; it is now quantified rather than a vague caveat).

**Practical implication for future Phase 5 design**: Hypothesis C (opening-range breakout, 1,008 signals at
15–120-*minute* horizons) is the one prior test with genuinely strong power, precisely because shorter
horizons carry far less absolute dispersion per signal and MNQ's own native bar frequency supports a much
larger sample. Where a mechanism can legitimately be tested at a shorter horizon without distorting the
mechanism itself, that design should be preferred going forward — not as a new rule, but as an explicit,
evidence-based preference. Daily-bar and small-sample event-driven hypotheses (like #147, next) remain
legitimate to test, but their results must carry this power caveat explicitly, and a growing count of
"falsified" daily-bar hypotheses should not be read as strong cumulative evidence against an MNQ edge
existing at all — only against the specific, large effect sizes these particular tests could have reliably
detected.

## 10. Candidate #147 tested as Hypothesis G (2026-08-02) — seven for seven, and the catalog's readily-testable candidates are now exhausted

Applied §9's own lesson directly: #147 was redesigned at intraday (1-minute) resolution rather than
retesting at daily scale, giving it by far this project's largest sample (170,600 events) and genuinely
strong power. **Result: falsified via a new failure mode** — one horizon was nominally significant but
economically trivial (~0.07 points, far below the 2.0-point materiality floor), a clean demonstration of why
this project's decision rules always require both conditions together. Full detail: `PHASE5_HYPOTHESIS_G_
RESULTS.md`.

**Seven hypotheses tested, seven falsified (A–G).** Every Tier 1/Tier 2 candidate from this document's
original prioritization, plus two newly-developed candidates (F, G) motivated by methodological lessons
learned along the way, are now closed. What remains in the catalog is the §4 "deprioritized" bucket — items
that were set aside for a stated reason (missing mechanism, infrastructure gap, Phase 6/8-only scope, or
requiring owner approval), not because they were judged worse candidates than A–G. **The next task is to
revisit that bucket explicitly**: either do the mechanism-development work needed to promote one of them
(day-of-week seasonality with a genuine scheduled-event reason, in the spirit of Hypothesis F; or the
entropy-momentum candidates, now that this project has more experience designing intraday, well-powered
tests), or conclude that Phase 5's single-mechanism markout-testing approach has reached a natural pause
point and the next highest-priority work is elsewhere in the pipeline (e.g., Phase 6 regime-conditioning
research applied to one of the seven already-tested mechanisms, even though none were validated standalone —
regime-conditioning a null result is not automatically informative and should not be pursued without its own
stated reason). This decision should be made explicitly next session, not defaulted into.

## 11. Hypothesis H (2026-08-02) — turn-of-month effect, eight for eight

After §10 explicitly flagged the next decision as open (not to be defaulted into), deliberately ruled out
regime-conditioning any of A–G (would require slicing already-observed data for a new angle, exactly the
"expand hypotheses after seeing outcomes" pattern this project prohibits) and the entropy candidates (real
infrastructure work still pending, an unresolved encoding-scheme question). Chose instead to develop a new,
independently-motivated calendar candidate in the same successful pattern as Hypothesis F: the turn-of-month
effect (Ariel 1987) — a well-documented, mechanism-grounded (scheduled institutional flow), MNQ-relevant
academic finding, not previously tested here.

**Result: clean negative.** 47 turn-of-month events, 2020–2023: the core 4-day-window prediction showed
*negative* excess over baseline (−2.9 points) and was nowhere near significant (p=0.582) — not a close call.
Full detail: `reports/PHASE5_HYPOTHESIS_H_PREREGISTRATION.md`, `reports/PHASE5_HYPOTHESIS_H_RESULTS.md`.

**Eight hypotheses tested, eight falsified (A–H).** The pattern of "cleanest nulls come from the most
established/crowded ideas" continues — both of this project's two published-academic-finding candidates (F:
pre-FOMC drift, H: turn-of-month) were small-sample and carry the power caveat, but only F showed any
directionally-suggestive signal; H was unambiguous. The next decision (mechanism work on the entropy
candidates, or another calendar/event idea, or a pipeline-stage move) remains open and should again be made
deliberately, not defaulted into.

## 12. Hypothesis I (2026-08-02) — rejection-tail-bar majority continuation, nine for nine

Chose a genuinely new price-action category (Entry #36, "Big Tail Bars" — a candlestick-rejection counting
pattern) over the entropy candidates (still infrastructure-blocked) or a third calendar effect (diminishing
marginal information after F and H). Needed no new infrastructure — only OHLC arithmetic already used
elsewhere in this project.

**Result: falsified, borderline on one horizon only.** 399 signals: only the 20-day horizon reached the
boundary of significance (p=0.050, CI lower bound barely above zero), and the pre-registered rule requires
≥2 of 4 horizons — the outcome doesn't depend on resolving that boundary case. The excess-over-baseline
pattern across horizons was non-monotonic (+3.8, +7.1, −12.5, +12.7), more consistent with noise than a real,
building effect. Full detail: `reports/PHASE5_HYPOTHESIS_I_PREREGISTRATION.md`, `reports/PHASE5_HYPOTHESIS_
I_RESULTS.md`.

**Nine hypotheses tested, nine falsified (A–I).** Updated observation (`PHASE5_HYPOTHESIS_I_RESULTS.md` §6):
the established/well-known ideas (A, C, E, H) have consistently produced the cleanest nulls, while the more
distinctive or structurally unusual ideas (B, D, F, I) have more often produced ambiguous or underpowered
results rather than clean confirmation or clean rejection — still an open, unresolved observation about
methodology, not evidence for any specific mechanism.

## 13. Hypothesis J (2026-08-02) — entropy-conditioned momentum vs. reversion, resolving a Phase-1-era open question, with a real methodological lesson

Finally resolved the encoding-scheme question (Q18.2) that had held AFML's entropy-conditioning hypothesis
(#50/#51) out of Phase 5 since Phase 1: could not independently verify MLAM's recommended Hacine-Gharbi
binning formula from a reliable source, so substituted the well-established Freedman–Diaconis rule instead
— disclosed explicitly, not silently. Built a paired-difference test design (conditioned strategy vs.
always-momentum and vs. always-reversion) after recognizing the naive unpaired comparison function would
have been the wrong tool for two arms that are identical by construction on a subset of days.

**Result: falsified per the decision rule, but flagged as methodologically inconclusive, not a clean null.**
A real design flaw was found *after* running (not before, and not corrected — reported as-is per this
project's no-retry rule): the bin count (k=74, from the full 1,242-day sample) was mismatched to the
20-day rolling window actually used for entropy, so the entropy measure was dominated by the small-window
"pigeonhole" ceiling (95% of `log2(20)`) rather than genuine market-compression variation. Full detail:
`reports/PHASE5_HYPOTHESIS_J_PREREGISTRATION.md`, `reports/PHASE5_HYPOTHESIS_J_RESULTS.md`.

**Ten hypotheses tested (A–J), nine cleanly falsified and one methodologically inconclusive.** A new,
general lesson logged: when combining two independently-reasoned design choices (here, a bin count sized for
one sample and a window sized for a much smaller one), their *interaction* must be checked before running,
not just each choice's own reasoning in isolation — a fourth instance of this project's "verify before
trusting" discipline, this time about interacting design choices rather than a single function's boundary
case.

## 14. Hypothesis K (2026-08-02) — entropy-conditioning, corrected, closes the Q18.2 investigation

A new, separately pre-registered trial correcting Hypothesis J's discovered bin-count/window-size mismatch
— not a rerun of J, whose own result stands unchanged. First checked, and reported explicitly, that naively
reapplying Freedman–Diaconis at the window's own size (N=20) does not fix the problem (would give k≈18.7,
still ~98% of the pigeonhole ceiling); Freedman–Diaconis is simply the wrong tool for discretizing tiny
repeated samples. Replaced it with a directly-reasoned fixed bin count (k=4, targeting ~5 observations per
bin on a 20-day window) — a stated design choice, not an asymptotic formula misapplied to an unsuited
sample size.

**The fix worked: the entropy measure is now valid.** Median rolling entropy sat at 93.6% of the true,
bin-count-imposed ceiling (2.0 bits, k=4) rather than 95% of a window-size artifact (4.32 bits) — bin count,
not window size, is now the binding, informative constraint, exactly as intended.

**Result: falsified per the decision rule (no horizon beat both comparison arms in the positive
direction) — but with a genuinely new, distinctive finding.** At the 1-day horizon, the conditioned
strategy was *significantly worse* than both always-momentum (p=0.004) and always-reversion (p=0.045), not
merely statistically indistinguishable from either. This is a different failure mode from every prior
Phase 5 result: a real, statistically significant effect, present, but pointing exactly opposite to the
hypothesis's prediction. Speculative, explicitly-flagged-as-unconfirmed explanation: a median-split
classification likely reclassifies frequently near the boundary, and each switch shortly before a
short-term continuation costs the conditioned strategy relative to staying on one side throughout — most
visible at the shortest horizon, where a recent switch has had the least time to be proven right. Full
detail: `reports/PHASE5_HYPOTHESIS_K_PREREGISTRATION.md`, `reports/PHASE5_HYPOTHESIS_K_RESULTS.md`.

**Disposition: closed, not logged as a new candidate.** Per this project's discipline against expanding
hypotheses after seeing outcomes, the 1-day wrong-direction result is documented plainly here and in the
results doc, but is not adopted, pursued, or retested within this trial. Unlike Hypothesis B's wrong-
direction result (logged as candidate #147 and later independently tested as Hypothesis G), this finding is
**not** promoted to a numbered future candidate: B's result was a directionally consistent hint with an
independently-statable mechanism of its own (worth a fresh, standalone hypothesis), whereas K's 1-day result
is explained only by a speculative artifact of the switching mechanism itself (boundary-flicker cost), not
by a distinct market mechanism with its own named loser — promoting it would mean pre-registering a test of
"switching has a cost," which is closer to restating the null result than proposing new evidence-based
theory. If a future session identifies an independent, falsifiable mechanism for why switching costs would
be MNQ's genuine edge (rather than a byproduct of this test's specific design), that would warrant its own
fresh candidate at that time — not now, and not by default.

**Eleven hypotheses tested (A–K): ten cleanly falsified, one methodologically inconclusive.** The
Q18.2 encoding-scheme investigation (open since Phase 1) is now fully closed: AFML's entropy-conditioning
idea, in this specific, now-validly-tested operationalization, does not hold on MNQ. The catalog of
readily-testable candidates remains exhausted (per §10); the next hypothesis, if any, requires the same
deliberate, non-default candidate-selection process used for H, I, J, and K.

## 15. Hypothesis L (2026-08-02) — intraday VWAP-deviation reversion, a genuinely new candidate, twelve for twelve

With the Phase 1 catalog confirmed exhausted (cross-checked against the raw candidate log, not just this
document's own triage — see `project_v15_framework_status.md` session 20+) and Phase 11 broker research
blocked on an owner-only action (Rwanda verification), developed a fresh candidate from first principles
rather than force a marginal catalog item (day-of-week seasonality still lacks a stated causal reason;
MA-stretch/Bollinger remain a low-prior baseline check, not a priority) or repeat an already-exhausted
direction. **Mechanism**: VWAP is a standard institutional execution benchmark; execution algorithms
mechanically trade against large intraday deviations from the session's cumulative VWAP to keep their own
fills on-benchmark, creating real mean-reverting pressure — named loser: momentum-chasing participants who
push price away from VWAP immediately before benchmark-tracking algos revert it. Required new,
purpose-built (and boundary-case-verified before use) infrastructure: `engine/features/session_vwap.py`,
anchored to Phase 2's own already-audited 23:00 UTC session boundary rather than a new timezone assumption.

**Result: falsified — no horizon significant at α=0.05.** Unlike the cleanest nulls (A, C, E, H), this one is
directionally consistent (positive excess at 5m/15m/30m) with wide confidence intervals extending well past
the materiality floor — an "underpowered-looking" null, not a clean one, joining B/D/F/I/J's 1d-negative
finding as a sixth instance of the observed distinctive-idea-produces-ambiguous-result pattern. Full detail:
`reports/PHASE5_HYPOTHESIS_L_PREREGISTRATION.md`, `reports/PHASE5_HYPOTHESIS_L_RESULTS.md`.

**A genuinely useful methodological footnote surfaced, not a bug requiring retraction**: building this test's
session-aware ATR(20) revealed that every prior daily-bar hypothesis (A, B, D, E, F, H, I, J, K) built its
daily bars via calendar-date (midnight UTC) resampling, not the corpus's true 23:00 UTC session boundary
Phase 2 itself established. Each of those tests' own internal signal-vs-baseline comparison remains valid
(the same convention applied uniformly on both sides), so this is not grounds to retest any of them — but the
23:00 UTC session-boundary convention is the more precise one and should be the default for any future
daily-bar construction in this project.

**Twelve hypotheses tested (A–L): eleven falsified/closed, one (J) methodologically corrected by K.** No
candidate has met this project's joint significance-and-materiality bar. The next decision — another fresh
candidate, closing Phase 11's remaining owner-blocked step, or another pipeline stage — again requires its
own explicit, non-default reasoning, not a default continuation of whichever felt easiest.

## 16. Aggregate PSR/DSR check across all 14 logged trials (2026-08-02) — fulfills a standing RESEARCH_RULES.md §0.5 requirement, not a new hypothesis

With four consecutive sessions' worth of near-miss results accumulating (D's 10d p=0.087, I's 20d p=0.050
boundary, L's wide-CI positive excess) and RESEARCH_RULES.md §0.5 (v15.2) explicitly requiring PSR-then-DSR
reporting "where multiple variants are compared" — a requirement the variant-budget tracker was specifically
built to support (`engine/variant_budget.py`'s own stated purpose) but never yet actually run — computed it.
**Result: the single best-observed trial across all 14 (Hypothesis D, annualized Sharpe 1.028) yields
DSR = 0.72, well below the conventional 0.95 bar.** Even the best draw from 14 independent looks at this data
is not distinguishable from what pure chance alone would be expected to produce. This is a rigorous,
quantitative confirmation of what every individual hypothesis's results doc already concluded qualitatively
and separately — full detail, including a discovered (and now fixed-going-forward, not retroactively edited)
gap in how each trial's representative return-series horizon was chosen, in
`reports/PHASE5_AGGREGATE_DSR_ANALYSIS.md`. Not logged against the variant budget (a diagnostic over
existing trials, like `PHASE5_POWER_ANALYSIS.md`, not a new trial itself).

**Going-forward process fix**: every Phase 5 pre-registration from Hypothesis M onward must name its single
"primary reporting horizon" in advance (before results are seen), and `engine/variant_budget.py`'s
`log_trial` now accepts `return_series_horizon` to record it — closing the inconsistency this analysis
found without touching any already-logged (and append-only, by design) historical entry.

## 17. Program closing report written (2026-08-02) — this cycle has reached a formal closure point

With twelve hypotheses tested (A–L, all falsified/closed), the aggregate DSR check complete, and the owner's
standing instructions explicitly framing "the previous research cycle" as having reached formal closure and
requiring a 3-part justification before any new hypothesis cycle, wrote
`reports/PHASE5_PROGRAM_CLOSING_REPORT.md` — a consolidated, mirror-structured (to `reports/
PHASE4_5_CYCLE_CLOSING_REPORT.md`, the v14.0 MBO cycle's own closing report) final statement on this specific
cycle: single-mechanism, hand-built, univariate OHLCV hypothesis testing on the 2020-2023 development block.
**This is a documentation deliverable, not a decision that forecloses future research** — §8 of that report
states explicitly what would justify reopening this direction (a genuinely new mechanism, dataset, or
methodology, or new evidence), operationalizing this project's own "closed directions stay closed absent a
justified reason" rule for future sessions to check against rather than re-litigate from scratch each time.

This document (`PHASE4_PRIORITIZED_RESEARCH_QUESTIONS.md`) remains the detailed, chronological working log;
the new closing report is the consolidated, final-word summary for anyone (including a future session) who
needs the headline conclusion without reading all sixteen sections above.

## 18. Reopening condition 3 satisfied — Hypothesis ML1 pre-registered (2026-08-03)

The owner reviewed and **approved** `reports/PHASE5_MULTIVARIATE_METHODOLOGY_PROPOSAL.md` (§17), satisfying
Phase 5's condition 3 (a materially different methodology). This is the first Phase 5 trial using anything
other than a hand-built univariate rule. Built and boundary-case-verified genuinely new infrastructure
(`engine/features/triple_barrier.py`, AFML Ch.3's side-agnostic base-case labeling — 7 tests passing,
including one that caught and fixed a real design flaw: checking barrier touches against close-to-close
alone would have systematically missed intrabar touches that reverted before the close, fixed by checking
against each bar's high/low instead) — confirmed `engine/features/purged_cv.py`'s existing `purge_zone`
already correctly anticipates triple-barrier's variable per-event label horizon (its own docstring names
this exact case; using the vertical barrier's maximum as the purge width is the conservative, correct
choice, requiring no code change) — then wrote a full pre-registration
(`reports/PHASE5_HYPOTHESIS_ML1_PREREGISTRATION.md`): mechanism and named loser stated at the joint/
interaction level; five theory-driven feature families (11 concrete features) explicitly justified as NOT
selected because any specific univariate result looked promising, with the overlap between some families
and already-tested mechanisms explicitly disclosed rather than hidden; Random Forest per this project's own
Phase 1 Convergence #3; an 8-configuration hyperparameter grid declared as an explicit sub-budget (14→22 of
45 once run); a fixed decision rule reusing the already-built and boundary-tested aggregate DSR methodology
(DSR > 0.95 AND ≥2.0-point materiality, both required, matching every prior hypothesis's own joint bar).

**Not yet executed.** Per this project's established discipline (every prior hypothesis separated
pre-registration from execution) and given this trial's substantially larger scope than any single prior
one, implementation and running against real 2020-2023 data is deliberately left as a separate, subsequent
step, not rushed into the same session as the design itself.

**Important scope note**: this does not retract or re-litigate A-L's closure (§16-17) or the DSR=0.72 finding
against that specific idea-space — ML1 is a genuinely different methodology (multivariate, triple-barrier
labeled, purged-CV-validated classifier), run as its own new trial, not a re-test of A-L under a new name.

## 19. Hypothesis ML1 executed and falsified (2026-08-03) — thirteen for thirteen

Ran `scripts/phase5_hypothesis_ml1_test.py` exactly per the frozen pre-registration. 1,170 session-aware daily
bars, 1,084 valid triple-barrier-labeled events (500 upper / 465 lower / 119 vertical-barrier, a genuinely
balanced split). **Result: NOT SUPPORTED.** Best of 8 hyperparameter configurations (200 trees, depth 5,
`max_features='sqrt'`) cleared the pre-registered materiality floor (+6.53 points/bet) but its DSR (0.5683,
using the pre-registered raw 8-trial count) fell well short of the required 0.95 — both conditions were
required, matching every prior hypothesis's own joint rule.

**A genuine grid-design finding, surfaced and robustness-checked, not hidden**: every `max_features='sqrt'`/
`'log2'` pair produced byte-identical results — `sqrt(10)` and `log2(10)` both round to 3 for exactly 10
input features, making the two settings numerically degenerate at this specific feature count. The declared
"8 configurations" were therefore only 4 genuinely distinct. Recomputed DSR using the honest, deduplicated
4-trial count: 0.5976 — higher, as expected with fewer trials, but still far short of 0.95. **The falsification
holds regardless of which count is used.**

**MDI/MDA/SFI feature importance (RESEARCH_RULES.md §0.5's unconditional requirement) corroborates the result from a
completely different angle**: MDI (in-sample) ranked trend/volatility features highest, but MDA (out-of-fold)
showed near-zero-to-negative importance for every feature, and SFI showed **every single feature's standalone
out-of-fold accuracy at or below the majority-class baseline (0.4613)**. Not one of the ten theory-driven
features carries individually detectable out-of-sample signal — a coherent explanation for why the joint
model's own DSR also failed, not just an isolated negative number.

**Thirteen hypotheses now tested across this project's Phase 5 program (A–L plus ML1): all thirteen
falsified.** Phase 5's reopening condition 3 (materially different methodology) has now been exercised, not
just satisfied on paper, and the disciplined, non-snooped attempt did not find what the proposal hoped it
might. Full detail: `reports/PHASE5_HYPOTHESIS_ML1_PREREGISTRATION.md`,
`reports/PHASE5_HYPOTHESIS_ML1_RESULTS.md`. Variant budget: 14 → 22 of 45.

## 20. Timeframe evaluation, requested by the owner (2026-08-03): was daily bars the right choice for ML1?

Before any further work, the owner asked for an honest evaluation of whether ML1's daily-bar design was
appropriate given the project's own primary (though non-forced) intraday-execution objective, and whether the
conclusion should stand or a differently-timed attempt is warranted — explicitly cautioning against assuming
intraday is better just because it's the deployment goal. Full evaluation:
`reports/PHASE5_ML1_TIMEFRAME_EVALUATION.md`.

**Summary**: ML1's own conclusion stands — a valid, multi-method-corroborated negative finding, more
consistent with genuine absence of signal in these features than with pure underpowering (the sample was
3–6x larger than this project's own already-flagged-underpowered daily tests, and the null was a clean sweep
across MDA/SFI, not the noisy/ambiguous pattern underpowering typically produces). **A real process gap was
found and named honestly**: ML1's pre-registration never explicitly weighed timeframe against this project's
own prior, self-authored design preference (`PHASE5_POWER_ANALYSIS.md`: shorter-horizon/larger-sample tests
"carry more evidentiary weight per unit of research effort"). This project has direct precedent for a
daily→intraday redesign (Hypothesis G) — but G's mechanism had an inherent, theoretical tie to minutes-scale
resolution that ML1's regime-conditioning mechanism does not equally share, making an intraday ML2 a
genuinely open question, not a forced "obviously yes." Presented as a decision point for the owner, not
started unilaterally, given its scope is comparable to ML1's own build.

## 21. Tiered ML2 proposal: does aggregation-driven measurement loss (not mechanism timescale) justify a targeted follow-up? (2026-08-03)

The owner asked for a further, more precise evaluation: not "should the mechanism be tested at intraday
scale" (§20 already found that weakly justified), but specifically whether daily aggregation destroyed
information ML1's own features needed. Full evaluation and proposal:
`reports/PHASE5_ML2_AGGREGATION_EVALUATION_AND_PROPOSAL.md`.

**Found concrete, specific (not speculative) evidence for exactly two of ML1's ten features**: `vol_20d`/
`vol_60d` used close-to-close daily returns, a well-established, quantifiable information loss relative to
genuine intraday realized volatility; `liquidity_cs_spread` used daily-resolution Corwin-Schultz, which this
project's OWN Phase 2 audit already found implausible at that resolution (median implied spread ~16.5
points, unrealistic for MNQ). ML1's MDA/SFI results couldn't distinguish "no signal" from "poorly-measured
signal" for these two specific features.

**Proposed a tiered, scoped follow-up, not a blanket "redo everything intraday"**: Tier 1 (recommended for
consideration) replaces only these two features with intraday-derived equivalents, holding the daily-scale
labeling, holding period, remaining features, model, CV, and decision rule fixed — a narrow, well-isolated
test, not a retry of ML1 hoping for a different draw (the two features were among ML1's *weakest*, not
selected because they looked promising). Tier 2 (full intraday redesign) remains evaluated but not
recommended as the next step, per §20's weaker mechanism-level justification. **Presented as a decision
point for the owner — not started.**

## 22. Hypothesis ML2 (Tier 1) executed and falsified (2026-08-03) — fourteen for fourteen

The owner approved Tier 1 specifically ("evaluate the narrower question first... whether ML1's result was
affected by measurement limitations"). Ran `scripts/phase5_hypothesis_ml2_test.py` exactly per
`reports/PHASE5_HYPOTHESIS_ML2_PREREGISTRATION.md`: identical labels, model, hyperparameter grid, CV, and
decision rule to ML1, with only `vol_20d`/`vol_60d`/`liquidity_cs_spread` replaced by intraday-derived
`realized_vol_20d`/`realized_vol_60d`/`liquidity_relative_volume`. Built and boundary-verified new
infrastructure (`engine/features/realized_vol.py`, including a dedicated test confirming the inter-session
gap return is correctly excluded from both sessions' realized-vol sums). Sanity check confirmed isolation:
1,084 events, label distribution identical to ML1 (500/465/119).

**Result: NOT SUPPORTED, same as ML1 — but with a materially larger point estimate.** Best config's
annualized Sharpe (0.514) and mean return (+13.02 pts/bet) both roughly **doubled** ML1's corresponding
figures (0.256, +6.53 pts/bet), using the identical hyperparameter configuration. DSR = 0.6086 (raw N=8) /
0.6706 (deduplicated N=4, the same `sqrt`/`log2` grid degeneracy recurred) — both still well below 0.95.
MDA feature importance rose across nearly every feature (most notably the two replaced ones), while SFI
still showed every feature, including the improved ones, at or below the 0.4613 majority-class baseline
standalone.

**Honest, two-part conclusion**: the aggregation/measurement-quality concern that motivated ML2 was **real**
— better-measured volatility and liquidity inputs carried more genuine, model-usable information than ML1's
crude daily proxies — but **not sufficient** to move the joint model's result past this project's
pre-registered statistical bar. ML1's original finding stands, now with stronger, more specific support:
the shortfall is not simply explained by poor daily-resolution measurement.

**Fourteen hypotheses now tested across this project's entire Phase 5 program (A–L, ML1, ML2): all fourteen
falsified.** Full detail: `reports/PHASE5_HYPOTHESIS_ML2_PREREGISTRATION.md`,
`reports/PHASE5_HYPOTHESIS_ML2_RESULTS.md`. Variant budget: 22 → 30 of 45.

## 23. Post-Closure Evaluation (2026-08-03) — engineering/reproducibility gap found and fixed

With Phase 5 now at fourteen-for-fourteen falsified and no owner input pending, ran RESEARCH_RULES.md §5's 8-category
Post-Closure Evaluation Rule fresh rather than assuming the prior session's conclusion still holds.

**Category 1 (research reopening)**: checked `PHASE5_PROGRAM_CLOSING_REPORT.md` §8's four conditions again.
None satisfied — no genuinely new independently-derived mechanism, no materially different dataset with its
own justification, no fresh (not-yet-exercised) methodology, no new evidence changing expected information
gain. Correctly did not open a fifteenth hypothesis.

**Categories 2–3 (engineering / reproducibility)**: systematically diffed every module in `engine/` and
`engine/features/` against `tests/`. Found one real, concrete, previously-unnoticed gap:
`engine/features/structural_breaks.py` (`cusum_filter`, `cusum_filter_with_direction`, `rolling_adf`) had
**zero test coverage** — despite being the module behind the CUSUM/rolling-ADF diagnostic that produced the
RESEARCH_RULES.md v15.3 regime-taxonomy finding (the March–April 2025 structural-break flag), a result that is now
load-bearing in the framework document itself. Every other `engine/`/`engine/features/` module was confirmed
covered (`engine/canonical.py`, `engine/book_builder.py`, `engine/corpus.py`, `engine/instruments.py`,
`engine/variant_budget.py`, `engine/adapters/databento_pre.py`, and all remaining `engine/features/*.py`
each have a corresponding `tests/test_*.py`).

Added `tests/test_structural_breaks.py` (16 tests) following this project's own established boundary-case-
first discipline: CUSUM's threshold boundary (exactly-at-threshold must NOT fire, strict inequality),
accumulator reset behavior, repeated-crossing detection, the floor-at-zero non-leakage property between
consecutive same-sign runs, direction-label correctness; `rolling_adf`'s shorter-than-window all-NaN
boundary, output index/length alignment, a random-walk-vs-mean-reverting relative sanity check (confirms the
diagnostic actually discriminates in the expected direction), and a degenerate constant-price-series case
(must not crash). **All 16 passed on first attempt** — unlike three prior boundary-testing passes in this
project's history that did catch real bugs, this one did not, and is reported exactly that way rather than
inflated into a more significant finding than it was.

**Categories 4–8**: considered and no equally concrete, evidence-backed gap was found beyond what is already
tracked and disclosed elsewhere (CPCV/PBO remain named-but-unbuilt supplementary tools per RESEARCH_RULES.md §0.5/
§0.8 — a known, already-documented gap, not a new finding this pass; building them now would mostly
re-confirm already-decisive negative DSR results at low expected information value). Did not manufacture
additional work in these categories.

**Full suite: 217/217 passing (201 prior + 16 new).** Full detail logged in
`config/project_config.yaml`'s `engineering.reproducibility_hardening` and
`engineering.post_closure_evaluations` fields.

## 24. Tier 2 (full intraday-native ML redesign) evaluated and declined (2026-08-03)

The owner asked directly whether ML1/ML2's results justify a full intraday-native ML investigation — not
just ML2's narrow feature-measurement fix — instructing explicitly not to assume intraday will work and not
to assume it should be pursued simply because prior attempts failed. Full analysis:
`reports/PHASE5_ML3_INTRADAY_NATIVE_EVALUATION.md`.

**Conclusion: not justified.** Two lines of reasoning: (1) ML2's actual result shows a *shallow* DSR
gradient — a ~2x point-estimate improvement from replacing 2 of 10 features moved DSR by only 0.04–0.07 on a
scale needing to close a ~0.28–0.35 gap to reach 0.95 — not a trajectory that credibly extrapolates to
crossing the bar with a full redesign; SFI still shows every feature at or below baseline standalone,
unchanged in kind from ML1. (2) ML2 was deliberately designed to hold labeling/holding-period fixed
(isolating measurement quality), so it left the actual mechanism-timescale question — whether
regime-conditioning works better at intraday scale — exactly where `PHASE5_ML1_TIMEFRAME_EVALUATION.md`
found it: a weak case, since regime effects are legitimately daily-or-longer-cadence in this project's own
source literature, unlike Hypothesis G's inherent microstructure tie to intraday resolution. Nothing new
favors reopening that question.

**A genuinely new, independently important finding surfaced in the process**: RESEARCH_RULES.md §0.1 requires every
candidate's stop distance to be checked against the $400/3%-equity affordability ceiling (6.0 points);
neither ML1 nor ML2's results report did this. Computed directly from the same `barrier_vol`/`SL_MULT` both
trials actually used: median implied stop distance **329.7 points**, mean 354.6 — **0.0% of the 1,149-day
sample was affordable.** Both trials would have been categorically undeployable at current capital even had
they cleared DSR. Retroactively documented as addenda to `PHASE5_HYPOTHESIS_ML1_RESULTS.md` and
`PHASE5_HYPOTHESIS_ML2_RESULTS.md` — does not reopen or retract either falsification, but is now a standing
affordability pre-check for any future candidate's pre-registration.

**Disposition**: Phase 5 closure stands. Condition 3 has now been evaluated against three specific
candidates (ML1 executed/falsified, ML2 executed/falsified, Tier 2 evaluated/declined) — a third disciplined,
evidence-based negative outcome, not an omission. `PHASE5_PROGRAM_CLOSING_REPORT.md` §8 updated accordingly.

## 25. Capital-constraint review: personal $400 vs. prop-first deployment (2026-08-03)

The owner raised whether the intended business model may be prop-account-first rather than starting from
$400 personal capital, and asked whether RESEARCH_RULES.md §0.1's affordability gate should change accordingly —
explicitly instructing not to remove the constraint automatically, and to assess what would replace it. Full
analysis: `reports/CAPITAL_CONSTRAINT_REVIEW_PERSONAL_VS_PROP.md`.

**Key finding**: RESEARCH_RULES.md §0.14 (v15.1, sharpened v15.4) already directly addresses the *directionality*
question — capital-vehicle selection must never precede or shape research, in either direction — and this
review does not recommend touching that. The narrower, genuinely open question is which number Stage 1's
affordability *screen* should default to under real uncertainty about the deployment path. A prop account's
binding constraints (Earn2Trade GAU50, per `reports/archive/RULES_v14_MBO_PROPFIRM_FRAMEWORK_ARCHIVE.md`
§14: $1,100 daily loss limit, $2,000 EOD trailing drawdown, both evaluated in real time including on
unrealized P&L, a 30% consistency rule, a ~6-contract-equivalent ladder, no overnight) are structurally
different in *kind* from retail 3%-of-equity-per-trade, not just a bigger version of the same formula.

**Illustrative concreteness**: ML1/ML2's 329.7-point median stop — 0.0% affordable at $400/6pts — would
plausibly fall within a prop-account-derived per-trade budget (roughly 55–140 points under one reasonable
daily-limit-based illustrative assumption), even though that trial remains falsified on DSR grounds
regardless. This shows the $400 gate is not a neutral conservative default if the real target is prop
capital — it risks silently discarding prop-viable candidates.

**Recommendation (not yet adopted, pending owner decision)**: keep $400/3%/6pt as the Stage 1/2 default gate
unchanged; add a required, non-gating supplementary disclosure reporting every candidate's stop distance
against both the $400 ceiling and GAU50's actual parameters, so prop-viable-but-$400-unaffordable candidates
aren't lost without a record. A full gate replacement (making GAU50 primary) would require the owner to
confirm prop-first as the *firm* plan and would be a separate major architectural change, not decided here.
Presented as a 3-way decision point. `config/project_config.yaml`'s `capital_scaling_path.
capital_constraint_review` field logs the full recommendation and pending decision.

**ADOPTED 2026-08-03** — implemented as RESEARCH_RULES.md v15.6 (dual-disclosure requirement added to §0.1). Running
the actual GAU50 percentage calculation (rather than the review's original illustrative arithmetic) produced
a materially less favorable, corrected figure for ML1/ML2: mean 64.5% / median 59.9% of GAU50's $1,100 daily
loss limit consumed at just 1 contract, with 9.4% of days exceeding the entire daily limit outright — stated
plainly as a correction in the review document and in both results reports' new §9 addenda.

## 26. MBO-native ML evaluated — a cheaper, more targeted alternative surfaced instead (2026-08-03)

The owner asked whether MBO-native ML (applying ML directly to MBO data, on the premise that meaningful
microstructure mechanisms were found in MBO but lost via OHLCV translation and manual feature design) is a
justified future direction. Full analysis: `reports/MBO_NATIVE_ML_EVALUATION.md`.

**The stated premise needed a factual correction, made honestly rather than glossed over**: per
`PHASE4_5_CYCLE_CLOSING_REPORT.md` §3's own bottom line, most of v14.0's real-looking MBO signals were killed
by passive-fill adverse selection or cost non-viability — execution-realism problems, not signal-detection or
aggregation-loss problems. The two mechanisms that failed on signal grounds (idea #15, #14/H22) failed on
additional MBO data itself, un-aggregated — evidence against, not for, an aggregation-loss story. The one
direct MBO-native reopening check already performed in this v15.0 cycle
(`PHASE5_PROGRAM_CLOSING_REPORT.md` §9, `flow_persistence.py`) reproduced an already-known v14.0 negative
finding (#18, WEAK/MOSTLY REJECTED) without needing ML.

**A cheaper, more directly targeted, already-sanctioned alternative was surfaced**: RESEARCH_RULES.md §5 point 5
already permits re-testing v14.0 findings killed *specifically* by the old passive-limit-only execution
doctrine (now removed, §0.4) under a different execution assumption — idea #7's H7a and idea #12/13-reframed
are named, replicated, real signals that failed only at the passive-fill-realizability gate. As far as this
project's record shows, this has never actually been tried. It requires no new ML infrastructure and directly
targets the documented failure mode.

**MBO-native ML itself was split into two genuinely different versions** (mirroring the ML2 Tier 1/Tier 2
discipline): Option A (joint/multivariate ML over MBO's *existing* hand-crafted features — `flow_persistence`,
`iceberg_absorption`, `net_drain`, `order_flow`, `passive_fill`, `queue_promotion`, `thin_book_impact` — the
same rationale as ML1, applied to a different dataset) is feasible and defensible if pursued. Option B (ML on
raw/less-processed MBO representations, e.g. sequence models) has no grounding in this project's own
source-material corpus and would currently violate RESEARCH_RULES.md §0.5's "theory before statistics" standard.

**Concrete constraints named for Option A**: the 2020-discovery-only/never-calibration rule (RESEARCH_RULES.md §0.8)
leaves only five 2026 months (443 daily MBO files on disk) as calibration-eligible data — thinner than even
ML1/ML2's 1,084-event sample, for a technique needing more data, not less; MBO event-level autocorrelation
makes the "bets not raw count" effective-sample-size problem sharper than at daily-bar resolution; a full
attempt would consume a material share of the 15/45 remaining variant budget.

**Recommendation**: not currently justified as the next step, not closed either. Priority order: (1) re-test
the execution-killed v14.0 findings under an open execution assumption first — cheaper, already sanctioned,
untried; (2) if pursued, MBO-native ML should be Option A only, with its own full pre-registration; (3)
Option B not justified without new source material. Presented as a 3-way decision point.

**CORRECTION (2026-08-03, same day, caught while proceeding on the owner's "continue")**: this section's
original write-up named "idea #12/13-reframed" as one of the two execution-killed MBO findings eligible for
re-scoping. That was a factual error — idea #12 (overreaction-fade) was blocked by regime-estimator
*latency*, unrelated to execution method, and idea #13-reframed (Kyle's λ) was validated but explicitly
non-tradable (defensive/regime-flag use only). The correct pairing, matching
`PHASE4_5_CYCLE_CLOSING_REPORT.md`'s own "idea #7's Step 8, and trial 12's Step 8" wording, is **idea #7
(round-number battleground) and idea #1-refined / "trial 12" (post-touch replenishment)**. Corrected in
`reports/MBO_NATIVE_ML_EVALUATION.md` directly, with the error left visible and annotated rather than
silently edited away. While re-verifying, also found idea #7's own directional sub-test (H7c) was left
**INCONCLUSIVE** on only 4 days and — unlike its three sibling flagged results — never given the same
nine-day corpus-extension treatment already established in this cycle. This is cheaper and
execution-method-agnostic, so it becomes the correct first step, ahead of any execution-method re-test.

## 27. H7c corpus-extension replication — pre-registered and running (2026-08-03)

Wrote `reports/PHASE5_H7C_ROUND_NUMBER_REPLICATION_PREREGISTRATION.md`, reusing the exact nine-day
corpus-extension set already established for the idea #1-refined/idea #15/idea #14/H22 replications
(no new day-selection judgment made), and `scripts/test_h7c_round_number_replication.py`, which imports and
reuses `test_h7c_round_number_response.py`'s `run()` function unchanged — zero new code beyond the day-list
wrapper and summary aggregation. Pre-registered confirmation/falsification bar: the same one H7c's own
original pre-registration set (majority of days/horizons negative; at least 2 of the now-13 days
significant). All nine required MBO daily files confirmed present and full-sized before running.

**Result: NOT SUPPORTED — H7c does not replicate.** Full results: `reports/
PHASE5_H7C_ROUND_NUMBER_REPLICATION_RESULTS.md`. Both pre-registered confirmation legs fail on the extended
13-day sample: the majority-negative-day share falls from 3/4 (75%) to 6/13 (46%, no longer a majority), and
only 1 of 13 days (not the required 2) shows significance at a majority of its own independent horizons —
the one new nominally-low-p day (2020-08-03) has only 1 of 3 significant horizons, short of the same
same-day standard 2020-03-13 met. **Caught and corrected a bug in the script's own aggregate summary line**
before trusting it (it used a looser ">=1 significant horizon" per-day criterion than the pre-registration
actually specified, which would have misread this as passing) — verified by hand against the raw per-horizon
output before write-up, per this project's standing verify-before-trusting discipline.

**Consequence for idea #7 overall**: now H7a VALIDATED (structural, unaffected); H7b INCONCLUSIVE; H7c NOT
SUPPORTED (this result); Step 8 already NOT SUPPORTED. No leg of idea #7 currently supports an
execution-method re-test — its directional premise did not survive the same scrutiny three sibling results
already passed or failed under. **Idea #1-refined ("trial 12," post-touch replenishment) is now the sole
well-evidenced remaining candidate** for a future execution-method re-test (`reports/
MBO_NATIVE_ML_EVALUATION.md` updated accordingly) — its directional signal was itself already REPLICATED
(not just originally observed) on the same nine-day extension during the v14.0 cycle, a stronger standing
than idea #7 ever reached.

## 28. Idea #1-refined aggressive-entry cost viability — genuinely open, not resolved (2026-08-03)

Pre-registered and ran `reports/PHASE5_H1_AGGRESSIVE_ENTRY_COST_VIABILITY_PREREGISTRATION.md` /
`_RESULTS.md`: reused the existing, unchanged post-touch-replenishment scripts across all 10
already-established 2020 days, this time extracting `pulled_mean` (the "pulled" cohort's own absolute
forward markout, not just its diff from "held") to compute a fader's entry-side economics against H16/Q28's
three illustrative cost levels.

**Mechanical result**: LOW (0.5pt round trip) "confirmed" (5 of 7 usable days), MEDIUM (1.0pt) and HIGH
(2.0pt) not supported (1 of 7, 0 of 7). **Not reported as a viability confirmation** — the LOW level was
calibrated to a single, one-way spread-crossing (entry) cost only; this test does not model exit cost at
all, and a genuine round trip (entry + exit) is closer to the MEDIUM/HIGH levels, both of which clearly
fail. A second finding: the edge is front-loaded and partially reverses by the 30s horizon on 3 of 7 days,
meaning any real strategy would need a fast exit — which tightens, not loosens, the missing exit-cost
concern. **Classification: NOT SUPPORTED as a cost-viability claim; genuinely open, not resolved either
way**, pending a dedicated exit-cost model (Step 8b, not attempted this pass). This is a materially more
nuanced outcome than idea #8's unconditional case (H16/Q28), which failed decisively at every cost level —
idea #1-refined's entry-side economics are closer to viable, even though the full round-trip question
remains unanswered.

No variant-budget slot consumed (cost-viability application to an existing trial, per the H16/Q28
convention).

## 29. Correction: the exit-cost model resolves §28 decisively — NOT SUPPORTED (2026-08-03, same day)

Built the exit-cost model §28 called for and, while doing so, **found and corrected a real error in §28's own
cost comparison**: `reports/PHASE5_H1_AGGRESSIVE_ENTRY_COST_VIABILITY_RESULTS.md` compared gross markout
directly against H16/Q28's LOW/MEDIUM/HIGH levels — but those levels are explicitly commission-and-fees only
(`PHASE4_H16_COST_VIABILITY_PREREGISTRATION.md` §1: "commission-plus-fee structures"; its own results
doc: "does not include spread-crossing cost... for either entry or aggressive exit"). §28's framing had
silently treated spread-crossing as already included, understating the true cost bar for an aggressive-entry
strategy.

**Correction** (`reports/PHASE5_H1_FULL_ROUND_TRIP_COST_CORRECTION.md`): added realistic entry- and exit-side
spread-crossing cost (0.25pt each way, per Phase 2's own "MNQ trades near a 1-tick spread" finding) on top of
commission, giving corrected totals of 1.00/1.50/2.50pt (LOW/MEDIUM/HIGH). Re-applied to the exact same,
already-computed `fader_points` — no new MBO processing needed. **Result: only 1 of 7 usable days clears the
corrected LOW total at a majority of horizons — NOT SUPPORTED, decisively**, converging with (not
contradicting) H16/Q28's original finding for idea #8's unconditional case.

**Both of this project's identified execution-killed MBO candidates (idea #7, idea #1-refined) have now been
re-examined under RESEARCH_RULES.md §5 point 5's open execution-method regime, and neither survives.** The "cheaper
alternative" path `reports/MBO_NATIVE_ML_EVALUATION.md` §3 identified is now exhausted — tried rigorously,
producing genuine negative results, not abandoned or left ambiguous. Next decision point reverts to
`MBO_NATIVE_ML_EVALUATION.md` §7's remaining options: pursue Option A (joint ML over MBO's existing features)
or decline and return to the standing Post-Closure Evaluation state.

No variant-budget slot consumed (cost-formula correction to an existing check, same convention as H16/Q28).

## 30. MBO-native ML Option A evaluated on the evidence — NOT JUSTIFIED, full evaluation closed (2026-08-03)

The owner asked for a final, evidence-based judgment on Option A specifically, instructing not to assume it
is correct just because the project's long-term objective is intraday trading. Full analysis: `reports/
MBO_NATIVE_ML_OPTION_A_FINAL_EVALUATION.md`.

**Not materially different from ML1/ML2**: Option A's methodology (joint RF across hand-crafted features,
hoping for an interaction effect univariate testing missed) is the identical technique already executed
twice on OHLCV data, both times returning a clean negative (MDA/SFI showing no feature — individually or
jointly, given DSR's failure — carrying real information). Swapping the input dataset without a reason to
expect the known failure mode not to recur is not a new research question.

**No stated mechanism**: Option A as scoped has no falsifiable interaction hypothesis or named loser
(RESEARCH_RULES.md §0.6/§0.5) — unlike ML1, which named regime-conditioning explicitly. This alone is disqualifying
independent of any other consideration.

**This session's own new evidence actively undercuts the case, not merely fails to support it**: idea #7's
H7c was a signal-detection question tested with more data, and the signal did not hold up — evidence a
joint model would not plausibly rescue what a larger univariate sample already showed wasn't robust. Idea
#1-refined's signal WAS real and replicated, and still failed decisively at the cost/execution stage, which
no modeling technique touches. Per `PHASE4_5_CYCLE_CLOSING_REPORT.md`'s own bottom line, re-confirmed this
session: this dataset's actual bottleneck is execution/cost realism, not an inability to detect signal —
exactly the one thing ML cannot fix.

**Expected value doubly discounted**: low prior probability of finding real joint structure (per ML1/ML2's
own precedent) AND, even if found, would still face the same execution/cost wall just re-confirmed twice
this session. Does not clear RESEARCH_RULES.md §0.7's selectivity standard.

**What would justify it in the future, stated precisely**: (1) a named, falsifiable interaction mechanism
with an economic story and a loser; (2) an independently resolved execution method for at least one MBO
mechanism with real signal, established before new signal-detection effort; (3) a concrete plan for the
2020-discovery-only/thin-2026-calibration split that doesn't require tuning on the thin slice; (4) a
specific, source-hierarchy-grounded reason to expect MBO's feature space to interact differently than
OHLCV's already did.

**Disposition: the full MBO-native ML evaluation is now closed in every branch** (Option A not justified,
Option B never justified, the cheaper execution-method alternative tried and exhausted). Three independent
lines of inquiry this session converge on the same finding — execution/cost realism, not signal absence, is
what blocks this dataset — a genuine, informative multi-threaded negative result. `reports/
MBO_NATIVE_ML_EVALUATION.md` §7 updated to reflect full closure. Returning to the standing Post-Closure
Evaluation state; no Phase 5 reopening condition currently satisfied.

## 31. Complete MBO hypothesis audit — no remaining unresolved, justified question found (2026-08-03)

The owner requested a full audit of every MBO hypothesis this project has tested, classified into
never-tested / signal-failed / execution-or-cost-failed / genuinely-remaining, with an execution-appropriate
re-evaluation for anything that survives — explicitly not searching for a reason to continue. Full audit:
`reports/MBO_HYPOTHESIS_COMPLETE_AUDIT.md`.

**Never tested**: idea #6 (positioning ahead of a stop-run) — excluded by deliberate adversarial-conduct
policy, not lack of opportunity; stays excluded, resurrecting it now would be exactly the "reason to
continue" pattern ruled out. Idea #19 (R(h) propagator decay) — built as tooling, never independently
hypothesis-tested.

**Failed on signal grounds** (twelve of sixteen declared mechanisms, plus idea #7's own directional leg,
H7c, closed this session): ideas #1, #3, #5/16, #11, #13 (original), #14/H22, #15, #18 all directly
falsified or non-replicating; idea #4 untestable (data-occurrence problem, not an open question); idea #10's
tradeable half (markout quality) was null/wrong-signed even though its fill-rate half held.

**Failed on execution/cost grounds**: exactly two mechanisms in this project's entire history ever had a
real, replicated signal killed specifically by passive-entry/cost realism — idea #7 (H7a validated
structurally, Step 8 not supported) and idea #1-refined (signal replicated across 7 of 10 days, Step 8 not
supported, and this session's corrected aggressive-entry/full-round-trip re-test also not supported). No
other mechanism in the register has this profile.

**Remaining candidate check**: idea #19 is the only never-tested item with a stated mechanism, but it
duplicates a question already answered three independent ways (Hypothesis G, idea #1-refined, idea #7) —
transient-impact reversion, found either null or real-but-cost-unviable each time. Not a materially
different research question; testing it would re-measure an already-answered phenomenon, not ask a new one.

**No execution-framework re-evaluation performed**, because nothing survives to warrant one: idea #19
duplicates an answered question, and idea #7/idea #1-refined already received exactly this treatment
(culminating in this session's corrected full round-trip cost model for idea #1-refined).

**Conclusion: no previously untested or incompletely-tested MBO question currently justifies further work.**
A complete, exhaustive negative result across the entire MBO research program (sixteen mechanisms, three
foundational questions, plus two fresh execution-regime re-examinations this session) — not a partial result
with an easy next step left on the table. Returning to the standing Post-Closure Evaluation state.

## 32. Next edge-discovery direction evaluated — no candidate currently justified (2026-08-03)

The owner asked for genuinely new, mechanism-first research directions for a future discovery cycle,
explicitly not reopening prior work, prioritizing forced-participant mechanisms over indicators/model
complexity. Full analysis: `reports/NEXT_EDGE_DISCOVERY_DIRECTION_EVALUATION.md`.

**Discipline applied before proposing anything**: explicitly inventoried every mechanism this project has
ever tested (A–L, ML1/ML2, all 16 MBO mechanisms) to avoid proposing a relabeled duplicate. Found that four
already-falsified hypotheses (C: opening-range continuation, F: pre-FOMC drift, H: turn-of-month flow, L:
VWAP-execution reversion) already occupy almost exactly the "scheduled event / forced institutional flow"
category the task pointed toward — a critical, sobering finding that shaped every subsequent candidate
judgment.

**Three genuinely distinct candidates generated and evaluated** (full 5-part treatment in the report):
(1) **cash-index closing-cross convergence window** — mechanistically distinct from C/F/H/L (arbitrage/
benchmark-to-close flow, not information-lag/drift/month-turn/VWAP-tracking), daily occurrence avoids F/H's
small-sample power problem, but its cleanest test needs unowned cash-index data (MNQ-only proxy is weaker);
(2) **quarterly futures-roll forced-rebalancing window** — distinct mechanism, but only ~24 occurrences,
the same power problem this project's own experience already showed kills F/H-scale designs; (3) **post-
announcement macro-reaction/reversion** — distinct from F's pre-drift, but shares F's small-sample problem
AND carries the highest staleness prior of anything considered (one of the most heavily arbitraged patterns
in professional trading). Options-dealer gamma/pinning and cross-instrument lead-lag were considered and
excluded on data-ownership grounds (would need new, currently-unauthorized data) without further evaluation.

**Conclusion: no candidate clears a genuinely justified bar for immediate pursuit.** Candidate 1 is the
best-formed reference candidate for a possible future attempt, but this project's own 4-for-4 failure rate
in the closely related institutional-flow family is a real, unfavorable prior this evaluation does not paper
over. Candidates 2 and 3 are excluded on this project's own previously-demonstrated power/staleness
evidence, not a fresh judgment call. **This project has now mapped a wide, mechanism-first cross-section of
the plausible MNQ hypothesis space across two datasets and two modeling paradigms and found nothing that
survives both signal-level scrutiny and realistic execution economics** — not proof no edge exists anywhere,
but a genuine, thorough negative result for this idea-space at current data/sample-size/cost constraints.
Returning to the standing Post-Closure Evaluation state; further work needs a genuinely new mechanism class,
owner-authorized new data, or new evidence.

## 33. Execution-quality-as-edge evaluated — not justified, evidence is already negative (2026-08-03)

The owner asked whether "can MBO/order-book information provide an execution advantage, identifying when/
where/how to execute more efficiently than a naive participant" is a genuinely new, justified research
direction, distinct from direction-prediction. Full analysis: `reports/EXECUTION_QUALITY_EDGE_EVALUATION.md`.

**The framing is new; the empirical content is not.** Idea #8 already measured naive passive-fill quality
unconditionally (corpus-wide adverse selection) and idea #10 already asked the exact proposed question —
does order-flow imbalance identify when a passive fill will be well-selected? Result: fill-*rate* improved,
but fill-*quality* (the dimension that determines profit) was null or wrong-signed. This is the single most
direct prior test of this exact question, and it already failed on the half that matters. Idea #7's and idea
#1-refined's execution re-tests (this session) also directly targeted "does a specific execution method
improve realized outcomes" and failed.

**No new mechanism was offered beyond OFI/queue-size, both already tried** — without one, further work would
be pattern-mining the same MBO feature space under an execution-research label, not a new hypothesis
(RESEARCH_RULES.md §0.5/§0.6).

**The decisive structural argument**: execution-quality improvement is bounded by the bid-ask spread itself
(≈1 tick, $0.50/contract at MNQ's typical spread) — a hard ceiling on what any timing skill could ever save
per trade. This project's own cost-viability gaps (H16/Q28: $0.40–$1.20/contract short; idea #1-refined:
fails even the cheapest full round-trip on 6 of 7 days) are frequently larger than that entire ceiling.
More fundamentally, execution quality is a multiplier on an existing directional edge — it has no value in
isolation, and this project does not currently have a validated edge to attach one to.

**One narrow, genuinely unisolated residual named for completeness**: pure exit-timing (independent of any
specific entry mechanism) has never been tested as its own question — given full mechanism/loser/
falsification treatment in the report — but not recommended, since it shares the same spread-bounded ceiling
and has no host strategy to enhance.

**Data/engineering**: no gap — all needed tooling (`passive_fill.py`, `queue_promotion.py`, `markout.py`,
`order_flow.py`, `thin_book_impact.py`) already exists. The obstacle is the evidence, not infrastructure.

**Conclusion: not justified.** Would become justified only with a genuinely new conditioning mechanism (not
OFI/queue-size) with its own stated economic story, or a validated directional edge elsewhere for
execution-quality work to enhance. Neither exists. Returning to the standing Post-Closure Evaluation state.

## 34. Market-edge mechanism research map — one genuinely new candidate identified, not yet ready to test (2026-08-03)

The owner requested a full, mechanism-first research map (not indicator/model-first): sweep participant
behaviors/constraints/incentives for a durable, competition-resistant MNQ inefficiency, cross-checked against
every completed line of research. Full map: `reports/MARKET_EDGE_MECHANISM_RESEARCH_MAP.md`.

**Fourteen mechanism categories swept**, applying the limits-to-arbitrage lens (a reason the behavior exists,
and a reason sophisticated capital hasn't already competed it away) to each. **Twelve already closed**: forced
calendar/institutional flow (H), contract-roll rebalancing (prior review), scheduled macro-event reaction (F,
prior review), VWAP-execution flow (L), cash-open information lag (C), detected-shock/regime-lag (B),
transient-impact reversion (G, idea #1-refined, idea #7 — three independent measurements), joint
regime-conditioning (ML1/ML2), passive-fill/execution-quality conditioning (idea #8/#10, this session's
execution-quality evaluation), estimation-lag regime-flagging (idea #12/13), options-gamma/pinning and
cross-instrument lead-lag (blocked on unowned data), quarter/year-end tax-flow effects (same power problem as
H). The cash-index closing-auction candidate from the prior review remains logged, unchanged, as the
best-formed already-identified option.

**One genuinely new candidate surfaced**: participant-composition-specific forced capitulation — MNQ's
micro-contract sizing plausibly skews its participant base toward small personal accounts and prop-evaluation
candidates, both bound by externally-fixed, price-independent daily loss limits (this project's own
researched GAU50 numbers among them); a sufficiently large adverse intraday move could force a disproportionate
share of this specific population to flatten simultaneously, distinct from generic post-shock dynamics
already tested (B, G, idea #12) because the threshold would be externally derived (from known account-rule
magnitudes) rather than fit to price data, and the causal story is population-specific, not generic
regime-lag. Given full mechanism/loser/falsification treatment.

**Two explicit, unresolved gaps named before recommending anything**: (1) no evidence yet that MNQ's
participant composition is actually different enough from NQ/ES to expect this — CFTC Commitment of Traders
reports (public, free, not currently used) would be the natural check; (2) the same power-vs-plausibility
tension that weakened F/H/the roll candidate — a threshold large enough to force mass capitulation is
plausibly rare; one small enough to occur often is plausibly too small to matter — not yet resolved with real
numbers.

**Conclusion: not yet ready for a pre-registration.** The most theoretically distinct addition to this
project's mechanism catalog from this exercise, but blocked on resolved evidence, not engineering readiness.
No candidate in the full map currently clears the bar for an active research trial. Returning to the standing
Post-Closure Evaluation state.

## 35. Capitulation candidate: power-vs-plausibility gap resolved with real numbers; participant-composition gap remains open (2026-08-03)

Continuing directly from §34's two named gaps, computed real occurrence counts from the owned 2020-2023
corpus (no new data, no infrastructure) to resolve the power-vs-plausibility tension. Full analysis:
`reports/CAPITULATION_THRESHOLD_POWER_ANALYSIS.md`.

**Real numbers**: each session's worst intraday adverse excursion from the open, across 1,170 sessions
(median 172pts, mean 197pts). GAU50's own $1,100 daily-limit-equivalent threshold (550 points) occurs on only
22 sessions (1.9%, ~5.5/year) — unusable, smaller than Hypothesis F's already-power-limited 31 events. A
250-330 point threshold occurs on 80-174 sessions (27.4%/14.9%, ~80/~44 per year) — well-powered, and
economically motivated independently: the claimed population is small PERSONAL accounts (this project's own
§0.1 framework), not $50K funded accounts, so the economically-correct threshold for the bulk of that
population is well below GAU50's scale; 330 points also happens to coincide with this project's own
already-established 2-sigma barrier_vol threshold (ML1/ML2), an independently-derived number, not chosen to
maximize sample size. A multi-threshold dose-response design (200/250/330/400pts) was noted as the more
rigorous version, partially mitigating threshold-artifact risk.

**What remains unresolved**: gap 1 (participant-composition evidence) is untouched by this analysis. The
natural check — CFTC Commitment of Traders reports comparing non-reportable/small-trader position shares
across MNQ/NQ/ES — requires a data source not currently owned. Small, free, public, but still a scope
addition requiring explicit owner authorization, not assumed or acquired here.

**Status**: one of two named gaps substantively resolved with real numbers. Still not ready for a
pre-registration pending the owner's decision on whether to authorize the COT data check.

## 36. CFTC COT data authorized and checked — participant-composition gap closed, mechanism refined (2026-08-03)

Owner authorized the CFTC Commitment of Traders check named in §34/§35. Full findings:
`reports/CAPITULATION_CANDIDATE_COT_EVIDENCE_AND_STATUS.md`.

**Real, public, verifiable evidence obtained** (CFTC Traders in Financial Futures report, two snapshots —
current, and 2022-06-14, inside this project's own development block): MNQ's nonreportable (small/retail
trader) LONG share is 40.7% (current) / 55.8% (2022) — 3-5x NQ's 14.3%/14.9% and ES's 13.0%/10.4% — a real,
historically-consistent, dramatic difference, not a recent artifact. **Gap 1 from §34/§35 is substantively
closed.**

**Unexpected, useful refinement found while checking this**: the retail skew is specifically on the LONG
side — MNQ's short side is dominated by Leveraged Funds (64.5%-85.2%), a different, more sophisticated
population. This sharpens the mechanism's own prediction: the capitulation story is about forced LONG
liquidation on a large DOWNWARD move specifically, not a symmetric either-direction trigger as originally
scoped in §34.

**Power re-verified for the corrected, asymmetric (downside-only) trigger**: 250-330 downside points still
gives 105-183 occurrences (9.0%-15.6% of days, ~26-46/year) — comfortably above Hypothesis F's demonstrated
31-event power ceiling, even restricted to the single theoretically-correct direction.

**Honest limits of this evidence, stated explicitly**: COT's "nonreportable" category includes long-term
buy-and-hold retail holders, not only active day-traders with tight daily-loss discipline — this evidence
establishes MNQ's participant base is genuinely different (a necessary precondition), not that the specific
synchronized-capitulation price-action signature actually occurs. That remains what an actual pre-registered
test would need to determine.

**Updated status**: both gaps named in the original research map are now substantively addressed. The
candidate has moved from "not yet ready" to a state where a formal pre-registration is the appropriate next
step, should the owner choose to proceed — not started here, as that is its own, distinct decision point.

## 37. Hypothesis M pre-registered and executed — NOT SUPPORTED, fifteenth falsification (2026-08-03)

Wrote `reports/PHASE5_HYPOTHESIS_M_CAPITULATION_REVERSION_PREREGISTRATION.md`: primary threshold 330 points
(this project's own already-established 2-sigma barrier_vol convention from ML1/ML2, not chosen to maximize
occurrence count), control threshold 100 points (to isolate a mechanism-specific effect from generic
mean-reversion), trigger = first 1-minute bar whose low reaches open-minus-threshold, eligibility requiring
≥120 minutes remaining in-session, forward returns at 15/30/60/120min and session close, joint decision rule
(materiality+significance at the primary threshold AND significantly larger than the control) via
`block_bootstrap_mean`/`block_bootstrap_difference`. Ran `scripts/phase5_hypothesis_m_test.py`.

**Result: NOT SUPPORTED.** 92 eligible primary-threshold events (105 raw occurrences minus 13 excluded for
insufficient remaining session time, exactly matching the pre-registration-stage power estimate). Every
horizon's point estimate was positive (+3.96 to +15.52 points, growing with horizon) but none cleared
significance (smallest p=0.216 at 60min, n=92) — condition 1 met at 0 of 5 horizons, condition 2 at 0 of 5,
both jointly at 0 of 5, well short of the required majority.

**Regime breakdown revealed something more informative than the aggregate null**: the positive point
estimate is driven almost entirely by 2020 (COVID-crash year, by far the largest per-event bounce); 2022 —
the year contributing the MOST events (44 of 92, nearly half the sample) — showed NEGATIVE point estimates
at 3 of 5 horizons (continuation, not reversion). A mechanism claiming a general, repeatable effect should
not flip sign in the regime contributing the most data. Diagnostic conclusion: the aggregate result is
better described as "2020's crash-and-V-recovery episode" than a persistent structural regularity.

**Disposition**: H_M closed at this specification, NOT SUPPORTED. Fifteenth hypothesis tested across this
project's Phase 5 program (A-L, ML1, ML2, M): all fifteen falsified. The real, verified participant-
composition evidence (COT data) is unaffected by this result — it is the specific operationalized prediction
(330pt threshold → statistically distinguishable, regime-independent 1-minute-bar reversion) that failed,
not the underlying premise that MNQ's participant base is genuinely different. A further attempt would need
a materially different operationalization and fresh justification, not a retry of this design.

Full suite 217/217 passing (no engine code changed). Variant budget 30 → 31 of 45.

## 38. Comprehensive mechanism-discovery research map (v2, stricter competition standard) — verdict B: interesting but none justify testing (2026-08-03)

The owner requested a formal, full-rigor market-mechanism discovery phase: explicit economic-foundation,
participant, incentive/constraint, loser, competition, novelty, and testability criteria for every candidate
— not a strategy search. Full report: `reports/MNQ_MECHANISM_DISCOVERY_RESEARCH_MAP_V2.md`.

**Applying the new, stricter competition-analysis lens changed at least one prior assessment**: the
cash-index closing-auction convergence candidate (previously logged as "best-formed, not high-confidence")
was re-evaluated and downgraded to **"real mechanism but likely already competed away"** — index arbitrage
is one of the most professionally exploited strategies in electronic markets (bank/dedicated-arb desks with
direct cash-basket access, real-time cost-of-carry models, colocation), advantages this project cannot
replicate; its loser identification was also found comparatively weak on honest re-examination.

**Two new candidates considered and rejected on novelty grounds specifically** (not competition or
testability): multi-day margin-call-driven forced liquidation at the next session's open targets the SAME
population Hypothesis M already tested, differing only in trigger timing — insufficient novelty per this
project's own reopening standard. CTA/risk-parity vol-targeting deleveraging substantially overlaps with
ML1/ML2's own volatility-feature testing, which already found zero individual or joint predictive signal
from volatility state.

**One candidate excluded on a factual applicability check**: the Pattern Day Trader (PDT) rule was
considered as a possible source of forced small-account behavior, but PDT is a FINRA/SEC securities-account
rule and does not govern futures accounts — factually inapplicable to MNQ, not merely deprioritized. Recorded
explicitly so this isn't re-proposed later without the same check.

**One candidate excluded on testability grounds**: a disposition-effect/trapped-trader volume-profile
mechanism has real behavioral-finance grounding but cannot be tested without unverifiable assumptions about
aggregate cost-basis distribution — a proxy-for-a-mechanism problem, not a measurement of the mechanism
itself.

**Options-dealer gamma/pinning** remains data-blocked (unowned options data) and was additionally flagged as
likely already crowded/monitored even if data were obtained.

**Final verdict: (B) Interesting mechanisms exist, but none currently justify testing.** Not (A) because
nothing simultaneously clears economic foundation, a clear loser, genuine novelty, AND competition/
exploitability for a small, non-colocated trader. Not (C) because real, statable economic mechanisms were
found (closing-auction convergence, dealer gamma) — they fail on competition/data grounds, not on a total
absence of defensible logic. No hypothesis proposed merely to continue research. Returning to the standing
Post-Closure Evaluation state.

## 39. Accessible trading edge research map — beyond MNQ-intraday scope (2026-08-03, exploratory, not a Phase 5 hypothesis)

The owner requested a broader exploratory phase: where might a small independent trader realistically find
an edge, across markets and time horizons, not constrained to MNQ or intraday. **Flagged explicitly at the
outset that this is broader than RESEARCH_RULES.md's current explicit MNQ-only scope** — treated as exploratory
analysis, not a redefinition of the active project's own scope; adopting any candidate found here would need
its own deliberate decision and, if it changes what the active program covers, a genuine RESEARCH_RULES.md revision.
Full report: `reports/ACCESSIBLE_TRADING_EDGE_RESEARCH_MAP.md`.

**Six candidates given full analysis** across markets/horizons: overnight-vs-intraday return decomposition
(equity index instruments, incl. MNQ itself — the standout, since it needs no new market or data), post-
earnings-announcement drift (equities, strong academic evidence, needs new market+data), commodity
hedging-pressure roll yield (needs new market+data, but a genuinely different mechanism TYPE — willing risk
transfer rather than adverse selection), FX carry trade (real premium, rejected on risk-suitability for a
small undiversified account), time-series momentum/trend-following (real, durable, rejected on
diversification-capital grounds specific to this project's size), VIX term-structure roll yield (real but
catastrophically crowded, rejected on risk-suitability — cited the 2018 "Volmageddon" blowup explicitly).

**Verified the one candidate needing no new data or scope decision, same session**: decomposed the owned
2020-2023 MNQ corpus into cash-session (9:30-16:00 ET) intraday and overnight segments (1,234/1,233
observations). Overnight contributed more of MNQ's cumulative return (+33.5% vs +21.3%) — directionally
consistent with the general academic overnight-effect literature — but neither segment's mean, nor the
difference between them, is statistically significant (p=0.807 for the difference) at this sample size.
**Inconclusive, not confirmed** — reported honestly rather than either dismissed or oversold.

**Final verdict: (B) Interesting opportunities exist, but none currently justify testing**, with the overnight
candidate the closest to actionable and explicitly flagged as needing a longer sample/regime breakdown before
being treated as more than a plausible, unconfirmed pattern. No strategy proposed. This exercise sits outside
the formal Phase 5 hypothesis program (no variant-budget slot consumed) given its explicit exploratory,
outside-current-scope framing.
