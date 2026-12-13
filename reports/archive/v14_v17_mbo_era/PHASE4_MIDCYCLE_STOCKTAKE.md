# Phase 4 — Mid-Cycle Stock-Take (9 of 18 Trials Spent)

**Written at the halfway point of the declared variant budget** (`reports/PHASE2_SPLIT_AND_BUDGET.md`: 18
slots, one per surviving base mechanism plus 2 combination-candidate reserves), per session 18's own
recommendation not to keep spending trial slots mechanically without a deliberate reprioritization pass.
This is Phase 4 work revisited mid-cycle, not a new phase — RESEARCH_RULES.md's own Phase 4 exists to "prioritize
the research questions," and nine trials in is exactly the point to check that priority ordering still
holds, rather than to keep it implicit.

## 1. Status of all 16 surviving base mechanisms

| # | Mechanism | Status this cycle | Classification | Key finding |
|---|---|---|---|---|
| 1 | Thin-book impact amplification | **TESTED** (trial 9) | REJECTED | Impact larger on *thick* books on the most reliable day — opposite the naive prediction; thick depth at a touched level is structurally rare |
| 3 | Sweep-depletion (both faces) | **TESTED** (trial 7) | REJECTED | Wrong-direction on every testable day; sharpened #14/H22 as apparently single-tick-specific |
| 4 | Iceberg / refreshing-wall absorption | **TESTED** (trial 5) | UNTESTABLE/UNDERPOWERED | Genuine ≥3x-displayed refreshing essentially never occurs at this threshold |
| 5 | Forced-liquidation / self-reinforcing cascade (generalized) | **NOT TESTED** | — | CORE, Group C continuation. F>μ + one-sided aggressor persistence into a thinning book |
| 6 | Positioning ahead of stop-runs | NOT TESTED | — | ADVERSARIAL, held to the strategic-boundary gate; explicitly lowest priority (RESEARCH_RULES.md 0.11) |
| 7 | Round-number battleground | **TESTED** (trials 3, sub-tests H7a/b/c) | PARTIALLY VALIDATED | H7a (queue size) cleanly validated; H7b/H7c (defense, forward response) inconclusive |
| 8 | Queue-aware fill-quality | **NOT TESTED** | — | CORE (repurposed to passive) — a Phase 3 execution-quality tool, not yet built or exercised |
| 10 | Order-book imbalance | Already DOWNGRADED pre-cycle | DOWNGRADED | Lehalle's sub-tick finding not yet directly re-confirmed on this corpus this cycle |
| 11 | Verified-stickiness defensive filter | **TESTED** (trial 4) | REJECTED | Clean falsification; wrong-direction as often as right, roughly symmetric |
| 12 | Overreaction-fade in transitory regime | **BLOCKED** | — | Needs a validated real-time regime-flip trigger; none produced yet (trial 6 tried and came back null) |
| 13 | Permanent/transitory regime master switch | **TESTED** (trial 6) | NULL/INCONCLUSIVE | Out-of-sample days lacked λ variation to test against; reframed as a stress-intensity-proxy candidate |
| 14 | Replenishment character (= H22) | **TESTED** (trial 2, extended) | CONDITIONALLY SUPPORTED | Power-limited, not regime-conditional; sharpened by #3 as apparently single-tick-specific |
| 15 | Best-level net order flow | **TESTED** (trial 8) | NULL/INCONCLUSIVE | Best-powered day showed a clean, strong, predicted-direction effect (p=0.0000); 3 smaller days null |
| 16 | Participation-algo reflexive loop (generalized) | **NOT TESTED** | — | CORE, Group C. Co-acceleration of volume/imbalance/velocity into a thinning book |
| 18 | Signed-flow persistence | **TESTED** (trial 1, extended) | WEAK/MOSTLY REJECTED | 5s horizon mostly fails; replication did not hold the original calm/stress story |
| 19 | R(h) real-time propagator decay | Used as **tooling** within trial 6 | — | Not independently hypothesis-tested; functions as an estimator inside idea #13's test, not a standalone claim |

**9 mechanisms tested this cycle (trials 1–9); 5 never touched (#5, #6, #8, #16, plus #10's re-confirmation);
1 blocked (#12); 1 used only as tooling (#19).** Of the 9 tested: 1 partially validated, 1 conditionally
supported, 2 null/inconclusive, 4 rejected, 1 untestable. **Not a single mechanism this cycle has produced
a clean, unqualified VALIDATED result** — every positive-leaning finding carries a real caveat (power
limitation, inconclusive sub-leg, or a directly-tested real-time analog that failed).

## 2. The gap this stock-take surfaces: no mechanism has reached Phase 5 Step 8 yet

RESEARCH_RULES.md's Phase 5 methodology is a sequence: Steps 1–6 define, find examples, measure, compare,
falsify, and classify a mechanism; **Step 7 builds the thesis-invalidation function; Step 8 tests passive-
execution realizability** ("fill probability, queue position required, partial and missed fills, repricing
cost, post-fill markouts under both cancel-provenance bounds. A mechanism that works only with assumed
market-order fills is not validated"). **Every test run this cycle has stopped at Step 6 (classification)
— none has gone on to Step 8.** This was appropriate while mechanisms were still being falsified faster
than they were being confirmed (4 of 9 rejected outright), but it is worth naming plainly now: **even the
two least-bad results this cycle (#7's H7a, #14/H22) are event-study/diagnostic findings, not yet
operationalized as a causally-computable, real-time entry trigger with a demonstrated realizable fill.**

Looking closer at why neither is actually ready for Step 8 yet:

- **#7's validated leg (H7a) is a structural fact, not a signal**: round numbers show bigger resting queues.
  That alone implies nothing tradeable — the tradeable claim (round numbers resist because they're
  defended) needed H7b or H7c, and both came back inconclusive. There is no validated *directional*
  prediction here to run a fill-realizability test against yet.
- **#14/H22's directional prediction (sticky → reversion) is real but its classification is retrospective**
  — determined at a fixed 2s window's end, not causally available at decision time. **The natural
  causally-computable, real-time analog of exactly this signal was already built and tested this cycle: idea
  #11.** It was REJECTED, with a clean, well-powered, wrong-direction result on the majority of days. So the
  one concrete attempt to turn #14/H22 into something a live engine could actually act on has already been
  tried and has already failed — running a passive-fill test on the *retrospective* version now would test
  something no engine could ever compute in time to trade.

**Conclusion: this is not an oversight to correct by jumping to Step 8 on a mechanism that doesn't have a
qualifying real-time trigger yet — it is an honest description of where the research actually stands.**
Continuing to falsify/classify additional CORE mechanisms (Step 1–6 territory) remains the right use of the
remaining budget until one produces a genuinely validated, causally-computable directional trigger. Forcing
Step 8 onto #7 or #14/H22 now would mean testing fill realizability for a signal that either isn't
directional (H7a) or has already failed its own real-time test (H22-via-#11) — exactly the kind of
premature, undisciplined shortcut RESEARCH_RULES.md's methodology exists to prevent.

## 3. What remains genuinely worth testing, in priority order

1. **#5 and #16 (forced-liquidation cascade / participation-algo reflexive loop), tested together as one
   combined mechanism.** Both describe the same underlying signature — sustained, self-reinforcing,
   one-sided aggressive flow into a thinning book, predicting continuation while active and sharp reversion
   at exhaustion — differing mainly in emphasis (margin-liquidation framing vs. participation-algo framing,
   both explicitly generalized in the source register to the same order-flow-observable fingerprint since
   their structural-limit sub-components are excluded per RESEARCH_RULES.md 0.12). This is the largest remaining
   untested CORE idea, has a natural, partially-built infrastructure path (`engine/features/order_flow.py::
   RollingSignedFlow` for the F-vs-μ persistence read), and is genuinely different in kind from everything
   tested so far — a *sustained* multi-event regime, not a single promotion/trade/episode.
2. **#8 (queue-aware fill-quality)**, not as a fresh directional hypothesis but as the Phase 3
   execution-quality tool RESEARCH_RULES.md 0.7 requires regardless of which mechanism eventually clears Step 8 —
   building fill-probability-by-queue-position machinery now means it is ready the moment a mechanism does
   qualify, rather than becoming a bottleneck later.
3. **#10's direct re-confirmation** (Lehalle's sub-tick order-book-imbalance finding, on this specific
   corpus) is cheap, already-scoped, and would close out the one already-downgraded idea the source
   document explicitly asks to be re-checked rather than assumed.
4. Follow-up trials flagged across sessions 13–18 (idea #15's forward-actionable alarm version, idea #3's
   single-tick-restriction refinement of #14/H22, idea #4's re-test with an empirically-justified
   threshold, idea #11's signed-flow-conditioned refinement) remain available but are refinements of
   already-tested ground, not fresh mechanism coverage — lower priority than #5/#16 while CORE mechanisms
   remain completely untouched.
5. **#12 stays blocked** (no validated regime-flip trigger exists); **#6 stays lowest priority**
   (ADVERSARIAL, RESEARCH_RULES.md 0.11).

## 4. Decision

**Proceed with idea #5/#16 (combined) as trial 10 of 18**, continuing mechanism discovery/falsification
rather than prematurely advancing an unready result to Step 8. Re-run this stock-take again once the
budget reaches roughly three-quarters spent (~trial 13–14) or sooner if a mechanism produces a genuinely
clean, unqualified validated result that would make Step 8 work worthwhile.
