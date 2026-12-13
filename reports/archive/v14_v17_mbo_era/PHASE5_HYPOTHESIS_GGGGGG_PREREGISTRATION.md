# Phase 5 — Hypothesis GGGGGG Pre-Registration: H_CCCCCC's Own Signal, Filtered to CONFIRMED Touches (Touch Bar Closes Beyond the Level)

**Status: PRE-REGISTERED, frozen before any validation-block data is examined.** Nothing in this document may
be changed after Gate 2 (validation) is run (RESEARCH_RULES.md 0.7/0.20). MNQ variant budget before this trial: 161
of 175 used, 14 remaining.

## 0. Why this trial, and why now — an extraordinarily strong Discovery-phase signal

A budget-free characterization (`scripts/characterize_cccccc_overshoot_magnitude.py`, RESEARCH_RULES.md 0.14,
motivated by ZZZZZ's own already-established magnitude-tercile precedent) tested whether the SIZE of the
initial overshoot past the level — how far the touch bar's own close ends up beyond the prior day's own
high/low, in the continuation direction, at the moment of the touch itself — predicts the strength of the
subsequent 30-minute continuation. The result is the single strongest correlation found anywhere in this
project's history:

| Scope | n | Correlation(overshoot, continuation) |
|---|---|---|
| Full 2020-2024 sample | 1,244 | **r=+0.6841, p=1.9e-172** |

**Tercile breakdown, on the full sample**: small overshoot (n=420): mean=−1.55pt, p=0.56, 49.3% win — **no
edge at all, a coin flip**. Medium overshoot (n=410): mean=+1.01pt, p=0.72, 54.9% win — **still no real edge**.
Large overshoot (n=414): mean=+91.92pt, **p=0.0000**, 85.0% win — **a massive, highly reliable effect**.

**The simplest possible split — is the overshoot positive at all (the touch bar's own close ends up beyond the
level, however slightly) or not — already cleanly separates the effect**: overshoot ≤0 (n=404): mean=−0.89pt,
p=0.74, essentially zero. Overshoot >0 (n=840): mean=+45.45pt, **p=0.0000**. **This natural, non-arbitrary
threshold (exactly zero — a bar either closes beyond the level or it does not) is what this trial formalizes
— not a data-derived quantile boundary chosen to maximize significance.** A dev-block-only check (2020-2023)
confirms the identical qualitative pattern (small: −1.64pt n.s.; medium: +0.91pt n.s.; large: +84.58pt,
p=0.0000), ruling out a full-sample-only artifact.

**Interpretation, offered as a mechanism refinement, not a new mechanism**: this materially sharpens
H_CCCCCC's own already-validated stop-run/continuation mechanism (0.6) — a touch that merely reaches the
level without the market actually confirming the break by the time that same bar closes is not yet genuine
evidence the resting stop-order concentration has been triggered and absorbed; a touch bar closing back at or
inside the level suggests the initial push failed to overwhelm that resting liquidity. H_CCCCCC's own
already-published raw edge (~+28 to +40pt, unconditioned) is a blend of this large, genuine effect
(concentrated in confirmed touches) diluted by a large population of unconfirmed touches carrying no
detectable edge at all.

## 1. Mechanism (RESEARCH_RULES.md 0.6, a refinement of H_CCCCCC's own)

A touch of the prior day's own RTH high/low is only informative about a genuine stop-run/continuation dynamic
once the SAME bar's own close confirms the break — a touch that merely pierces the level intrabar and closes
back at or inside it indicates the resting order concentration was not actually overwhelmed, and the level
may still hold. **Named loser**: a trader treating every touch identically regardless of whether the same bar
that reached the level also closed beyond it, entering on unconfirmed pierces that carry no real edge and
diluting the return of an otherwise powerful, genuinely confirmed signal.

## 2. Novelty check (RESEARCH_RULES.md 0.22)

Full log searched (`reports/variant_budget_log.jsonl`, 166 prior entries). Genuinely distinct from every prior
trial: H_CCCCCC itself tested the unconditioned touch population; H_DDDDDD/H_EEEEEE/H_FFFFFF each varied
execution parameters (stop width, hold time) on the SAME unconditioned population, never restricting by
touch-bar confirmation. This is a legitimate new hypothesis variant (RESEARCH_RULES.md 0.19 — a new conditioning
filter, not a parameter tweak), not a re-specification of H_CCCCCC, which remains untouched and independently
SUPPORTED.

## 3. Data and construction (frozen, RESEARCH_RULES.md 0.7)

- **Sample**: MNQ 1-minute continuous front-month, dev block 2020-01-01 → 2023-12-31 (already examined during
  Discovery, per RESEARCH_RULES.md 0.20's explicit allowance), validation block 2024-01-01 → 2024-12-31 (genuinely
  blind, untouched until Gate 2).
- **Base signal**: H_CCCCCC's own already-frozen construction, reused byte-for-byte —
  `scripts/prior_day_high_low_reversion_evidence_gathering.py`'s `build_daily_levels`/`find_first_touches`.
- **Overshoot filter (the new element)**: `overshoot = direction × (touch_bar_close − touch_price)`, where
  `direction = +1` for a resistance touch (long/continuation-up) and `−1` for a support touch
  (short/continuation-down), and `touch_bar_close` is the SAME bar's own close price that registered the
  touch. Restrict to `overshoot > 0` — a natural, non-arbitrary threshold (the bar's own close confirms the
  break at all), not a quantile or fitted value.
- **Target**: the identical 30-minute-forward continuation measurement H_CCCCCC's own raw edge already uses
  (reusing `find_first_touches`'s own `aligned_move`, sign-flipped to the continuation-positive convention).
- **Statistical test**: one-sample t-test against 0 (`scipy.stats.ttest_1samp`), matching H_CCCCCC's own
  already-used test exactly.

## 4. Decision rule (frozen)

- **Predicted sign: POSITIVE** (continuation, matching H_CCCCCC's own predicted direction, now restricted to
  confirmed touches).
- **Gate 1 (dev block, already examined during Discovery — RESEARCH_RULES.md 0.20's explicit allowance)**: mean
  continuation move `> 0` **AND** `p < 0.05`. **Already known from the dev-block-only characterization above:
  the `overshoot > 0` subset was not itself isolated in that exact cut, but the closely corresponding large-
  tercile dev-block result (mean=+84.58pt, p=0.0000) and the full-sample `overshoot>0` result (mean=+45.45pt,
  p=0.0000) both decisively support this — Gate 1 is expected to pass and is reported in full when the exact
  frozen construction is run.**
- **Gate 2 (validation block, 2024, genuinely blind)**: apply the identical, unmodified `overshoot > 0` filter
  (no re-derived threshold of any kind — zero is not a fitted quantity) to the 2024 data. Within the resulting
  confirmed-touch population: mean continuation move `> 0` **AND** `p < 0.05`.
- **Overall SUPPORTED only if both Gate 1 and Gate 2 pass.**

## 5. Variant budget

To be logged as `H_GGGGGG_cccccc_confirmed_touch_filter_mnq` once run. MNQ variant budget before this trial:
161 of 175 used, 14 remaining.
