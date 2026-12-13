# Phase 5 — Idea #7, Sub-test H7c: Round-Number Forward Price Response — Results

Pre-registration: `reports/PHASE5_H7C_ROUND_NUMBER_FORWARD_RESPONSE_PREREGISTRATION.md`, written and
committed before any number below was computed. Tooling: `engine/features/queue_promotion.py::
QueuePromotionClassifier`, extended with the opt-in `round_increment` parameter (two additional
`MarkoutTracker`s, `round`/`nonround`, fed the same `tp.direction` sign convention as the existing
sticky/pulled/ambiguous buckets — unrelated to that classification). Run via
`scripts/test_h7c_round_number_response.py`. Same four 2020 days as H7a/H7b, same 2s classification
window, same `round_increment=10.0`, first 300,000 events each (discovery/falsification only, RESEARCH_RULES.md
0.20).

## Results

Sign convention (unchanged, regression-tested): **positive = continuation, negative = reversion**. The
reported quantity is `mean(round) - mean(nonround)`; a negative value means round-number promotions were
*more reversionary* than non-round ones, exactly what the battleground story predicts.

| Day | n round / non-round | 100ms/500ms/1s diff | p | 5s diff | p | 30s diff | p |
|---|---|---|---|---|---|---|---|
| 2020-01-02 | 422 / 25,526 | −0.034 | 0.238 ns | −0.044 | 0.110 ns | −0.046 | 0.251 ns |
| 2020-03-13 | 1,463 / 61,581 | **−0.178** | **0.015 SIG** | **−0.207** | **0.013 SIG** | −0.153 | 0.371 ns |
| 2020-06-15 | 747 / 32,430 | +0.008 | 0.997 ns | +0.037 | 0.721 ns | −0.308 | 0.111 ns |
| 2020-03-20 | 1,424 / 57,324 | −0.017 | 0.769 ns | −0.001 | 0.891 ns | −0.168 | 0.308 ns |

**A necessary caveat before reading this table as five independent tests per day: it isn't.** As already
documented in `reports/PHASE5_H22_QUEUE_PROMOTION_RESULTS.md`, `MarkoutTracker` resolves a horizon using
the mid-price at the *first* subsequent event on/after that threshold — on a large-tick, bid-ask-bounce-
dominated instrument like MNQ, top-of-book frequently doesn't move for well over a second, so 100ms/500ms/
1s collapse to numerically identical values (confirmed again here, to full float precision, on all four
days). **The effective number of independent horizon measurements per day is three** (collapsed-short,
5s, 30s), not five — this matters for how "majority of horizons" is read below, and inflating it to five
would overstate the evidence.

## Reading against the pre-registered falsification criteria

The pre-registration set the confirmation bar *before* any of the above was seen: **a more negative diff
at a majority of horizons on a majority of days, with at least one horizon significant on at least 2 of 4
days in the predicted direction.**

- **Direction, using the 3 independent horizons per day:** 2020-01-02 (3/3 negative), 2020-03-13 (3/3
  negative), 2020-03-20 (3/3 negative) — **3 of 4 days consistently negative across every independent
  horizon**, satisfying "majority of horizons on a majority of days." 2020-06-15 (the crash day) is the
  exception: 2 of 3 independent horizons positive, 1 negative — the only day pointing the wrong way.
- **Significance:** only **one day** (2020-03-13) reaches significance, at 2 of its 3 independent horizons
  (collapsed-short and 5s; 30s is not significant even there). **The pre-registered bar required at least
  2 of 4 days significant — this is not met.** One significant day, however clean, is not two.

**Verdict per the criteria written in advance: H7c neither confirms nor falsifies.** It does not clear the
confirmation bar (needs 2 significant days, has 1). It does not meet the falsification bar either (needs a
majority of days pointing the wrong way; only 1 of 4 does). This is the pre-registration's own "null /
underpowered" bucket, and it is reported as such rather than rounded up to either side.

## What is nonetheless worth recording, without over-claiming

- **2020-03-13 alone is a clean, strong, multi-horizon result**: −0.178 at the collapsed-short horizon
  (p=0.015) and −0.207 at 5s (p=0.013), both sizeable relative to the ~0.09–0.35 point scale of the
  non-round baseline itself. If this project were testing a single day, this would read as a real effect.
  It is exactly the discipline of pre-registering a multi-day bar that prevents reporting one good day as
  the finding — three other days do not replicate it at the same strength, and one (the crash day)
  point-estimates the opposite way.
- **The crash day (2020-06-15) is the one day that breaks the pattern**, and it does so unevenly — 2 of 3
  independent horizons slightly positive (near zero, wide CIs, nowhere close to significant), 1 (30s) has
  the single largest point estimate of the whole table (−0.308) but also its widest CI ([−0.730, +0.060])
  and is not significant. This is consistent with idea #14/H22's own finding
  (`reports/PHASE5_H22_QUEUE_PROMOTION_RESULTS.md`) that stress-day promotion dynamics behave differently
  and noisily from calm days — not a new finding here, but a second, independent corroboration of it from
  a completely different slice of the same promotion-detection machinery.
- **Sample sizes remain small and imbalanced** for the round-number group specifically (422–1,463
  promotions vs. 25,526–61,581 non-round, matching H7a/H7b exactly, since this reuses the identical
  promotion-detection and round/non-round partition) — consistent with H7a/H7b's own observation that this
  is a genuine power constraint of the mechanism (round-number promotions are rare) rather than a
  measurement artifact.

## Interpretation

**H7c is directionally suggestive but does not meet its own pre-registered bar for confirmation.** Three
of four days point the same way the battleground story predicts (more reversion at round numbers), and one
of those three reaches clean significance at two of three independent horizons — but the pre-registration
explicitly required two significant days, not one, precisely to guard against exactly this kind of "one
good day, three ambiguous ones" pattern being over-read. It is not rejected either: only one day points the
wrong way, and that day is the known-anomalous crash day already flagged elsewhere in this cycle as
behaving differently from calm-day dynamics.

**Idea #7's overall standing is unchanged by this test, and now has three independent pieces of evidence
pointing the same direction without any of them individually clearing a full validation bar:** H7a
(queue size) is cleanly validated; H7b (verified defense) is inconclusive/underpowered; H7c (forward price
response) is directionally consistent on 3 of 4 days but statistically short of its own pre-registered bar.
**The composite picture is "a real, structurally consistent phenomenon that this corpus and this
sample size cannot yet pin down with full statistical confidence at any single leg of it"** — which is a
different, more informative conclusion than any one sub-test read alone, and is consistent with (not a
contradiction of) idea #10's already-downgraded "real but not yet directly tradable" pattern.

## What this does NOT establish

- 2020-only (RESEARCH_RULES.md 0.20); nothing here may calibrate a 2026 threshold.
- The within-classification cross (round+sticky vs. round+pulled vs. non-round+sticky vs. non-round+pulled)
  remains explicitly out of scope, per the pre-registration's own §6 — deferred, not run.
- Only the 10.0-point round-number convention was tested; other conventions remain untested.
- Signal-level diagnostic only (RESEARCH_RULES.md 0.16) — no fill probability, queue position at entry, execution
  cost, or window constraint applied.
- **A 4-day sample cannot distinguish "the effect is real but this corpus slice is underpowered" from "the
  effect is not real and 2020-03-13 is a false positive."** Both readings remain live until a larger sample
  (more 2020 discovery days) is examined — flagged as the natural way to increase power on this specific
  sub-test if it is pursued further, rather than declaring victory or defeat on four days.

## Classification

**H7c: INCONCLUSIVE, directionally suggestive, does not meet its own pre-registered confirmation bar.**
Neither validated nor rejected by its own stated criteria. **Idea #7 overall: PARTIALLY VALIDATED,
unchanged from the H7a/H7b classification** — H7a (queue formation) VALIDATED; H7b (verified defense)
INCONCLUSIVE/underpowered; H7c (forward response) INCONCLUSIVE/directionally suggestive. The tradeable
mechanism (round numbers cause more reversion, reliably enough to trade) remains unconfirmed across all
three legs tested.

## Multiple-comparisons / variant-budget note

**Cumulative trial count: still 3 of 18** (idea #18 = trial 1, idea #14/H22 = trial 2, idea #7 = trial 3,
inclusive of H7a/H7b/H7c as sub-trials of the same mechanism slot per
`reports/PHASE2_SPLIT_AND_BUDGET.md` §4).
