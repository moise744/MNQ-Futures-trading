# Phase 5 — Hypothesis EE Results: FOMC Statement Sentiment → 30-Minute Reaction — FALSIFIED

**Result: NOT SUPPORTED.** Executed exactly as pre-registered in `reports/PHASE5_HYPOTHESIS_EE_PREREGISTRATION.md`
— the lexicon, window boundaries, and decision rule were all committed to disk before the statement text was
even fully fetched. No definition was changed after seeing output. Full console output and script:
`scripts/phase5_hypothesis_ee_fomc_sentiment.py`. Statement data: `data/external_macro/fomc_statements_2020_2023.jsonl`
(34 verbatim statements, 31 scheduled + 3 unscheduled 2020 emergency announcements, fetched via direct `curl`
against federalreserve.gov, cross-validated against an independently-sourced 31-date scheduled-meeting list
already used elsewhere in this project for Hypotheses F and V — exact match).

## 1. What was tested

29 scheduled FOMC meetings with a non-zero net hawkish/dovish lexicon score (2 of 31 scored exactly zero,
excluded from the primary test per the frozen rule). Primary test: does `sign(-sentiment) × reaction`
(a "go long on net-dovish, short on net-hawkish" rule's own realized point return, measured over MNQ's
14:00-14:30 ET statement-to-press-conference window) average significantly positive?

## 2. Result

**Not significant, though correctly signed and material.** n=29, mean **+23.21 pts**, p=**0.1240**, 95% CI
**[−6.71, +51.51]** — the interval leans positive but still comfortably includes zero.

**Decision, applied exactly per the frozen rule: NOT SUPPORTED** (p=0.1240 ≥ 0.05).

## 3. Interpretation

**A genuine face-validity check on the lexicon itself, worth reporting even though it isn't part of the frozen
decision rule**: the per-meeting sentiment scores track real, known Fed history sensibly — every 2020-2021
statement (the ultra-accommodative, nearly the entire zero-rate/QE era) scores net-dovish, and the score flips
to net-hawkish starting exactly at the 2022-03-16 meeting, the first hike of the 2022 tightening cycle, and
stays predominantly hawkish through 2023. This is a meaningful sanity check that the frozen lexicon is
measuring something real about the statements' own language, not just noise — the construction has good face
validity even though the statistical test built on top of it didn't reach significance at this sample size.

**Established fact**: at n=29, this specific test does not distinguish the predicted relationship from chance.
Individual meetings show both clean hits (2022-03-16, the most hawkish reading in the sample, reaction −210.0pt
— the single largest magnitude in either direction, in the predicted direction) and clean misses (2022-11-02,
a hawkish reading, reaction +184.75pt — the opposite direction) — a genuinely mixed picture, not one dominated
by a handful of outliers in one direction.

**What this does and does not mean**: this does not mean statement language carries no market-relevant
information (Hypothesis V's own SUPPORTED-descriptive finding already shows the market treats the 14:00 ET
release as informationally significant via a realized-volatility lens) — it means this specific simple,
frozen, unweighted keyword-count lexicon does not translate into a directionally predictive signal within this
particular 30-minute window at n=29. A more sophisticated sentiment-scoring approach (weighted terms, sentence-
level context, a genuine NLP model rather than keyword counting) might behave differently, but that would be a
materially different construction requiring its own separate pre-registration, not a post-hoc refinement of
this one.

## 4. Disposition

**Closed as falsified under its own frozen rule (RESEARCH_RULES.md 0.17 Category A)**, correctly-signed-but-inconclusive
rather than wrong-signed — the third such result this continuation (after H_CC and H_DD), a pattern worth
naming: this corpus's remaining untested MNQ mechanism space, at this point in the project's history, appears
populated more by plausible-but-underpowered effects than by either strong undiscovered edges or clean nulls.
Not queued for a lexicon refinement or window adjustment without independent new justification (RESEARCH_RULES.md 0.21).

## 5. Variant budget

Trial logged: `hypothesis_id="H_EE_fomc_statement_sentiment"`, trial_id 58, phase 5. Genuine MNQ trial count now
**55 of 75, 20 remaining.**
