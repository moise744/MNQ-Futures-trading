# FX & XAU/USD Track — Cross-Pair Phase 5 — Hypothesis T Pre-Registration: FOMC Decision-vs-Minutes, Pooled 3-Pair Meta-Analysis

**Track:** FX & XAU/USD, cross-pair test spanning **USD/JPY, EUR/USD, GBP/USD**. **Phase:** 5, logged as USD/JPY
trial 20 of the declared 40 (§5 explains why this trial is charged to USD/JPY's own ledger despite being a
cross-pair test). **Status:** FROZEN before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and mechanism — combining already-closed, independent evidence, not new raw data collection

Three individually pre-registered and closed hypotheses (USD/JPY-S, EUR/USD-M, GBP/USD-M) all tested the
identical FOMC decision-vs-minutes magnitude claim on three structurally different pairs, all correctly signed
on both blocks, none individually reaching significance:

| Pair | Dev p (one-tailed) | Dev n (decision) | Validation p | Validation n |
|---|---|---|---|---|
| USD/JPY (S) | 0.0916 | 87 | 0.1620 | 24 |
| EUR/USD (M) | 0.1248 | 87 | 0.3400 | 24 |
| GBP/USD (M) | 0.0668 | 85 | 0.3076 | 24 |

**This hypothesis does not collect any new price data or re-run any of the three closed hypotheses** — it
combines their own already-computed, already-reported p-values via a standard meta-analytic technique
(**Stouffer's weighted Z-score method**), the methodologically correct way to combine evidence from multiple
independent samples testing the identical directional hypothesis, without literally pooling heterogeneous raw
magnitude data across three differently-scaled currency pairs (which would risk conflating each pair's own
distinct volatility regime). This is a genuinely distinct statistical design from the three individual
per-pair tests (RESEARCH_RULES.md 0.19 — a new hypothesis variant, logged as its own trial, not a free re-interpretation
of the three already-closed results) and is explicitly named as the well-motivated next step in GBP/USD
Hypothesis M's own results.

**Mechanism**: unchanged from the three individual hypotheses — a genuine policy decision carries new
information; deliberation about an already-known decision (the minutes) carries comparatively less.

**Sign, stated in advance**: **positive** — the combined, pooled evidence across all three pairs shows FOMC
decision days reacting more than their own corresponding minutes-release days.

## 2. Construction — frozen, a meta-analysis of already-closed results, not a new raw-data test

For each block (dev, validation), convert each pair's own already-reported one-tailed p-value `p_i` to a
z-score via `z_i = Φ⁻¹(1 − p_i)` (the standard normal inverse CDF). Combine via Stouffer's method, weighted by
each pair's own qualifying-event sample size (`w_i = √n_i`, the standard Stouffer weighting):

```
Z_combined = Σ(w_i × z_i) / √(Σ w_i²)
p_combined = 1 − Φ(Z_combined)
```

Applied separately to the development block (3 pairs' own dev results) and the validation block (3 pairs' own
validation results) — mirroring this track's own two-gate structure exactly, but at the meta-analytic level.

## 3. Decision rule

Gate 1 (dev block, pooled): `p_combined < 0.05` (all three individual dev-block point estimates are already
confirmed correctly signed, so no separate sign check is needed — Stouffer's method as constructed here already
assumes concordant direction). Gate 2 (validation block, pooled): same method, computed and reported regardless
of Gate 1's outcome for transparency, decisive only if Gate 1 first passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level (RESEARCH_RULES.md 0.2 — a magnitude finding only, NOT directional; and,
  per the three underlying hypotheses' own individual disclosures, would still rest on the computed-not-
  individually-verified minutes-date construction, RESEARCH_RULES.md 0.18).

## 4. What this hypothesis does not itself change

**This meta-analysis, regardless of its own outcome, does not reopen or change any of the three underlying
per-pair hypotheses' own frozen NOT SUPPORTED dispositions** (RESEARCH_RULES.md 0.7/0.20) — USD/JPY-S, EUR/USD-M, and
GBP/USD-M each remain individually NOT SUPPORTED on their own terms regardless of what this combined test shows.
A SUPPORTED result here would be reported as **new, additional evidence of a cross-pair-general effect**,
distinct from and not retroactively applied to the three individual pair-level claims.

## 5. Variant-budget logging — a disclosed cross-pair exception to the never-pooled-budget rule

RESEARCH_RULES.md 0.24 pt.8 states variant budgets are never pooled across pairs — that rule governs each pair's own
budget *ledger*, and remains fully intact here (this trial does not draw from EUR/USD's or GBP/USD's own
budgets, and does not touch their own remaining-trial counts). This specific trial, being genuinely cross-pair
in its own statistical design (a meta-analysis of three pairs' own results, not a test conducted "on" any
single pair's own price data), is logged against **USD/JPY's own ledger only**, as the originating/anchor pair
for this family (Hypothesis S was this family's own first leg) — a disclosed convention for this specific case,
not a general precedent for future cross-pair meta-analyses, which should each state their own logging
convention explicitly.

`hypothesis_id="FXGOLD_CROSSPAIR_T_fomc_decision_vs_minutes_meta_analysis"`, phase 5, trial 20 of USD/JPY's own
declared 40. Logged via `engine/fxgold_usdjpy_variant_budget.py`.

## 6. What this pre-registration explicitly does not claim

Raw edge only (0.2), a magnitude/volatility-impact finding, NOT directional. Not a claim that pooling raw
magnitude data across three differently-scaled pairs would produce the identical result — that would be a
materially different, methodologically weaker design, deliberately not used here. The minutes-release dates
remain a **computed approximation** (RESEARCH_RULES.md 0.18, per each underlying hypothesis's own §6 disclosure) —
unaffected by this meta-analytic combination.
