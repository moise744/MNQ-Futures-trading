# Phase 5 — Hypothesis T: Mechanism Development + Pre-Registration
## Lunch-Effect Continuation (Quiet-Lunch-Conditioned Morning-to-Afternoon Trend Resumption), 2024 Validation-Block Test

**Status: mechanism developed and stated below; pre-registration fixed BEFORE any 2024 result is computed.**
Elevates the "lunch effect" candidate (`LUNCH_EFFECT_EVIDENCE_GATHERING.md`, disposition: "still open, not
closed") from Discovery-phase exploration to a genuine, fully-rigorous Phase 5 hypothesis with a fixed decision
rule — the first time this candidate receives a frozen, pre-registered formal test.

## 0. Why this candidate, honestly, including its own prior Discovery-phase results

`LUNCH_EFFECT_EVIDENCE_GATHERING.md` explored this claim across several constructions on the 2020-2023
development block, all disclosed and none promoted to a decision rule: a median-split test (quiet-lunch r=+0.066
p=0.174, volatile-lunch r=+0.006 p=0.916 — directionally consistent, not significant), an economic-significance
trading-rule check (+5.656pt/trade, p=0.083 — borderline), and a more statistically efficient continuous
interaction regression (`afternoon_ret ~ morning_ret + lunch_range_z + morning_ret × lunch_range_z`,
interaction coefficient −0.0743, block-bootstrap p=0.0828 — still short of significance, but with 3 of 4
individual years pointing the theory-consistent negative direction, per that document's own §3). None of this
was a formal decision — the document's own disposition states this explicitly ("No variant-budget cost...
remain Discovery-phase, no decision rule applied") and flags the candidate as "worth prioritizing for revisit"
rather than closed.

**This is not treated as strong enough evidence to declare an edge** — every construction fell short of
α=0.05 — **but it is also not treated as a clean null**, which is why this is a fresh formal test rather than
either a manufactured new hypothesis or a reopening of something closed (RESEARCH_RULES.md 0.22 does not apply: nothing
here was ever closed).

**A real methodological risk, addressed directly rather than ignored**: because several constructions of this
same claim were already run and their p-values already seen on the 2020-2023 development block, freezing a
formal decision rule and testing it on THAT SAME block now would carry real confirmation-bias/cherry-picking
risk (RESEARCH_RULES.md 0.7) — which of the several already-seen results would get promoted to "the" formal test is not
a decision that can honestly be made after the fact. **This pre-registration avoids that risk entirely by
testing on the 2024 validation block instead** — a sample this candidate, in any of its constructions, has
never been run against. This is a genuine out-of-sample confirmatory test of an already-fully-specified
construction, not a search for the best-looking result on already-seen data.

## 1. Mechanism (RESEARCH_RULES.md §0.6 — name the loser)

Lunch (~11:30–13:30 ET) is MNQ's thinnest-liquidity window (already established in the
`LIQUIDITY_CONDITIONED_BREAKOUT_EVIDENCE_GATHERING.md` candidate — volume dips ~45% from the open). A quiet
lunch (low range) reflects genuine consolidation of the morning's information, not a change of view — once
higher-liquidity afternoon flow returns, the morning trend is more likely to resume. A volatile/reversing lunch
instead suggests the morning trend was already breaking down before afternoon liquidity returns. This is a
well-documented practitioner/academic concept (QuantPedia's "Lunch Effect in the U.S. Stock Market Indices,"
also present in this project's own `video_transcripts/` reading notes per the original evidence-gathering
document).

**Named loser**: participants who treat a quiet lunch period as "nothing happening" and exit or fade the
morning's position during the low-liquidity window, missing the afternoon resumption that genuine consolidation
(as opposed to a real reversal) predicts — the counterparty to whoever holds through lunch and is compensated
for correctly reading a quiet midday as consolidation rather than exhaustion.

## 2. Mechanism-timeframe compatibility check (RESEARCH_RULES.md §0.16)

A session-structure mechanism (morning trend / lunch consolidation / afternoon resumption), naturally operating
at the intraday session-segment level — matching the "session dynamics" row of RESEARCH_RULES.md 0.16's illustrative
table (minutes to hours). Data: already-owned 1-minute continuous front-month OHLCV, no new data required.

## 3. Signal definition — fixed before any 2024 result is computed, identical to the already-run construction

**Data**: `engine.corpus.load_continuous_front_month`, 1-minute front-month continuous, roll-adjusted,
**2024-01-01 to 2024-12-31 only** (the declared validation block) — NOT the 2020-2023 development block any
prior exploration used, per Section 0's reasoning.

**Session segments** (America/New_York, DST-aware — identical convention to the original discovery script,
`scripts/lunch_effect_interaction_evidence_gathering.py`):
- Morning: 09:30–11:30 ET. `morning_ret = close(last morning bar) - close(first morning bar)`.
- Lunch: 11:30–13:30 ET. `lunch_range = high(max, lunch bars) - low(min, lunch bars)`.
- Afternoon: 13:30–16:00 ET. `afternoon_ret = close(last afternoon bar) - close(first afternoon bar)`.

Days missing any of the three segments are dropped (identical rule to the original script).

**Standardization**: `lunch_range_z = (lunch_range - mean(lunch_range)) / std(lunch_range)`, computed using
**only the 2024 sample's own mean/std** (a within-validation-period standardization convention — this
transforms the input variable's scale only, it does not fit or peek at any regression coefficient, so it
introduces no look-ahead into the actual test being run).

**Model, identical functional form to the already-run construction**:
`afternoon_ret ~ morning_ret + lunch_range_z + morning_ret × lunch_range_z` (OLS point estimate; significance
via block-bootstrap, block size = 5 trading days — identical to the original script, not re-chosen).

## 4. Decision rule, fixed in advance

**H_T (lunch-effect continuation) is supported if:**
The interaction coefficient (`morning_ret × lunch_range_z`) is **negative** (theory-consistent direction —
higher lunch range weakens the morning-to-afternoon continuation link) **and** statistically significant
(block-bootstrap, α=0.05, two-sided test, 5,000 resamples, seed=0).

**Not supported** if the interaction coefficient is not significant at α=0.05, **or** is significant but
wrong-signed (positive) — per the established sign-gating discipline this project applies throughout.

**No materiality floor is specified for this test** — unlike the point-estimate/mean-return hypotheses
elsewhere in this project, a regression interaction coefficient's "economic size" is not directly comparable to
a points-based materiality floor; if this hypothesis is supported, its economic significance (translated into
an actual trading rule's expected P&L, mirroring the original Discovery-phase "Check 3" trading-rule
construction) is a natural, disclosed follow-up question for Phase 6, not a precondition for this test's own
decision.

## 5. What would NOT count as a fair test

- Adjusting the session-boundary times, the block size, or the standardization convention after seeing the
  2024 result.
- Reverting to the 2020-2023 development block if the 2024 result is unfavorable.
- Treating a significant but wrong-signed result as anything other than not-supported.
- Using 2025 holdout data — 2024 validation block only.
- Cherry-picking among the median-split, trading-rule, or interaction-regression constructions after seeing
  which one looks best on 2024 — only the interaction-regression construction (Section 3) is tested, because
  it was the most statistically efficient and most recently refined construction already specified in Discovery,
  not because it happens to look best on new data (which has not yet been seen at the time this is written).

## 6. Variant budget

1 trial. Logged via `engine.variant_budget.log_trial` as `H_T_lunch_effect_continuation_2024_validation`,
bringing the genuine cumulative count to 44/45 once run (per `config/project_config.yaml`'s reconciled count —
**1 trial of budget remains after this one**).
