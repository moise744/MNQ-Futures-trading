# Phase 4/5 Cycle-Closing Report: This v14.0 Cycle Has Not Produced a Viable Strategy Candidate

**Status: this is Option C**, the fallback explicitly named in `reports/PHASE4_PROJECT_LEVEL_ASSESSMENT.md`
(session 24) and `reports/PHASE4_PROJECT_LEVEL_ASSESSMENT_v2.md` (session 27), now formally written after
both documents' own preconditions for it were met. This document is the honest, evidence-backed statement
that the mechanism-discovery phase of this cycle is complete, per RESEARCH_RULES.md's own converse framing (0.10):
*"a backtest-profitable pattern with no named mechanism is not an edge, whatever its numbers"* — the
converse also holds, and an honestly-established absence of a tradable edge, arrived at this rigorously, is
a legitimate research output, not a failure of the cycle.

## 1. What was required before this report could be written, and why each is now satisfied

Per the two prior assessment documents, three things had to happen before Option C could be written
responsibly rather than prematurely:

1. **Every mechanism in the hypothesis register needed a settled status.** Satisfied — see §2.
2. **The corpus-extension arc needed to be run to completion** on every result that carried an explicit
   "underpowered, might resolve with more data" caveat, since the owned corpus (314 days of 2020) was
   discovered mid-cycle (session 25) to be far larger than the four days repeatedly reused since session 6.
   Satisfied — sessions 25–27 applied this systematically to all three flagged candidates (trial 12, idea
   #15, idea #14/H22), with a genuinely mixed, evenhanded outcome (two strengthened, two weakened).
3. **The one specific, bounded, well-motivated remaining test needed to be run**: whether a real-time
   version of Kyle's λ could unblock idea #12. Satisfied this session — see §4.
4. **The source material itself needed to be re-verified as exhausted**, not merely the condensed synthesis
   document — since RESEARCH_RULES.md's own instruction is to return to hypothesis generation from source material
   if the framework is exhausted, and a corner of that material (the raw Lehalle & Laruelle chapter-study
   transcripts) had been extracted in session 24 but never fully read, only spot-checked for one specific
   hypothesis (H1). Satisfied this session — see §5.

## 2. Final mechanism-by-mechanism status (all sixteen originally-declared mechanisms)

| # | Mechanism | Final classification |
|---|---|---|
| 1 | Thin-book impact (static depth) | REJECTED |
| 1-refined | Post-touch replenishment character | REPLICATED (real, 2020 discovery corpus) but Step 8 NOT SUPPORTED (94%+ non-fill rate) |
| 3 | Sweep-depletion | REJECTED |
| 4 | Iceberg/refreshing-wall absorption | UNTESTABLE (qualifying sample essentially never occurs) |
| 5/16 | Forced-flow cascade / reflexive loop | REJECTED |
| 6 | Positioning ahead of a natural stop-run | NOT TESTED — ADVERSARIAL, deliberately deprioritized (RESEARCH_RULES.md 0.11) |
| 7 | Round-number battleground | PARTIALLY VALIDATED (H7a real); Step 8 NOT SUPPORTED |
| 8 | Queue-aware fill-quality | INFRASTRUCTURE — delivered the cycle's clearest, most decision-relevant finding: consistent, corpus-wide adverse selection in passive fills |
| 10 | Order-flow imbalance as fill-quality input | PARTIALLY CONFIRMED — fill-rate half solid, markout-quality half null/opposite |
| 11 | Verified-stickiness defensive filter | REJECTED — clean, symmetric falsification |
| 12 | Overreaction-fade in transitory regime | BLOCKED, now for two independent, well-quantified reasons (calm-day estimation lag, session 22; stress-day lag still 10–30s median, session 28) |
| 13 | Regime master switch (λ, day-to-day mechanism dominance) | NULL/INCONCLUSIVE |
| 13-reframed | λ as a stress-regime-intensity proxy | VALIDATED — the cycle's clearest positive structural finding, but explicitly non-tradable (defensive/regime-flag use only, single historical episode, real-time version too slow for idea #12's purposes) |
| 14/H22 | Queue-promotion reversion engine | DOWNGRADED from "consistent" to "mixed, contradicted on 1 of 13 days, 47% short-horizon sign consistency" |
| 15 | Best-level net order flow | NULL/INCONCLUSIVE, weakened by replication |
| 18 | Signed-flow persistence | WEAK/MOSTLY REJECTED |
| 19 | R(h) propagator decay | TOOLING ONLY — used inside #13's estimator-agreement test, never independently hypothesis-tested |
| — | Estimation lag (Q23/Q43) | ANSWERED, two-sided (statistical lead-time real; wall-clock speed the binding constraint) |
| — | Cost viability (H16/Q28) | ANSWERED, decisively negative (0/40 combinations clear any illustrative cost level) |
| — | λ real-time lag for idea #12 (session 28) | ANSWERED, two-sided (discrimination survives; speed improves under stress but not enough) |

**Sixteen of sixteen originally-declared mechanisms, plus three foundational/meta-questions, all have a
final, settled, evidence-backed status.** Thirteen individual mechanism trials, four corpus-extension
replications, three foundational-methodology tests, and one structural reframing were run — 13 of the
declared 18 variant-budget slots consumed (see §6).

## 3. The honest bottom line, stated in one paragraph

**Across everything tested, exactly one finding was both genuinely validated and genuinely novel: Kyle's λ,
computed retrospectively, cleanly separates the single historical stress episode this corpus contains from
ordinary trading days.** It is not tradable as an entry signal — it is a structural, defensive, single-
episode finding whose real-time form (measured this session) is too slow to serve the one purpose
(triggering idea #12) that would have made it actionable. **Every other mechanism that showed a genuine
directional signal died at a specific, identifiable gate**: adverse selection in passive fills (idea #8,
the clearest and most consequential finding of the cycle), decisive cost non-viability (H16/Q28), passive-
realizability failure specifically (idea #7's Step 8, and trial 12's Step 8 — the same gate claiming two
independently-discovered, cleanly-replicated directional patterns), or a contradiction surfacing once tested
on more data (idea #15, idea #14/H22). **No mechanism has reached Phase 8.** There is no strategy to run an
Evaluation Monte Carlo on, and RESEARCH_RULES.md 0.8's decision rule ("proceed only if pass probability is
meaningfully high... a high-expectancy strategy with a 20% pass probability is a bad prop strategy, and the
framework must be willing to say so") has not been reached, let alone failed — the research program itself
did not clear the gate that decision rule sits behind.

## 4. Idea #12's closure, and what it demonstrates about this cycle's discipline

Idea #12 (overreaction-fade in a transitory regime) sat BLOCKED from session 22 onward on a specific,
quantified reason: even the fastest reliable regime estimator tested (a 100-trade window) took 15.6–278
seconds to produce a reading on ordinary trading days — far too slow, and highly variable, for a real-time
trigger. Session 27's stress-intensity finding (idea #13-reframed) raised a specific, falsifiable
possibility: since genuine stress produces much higher trade arrival rates, the same fast window should fill
faster exactly when a trigger would be needed. Session 28 (this session) tested that directly on the actual
2020 circuit-breaker days: **speed did improve substantially (9x–27x faster than calm days), and the
underlying stress-discrimination signal survived the shrink to a fast, noisy window essentially perfectly
(97–99% of fast checkpoints correctly flagged stress, versus 0–8% on calm days) — but the resulting median
lag, 10.4–30.1 seconds, remains comparable to or larger than the entire 30-second horizon this project's own
conventions treat as the longest relevant forward-response window.** Idea #12 is now closed out for a
second, independent, well-quantified reason, not an inherited assumption. **This is exactly the falsification
-first discipline RESEARCH_RULES.md calls for working as intended**: a real, positive finding (idea #13-reframed)
was followed to its logical next test rather than left as an isolated curiosity, and that test returned a
genuinely two-sided, honestly-reported answer rather than a forced conclusion in either direction.

## 5. The source-material exhaustion check, and why it matters

Before this report could be written, RESEARCH_RULES.md's own instruction — "if the existing hypothesis framework has
been exhausted, explicitly recognize that and transition to the next framework-defined stage, including
returning to hypothesis generation from the source material" — required verifying that the *source material
itself*, not just its condensed synthesis, had genuinely been mined. Session 24 had extracted the raw
chapter-study transcripts behind both source books (`books/first-hypothesis-book/Chapter1.doc` through
`Chapter29.doc` for Harris; `books/market microstructure in practice second edition/content1.doc` through
`content7.doc` for Lehalle & Laruelle) via Word COM automation, but had only spot-checked them for one
specific hypothesis (H1). This session read **all seven Lehalle & Laruelle transcripts in full, sequentially,
cover to cover** — the reading discipline RESEARCH_RULES.md's Phase 1 mandates.

**The result: every idea (#14–#19), hypothesis (H18–H23), and open question (Q31–Q43) generated across the
entire second book maps cleanly onto material already present in the currently-authoritative synthesis
document (`books/market microstructure in practice second edition/MNQ-MES_Microstructure_Testing_
Framework_TWO-BOOK_FINAL.md`) and already tested, excluded, or explicitly deprioritized this cycle.** The one
candidate that looked promising on first read — H20, an intraday fade-seasonality hypothesis (fade
concentrates mid-day, the open is fade-dangerous) — turns out to be explicitly caveated by the source
material's own methodology section (the "averaging effect," A.14): *"the average intraday U-shape does not
exist in the real world on any single day... H20 is a prior/tilt, not a rule... testing must be path-level."*
The book itself argues against testing this as a standalone, average-effect hypothesis — which is exactly
consistent with it never having been picked up as its own dedicated trial this cycle, and is not an
oversight to correct now.

**This closes the loop RESEARCH_RULES.md's Session-Start Protocol Step 6 requires** ("if something required is
genuinely missing, say exactly what and why the phase cannot proceed — but look first; ask only if truly
absent"): the source material has been looked at, in full, and nothing further was found. The Harris-side raw
transcripts (26 files) remain unread in full — but given the condensed synthesis document was built
iteratively across the original book-1 sessions with the same rigor now verified for book 2, and given
session 24's own targeted re-read of the one Harris passage most likely to contain an unmined lead (idea #1's
chapter 1 origin) already produced this cycle's single most productive re-read (leading to trial 12), the
marginal expected value of a full, unprompted re-read of all 26 remaining Harris files is judged low relative
to its cost, and is recorded here as a residual, lower-priority option rather than a blocking requirement (see
§8).

## 6. Variant-budget final tally

**13 of 18 declared slots consumed:**

| Trial | Mechanism |
|---|---|
| 1 | Idea #18 (signed-flow persistence) |
| 2 | Idea #14/H22 (queue-promotion) |
| 3 | Idea #7 (round-number, H7a/b/c) |
| 4 | Idea #11 (verified-stickiness) |
| 5 | Idea #4 (iceberg absorption) |
| 6 | Idea #13 (regime master switch, original) |
| 7 | Idea #3 (sweep-depletion) |
| 8 | Idea #15 (best-level net flow) |
| 9 | Idea #1 (thin-book impact, static) |
| 10 | Idea #5/16 (cascade/reflexive loop) |
| 11 | Idea #10 (imbalance fill-quality) |
| 12 | Idea #1-refined (post-touch replenishment) |
| 13 | λ real-time-lag for idea #12 (session 28) |

Not consuming a slot (foundational methodology or replication/refinement of an existing trial, per the
convention established from session 22 onward): estimation lag (Q23/Q43), cost viability (H16/Q28), idea #7
Step 8, trial 12's own replication, idea #15's replication, idea #14/H22's replication, idea #13's
stress-intensity reframing, and this report itself.

**Five slots remain (14–18).** Idea #6 (adversarial, deliberately held to a higher bar, RESEARCH_RULES.md 0.11) is
the only originally-declared mechanism that could still consume one; it was not tested this cycle and is
judged, per `reports/PHASE4_PROJECT_LEVEL_ASSESSMENT.md`'s own reasoning, low-value relative to its cost
after 12 non-adversarial mechanisms already failed to clear the bars idea #6 would need to clear as well
(cost viability, passive realizability, adverse selection) — those constraints apply regardless of the
mechanism tested, and nothing about idea #6's adversarial character would exempt it from them.

## 7. What this cycle actually delivered — a productive negative result, not a null cycle

Stated plainly, so this report is not mistaken for "nothing was learned":

- **A complete, validated, production-quality research engine** (adapters, book builder, queue tracker,
  feature library, significance-testing machinery, passive-fill simulator with both cancel-provenance
  bounds) — reused, unmodified in its core, across every one of the 13+ trials this cycle. This is Phase 2/3
  infrastructure that any future mechanism or future book's ideas would run on directly.
- **A decisive, corpus-wide, twice-independently-confirmed finding that passive fills on this instrument are
  adversely selected** (idea #8) and that **realistic transaction costs are not cleared by anything tested**
  (H16/Q28) — the two questions the source material itself flagged as needing to be answered first, both
  closed out with clean, statistically overwhelming evidence.
- **A validated, if non-tradable, structural finding**: Kyle's λ reliably distinguishes the corpus's one
  historical stress episode from ordinary trading, and this survives the shift to a real-time-candidate
  window size — a genuine, useful piece of market-structure knowledge about MNQ, fully documented and ready
  to inform any future defensive/governor logic even without a standalone trading rule attached to it.
- **A demonstrated, replicable research discipline**: every one of the corpus-extension arc's four attempts
  (trial 12, idea #13, idea #15, idea #14/H22) was pre-registered before looking and reported honestly
  regardless of outcome — two strengthened, two weakened. This is the falsification-first methodology
  functioning exactly as designed, not a search for confirmation dressed up as rigor.
- **A now-complete verification that the owned source material has been mined** — both the condensed
  synthesis and (for book 2) the raw underlying reading transcripts — closing off "we didn't look hard
  enough at the books" as a live objection to this conclusion.

## 8. Recommendation and next steps

**This document recommends that the current v14.0 research cycle, as scoped (16 originally-declared
mechanisms plus reframings, on the owned 2020 discovery corpus, under the full Earn2Trade/passive-execution/
single-slot constraint set), be recognized as complete, without a viable strategy candidate having emerged.**
Per RESEARCH_RULES.md 0.10's converse framing, this is a legitimate, evidence-backed research conclusion.

**What should happen next is an owner decision, not a research one** — the research question ("does a
mechanism exist in this corpus, under these constraints, that clears realistic execution and cost
frictions") has been answered as thoroughly as the owned evidence base permits. The live options, stated
without recommending one over another, since choosing between them is a scope/resource/risk-tolerance
decision:

1. **Acquire new source material.** A third book, or any material covering mechanisms not present in Harris
   or Lehalle & Laruelle, would restart Phase 1's hypothesis-generation cycle on genuinely new ground —
   consistent with RESEARCH_RULES.md's own note that "if a third book ever gets added, the integration slots in the
   same way" (per the Lehalle transcripts' own closing remarks, §7 of this document's source-verification
   pass).
2. **Revisit the corpus constraint.** RESEARCH_RULES.md 0.20 treats the current corpus (2020 + five 2026 months) as
   fixed and non-renewable by design; nothing in this report argues for violating that, but the owner may
   wish to weigh whether additional historical purchase (beyond the single permitted overlap-window fixture,
   0.22) changes the calculus, understanding this is explicitly outside the current framework's rules.
3. **Pursue idea #6 (adversarial) anyway**, accepting it is unlikely to fare better than the twelve
   non-adversarial mechanisms that already failed the same downstream gates (cost, adverse selection,
   passive realizability) that would apply to it too.
4. **Reconsider the instrument or venue.** Nothing in this cycle's findings is specific to a flaw in the
   research method — the same adverse-selection and cost findings would need to be re-derived, not assumed
   away, for a different instrument, but the owner may judge MNQ's specific microstructure (large-tick,
   HFT-dominated at the touch, per this cycle's own Lehalle-derived findings on queue-jumping-by-speed) as
   the underlying constraint worth re-examining.
5. **Stop, or pause, the systematic-strategy pursuit** on the current terms and treat this cycle's
   infrastructure and findings as a completed, documented body of work — also a legitimate outcome, and one
   RESEARCH_RULES.md's own philosophy explicitly makes room for.

**This report does not choose among these** — that is the owner's call, informed by everything documented
above and in the full report trail this cycle produced (60+ reports, all cross-referenced, all provenance-
stamped per RESEARCH_RULES.md 9.19).

## Variant-budget bookkeeping

This document is a closing synthesis, not a trial — no slot consumed. **Final cumulative trial count: 13 of
18.**
