# Phase 5 — Idea #1 (Thin-Book Impact Amplification) — Results

Pre-registration: `reports/PHASE5_H1_THIN_BOOK_IMPACT_PREREGISTRATION.md`, written and committed before
any number below was computed. Tooling: `engine/features/thin_book_impact.py::ThinBookImpactClassifier`
(new, purpose-built). Run via `scripts/test_h1_thin_book_impact.py`. Same four 2020 days used throughout
this cycle, `thin_threshold<=5`, `thick_threshold>=15`, `trade_size_filter=1`, first 300,000 events each
(discovery/falsification only, RESEARCH_RULES.md 0.20).

## A real implementation bug found and fixed before any result was computed

The first run of this test produced **zero** classified observations on every single day, despite 1-lot
trades being the single most common trade size in this corpus (60.7% of all TRADE records on 2020-01-02,
confirmed by direct measurement). Investigating (the same "does this suspicious number have an
explanation" discipline this project applies throughout) found a real bug: the original implementation
looked up the touched level's depth via `book.bids.get(trade.price)`, trusting the TRADE record's own
`price` field as a dict key. **A direct check (40 sampled 1-lot trades on 2020-01-02) found 40/40 misses**,
off by 0.25–0.75 index points from any level actually resting in the reconstructed book — the same
"implied-matching, don't trust a trade/fill record's own price field" lesson already documented for FILL
records (`reports/PHASE2_BOOK_AND_QUEUE_VALIDATION.md`) and used throughout
`engine/features/queue_promotion.py`, newly surfaced here because this is the first tool this cycle to use
a raw price field as a *book dict key* rather than only as a markout reference price. **Fixed** to resolve
the touched level via the paired FILL's `order_index` entry — the same, already-proven pattern — with a
new regression test (`test_depth_resolved_via_order_index_even_when_trade_price_differs_from_resting_price`)
locking in the fix. This is reported transparently per RESEARCH_RULES.md's own review requirement; no pre-registered
hypothesis, threshold, or method was changed — only a genuine data-fidelity defect was corrected before any
real result existed to be influenced by it.

## Results (after the fix)

Sign convention: `diff = mean(thin) − mean(thick)`; **H1's prediction is positive** (thin book should show
larger, more continuation-favoring impact than thick book).

| Day | n_thin / n_thick | 100ms diff (p) | 500ms diff (p) | 1s diff (p) | 5s diff (p) | 30s diff (p) |
|---|---|---|---|---|---|---|
| 2020-01-02 | 3,954 / **84** | −0.138 (0.000) **SIG, wrong** | −0.103 (0.006) **SIG, wrong** | −0.120 (0.002) **SIG, wrong** | −0.101 (0.395) ns | −0.191 (0.268) ns |
| 2020-03-13 | 12,663 / **10** | −2.00 (0.000) **SIG, wrong** | −2.93 (0.000) **SIG, wrong** | −3.20 (0.000) **SIG, wrong** | −3.77 (0.000) **SIG, wrong** | −9.50 (0.000) **SIG, wrong** |
| 2020-06-15 | 6,710 / **2** | −0.016 (0.003) SIG | −0.145 (0.000) SIG | −0.267 (0.000) SIG | +0.291 (0.000) SIG | +1.823 (0.000) SIG |
| 2020-03-20 | 11,969 / **5** | −0.156 (0.000) **SIG, wrong** | +0.058 (0.000) SIG, right | +0.818 (0.000) SIG, right | +1.432 (0.000) SIG, right | +5.480 (0.000) SIG, right |

**The dominant, unplanned-for pattern in this data is the extreme class imbalance: `n_thick` is a tiny
fraction of `n_thin` on every day (84, 10, 2, 5 vs. 3,954–12,663).** Genuinely thick (≥15 contracts
displayed) best-level depth at the exact instant a 1-lot trade hits it is rare in this corpus — itself a
structural finding, discussed below.

## Reliability caveats, applied consistently with this cycle's established discipline

- **2020-06-15 (`n_thick=2`) is discounted, not treated as evidence**, exactly matching the precedent set
  for idea #4's degenerate `n=2` result (`reports/PHASE5_H4_ICEBERG_ABSORPTION_RESULTS.md`): the block
  bootstrap with 2 raw observations resamples from just those two points repeatedly, producing an
  artificially confident p-value that describes the arithmetic of 2 numbers, not real evidence.
- **2020-03-13 (`n_thick=10`) and 2020-03-20 (`n_thick=5`) carry a real but lesser reliability caveat**,
  comparable to idea #3's `n=12` treatment: non-degenerate, but the extreme magnitudes on both days
  (2020-03-13's diff reaches −9.5 at 30s; 2020-03-20's reaches +5.5) are exactly the signature of a
  small sample dominated by one or two outlier observations, not a stable, representative effect — plausible
  given how rare "thick" observations are (both days have `n_excluded_middle` far larger than `n_thick`:
  84 and 56 respectively), so a handful of thick trades landing near an already-unusual, high-volatility
  moment could easily produce swings this large without reflecting the general thin-vs-thick relationship.
- **2020-01-02 (`n_thick=84`) is the most reliable single day** — the only one with a thick sample large
  enough to trust at face value — and it is **clean, consistent, and significant in the wrong direction**
  at the three shortest horizons.

## Reading against the pre-registered criteria

**Excluding the discounted 2020-06-15, of the three usable days: two (2020-01-02, the most reliable;
2020-03-13) show the wrong direction on all 5 horizons, both with multiple significant results; the third
(2020-03-20) shows the *predicted* direction on 4 of 5 horizons but the *wrong* direction at exactly the
shortest, most mechanistically immediate horizon (100ms) — the one horizon a genuine "impact amplification"
story should show most cleanly.** This is a majority of usable days pointing the wrong direction (2 of 3),
including the single most trustworthy day, meeting the pre-registered falsification bar ("wrong direction
on a majority of days/horizons").

## Interpretation

**H1, as pre-registered, is REJECTED — and the class-imbalance finding is arguably the more useful result
of this test.** The naive "thin book → bigger impact" intuition is not supported; if anything, on the most
reliable day, a 1-lot trade landing on a *thick* level (≥15 resting contracts) was followed by *more*
persistent, continuation-favoring price movement than one landing on a thin level. A plausible (not
separately validated) mechanistic reading, consistent with two other findings already made this cycle: idea
#11's finding that large absorbed volume can indicate an aggressive, still-active metaorder rather than a
defensive wall (`reports/PHASE5_H11_VERIFIED_STICKINESS_RESULTS.md`), and idea #3's finding that
sweep-restricted (larger, more forceful) events behave differently from ordinary single-tick ones
(`reports/PHASE5_H3_SWEEP_DEPLETION_RESULTS.md`). **A thick level that a 1-lot trade nonetheless manages to
move price through may itself be a rarer, more informative event — selecting for moments of already-elevated
directional pressure — than a thin level being tapped, which happens constantly and mostly uneventfully.**
This is an interpretation, not a demonstrated mechanism.

**The rarity of genuinely thick single-touched-level depth is itself a structural finding worth carrying
forward**: on a corpus already characterized as "large-tick, deep top-of-book" by the source material, the
*exact level a 1-lot trade happens to touch* is thin far more often than thick — consistent with, and
adding texture to, idea #4's finding that dramatic, repeatedly-refreshing absorption is rare
(`reports/PHASE5_H4_ICEBERG_ABSORPTION_RESULTS.md`) and idea #11's finding that a bare volume-absorption
threshold conflates multiple mechanisms (`reports/PHASE5_H11_VERIFIED_STICKINESS_RESULTS.md`). Depth at
the touched level is evidently a skewed, thin-book-dominated distribution most of the time.

## What this does NOT establish

- 2020-only (RESEARCH_RULES.md 0.20); nothing here may calibrate a 2026 threshold.
- Idea #1 is explicitly structural/conditioning, not a standalone signal (§1 of the pre-registration) —
  this result says nothing about whether book depth is useful as an input to *other* mechanisms' expected
  impact, only that the simple, direct "thin implies bigger impact" reading is not supported as tested.
- The 1-lot size control and the 5/15 depth thresholds are one pre-registered convention; a ratio-based
  normalization or different thresholds were not tried and would each need separate pre-registration.
- Three of four days' thick samples are small enough (2, 5, 10) that this result should be read as
  suggestive of a real, if surprising, pattern rather than conclusively established — a larger-sample
  or full-year re-test would materially strengthen or weaken this reading.
- Signal-level diagnostic only (RESEARCH_RULES.md 0.16) — no fill probability, queue position at entry, execution
  cost, or window constraint applied.

## Classification

**H1: REJECTED**, per the pre-registered bar (majority of usable days, including the most reliable one,
wrong-direction). Reported alongside two genuinely useful secondary findings: (a) a real implementation bug
found and fixed before any result existed, reinforcing the value of investigating suspicious/degenerate
outputs rather than accepting them; and (b) the class-imbalance observation that thick best-level depth at
a touched price is structurally rare in this corpus, adding to a growing, cross-idea picture (#4, #11, #1)
that naive volume/depth thresholds tend to be far more restrictive on MNQ than intuition suggests.

## Multiple-comparisons / variant-budget note

**Cumulative trial count: 9 of 18 — the halfway point of the declared budget** (idea #18 = trial 1, idea
#14/H22 = trial 2, idea #7 [H7a/H7b/H7c] = trial 3, idea #11 = trial 4, idea #4 = trial 5, idea #13 = trial
6, idea #3 = trial 7, idea #15 = trial 8, idea #1 = trial 9).
