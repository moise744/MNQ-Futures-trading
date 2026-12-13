# Phase 5 — Idea #1 (Thin-Book Impact Amplification) — Pre-Registration

**Written and committed before any of the numbers below are computed or inspected.** Idea #15 closed
session 17 as null/inconclusive (`reports/PHASE5_H15_NET_DRAIN_RESULTS.md`), with idea #1 flagged as the
next candidate. This is **idea #1** — a new mechanism slot: **trial 9 of 18**
(`reports/PHASE2_SPLIT_AND_BUDGET.md`), and the first **Group E structural/conditioning** idea tested this
cycle (every prior test targeted a standalone directional or predictive mechanism).

## 1. What idea #1 is, and what kind of claim it makes

Source document (line 211): **"#1 — Thin-book impact amplification. STATUS: STRUCTURAL."** *"Measure
impact per unit aggressive volume conditional on book size (queue depth at best)... on a large-tick book,
book size (not spread) is the live liquidity gauge; small book size → more impact per unit, and
inventory-driven cancellation thins the book faster than raw consumption."* Expected: *"same aggressor
size → larger tick-step impact when book size is small."* Purpose: *"condition every other idea's expected
impact on current book size."*

**This is explicitly a structural/conditioning variable, not a standalone trading signal** (Group E,
already correctly described this way in `reports/PHASE1_RESCOPING_ADDENDUM_v14.md`) — it exists to inform
how other mechanisms' expected impact should be read, not to be traded directly. This pre-registration
tests the structural claim itself, on its own terms, as RESEARCH_RULES.md Phase 5 requires for any hypothesis
before it can be used to condition anything else.

## 2. Hypothesis (H1)

**Size control, chosen for cleanliness over a ratio:** rather than normalizing impact by trade size (a
ratio introduces its own noise, especially for small trades, and none of this project's existing tools —
`MarkoutTracker` included — carry a trade-size field to divide by after the fact), **this test restricts to
1-lot aggressor trades only** — the single cleanest, most common size control available, matching "same
aggressor size" in the source text exactly rather than approximating it with a ratio.

**Book depth at the touched level, captured causally, no look-ahead:** for each 1-lot TRADE, read the
touched level's `total_size` **immediately before** the paired FILL/CANCEL mutations that follow it in the
same canonical event are applied — legitimate and lossless because Databento's own event-boundary
convention places the TRADE record before its paired FILL/CANCEL records within one atomic event
(`engine/adapters/databento_pre.py`'s own docstring, verified empirically against this corpus: *"a TRADE
record... is immediately followed by one or more FILL/CANCEL records"*), so reading book state via the
same `on_before_mutation` hook pattern already used throughout this cycle, at the TRADE mutation itself,
correctly captures the pre-consumption depth.

**Thin/thick split, pre-specified, not tuned to any observed distribution:** `thin` = pre-trade
`total_size <= 5` contracts; `thick` = pre-trade `total_size >= 15` contracts; **excluded middle** (6-14) —
the same three-way split pattern already used for idea #4 (low-volume exclusion) and idea #3 (depth-2
exclusion), avoiding an arbitrary median split in favor of contrasting genuinely thin against genuinely
thick conditions.

**H1 (primary):** among 1-lot aggressor trades, the mean aggressor-signed forward price response
(`engine.features.regime.PriceResponseEstimator`'s existing convention: positive = price continues in the
aggressor's favor, i.e., impact persists) is **more positive** (larger, more continuation-like — a bigger
"tick step") for `thin`-book trades than for `thick`-book trades, at one or more of the horizons
100ms/500ms/1s/5s/30s.

## 3. Falsification criteria — stated before looking

Same bar shape used for every hypothesis this cycle:

- **Confirms:** thin-group markout more positive than thick-group on a majority of independent horizons,
  on a majority of the 4 days, with at least one horizon significant (block bootstrap, p<0.05) on at least
  2 of 4 days in the predicted direction.
- **Actively falsifies:** thin-group markout *less* positive (or more negative) than thick-group on a
  majority of days/horizons — the opposite of the prediction.
- **Null/underpowered:** no consistent sign, no significance anywhere, inconsistent across days.
- **Untestable:** if restricting to 1-lot trades leaves too few observations in either depth bucket on a
  given day (the recurring risk flagged since idea #4), reported honestly as such for that day rather than
  forced into a conclusion.

## 4. What would NOT count as a fair test

- Tuning the thin/thick thresholds after seeing a null result — both fixed now.
- Switching from the 1-lot size control to a ratio-based normalization after seeing a null result with
  1-lot trades — a different method would be a separately pre-registered trial.
- Using 2026 data — forbidden under RESEARCH_RULES.md 0.20 regardless of outcome.
- Treating a significant result as a tradable strategy — idea #1 is explicitly structural/conditioning
  (§1); even a confirmed result here informs how *other* mechanisms' impact should be read, not a
  standalone entry rule.

## 5. Method

- **Data:** same four 2020 days used throughout this cycle (2020-01-02, 2020-03-13, 2020-06-15,
  2020-03-20), first 300,000 events each — discovery/falsification only (RESEARCH_RULES.md 0.20). No 2026 data.
- **New code:** `engine/features/thin_book_impact.py::ThinBookImpactClassifier` — a small, purpose-built
  classifier reusing `MarkoutTracker` unchanged (two instances, `thin`/`thick`) and the identical
  aggressor-side convention already established in `engine.features.regime.PriceResponseEstimator`
  (`engine.features.order_flow.aggressor_side`) — not a reimplementation, a thin routing layer that adds
  only the pre-trade depth read and the size/depth filtering.
- **Significance:** `block_bootstrap_difference`, `block_size=15`, `n_bootstrap=2000` — unchanged from
  every prior test this cycle.
- **Right-censoring:** `count_by_horizon` reported alongside every mean.

## 6. Variant-budget bookkeeping

Idea #1 is a new mechanism slot: **trial 9 of 18** (idea #18 = trial 1, idea #14/H22 = trial 2, idea #7
[H7a/H7b/H7c] = trial 3, idea #11 = trial 4, idea #4 = trial 5, idea #13 = trial 6, idea #3 = trial 7,
idea #15 = trial 8, idea #1 = trial 9). **This reaches the halfway point of the 18-slot budget.**
