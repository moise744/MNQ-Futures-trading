# Evaluation: Is MBO-Native Machine Learning a Justified Future Research Direction?

**Requested by the owner**: evaluate MBO-native ML — applying ML directly to MBO-native information, on the
premise that previous research found potentially meaningful microstructure mechanisms in MBO data, while
OHLCV-based translation attempts did not survive validation, and manual feature design/aggregation may have
lost real patterns. **This document is analysis only — nothing is executed.** Any resulting work would be a
major architectural change (new primary dataset for Phase 5, new methodology) requiring the standard 4-part
justification and explicit sign-off before implementation.

## 1. Correcting the premise, honestly, before evaluating the direction it motivates

The stated motivation doesn't quite match what this project's own record shows. Getting this right matters —
the actual justification for MBO-native ML needs to rest on what really happened, not a close-but-inexact
recollection of it.

**What `reports/PHASE4_5_CYCLE_CLOSING_REPORT.md` §3 actually found** (the v14.0 cycle's own bottom line,
stated in one paragraph): *"Every other mechanism that showed a genuine directional signal died at a
specific, identifiable gate: adverse selection in passive fills (idea #8, the clearest and most consequential
finding of the cycle), decisive cost non-viability (H16/Q28), passive-realizability failure specifically
(idea #7's Step 8, and trial 12's Step 8...), or a contradiction surfacing once tested on more data (idea
#15, idea #14/H22)."*

Breaking this down by actual cause, across all sixteen declared mechanisms:

- **Most mechanisms that showed real signal were killed by execution realism or cost, not by an absence of
  statistical signal.** Idea #7 (round-number battleground) and **idea #1-refined / "trial 12"** (post-touch
  replenishment) both had a *replicated, real* directional pattern that failed specifically at the
  passive-fill-realizability step — an execution problem, not a signal-detection problem. (**Correction**:
  an earlier draft of this document named "idea #12/13-reframed" here instead — that mechanism was actually
  blocked by regime-estimator *latency*, an unrelated failure mode; the correct pairing, matching the
  closing report's own "idea #7's Step 8, and trial 12's Step 8" wording, is idea #7 and idea #1-refined.)
  Idea #8 delivered the cycle's single clearest finding: passive fills are *consistently, corpus-wide
  adversely selected* — again an execution property, not a statement about whether a signal exists in the
  data.
- **Two mechanisms (idea #15, idea #14/H22) failed because a signal that looked real did not replicate on
  additional MBO data** — tested with *more MBO data itself*, not lost through translation to a coarser
  representation. This is actually evidence against, not for, an "aggregation destroyed it" story for those
  two cases specifically.
- **One MBO-derived reopening candidate has already been checked directly against fresh MBO-native tooling**
  in this v15.0 cycle: `reports/PHASE5_PROGRAM_CLOSING_REPORT.md` §9 found that
  `engine/features/flow_persistence.py` (`BurstConditionedResponse`), built specifically for order-flow-burst
  detection on the owned 2020 MBO corpus, duplicates v14.0's own mechanism #18 ("Signed-Flow Persistence"),
  already tested, replicated, and classified **"WEAK/MOSTLY REJECTED."** This is the one case in this
  project's history that most closely resembles "test an MBO idea MBO-natively" — and it returned the same
  negative finding v14.0 already had, without needing ML.
- **No Phase 5 (A–L) hypothesis was a deliberate OHLCV translation of a specific validated v14.0 MBO
  mechanism.** Hypothesis G (the closest candidate) was independently derived from general transient-impact
  microstructure theory, surfaced incidentally during Hypothesis B, and pre-registered on its own terms — not
  built to re-test a specific v14.0 finding. It was also independently falsified.

**Corrected framing**: the record does not support "meaningful MBO mechanisms existed and were lost in OHLCV
translation." It supports a narrower, different claim — **most of v14.0's real-looking MBO signals were
killed by the old passive-limit-only execution doctrine and cost realism, not by any data-representation or
feature-design limitation** — and separately, **v15.0's own direct MBO-native re-check of the one plausible
reopening candidate reproduced an already-known negative result.**

## 2. What this correction implies for the actual case for MBO-native ML

The corrected picture changes which argument for MBO-native ML is actually available:

- **Weak, not well-supported by evidence**: "ML would recover signal that manual feature design or
  aggregation destroyed." The cases that actually failed on signal grounds (idea #15, #14/H22) failed on MBO
  data itself, un-aggregated — so aggregation isn't the diagnosed cause there, and the execution-killed cases
  (#7, #8, #12) didn't fail on signal grounds at all, so there's no "lost signal" for ML to recover in the
  first place — the signal was found; it just couldn't be captured with realistic passive fills.
- **Available, but different from what was asked**: the same rationale that justified Hypothesis ML1 for the
  OHLCV corpus — *"can a joint, multivariate model recover an interaction effect that mostly-univariate,
  individually-tested mechanisms could not see?"* — applies with at least equal force to MBO, since MBO's
  natural feature space (order-book depth across levels, queue dynamics, multiple concurrent event types) is
  considerably higher-dimensional than the sixteen mechanisms' mostly one-at-a-time treatment. This is a
  legitimate, precedented rationale — but it is a claim about **untested joint/interaction structure**, not
  about **information destroyed by aggregation or manual design**, and it should be evaluated and justified on
  those terms if pursued, not the terms originally offered.

## 3. A cheaper, more directly targeted alternative already sits unexploited in this project's own framework

RESEARCH_RULES.md §5 point 5 already names exactly this situation: *"any v14.0 finding that was rejected specifically
because of the old execution-method-only (passive-limit) or data-only (MBO-only) assumptions — not because
the underlying mechanism itself was falsified — is eligible for re-examination under the new, open
execution-method regime."* Idea #7's H7a and idea #1-refined ("trial 12," post-touch replenishment,
REPLICATED on the full 2020 discovery-day sample) are named, real, replicated directional findings that
failed *specifically* at the passive-fill-realizability gate — not because no signal existed.
**v15.0 removed the passive-limit-order-only doctrine** (RESEARCH_RULES.md §0.4) precisely so execution method could
be chosen by evidence. As far as this project's own record shows, **no session has yet re-tested either of
these two specific, already-identified, execution-killed MBO findings under a different, realistically-modeled
execution assumption** (e.g., a marketable/aggressive order instead of a purely passive resting limit) —
idea #1-refined's own Step 8 report explicitly names an aggressive entry as an untested "theoretical
alternative," not pursued at the time only because it would have contradicted v14.0's now-removed
entry-side doctrine.

**A further refinement, found while re-verifying this section for precision**: idea #7's own *directional*
sub-test (H7c — "does price actually revert more at round numbers," independent of fill mechanics) was left
**INCONCLUSIVE, not falsified**: directionally consistent on 3 of 4 tested days, but short of its own
pre-registered significance bar (needs 2 significant days, has 1). Unlike its three sibling flagged results
(idea #1-refined, idea #15, idea #14/H22), **H7c was never given the same nine-day corpus-extension
treatment** those three received in sessions 25–27 — an even cheaper, execution-method-agnostic step
available before any execution-method question for idea #7 needs to be reached at all.

This is a materially cheaper, more directly targeted next step than MBO-native ML, for three reasons: (1) it
requires no new modeling infrastructure — only a different, already-authorized execution-method assumption
applied to mechanisms whose *signal* is already established; (2) it is explicitly, already sanctioned by
RESEARCH_RULES.md's own re-scoping rule, rather than requiring a fresh 4-part major-change justification; (3) it
tests the actual, documented failure mode directly, rather than hoping a different modeling technique
incidentally routes around a problem that was never about modeling technique in the first place.

**This should be weighed as a real alternative or precursor, not dismissed in favor of the larger ML
undertaking by default.**

## 4. If MBO-native ML is still wanted: two genuinely different versions of the idea, not one

The request bundles two distinct undertakings with very different cost and justification profiles. Separating
them (the same discipline `PHASE5_ML2_AGGREGATION_EVALUATION_AND_PROPOSAL.md`'s Tier 1/Tier 2 split used) is
necessary before either could be pre-registered:

**Option A — joint/multivariate ML over MBO's existing, already-built hand-crafted features.**
`engine/features/` already contains substantial MBO-native tooling: `flow_persistence.py`,
`iceberg_absorption.py`, `net_drain.py`, `order_flow.py`, `passive_fill.py`, `queue_promotion.py`,
`thin_book_impact.py`, `markout.py`/`bar_markout.py` — most of v14.0's sixteen mechanisms' own feature
inputs. A Random Forest (or similar) fit jointly across these, directly paralleling ML1's OHLCV design, is
feasible with modest incremental engineering. **This tests §2's legitimate rationale (joint/interaction
effects) directly.** It does not test "manual feature design missed something," since the features themselves
are the same ones already hand-designed and individually tested.

**Option B — ML on a less-processed / raw MBO representation (sequence models, learned feature
extraction).** This is the version that would actually test the "manual feature design itself lost
information" premise. It requires substantial new infrastructure this project does not currently have, and
critically, **none of the seven books in this project's research corpus cover deep/sequence learning on raw
limit-order-book streams in any depth** — meaning this option currently has no grounding against RESEARCH_RULES.md
§0.5's "theory before statistics" requirement ("every feature or rule tested must trace to a stated,
falsifiable reason it might work, logged before results are seen... undirected feature mining across
arbitrary indicator libraries is exactly the failure mode" the corpus warns against most forcefully). Pursuing
Option B as currently scoped would itself be undirected relative to this project's own evidentiary standard,
not a disciplined extension of it.

**Option A is the defensible starting point if this direction is pursued at all. Option B needs its own,
separately justified case — ideally after new source material on the specific technique exists in the
corpus, not before.**

## 5. Real, concrete constraints on Option A, specific to ML (not to hand-designed rules)

- **The 2020 discovery/falsification-only rule (RESEARCH_RULES.md §0.8) is a genuine, sharper constraint for ML than
  it was for v14.0's rule-based tests.** "MBO corpus discipline is unchanged from v14.0 where it's still
  used: 2020 remains discovery/falsification-only, never calibration." An ML model with a hyperparameter grid
  (as ML1/ML2 both had) needs a legitimate calibration/validation split — but 2020 cannot serve that role,
  leaving only the five 2026 months (443 total MBO daily files currently on disk span this window) as
  calibration-eligible data. That is a materially thinner validation base than even ML1/ML2's already-tight
  1,084-event daily-bar sample, for a technique that typically needs more data to avoid overfitting, not
  less.
- **Effective sample size is a sharper problem at the event level than at the daily-bar level.** RESEARCH_RULES.md
  §0.5's "bets, not raw trade/bar count" discipline exists precisely because autocorrelated observations
  overstate evidence — and MBO events are far more serially dependent, over much shorter windows, than daily
  bars are. Raw MBO event counts (potentially millions per day) are not a proxy for independent information;
  without careful uniqueness/uniqueness-weighted-bootstrap treatment (the same AFML machinery ML1/ML2 already
  disclosed as deferred, not built), an MBO-native ML model risks a substantially overstated effective sample
  size relative to even ML1/ML2's own honestly-flagged simplification.
- **Variant budget**: 15 of 45 remain. A full MBO-native ML pre-registration, grid, and importance analysis
  would plausibly consume a comparable share to ML1+ML2's combined 16 trials — a material fraction of what's
  left, for a direction whose strongest available rationale (§2) is narrower than originally proposed.

## 6. Recommendation

**Not currently justified as the next step, but not closed either.**

**UPDATE (2026-08-03): step 1 below has been executed.** `reports/PHASE5_H7C_ROUND_NUMBER_REPLICATION_
RESULTS.md` extended H7c to the full nine-day set and found it **NOT SUPPORTED** — both pre-registered
confirmation legs fail (majority-negative-day share falls from 3/4 to 6/13; only 1 of 13 days, not the
required 2, shows significance at a majority of its own horizons). **Idea #7 is therefore removed from
consideration for an execution-method re-test** — its directional premise did not survive the same scrutiny
three sibling results were already put through. The plan below is updated accordingly.

1. ~~Extend H7c to nine more days~~ — **DONE, NOT SUPPORTED.** Idea #7 no longer a live candidate for step 2.
2. ~~Re-test idea #1-refined's entry-side economics under an aggressive-entry assumption, then build the
   exit-cost model~~ — **DONE, NOT SUPPORTED (decisively).** `reports/PHASE5_H1_AGGRESSIVE_ENTRY_COST_
   VIABILITY_RESULTS.md`'s entry-only comparison initially looked promising (5 of 7 days) but omitted
   spread-crossing cost entirely — a real error, found and corrected while building the exit-cost model:
   `reports/PHASE5_H1_FULL_ROUND_TRIP_COST_CORRECTION.md` adds realistic entry+exit spread-crossing cost on
   top of commission and finds only 1 of 7 days clears even the cheapest corrected total — converging with
   H16/Q28's original decisive rejection. **Both identified execution-killed MBO candidates (idea #7, idea
   #1-refined) have now been re-examined under the open execution regime and neither survives.** This
   cheaper-alternative path is exhausted.
3. **If that is exhausted or the owner wants ML specifically**: Option A (joint ML over MBO's *existing*
   hand-crafted features) is the defensible version — same rationale and methodology class as the
   already-precedented ML1, applied to a different, already-owned dataset (materially different dataset,
   condition 2). It would need its own full pre-registration, explicitly naming the calibration-split
   constraint (§5) and a plan for the effective-sample-size problem, before any data is touched.
4. **Option B (raw/representation-learning ML on MBO)** is not currently justified — no grounding exists yet
   in this project's own source-material standard, and it should not be pursued without new material or an
   independently strong reason first.

## 7. Decision point for the owner — RESOLVED

**§6.2's exit-cost model is now complete** (`reports/PHASE5_H1_FULL_ROUND_TRIP_COST_CORRECTION.md`) — both
identified cheaper-alternative candidates are closed out, NOT SUPPORTED. Option A was then evaluated on its
own merits, on the owner's explicit request, in `reports/MBO_NATIVE_ML_OPTION_A_FINAL_EVALUATION.md`:
**NOT JUSTIFIED** — the exact methodology already failed twice (ML1, ML2) with no stated interaction
mechanism for why MBO's feature space would behave differently, and this session's own new evidence (idea
#7/idea #1-refined) shows the dataset's actual bottleneck is execution/cost realism, which no modeling
technique addresses. **This whole document's evaluation is now closed in every branch**: Option A not
justified, Option B never justified, the cheaper execution-method alternative tried and exhausted (NOT
SUPPORTED). The full MBO-native ML direction does not clear this project's evidentiary bar as of this
session. Returning to the standing Post-Closure Evaluation state.
