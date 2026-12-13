# Phase 5 — H1-Refined: Post-Touch Replenishment Character of a Touched Thick Level — Pre-Registration

**Written and committed before any number below is computed.** This is the outcome of the targeted re-read
recommended by `reports/PHASE4_PROJECT_LEVEL_ASSESSMENT.md` §5 (Option B): re-read the specific source
passages behind H1 (thin-book impact, Harris seed) and H22 (queue-promotion), since these are the places
this cycle's results *contradicted* a stated prediction rather than merely failing to confirm it.

## 1. What the re-read found

Two source documents were re-read in full: `books/first-hypothesis-book/MES-MNQ_Microstructure_Idea_Log_
and_Testing_Framework.md` (§10, H1: "thin depth → larger impact... *mod* confidence") and the currently-
authoritative `books/market microstructure in practice second edition/MNQ-MES_Microstructure_Testing_
Framework_TWO-BOOK_FINAL.md` (Group E, idea #1). The extracted original chapter-study transcript
(`books/first-hypothesis-book/Chapter1.doc`, read via Word COM extraction since the `Read` tool cannot parse
`.doc`) was also read in full — it is the genuine source seed for H1, not corrupted content.

**The load-bearing finding is in the two-book document's own idea #1 STRUCTURAL entry** (not previously
re-read carefully during the original H1 test's pre-registration or results write-up):

> *"on a large-tick book, book size (not spread) is the live liquidity gauge; small book size → more impact
> per unit, **and inventory-driven cancellation thins it further (a hit triggers providers to pull adjacent
> quotes)**."*

This is **two distinct mechanisms bundled into one hypothesis**, and `reports/PHASE5_H1_THIN_BOOK_IMPACT_
RESULTS.md` (session 18) tested only the first: static, pre-touch displayed depth at the touched level.
That test was cleanly REJECTED — on the most reliable day, *thick* levels showed *more* continuation-
favoring impact than thin ones, the opposite of the naive prediction.

**The second mechanism — that a touch triggers cancellation of adjacent/resting liquidity, which is what
actually amplifies impact — was never operationalized or tested.** It offers a direct, mechanism-grounded
explanation for the reversal: a nominally "thick" level (≥15 displayed) is not a monolith. Some thick
touches are followed by the level holding or replenishing (genuine resting commitment); others are followed
by net cancellation at that same level (the displayed size evaporates once it's been traded against — Harris's
own "inventory-driven cancellation" and consistent with the "free option written to the market" theme from
Chapter 1 itself: a passive order is happily left resting until someone informed trades against it, at which
point the poster's incentive is to pull related resting size, not add to it). **If this disaggregation
recovers the intuitive relationship — thick+held showing less impact, thick+pulled showing more — it
explains why the raw, undisaggregated "thick" bucket showed the reversed result: it was averaging two
opposite regimes together.**

This is also independently consistent with H22's general finding elsewhere in this cycle (idea #14,
CONDITIONALLY SUPPORTED): pulled/reset liquidity favors continuation, sticky/held liquidity favors reversion
— H22 was tested on the *newly-promoted* best queue after a full tick move; this test applies the same
fill/cancel accounting logic to the *touched* level itself, before any tick move has necessarily occurred.

## 2. What is tested

**H1-refined (a question with a directional prediction, not a re-run of the original H1):** among trades
that touch a **thick** level (≥15 resting contracts, the existing `thick_threshold` from
`reports/PHASE5_H1_THIN_BOOK_IMPACT_PREREGISTRATION.md`, unchanged), does the level's own subsequent
fill/cancel behavior over a fixed window predict the sign and magnitude of forward price impact —
specifically, do thick-and-subsequently-**pulled** touches show *more* continuation-favoring impact than
thick-and-subsequently-**held** touches?

**Falsifiable prediction:** `thick_pulled` mean forward markout > `thick_held` mean forward markout, at
multiple horizons, on a majority of usable days. If disaggregation recovers something closer to the
originally-expected relationship (`thick_held` impact ≤ the original undifferentiated `thin` result, or at
least clearly below `thick_pulled`), that would be read as **explaining** session 18's reversal, not merely
adding a new independent finding.

**What would falsify it:** no separation between `thick_held` and `thick_pulled` forward response (i.e., the
post-touch fill/cancel split carries no information beyond the original static-depth split), or `thick_held`
shows *more* impact than `thick_pulled` (the opposite of the prediction).

## 3. Method — reusing existing, validated tooling

**No new mechanism, no new statistical machinery.** This extends `engine/features/thin_book_impact.py::
ThinBookImpactClassifier` with an **opt-in** `post_touch_window_ns` parameter (default `None`, fully
backward-compatible — every existing caller/test is unaffected), following this cycle's established pattern
of additive, opt-in extensions (`round_increment`, `verification_threshold`, `sweep_gap_ns` in
`queue_promotion.py`).

When enabled, for every touch classified **thick** (the existing, unmodified classification logic — the
5/15 thresholds and 1-lot trade-size filter from session 18 are unchanged), the touched level's exact
`(side, price)` — already resolved via the paired FILL's `order_index` lookup, the same "don't trust a
trade/fill record's own price field" pattern already proven in this module and in `queue_promotion.py` — is
watched going forward for `post_touch_window_ns`. Fill and cancel volume at that exact level are accumulated
using **the identical accounting logic already validated in `QueuePromotionClassifier.on_before_mutation`**
(order's true resting location via `order_index`, not the mutation's own price field). At window end, the
touch is classified:

- **held**: `fill_volume > cancel_volume * sticky_ratio` (the level absorbed more than it shed — genuine
  resting commitment, or simply not touched further)
- **pulled**: `cancel_volume > fill_volume * sticky_ratio` (net cancellation — the displayed size evaporated)
- **ambiguous**: neither (including the common case of no further activity at all — reported separately,
  not folded into either bucket, matching `QueuePromotionClassifier`'s existing ambiguous handling)

`sticky_ratio = 1.0`, unchanged default from every prior use of this exact classification logic this cycle
(idea #14/H22, idea #11, idea #7). **`post_touch_window_ns = 2,000,000,000` (2s)** — the same window used
in every classification test this cycle (idea #14/H22, idea #7, idea #11, idea #3), chosen once and reused
throughout specifically so it is never tuned per-hypothesis.

Forward markout for `thick_held` / `thick_pulled` / `thick_ambiguous` is measured **from the original touch
instant** (not from window-end), using the exact same `MarkoutTracker` and aggressor-side sign convention
as the original `thin`/`thick` trackers — so the new sub-buckets' magnitudes are directly comparable to
session 18's original `thick` result, isolating exactly what the disaggregation adds.

## 4. Data and scope

Same four 2020 days used throughout this cycle, first 300,000 events each (discovery/falsification only,
RESEARCH_RULES.md 0.20). No 2026 data. Same `thin_threshold=5`, `thick_threshold=15`, `trade_size_filter=1` as
session 18 — this is a refinement of the thick cohort specifically, not a new sweep of thresholds.

## 5. What would NOT count as a fair test

- Tuning `post_touch_window_ns` or `sticky_ratio` after looking at results — both are fixed at values
  already used elsewhere this cycle, specifically to avoid this.
- Treating a positive result here as a validated, tradable strategy — this remains a Group E
  structural/conditioning diagnostic (idea #1's own stated status), not a standalone signal; it would still
  need its own Phase 5 Steps 8-12 (passive realizability, live-observability, single-slot, window, evaluation-
  rule) before being anywhere near Phase 8.
- Re-litigating session 18's original thin-vs-thick result — that result stands as REJECTED regardless of
  this test's outcome; this is a *narrower, different* question about the thick cohort's internal structure.
- Given the small `n_thick` counts already documented in session 18 (2, 5, 10, 84 across the four days),
  splitting `thick` further into `held`/`pulled`/`ambiguous` will produce very small per-bucket samples on
  most days. This is stated upfront, not discovered after the fact: **any day with a resulting sub-bucket
  n≤2 will be discounted, not treated as evidence, exactly matching the precedent already set for idea #4's
  and idea #1's own degenerate small-n handling.** Only 2020-01-02 (`n_thick=84`, the day session 18 itself
  flagged as "the most reliable") is likely to have enough thick touches to produce a trustworthy split; this
  is treated as a single reliable day at best, not four, and is reported as such rather than overstated.

## 6. Variant-budget bookkeeping

**This is a genuine new hypothesis test (not foundational methodology), directly derived from source
material's own previously-untested clause — it consumes one variant-budget slot: trial 12 of 18.**
