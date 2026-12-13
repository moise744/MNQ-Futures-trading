# Proposal: A Disciplined Multivariate/ML Approach to MNQ Research (Condition 3, Phase 5 Reopening)

**Status: PROPOSAL ONLY, awaiting owner review. Nothing in this document has been executed, no code has been
written against real data, and no variant-budget slot has been consumed.** This is a category-3 (knowledge
development) deliverable under the Post-Closure Evaluation Rule — a targeted application of already-read
material (AFML/MLAM), not random study — converting the standing, repeatedly-flagged "multivariate/ML is
untried, not ruled out" observation (`reports/PHASE5_PROGRAM_CLOSING_REPORT.md` §5, §8 condition 3) into a
concrete decision the owner can approve, amend, or decline. Building an ML pipeline is a major project
direction change (RESEARCH_RULES.md §5.7) and is **not** being started without explicit sign-off; this document is
that sign-off request, structured per RESEARCH_RULES.md's own required format for major direction changes.

## 1. What evidence motivates considering this

Twelve univariate, hand-built hypotheses (A–L) were tested individually against the 2020–2023 development
block; all failed the joint significance-and-materiality bar, and the aggregate PSR/DSR check confirmed even
the best of them isn't distinguishable from chance across fourteen looks (`reports/
PHASE5_AGGREGATE_DSR_ANALYSIS.md`). This is real evidence against *this idea-space tested one signal at a
time* — it is not evidence against the possibility that a **combination** of weak, individually-non-significant
signals could carry joint information a univariate test structurally cannot see (e.g., "momentum matters, but
only conditional on the volatility regime" — a genuine interaction effect, not detectable by testing momentum
alone and volatility alone as separate univariate hypotheses, which is what A–L collectively did).

## 2. Why the current approach (univariate rules) is insufficient to answer this specific question

By construction, every one of A–L tested exactly one signal's unconditional relationship with forward returns.
None tested whether a signal's efficacy is *conditional* on another variable's state, because that requires a
model with more than one input evaluated jointly — a categorically different question from "does momentum
alone predict returns," which is what was actually asked twelve times.

## 3. Why a disciplined multivariate approach could improve the probability of success — and why it might not

**Could help**: genuine regime-dependent effects (a documented, mainstream phenomenon in the literature — not
specific to any MNQ result found so far) are structurally invisible to univariate testing. A model that
jointly conditions on trend state and volatility regime, for instance, could in principle recover an effect
that neither variable shows in isolation.

**Might not help, stated honestly, not oversold**: this project's own dev-block sample (~1,000 daily bars)
is small for a multivariate model relative to typical ML-in-finance corpora; more model capacity generally
means more overfitting risk, not less, unless controlled very carefully; and the DSR analysis's finding —
that the search so far shows no signal even after correcting for multiple comparisons — does not become less
true just because the next attempt uses a different technique. **This proposal does not claim a multivariate
approach is likely to succeed. It claims the question is genuinely untested and has a plausible, literature-
grounded mechanism for why it could differ from what's already been tried** — which is what RESEARCH_RULES.md §0.5/§0.6
require before any test, not a probability estimate this document is not positioned to make honestly.

## 4. Concrete design, if approved — feature families chosen from theory, explicitly NOT from which of A–L looked closest to significant

**This is the single most important discipline point in this whole proposal.** Selecting features because a
prior univariate test on that exact concept had a smaller p-value would be textbook after-the-fact hypothesis
expansion (forbidden by this project's own standing rules). The families below are instead drawn from
standard, textbook ML-for-finance feature categories (AFML/MLAM discuss all five as canonical starting
categories, independent of any MNQ-specific result):

1. **Trend/momentum state** — returns over multiple lookback horizons (not one arbitrarily chosen window).
2. **Volatility regime** — realized volatility and range-based measures (ATR-style; note this reuses
   `engine/features/adx.py`'s and Hypothesis L's own ATR computation as *infrastructure*, not as a claim that
   ADX or ATR "worked" — they didn't, individually).
3. **Liquidity/spread state** — Corwin-Schultz-derived proxies (`engine/features/corwin_schultz.py`), already
   flagged in Phase 2 as not independently reliable at daily resolution but potentially useful as one input
   among several, not as a standalone signal.
4. **Calendar/seasonality state** — day-of-week, day-of-month, proximity to scheduled macro events — a
   standard AFML-discussed feature family, included despite H (turn-of-month) and F (pre-FOMC) both failing
   individually, precisely *because* this is a textbook category, not because either result was promising.
5. **Price-location-within-range** — where price sits relative to a recent high/low range — a standard
   market-structure feature family.

**An explicit, honest acknowledgment**: several of these families conceptually overlap with already-tested
univariate hypotheses (trend/D, volatility/L's ATR normalization, calendar/H and F). This is because trend,
volatility, and calendar effects are fundamental categories any reasonable model in this literature would
include as a starting point — the overlap is coincidental to both being reasonable choices, not evidence that
this proposal is secretly re-deriving features from A–L's results. If the owner is uncomfortable with this
overlap regardless, an alternative is to exclude any family conceptually adjacent to a tested hypothesis,
accepting a narrower starting feature set.

**Labeling**: triple-barrier (AFML Ch.3), volatility-scaled profit/stop barriers plus a maximum holding
period — genuinely new to this project (every univariate test used simple fixed-horizon forward markouts,
`engine/features/bar_markout.py`; triple-barrier is a materially different labeling methodology, satisfying
condition 2/3 of the reopening checklist on methodology grounds alone, independent of the multivariate
question).

**Validation**: purged/embargoed CV (`engine/features/purged_cv.py`, extended to handle triple-barrier's
label-horizon-dependent purge width) as primary; CPCV as the RESEARCH_RULES.md-mandated supplementary check
(never replacing the chronological walk-forward split, per RESEARCH_RULES.md §0.8 v15.2/v15.3). MDI/MDA/SFI feature
importance reported for whichever features the model actually uses (RESEARCH_RULES.md §0.5's feature-explanation
requirement applies to ML exactly as it does to hand-built rules). PBO via CSCV. PSR then DSR, using the
now-established methodology from `scripts/phase5_aggregate_dsr_analysis.py`, extended for a single model's
own internal hyperparameter search (this is explicitly required by RESEARCH_RULES.md §0.5: "purged/embargoed CV
covers hyperparameter search, not only final evaluation").

**Decision rule (must be fixed before any result is seen, exactly like every prior hypothesis)**: TBD at
pre-registration time if this proposal is approved — not specified here, since specifying it now, before
owner approval of the broader direction, would be premature.

## 5. Cost and complexity this would introduce, stated honestly

- New engineering: a feature pipeline (labeled feature/label alignment across the five families), a triple-
  barrier labeler (does not exist in this project yet), MDI/MDA/SFI computation, CSCV/PBO computation, an
  ONC-based effective-trial-count refinement for DSR (flagged as a deferred gap since the aggregate DSR
  analysis — this would be the first genuine use case that actually needs it).
- Real overfitting risk, larger than any single univariate test carried, requiring correspondingly more
  rigorous discipline, not less.
- Real time cost: this is a multi-session undertaking, not a single pre-registration-and-run cycle like
  Hypotheses A–L.
- Variant-budget consumption: hyperparameter search itself consumes trials under RESEARCH_RULES.md §0.5 (v15.2) —
  this would need its own, likely larger, sub-budget declared explicitly before starting, not folded silently
  into the existing 45-trial ceiling (31 remaining) without an explicit accounting decision.

## 6. What this proposal is NOT asking for

Not a request to start building immediately. Not a claim this will succeed. Not a reason to lower this
project's validation standards — every requirement in RESEARCH_RULES.md §0.5/§0.6/§0.7 applies to this exactly as it
applied to A–L. If declined, Phase 5 remains closed exactly as `PHASE5_PROGRAM_CLOSING_REPORT.md` describes,
and this document stands as the record that condition 3 (materially different methodology) was seriously
considered, not ignored.

## 7. Recommendation

Present this to the owner as a genuine decision point, not a default next step. If approved, the next session
would need to: (a) declare a sub-budget for the hyperparameter search explicitly, (b) write a full
pre-registration (feature list frozen, labeling parameters frozen, CV design frozen, decision rule frozen)
before touching any 2020–2023 data with this methodology, exactly as every prior hypothesis required. If
declined or deferred, no further action is needed — Phase 5 stays closed under its existing terms.
