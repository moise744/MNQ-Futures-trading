# Phase 4 — Project-Level Assessment: Where the v14.0 Cycle Actually Stands

**Written at the point session 23's own memory flagged as necessary**: both foundational questions the
hypothesis register names as needing to be tested before anything else (cost viability, estimation lag) are
now answered, neither favorably, and 11 individual-mechanism trials have produced not one clean,
unqualified VALIDATED result. RESEARCH_RULES.md's own instruction applies directly here: *"If the existing
hypothesis framework has been exhausted, explicitly recognize that and transition to the next
framework-defined stage... rather than forcing further tests of already-rejected ideas."* This document is
that explicit recognition, done rigorously rather than assumed.

## 1. Complete mechanism-by-mechanism final status

| # | Mechanism | Classification | What survives |
|---|---|---|---|
| 1 | Thin-book impact amplification | REJECTED | Thick books show *more* impact, not less — opposite the prediction |
| 3 | Sweep-depletion (both faces) | REJECTED | Sweep-restricted population reverses H22's own general finding |
| 4 | Iceberg / refreshing-wall absorption | UNTESTABLE | Genuine ≥3x-displayed refreshing essentially never occurs |
| 5/16 | Forced-flow cascade / reflexive loop | REJECTED | Accelerating flow shows less continuation than baseline, not more |
| 6 | Positioning ahead of stop-runs | NOT TESTED | ADVERSARIAL, deliberately deprioritized (RESEARCH_RULES.md 0.11) |
| 7 | Round-number battleground | PARTIALLY VALIDATED structurally; Step 8 NOT SUPPORTED | H7a (bigger queues) real; no realizable path found at any later stage |
| 8 | Queue-aware fill-quality | INFRASTRUCTURE | Delivered the cycle's clearest finding: consistent adverse selection |
| 10 | Imbalance as fill-quality input | PARTIALLY CONFIRMED | Fill-rate half solid; markout-quality half null/opposite |
| 11 | Verified-stickiness defensive filter | REJECTED | Clean falsification, roughly symmetric wrong-direction results |
| 12 | Overreaction-fade in transitory regime | BLOCKED | Needs a regime trigger; the trigger itself now shown impractically slow on quiet days |
| 13 | Regime master switch (out-of-sample λ) | NULL/INCONCLUSIVE | Sample lacked variation to test against |
| 14/H22 | Queue-promotion reversion | CONDITIONALLY SUPPORTED | Power-limited; sharpened to single-tick-specific by #3; own Step 8 never run |
| 15 | Best-level net order flow | NULL/INCONCLUSIVE | One strong day, three underpowered |
| 18 | Signed-flow persistence | WEAK/MOSTLY REJECTED | 5s horizon mostly fails; replication broke the original story |
| 19 | R(h) propagator decay | TOOLING ONLY | Used inside #13's test, never independently hypothesis-tested |
| — | Estimation lag (Q23/Q43) | ANSWERED, two-sided | Statistical lead-time real; wall-clock speed is the actual constraint (15.6s–278s) |
| — | Cost viability (H16/Q28) | ANSWERED, negative | 0/40 combinations clear any plausible cost level, by a wide, robust margin |

**Every readily-testable CORE mechanism from the source material has now been tried at least once.** Of 16
originally-declared surviving mechanisms, 13 have direct trial results, 1 (#19) was tooling-only, and only
2 (#6 adversarial, #12 blocked) remain genuinely untested — both for reasons already understood, not
oversight.

## 2. A self-correction, made before it became a mistake

While preparing this assessment, an apparent cross-session pattern suggested itself: "conditions requiring
an unusually forceful/aggressive break of a well-defended level tend to revert, not continue" — appearing
to link idea #1 (thick-book impact), idea #3 (sweep-restricted reversal), idea #5/16 (accelerating flow),
and idea #10 (favorable-imbalance fill quality). **Checking this carefully against each report's actual,
specific finding shows it does not hold up:**

- Idea #1 and idea #3's sweep-restricted result both point toward **more continuation** when a
  well-defended level breaks (thick books show *more* impact than thin; sweep-terminated "sticky"
  promotions show *more* continuation than single-tick "sticky" promotions).
- Idea #5/16 and idea #10 both point toward **more reversion** in a superficially similar setting
  (accelerating flow shows *less* continuation than baseline; favorable-imbalance fills show *worse*
  markout for the filled side).

**These are opposite directions, not a single pattern.** Asserting a unified story here would have been
exactly the kind of motivated, after-the-fact synthesis RESEARCH_RULES.md 0.10 warns against ("a backtest-
profitable pattern with no named mechanism is not an edge") — in this case, a pattern that is not even
consistently signed across its own supposed instances. **This is recorded explicitly so a future session
does not rediscover the same superficial resemblance and build on it without re-deriving that it fails the
same check.** The correct reading of these four results is what each one's own report already says:
four different, genuinely independent falsifications/partial-results, not four confirmations of one thing.

## 3. Assessment against RESEARCH_RULES.md's own decision criteria

**RESEARCH_RULES.md 0.8's decision rule**: *"proceed only if pass probability is meaningfully high under the
realistic fill model and expected cost-to-funded is affordable... A high-expectancy strategy with a 20%
pass probability is a bad prop strategy, and the framework must be willing to say so."* This cycle has not
reached the point of computing a pass probability (Phase 9's Evaluation Monte Carlo) because **no mechanism
has survived Phase 5 cleanly enough to build a Phase 8 strategy from in the first place** — the gate this
decision rule guards has not been reached, not been failed at the gate itself. That is a distinction worth
being precise about: this is not "we built a strategy and it has a low pass probability," it is "we have
not yet found a mechanism honest enough to build a strategy from."

**RESEARCH_RULES.md 9.7**: *"Theory before statistics. Undirected mining is disallowed — MBO will supply unlimited
spurious patterns to anyone willing to look."* Every trial this cycle was theory-first and pre-registered,
which is exactly why the honest outcome is mostly rejection rather than a growing pile of unfalsifiable
"interesting" results — the discipline is working as intended, even though it is not producing what the
project ultimately needs.

**RESEARCH_RULES.md 9.11, "falsification at the strategy level"**: normally invoked once a strategy exists and
live results deviate from backtest. No strategy has been built yet, so this has not been triggered — but
the *spirit* of falsification-at-every-level applies now: the research program itself, run honestly against
its own pre-registered bars for 11 trials plus two foundational checks, has not produced a viable strategy
candidate. Refusing to see that plainly would violate the same discipline that produced it.

## 4. Option analysis

**Option A — continue testing #6 and #12.** #6 is ADVERSARIAL and explicitly held to a higher bar
(RESEARCH_RULES.md 0.11); pursuing it now, after 11 rejections/null results on far less adversarial mechanisms,
would not be a well-motivated use of the remaining budget. #12 is blocked on exactly the estimation-lag
problem just quantified (session 22): its own literal operationalization needs a real-time regime trigger,
and the fastest version tested (100-trade window) takes 15.6–278 seconds depending on the day — usable on
some days, not on others, and never validated as producing a *reliable* fade/follow classification in the
first place (only that a fast and slow reading of the same estimator correlate with each other). Attempting
#12 now would mean building on an estimator whose absolute reliability was never established, only its
internal consistency across window sizes.

**Option B — a targeted re-read of the existing source material.** No new book exists (confirmed,
`reports/PHASE4_MIDCYCLE_STOCKTAKE_2.md` §4), but RESEARCH_RULES.md's own Phase 1 re-read triggers include *"a
Phase 5 result conflicts with its prediction"* — and this cycle has produced several such conflicts (idea
#1's reversed thin/thick finding chief among them, since it contradicts H1 directly, not just fails to
confirm it). A targeted re-read of the specific Harris/Lehalle-Laruelle passages behind H1 (thin-book
impact) and H22 (queue-promotion reversion) — the two hypotheses whose *predicted direction* was actually
contradicted, not merely unconfirmed — could surface a missed conditioning variable or boundary condition
that explains the reversal, which is a more principled way to generate a new hypothesis than
after-the-fact pattern-matching across unrelated tests (§2's cautionary example). This is a legitimate,
bounded, source-material-grounded activity, not a fresh open-ended re-read of everything.

**Option C — accept that this v14.0 cycle, as executed, has not found a viable mechanism, and say so
plainly.** This is not the same as abandoning the project. It means: the honest state of the evidence,
after rigorous, falsification-first testing of every readily-available mechanism plus both of the source
material's own named prerequisites, is that MNQ's 2020 discovery corpus has not yielded a signal that (a)
predicts direction reliably, (b) survives realistic passive-fill adverse selection, and (c) clears
plausible transaction costs. Per RESEARCH_RULES.md's own framing (0.10: *"a backtest-profitable pattern with no
named mechanism is not an edge, whatever its numbers"* — the converse also holds: an absence of edge,
established this rigorously, is a real and useful research output, not a failure of the session).

## 5. Recommendation

**Pursue Option B narrowly, then reassess — do not pursue Option A, and do not yet conclude Option C is
final.** Specifically: re-read the source passages behind H1 (thin-book impact, Harris) and H22/H18
(queue-promotion / replenishment-character, Lehalle & Laruelle) with the explicit, narrow question "does
either book's own reasoning, read more carefully, explain why the *opposite* of its stated prediction
would hold on this specific corpus" — since these are the two places this cycle produced a genuine
contradiction (not just a null result) worth understanding on its own terms, per the Phase 1 re-read
discipline. If that re-read surfaces a genuine, falsifiable, mechanism-grounded new hypothesis, pre-register
and test it as a fresh trial. If it does not, **this cycle's honest conclusion is Option C**, and the next
session should write that up formally as the Phase 4/5 closing report, current as of the actual evidence
gathered, rather than continuing to spend the remaining budget on mechanisms already known to be low-value
(#6) or built on an unresolved reliability question (#12).

This recommendation is itself falsifiable and reversible: if the targeted re-read produces a genuine lead,
the cycle continues productively; if not, saying so plainly is the correct application of everything this
project's own discipline has been building toward.

## Variant-budget bookkeeping

This assessment is synthesis and planning, not a hypothesis trial — **no slot consumed. Cumulative trial
count remains 11 of 18.**
