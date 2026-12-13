# Phase 5 — Idea #7, Sub-test H7c: Round-Number Forward Price Response — Pre-Registration

**Written and committed before any of the numbers below are computed or inspected.** This is the
deliberately-deferred third leg of idea #7, flagged explicitly in
`reports/PHASE5_H7_ROUND_NUMBER_RESULTS.md` ("What this does NOT establish") as the natural next test,
withheld from that session specifically to avoid running it only after seeing H7a/H7b and picking whichever
framing looked best. Same mechanism slot, same variant-budget trial (idea #7 = **trial 3 of 18** —
`reports/PHASE2_SPLIT_AND_BUDGET.md` §4 treats H7a/H7b/H7c as sub-trials of one mechanism's internal
development, not three separate holdout-eligible slots).

## 1. What H7a/H7b already established, and what they did NOT

- **H7a (VALIDATED):** round-number price levels attract a larger resting queue at the instant they become
  best price than non-round levels — clean, significant, on all 4 days tested.
- **H7b (INCONCLUSIVE, underpowered):** whether that larger queue is more likely to be classified "sticky"
  (fills dominate cancels within a 2s window) is not established — the sticky/pulled/ambiguous taxonomy has
  a <1% base rate, leaving too little power to detect a real H7b effect if one exists.
- **Neither H7a nor H7b is a test of price behavior.** They describe the queue at the level, not what price
  subsequently does. Idea #7's actual tradable claim — a round number is a "battleground" that price
  resists — is a statement about **forward price response**, not queue size or the fill/cancel attribution
  used by the sticky/pulled taxonomy. That is the gap this pre-registration closes.

## 2. Hypothesis (H7c)

**H7c:** Following a best-price promotion (RESEARCH_RULES.md 0.15/0.7 queue-promotion event, exactly as detected by
`engine/features/queue_promotion.py::QueuePromotionClassifier`), promotions that land on a round-number
price (multiple of 10.0 index points, the same pre-registered convention as H7a/H7b) show a **more
reversionary (more negative)** forward price response than promotions landing on a non-round price, at one
or more of the horizons 100ms / 500ms / 1s / 5s / 30s.

Sign convention (unchanged from `queue_promotion.py`'s existing, already-tested convention): **positive =
continuation** (price kept moving the same direction the promotion just moved), **negative = reversion**
(price moved back toward the pre-promotion level). This convention is reused exactly as-is — no new sign
logic is introduced for this test, which is deliberate: it is the same convention already regression-tested
in `tests/test_queue_promotion.py::test_forward_response_sign_convention_continuation_vs_reversion`.

**Critically, this is measured independent of the sticky/pulled/ambiguous classification.** Every promotion
gets tagged only by whether its landing price is round or non-round, regardless of what its fill/cancel
attribution turns out to be. This is a deliberately different, non-overlapping partition of the same
promotion events already being tracked — orthogonal to H7b, not a re-slicing of it. (A further slicing by
*both* roundness and stickiness together — e.g. "round AND sticky" vs "round AND pulled" — is explicitly
**not** part of this pre-registration; it would be a four-way split with even less power than H7b already
has, and is flagged as a possible future test only if H7c itself is significant and well-powered enough to
support it.)

## 3. Mechanism rationale — why this is the right next test, not fishing

The round-number-as-battleground story (hypothesis register idea #7) predicts that price behaves
differently around round numbers *because* of what happens at them, not merely that queues there look
bigger. H7a confirmed the precondition (bigger queues exist); H7c tests the actual consequence the
mechanism requires (price responds differently). If H7c is negative — no reversion difference — then idea
#7 reduces to "round numbers attract quote clustering" (an order-book cosmetic fact, closer to idea #10's
already-downgraded "real but not tradable" pattern) rather than a genuine price-behavior edge. If H7c is
positive, idea #7 graduates from queue-cosmetic to a real, still-unattributed (since H7b couldn't pin down
the mechanism) price-behavior finding worth further, more targeted investigation.

## 4. Falsification criteria — stated before looking

- **Confirms:** round-number promotions show a more negative (reversionary) mean forward response than
  non-round at a majority of the tested horizons, on a majority of the 4 days, with at least one horizon
  passing block-bootstrap significance (p < 0.05) on at least 2 of 4 days in the predicted direction. This
  bar is set deliberately lower than H7a's "all 4 days, every horizon" because H7c is a harder, noisier
  measurement (price response, not queue size) — matching the standard already applied to idea #14/H22
  (2 of 4 days significant, direction-consistent, was read as "real but power-limited," not as a full
  validation) rather than inventing a new, more lenient bar just for this test.
- **Actively falsifies (not just fails to confirm):** round-number promotions show *more* continuation
  (more positive response) than non-round on a majority of days/horizons — the opposite of the
  battleground story, which would be a genuine, reportable contradiction, not a null result.
- **Null / underpowered:** no consistent sign, no significance anywhere, inconsistent across days — read
  as "not established," parallel to how H7b was read, and not overstated as a rejection given the same
  base-rate concerns that hit H7b (round-number promotions are a small subset of all promotions: 422-1,463
  per day out of tens of thousands, per the H7a data already collected).

## 5. Method — reusing existing infrastructure, minimal extension

- **Data:** same four 2020 days as H7a/H7b (2020-01-02, 2020-03-13, 2020-06-15, 2020-03-20), first 300,000
  events each — discovery/falsification only (RESEARCH_RULES.md 0.20). No 2026 data.
- **Detection:** unchanged `QueuePromotionClassifier` promotion detection and 2s classification window
  (kept identical to H7a/H7b/H22 for comparability, not re-tuned for this test).
- **Extension required:** `QueuePromotionClassifier` currently routes every classified promotion's forward
  response into exactly one of three `MarkoutTracker` buckets (`sticky`/`pulled`/`ambiguous`). This test
  needs a second, orthogonal partition (`round`/`nonround`) fed the *same* `record_fill` call with the
  *same* `tp.direction` sign convention. Implemented as an **optional** `round_increment` constructor
  parameter — when `None` (the default), behavior is byte-identical to every existing caller (H7a/H7b's
  script, idea #14/H22's tests); when set, two additional `MarkoutTracker`s (`self.round`, `self.nonround`)
  are populated alongside the existing three, using the classifier's own `is_round_number()` (already
  present, already tested) against `tp.price`. No duplicate promotion-detection logic, no new class.
- **Horizons:** `MarkoutTracker`'s existing `DEFAULT_HORIZONS_NS` (100ms/500ms/1s/5s/30s) — the same set
  used everywhere else in this project, not hand-picked for this test.
- **Significance:** `engine/features/significance.py::block_bootstrap_difference`, same `block_size=15`,
  `n_bootstrap=2000` as H7a/H7b, applied per-horizon to (round mean-response) vs. (non-round mean-response).
- **Right-censoring:** per RESEARCH_RULES.md's effective-sample-size discipline, `count_by_horizon` is reported
  alongside every mean — the 30s horizon on later promotions in a 300k-event-bounded replay window may not
  resolve, and any horizon with a materially reduced count is flagged, not silently trusted equally to
  100ms.

## 6. What would NOT count as a fair test of H7c

- Slicing further by classification (round+sticky vs. round+pulled) after seeing the aggregate H7c result
  and picking whichever cut looks cleanest — that is exactly the after-the-fact test-shopping this
  pre-registration exists to prevent, and is explicitly deferred (§2).
- Changing the round-number increment (10.0) after seeing a null result at that increment, to search for a
  convention that "works" — other increments (25, 50, 100) are out of scope here and would each need their
  own fresh pre-registration if pursued later.
- Using 2026 data to "check" or extend the sample — forbidden under RESEARCH_RULES.md 0.20 regardless of outcome.
- Treating a significant result here as a tradable strategy — this remains a signal-level diagnostic
  (RESEARCH_RULES.md 0.16); no fill probability, queue position at entry, execution cost, or window constraint is
  applied at this stage.

## 7. Variant-budget bookkeeping

This is a sub-trial of idea #7 (mechanism slot, trial 3 of 18 — unchanged), not a new mechanism and not a
new slot consumed. Cumulative trial count remains **3 of 18** after this test runs, exactly as it was after
H7a/H7b.
