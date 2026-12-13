# Phase 5 Program Closing Report: The v15.0 OHLCV-Era Hypothesis Cycle Has Not Produced a Viable Strategy Candidate

**Status: this specific cycle — twelve pre-registered, mechanism-first Phase 5 hypotheses (A–L), tested against
the 2020–2023 development block using 1-minute OHLCV data — has reached a natural closure point.** This
mirrors, in structure and honesty standard, `reports/PHASE4_5_CYCLE_CLOSING_REPORT.md` (the v14.0 MBO cycle's
own closing report) — the same discipline applied to a different corpus, dataset, and hypothesis set. **This
report does not close Phase 5 permanently or forbid future hypotheses** — §8 states exactly what would justify
reopening it, per this project's own standing rule that closed directions stay closed absent a materially
different question, dataset, or methodology.

## 1. What was required before this report could be written, and why each is now satisfied

- **Every readily-testable candidate from the Phase 1 book catalog (146 items — corrected 2026-08-10; this
  was the sole document stating "147," inconsistent with `PHASE1_SYNTHESIS.md` and five other independent
  documents all stating 146) has been either tested,
  deprioritized with a stated reason, or logged as requiring infrastructure/owner input not yet available**
  (`reports/PHASE4_PRIORITIZED_RESEARCH_QUESTIONS.md` §1–16). Verified directly against the raw Phase 1
  candidate log, not just this project's own prior triage summary, before concluding exhaustion.
- **One genuinely new, independently-motivated hypothesis (L) was developed and tested** after the catalog was
  confirmed exhausted, specifically to check that closure wasn't premature — it also failed.
- **An aggregate, cross-trial statistical check (PSR/DSR) has been run**, not just twelve isolated individual
  verdicts — RESEARCH_RULES.md §0.5's explicit requirement, fulfilled for the first time this cycle
  (`reports/PHASE5_AGGREGATE_DSR_ANALYSIS.md`).
- **The one-shot 2025 holdout remains completely untouched** throughout all twelve trials — nothing in this
  report or the underlying research required or used holdout data.

## 2. Final hypothesis-by-hypothesis status (all twelve)

| ID | Mechanism | Resolution | Bar/scale | Sample |
|---|---|---|---|---|
| A | Range expansion vs. contraction as a breakout precondition | Clean negative, both arms | daily | n=352/187/165 |
| B | CUSUM-detected shock, slow-regime-recognizer continuation | Clean negative (1d wrong-direction hint, not adopted) | daily | n=207 |
| C | Opening-range breakout (9:30 ET) | Clean negative | intraday | n=1,008 |
| D | Low-ADX breakout timing | Falsified, least clean (10d p=0.087) — underpowered, not "almost confirmed" | daily | n=159 |
| E | Reversed momentum-confirmation (index-crowding) | Clean negative | daily | n=336 |
| F | Pre-FOMC drift | Falsified, directionally suggestive, underpowered (n=31) | daily | n=31 |
| G | Intraday post-shock liquidity-impact reversion | Falsified — nominally significant but two orders of magnitude below materiality floor | intraday (1m) | n=170,600 |
| H | Turn-of-month effect | Clean negative, unambiguous | daily | n=47 |
| I | Rejection-tail-bar majority continuation | Falsified, borderline on one horizon only (20d p=0.050) | daily | n=399 |
| J | Entropy-conditioned momentum/reversion | Methodologically inconclusive (bin-count/window-size flaw) — corrected by K, not itself interpreted | daily | n=1,223 |
| K | Entropy-conditioned momentum/reversion, corrected | Falsified — notable significant WRONG-direction result at 1d | daily | n=1,223 |
| L | Intraday VWAP-deviation reversion | Falsified, non-clean (wide CI, not a sharp null) | intraday (1m) | n=3,625 |

**Twelve tested, twelve falsified/closed.** Zero met the pre-registered joint significance-and-materiality bar
at any horizon. J is the only trial not independently interpretable (its own flaw), and K exists specifically
to give that mechanism a valid test, which also failed.

## 3. The honest bottom line, stated in one paragraph

Across twelve independently pre-registered mechanisms — spanning calendar effects, momentum, mean-reversion,
structural breaks, price-action patterns, liquidity-impact reversion, and information-theoretic regime
conditioning, tested at both daily and 1-minute resolution — **no candidate produced a result distinguishable
from noise once both statistical significance and a fixed economic-materiality floor were required together.**
The aggregate PSR/DSR check confirms this is not an artifact of evaluating each trial in isolation: even the
single best-observed result among all fourteen logged trials (Hypothesis D, annualized Sharpe 1.028) yields a
Deflated Sharpe Ratio of 0.72 — meaningfully below the conventional 0.95 confidence bar, i.e. not
distinguishable from what pure chance across fourteen independent looks at this data would be expected to
produce at its best (`reports/PHASE5_AGGREGATE_DSR_ANALYSIS.md`).

This does not prove no MNQ edge exists anywhere. It is specific evidence that **this idea-space** — hand-built,
univariate, mechanism-first rules operating on 1-minute OHLCV data over the 2020–2023 development block, under
this project's $400/3%-of-equity affordability ceiling and 2.0-point materiality floor — does not contain one,
at least not one large enough or clean enough for this project's sample sizes to detect. Section 8 states
plainly what would be a materially different question, dataset, or methodology, per this project's own
standing rule against reopening closed directions without one.

## 4. A recurring, honestly-logged pattern across the twelve trials

The single most consistent qualitative observation across this cycle, reaffirmed with each new trial
(`PHASE5_HYPOTHESIS_I_RESULTS.md` §6, `PHASE4_PRIORITIZED_RESEARCH_QUESTIONS.md` §12 and later): well-known,
heavily-published ideas (A, C, E, H) produced the cleanest, most unambiguous nulls; more distinctive or
structurally unusual ideas (B, D, F, I, K's 1d finding, L) more often produced ambiguous, wide-confidence-
interval, or wrong-direction results rather than either a clean confirmation or a clean rejection. This pattern
is itself only an observation, never treated as evidence for any specific mechanism — but it is a genuine,
repeated texture in this cycle's results, not a story imposed after the fact, and it directly motivated the
standing, unresolved power question addressed in item 5 below.

## 5. What remains genuinely open, not closed by this report

- **The power question** (`reports/PHASE5_POWER_ANALYSIS.md`): daily-bar tests at this cycle's typical sample
  sizes (n=31–399) have only 10–30% power to detect even 10–15x the materiality floor. This cycle cannot
  distinguish "there is a real, modest effect too small/rare for these samples to see" from "there is nothing
  there" — both remain honestly possible for the ambiguous-result trials (B, D, F, I).
- **Multivariate/ML approaches are untried**, not ruled out. RESEARCH_RULES.md §0.5 keeps this open; this cycle used
  hand-built, single-signal rules exclusively. A disciplined multivariate attempt would need entirely fresh,
  theory-driven feature selection **not informed by which of A–L looked closest to significant** — using that
  knowledge to pick features now would be exactly the after-the-fact hypothesis-expansion this project
  prohibits.
- **Cross-asset and options-derived data are untried**, not ruled out — genuinely new data sources, each
  requiring its own justification under RESEARCH_RULES.md §0.3 before being added, not assumed to help.
- **Regime-conditioning (Phase 6) has not been applied**, because no base mechanism validated to condition —
  applying it to a null result is not automatically informative and was correctly not pursued without its own
  reason (`PHASE4_PRIORITIZED_RESEARCH_QUESTIONS.md` §10).
- **The 2025 holdout remains completely untouched** and says nothing about any of this — it was never meant to.

## 6. Variant-budget final tally

**14 of 45 declared trials used.** 31 remain nominally available, but per this project's own standing
discipline (RESEARCH_RULES.md §0.7), budget headroom is not itself a reason to keep testing — every trial (used or
remaining) must independently clear the mechanism-clarity gate (§0.6) and the 3-part justification this
project's own operating instructions now require before any new one is opened.

## 7. What this cycle actually delivered — a productive negative result, not a null cycle

Consistent with `PHASE4_5_CYCLE_CLOSING_REPORT.md`'s own framing of the v14.0 cycle: a rigorous null is a
legitimate, valuable outcome (RESEARCH_RULES.md §1), not a failure to report quietly. This cycle delivered:

- Twelve honestly falsified, fully-documented mechanisms, each preserved with its own mechanism statement,
  named loser, pre-registration, and results doc — a permanent record of what was tried and why it didn't
  work, directly reusable if a future session considers a similar idea (check here first).
- A validated, reusable OHLCV research pipeline (`engine/corpus.py`, `engine/features/bar_markout.py`,
  `engine/features/significance.py` reused from v14.0) with real regression test coverage
  (`tests/`, 177 tests passing) — infrastructure that outlives any single hypothesis's outcome.
- A now-exercised aggregate PSR/DSR methodology (`engine/variant_budget.py`,
  `scripts/phase5_aggregate_dsr_analysis.py`) ready to reapply to any future trial set without rebuilding it.
- Several genuine, transferable methodological lessons, each fixed at the point of discovery, not silently
  absorbed: the bin-count/window-size interaction bug (J→K), the roll-adjustment double-counting bug, the
  single-seed-validation design flaw, the ADX docstring/behavior mismatch, the inconsistent variant-budget
  return-series-horizon convention (now fixed going forward).

## 8. What would justify reopening this specific direction

Per this project's own rule ("closed research directions must remain closed unless a materially different
question, dataset, or methodology provides a justified reason to revisit them"), reopening single-mechanism
OHLCV hypothesis testing on the 2020–2023 development block requires one of:

1. **A genuinely new mechanism**, independently derived (not selected because a prior trial looked close),
   satisfying RESEARCH_RULES.md §0.6's named-loser gate, with its own honest staleness assessment — the same bar every
   trial in this cycle already had to clear.
2. **A materially different dataset** — e.g., a specific, stated reason 1-minute OHLCV cannot answer a
   question that MBO-level order flow could (RESEARCH_RULES.md §0.3), or a new external data source with its own
   justified complexity cost.
3. **A materially different methodology** — e.g., a disciplined multivariate/ML approach with fresh,
   theory-driven (not snooped) feature selection, purged/embargoed CV, and PBO/DSR treatment from the start.
   **APPROVED by the owner 2026-08-03** (`reports/PHASE5_MULTIVARIATE_METHODOLOGY_PROPOSAL.md`) and
   **EXECUTED as Hypothesis ML1** (`reports/PHASE5_HYPOTHESIS_ML1_PREREGISTRATION.md` /
   `_RESULTS.md`, see `PHASE4_PRIORITIZED_RESEARCH_QUESTIONS.md` §19 for the complete record):
   **falsified**. Best of 8 hyperparameter configurations cleared the materiality floor but its DSR (0.57,
   robustness-checked to 0.60 under a disclosed grid-design correction) fell well short of the required 0.95.
   MDA/SFI feature importance corroborates: no individual feature beat the majority-class baseline
   standalone. This is a genuine, disciplined negative finding — condition 3 has now been *exercised*, not
   merely satisfied on paper, and a further methodology attempt would need its own fresh justification
   (§8 above), not a retry of ML1's exact specification. The owner then requested a narrower, honest
   follow-up evaluation — whether daily-bar *aggregation* specifically (not mechanism timescale) had
   hidden information ML1's own features needed — answered in
   `reports/PHASE5_ML2_AGGREGATION_EVALUATION_AND_PROPOSAL.md`'s tiered proposal, of which **Tier 1 was
   approved and EXECUTED as Hypothesis ML2** (`reports/PHASE5_HYPOTHESIS_ML2_PREREGISTRATION.md` /
   `_RESULTS.md`, `PHASE4_PRIORITIZED_RESEARCH_QUESTIONS.md` §22): also **falsified** (DSR 0.61,
   robustness-checked to 0.67), but with a point estimate and MDA importance both materially improved over
   ML1 — confirming the aggregation-driven measurement-quality concern was real without being sufficient to
   change the conclusion. **Condition 3 has now been exercised twice** (ML1 and ML2), both falling short;
   any further methodology attempt (a different model class, the still-deferred uniqueness-weighted
   bootstrap, or Tier 2's full intraday redesign) needs its own fresh justification, not a further retry.
   The owner then asked directly whether Tier 2 (full intraday-native ML redesign) was now justified —
   evaluated in `reports/PHASE5_ML3_INTRADAY_NATIVE_EVALUATION.md`: **not justified**. ML2's DSR moved only
   0.04–0.07 for a ~2x point-estimate improvement (a shallow gradient, not a promising trajectory), and ML2
   was deliberately designed to leave the mechanism-timescale question (whether regime-conditioning works
   better at intraday scale) untouched, so nothing new favors it since `PHASE5_ML1_TIMEFRAME_EVALUATION.md`'s
   original weak-case finding. That evaluation also surfaced an independent, previously unreported
   compliance gap: ML1/ML2's mechanism-implied stop distance (median 329.7 points) was never checked against
   the $400/3% affordability ceiling (6.0 points) — 0.0% of the 1,149-day sample was affordable, meaning
   both trials would have been undeployable even had they validated statistically. Retroactively documented
   in both results reports; does not reopen or retract either falsification. **Condition 3 has now been
   evaluated against three specific candidates (ML1, ML2, Tier 2), all declined or falsified — closure
   stands.**
4. **New evidence** — e.g., a future power-analysis refinement, or an operational/regulatory development,
   that changes the expected information gain relative to cost for a specific, named candidate.
   **Exercised once, successfully (2026-08-03)**: CFTC Commitment of Traders data
   (`reports/CAPITULATION_CANDIDATE_COT_EVIDENCE_AND_STATUS.md`) provided real, external, verifiable
   evidence that MNQ's participant composition (retail/nonreportable long share 3–5x NQ/ES's, confirmed at
   two points in time including inside this project's own development block) genuinely differs from its
   full-size sibling — new evidence this project did not previously have, justifying a fresh, mechanism-
   first hypothesis (M) rather than a re-test of anything already closed. Hypothesis M was then falsified on
   its own specific operationalization (`reports/PHASE5_HYPOTHESIS_M_CAPITULATION_REVERSION_RESULTS.md`) —
   the underlying COT evidence remains valid and unretracted; only the specific 330-point/1-minute-bar
   prediction failed. A further attempt at this same participant-composition premise would need its own new
   justification (a different, independently-motivated operationalization), not an automatic retry.

Absent one of these, the correct response to "should we test another OHLCV single-signal hypothesis" is no —
not because the underlying question ("does a profitable MNQ edge exist") is answered, but because this
specific, now-well-explored idea-space has not produced one, and continuing to sample from the same space
without new evidence is exactly the pattern this project's own discipline exists to prevent.

## 9. One specific reopening candidate checked and rejected (2026-08-02), so a future session doesn't re-litigate it

Hypothesis G (intraday post-shock reversal) used a 1-minute-bar-return CUSUM proxy to detect "shocks," not
genuine trade-level order flow — on its face, a plausible condition-2 candidate ("a materially different
dataset providing unique value," RESEARCH_RULES.md §0.3's own example question: *"does this signal's edge depend on
intra-bar order-flow information invisible in the bar's OHLC?"*). `engine/features/flow_persistence.py`
(`BurstConditionedResponse`) already exists, built for exactly this kind of genuine order-flow-burst
detection using the owned 2020 MBO corpus.

**Checked before proceeding, not assumed**: this tooling was built for, and already fully exercises, v14.0's
own mechanism #18 ("Signed-Flow Persistence") — a burst-of-signed-order-flow → price-continuation hypothesis,
already pre-registered, tested on two 2020 days, replicated on two more, and classified **"WEAK/MOSTLY
REJECTED"** in `reports/PHASE4_5_CYCLE_CLOSING_REPORT.md`. Critically, **#18's own pre-registration
explicitly built a two-sided falsification criterion from the start**
(`reports/PHASE5_H18_FLOW_PERSISTENCE_PREREGISTRATION.md`: *"if it decays more or reverses harder than
baseline, that would be a genuinely surprising, notable finding worth flagging prominently... also a
legitimate, reportable outcome"*) — and the replication data's reversal-at-5s finding on two additional days
is exactly that side of the already-pre-registered test, already reported and already folded into the WEAK/
MOSTLY REJECTED verdict. **The "does price revert after a genuine order-flow burst" question was not left
untested — it was tested, at finer (sub-second-to-30-second) resolution than G's own 1-minute proxy, and
already found weak/inconclusive.**

**Conclusion: this does not qualify under condition 2.** #18 was not rejected because of an MBO-only or
execution-method limitation (the re-scoping exception RESEARCH_RULES.md §5 actually grants) — it was tested with the
*most* granular data this project owns and still came back weak. Revisiting it now, hoping a reversion-framed
re-test on the same, already-heavily-mined 2020 MBO days would land differently, would be exactly the
forbidden "keep trying until something works" pattern, not a materially different question or dataset.
**Not pursued.** Logged here specifically so a future session encountering `flow_persistence.py` and G's own
"order-flow shock" framing doesn't have to redo this exact investigation from scratch.
