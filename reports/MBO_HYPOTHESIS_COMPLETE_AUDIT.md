# Complete Audit: Every MBO Hypothesis Tested, and Whether Any Genuinely Unresolved Question Remains

**Requested by the owner**: review every MBO hypothesis this project has ever tested, classify each by why it
closed, and determine whether any untested or incompletely-tested question remains that is genuinely
justified — not searching for a reason to continue, judged solely on accumulated evidence. **This document is
an audit and a recommendation. Nothing is executed.**

## 0. Source of record

`reports/PHASE4_5_CYCLE_CLOSING_REPORT.md` §2's table (all sixteen originally-declared v14.0 mechanisms plus
three foundational/meta-questions) is the authoritative register — RESEARCH_RULES.md's own revision log confirms
"16 mechanisms tested" as the complete, exhaustive set for that cycle. This session added two further,
freshly-executed re-examinations (idea #7's H7c extension, idea #1-refined's cost-corrected aggressive-entry
test) under v15.0's open execution-method regime. Every item below is accounted for exactly once.

## 1. Never tested

| Mechanism | Status | Why |
|---|---|---|
| **Idea #6** — positioning ahead of a natural stop-run | Deliberately not tested | Classified **adversarial** at declaration time (RESEARCH_RULES.md's exclusion of manipulative/predatory-adjacent mechanisms) and deprioritized by explicit policy choice, not for lack of evidence or opportunity. `PHASE4_PROJECT_LEVEL_ASSESSMENT.md`'s own reasoning judged it low-value relative to cost, since twelve non-adversarial mechanisms had already failed to clear the same bars (cost viability, passive realizability, adverse selection) this mechanism would also need to clear. |
| **Idea #19** — R(h) propagator decay | Built as tooling, never independently hypothesis-tested | Used only internally, inside idea #13's estimator-agreement cross-check — never pre-registered or tested as its own standalone directional hypothesis. |

**Idea #6 stays excluded by design** — nothing in this session's evidence changes the reason it was excluded,
and resurrecting it now (with every non-adversarial mechanism exhausted) would be exactly the "look for a
reason to continue" pattern explicitly ruled out for this review. **Idea #19 is addressed in §4.**

## 2. Failed because the signal itself was not supported (execution assumptions are not the reason)

| Mechanism | Classification | Nature of the failure |
|---|---|---|
| Idea #1 (thin-book impact, static depth) | REJECTED | Clean, direct falsification of the depth→impact relationship itself |
| Idea #3 (sweep-depletion) | REJECTED | Direct falsification |
| Idea #4 (iceberg/refreshing-wall absorption) | UNTESTABLE | Not a signal failure — the qualifying condition essentially never occurs in this corpus; a data-occurrence problem, not an open question |
| Idea #5/16 (forced-flow cascade/reflexive loop) | REJECTED | Direct falsification |
| Idea #10 (order-flow imbalance as fill-quality input) | PARTIALLY CONFIRMED, but the tradeable half failed | Fill-*rate* prediction held; the markout/*quality* half — whether OFI-favorable fills are actually well-selected — was null or wrong-signed. The half that failed is the half that would carry any edge; no execution change rescues a null directional signal |
| Idea #11 (verified-stickiness) | REJECTED | Clean, symmetric falsification |
| Idea #13 (regime master switch, original framing) | NULL/INCONCLUSIVE | Direct signal-level result |
| Idea #14/H22 (queue-promotion reversion) | DOWNGRADED to mixed/contradicted | Weakened specifically by adding more data — a replication failure, not an execution problem |
| Idea #15 (best-level net order flow) | NULL/INCONCLUSIVE | Weakened by replication, same pattern as #14/H22 |
| Idea #18 (signed-flow persistence) | WEAK/MOSTLY REJECTED | Direct signal-level result; independently re-confirmed this v15.0 cycle via `flow_persistence.py` reproducing the identical negative finding |
| **Idea #7's H7c** (directional sub-test, round-number forward response) | **NOT SUPPORTED — new this session** | Extended to the same 9-day corpus-extension its siblings received; majority-negative-day share fell from 75% to 46% (no longer a majority), and the significance bar (≥2 days) was not met even after correcting a summary-script bug that initially looked like a pass. This closes idea #7's own directional case on signal grounds, independent of its separate execution failure below |

Twelve of the sixteen declared mechanisms, plus idea #7's own directional leg, close here — on the signal
itself, not on how it would have been captured.

## 3. Failed primarily because of execution assumptions, passive-entry constraints, or cost modeling

Exactly **two** mechanisms in this project's entire history had a *real, replicated* directional signal that
failed specifically at the execution/cost stage — both already re-examined this session under v15.0's open
execution-method regime, per RESEARCH_RULES.md §5 point 5's own re-scoping rule:

| Mechanism | Signal status | Passive-entry result | Aggressive/open-execution re-test (this session) |
|---|---|---|---|
| **Idea #7** (round-number battleground, H7a) | H7a (queue-size structural fact) VALIDATED | Step 8: NOT SUPPORTED — round-number-restricted adverse-selection gap larger, not smaller, on 3 of 4 days | Not re-tested for execution — moot, since H7c (§2 above) removed the directional premise itself this session |
| **Idea #1-refined** (post-touch replenishment) | REPLICATED across 7 of 10 tested 2020 days — this project's single strongest MBO directional finding | Step 8: NOT SUPPORTED — 94%+ non-fill rate, a structural mismatch (the signal requires liquidity evaporating; a passive order needs liquidity to queue behind) | Tested under an aggressive entry, with correct full round-trip costing (commission + entry-side and exit-side spread-crossing, not commission alone): NOT SUPPORTED — only 1 of 7 usable days clears even the cheapest corrected total cost |

**Both are now closed on execution/cost grounds too, not merely on signal grounds.** Idea #7 turned out not
to need an execution re-test at all, since its own directional signal did not survive more data. Idea
#1-refined *did* get the full, correctly-costed execution-framework treatment its mechanism logically
required (marketable entry, since the signal is defined by disappearing liquidity a passive order cannot
queue behind) — and failed decisively once entry- and exit-side spread-crossing were both properly included
on top of commission, not substituted for it.

**No other mechanism in the full register has this profile** (real/replicated signal + passive-specific
failure mode). Idea #8 is infrastructure (the adverse-selection *measurement* itself, not a candidate entry
rule). Idea #12/13-reframed's blocker was **estimation latency**, a wall-clock speed constraint on computing
the trigger — unrelated to order type, and already answered decisively both for calm and stress-day
conditions (session 28); an execution-framework re-examination has nothing to offer a mechanism that cannot
be computed fast enough to act on in the first place.

## 4. Does any remaining item have a plausible mechanism and a clearly defined research question?

**Idea #19 (R(h) propagator decay) is the only candidate this audit needs to evaluate on the merits**, being
the sole formally never-independently-tested item with an existing, plausible economic grounding (temporary
vs. permanent price impact — the same microstructure theory underlying idea #1-refined, idea #7, and
Hypothesis G).

**It is not a materially different research question, and testing it would not be justified.** A propagator
function measures, in aggregate, exactly the same phenomenon idea #1-refined's event-conditioned classifier
already measured directly and specifically: whether price partially reverts after a liquidity-consuming
trade. This project has now tested that same underlying economic idea **three separate times, through three
different measurement lenses** — Hypothesis G (OHLCV-derived, intraday and daily), idea #1-refined
(MBO event-classifier, cancellation-conditioned), and idea #7 (MBO event-classifier, round-number-conditioned)
— and found it either statistically null (Hypothesis G, idea #7's H7c) or real but decisively cost-unviable
even under the most favorable execution assumption this project could construct (idea #1-refined). A fourth
measurement of the same underlying transient-impact phenomenon, via an aggregate propagator function instead
of an event classifier, would not ask a new question — it would re-measure a phenomenon this project's own
evidence has already shown (via idea #1-refined, its single cleanest and most-replicated MBO finding) does
not clear realistic round-trip costs even when the signal itself is genuinely real. There is no stated reason
to expect a propagator-based measurement to face a different cost structure than the event-classifier version
already tested to its full, correctly-costed conclusion this session.

**No other mechanism in the register qualifies for consideration here.** Everything in §2 failed on the
signal itself (no mechanism to re-examine); §3's two candidates have already received the execution-framework
treatment the question specifically asked for; idea #6 remains excluded by deliberate policy; idea #4 has no
qualifying data to test against regardless of mechanism or execution assumption.

## 5. Why no execution-framework evaluation is performed here

The task asked, for any candidate that remains justified, for an execution-appropriate evaluation (not
restricted to passive entry, not assuming aggressive execution automatically solves anything, with realistic
entry/exit/spread/fee/slippage accounting). **No candidate in this audit clears the threshold that would make
such an evaluation meaningful new work**: idea #19 would re-measure an already-answered question, and idea
#7/idea #1-refined have already received exactly this treatment — including, for idea #1-refined, the full
entry-and-exit round-trip correction this session specifically performed after finding and fixing a real
error in an earlier, entry-cost-only version of the same test. Constructing a fresh execution model for a
candidate with no new economic question would not be evaluating a hypothesis; it would be re-running an
already-answered one under a different label.

## 6. Conclusion

**No previously untested or incompletely-tested MBO research question currently justifies further work.**
Sixteen declared mechanisms plus three foundational questions were tested to a settled conclusion in the
v14.0 cycle; this session re-examined the only two with a genuine execution-assumption-dependent failure mode
under v15.0's open execution regime, using a corrected, realistic full round-trip cost model, and both failed.
The one formally untested item with a stated mechanism (idea #19) duplicates a question already answered
through three independent measurement approaches. The one other formally untested item (idea #6) remains
excluded by deliberate, unchanged policy. **This is a complete, exhaustive negative result across this
project's entire MBO research program, not a partial one with an easy next step left on the table.**

This does not mean no MNQ edge exists anywhere (RESEARCH_RULES.md's own standing distinction) — it means this
specific, now-fully-explored MBO idea-space, at the granularity and mechanisms this project has been able to
formulate and test, does not contain one that survives both signal-level scrutiny and realistic execution
economics. Per RESEARCH_RULES.md §5's reopening discipline, any future MBO work would need a genuinely new mechanism
(not a new measurement of an already-tested one), a materially different dataset consideration, or new
evidence — none of which this audit found. Returning to the standing Post-Closure Evaluation state.
