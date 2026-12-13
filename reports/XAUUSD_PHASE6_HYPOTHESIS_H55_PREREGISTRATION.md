# XAU/USD Phase 6 — Hypothesis H55 Pre-Registration: Does H2's Reversal Effect Concentrate When BOTH a Large Asian-Session Move AND Elevated Priced Gold-Volatility (GVZ) Are Present?

**Status: frozen before the formal decision rule is applied to the combined subset. Full Discovery-phase
exploration disclosed honestly below, per RESEARCH_RULES.md 0.20's explicit allowance for dev-block-only exploration
before formal pre-registration — nothing in this document was written after seeing the FORMAL decision rule's
own result.**

## 0. Honest disclosure of the exploratory process that led here (RESEARCH_RULES.md 0.7)

Motivated by the volatility-forecasting thread's own completion (H50–H54) and the still-open question of
whether the magnitude-forecasting predictors connect to anything directional, three things were checked
informally at the Discovery stage, in this order, before writing this pre-registration:

1. Split H2's own already-computed Asian→London session pairs (2008–2018, n=2,758 with a known prior GVZ
   reading) by GVZ alone (median split): high-GVZ half showed mean=+0.38pt, p=0.059 (a near-miss); low-GVZ
   half showed mean=+0.05pt, p=0.622 (essentially nothing) — directionally consistent with the mechanism
   (liquidity-artifact reversion should be more pronounced when overall priced volatility is elevated), but
   using a quick approximate cost figure, still well short of a cost hurdle.
2. Checked H14's own already-published large-move-only conditioning result for comparison (falsified under
   the cost gate, though mechanistically confirmatory — `reports/XAUUSD_PHASE6_HYPOTHESIS_H14...RESULTS.md`).
3. **Checked whether combining BOTH conditions (large |asian_return|, matching H14's own median-split
   convention exactly, AND high GVZ, matching item 1's own median-split convention exactly) concentrates the
   effect further**: n=797, mean=+0.6691pt, p=0.0240, against a quick approximate worst-case cost of ~0.81pt
   — closer to clearing cost than either single-variable conditioning, though using an approximate, not the
   formally-established, cost methodology.

**This combined condition is proposed as the formal hypothesis below not because it was the best-looking of
several arbitrary cuts, but because it represents a single, coherent, mechanism-motivated construct**: H2's
own stated mechanism (Section 2 of its pre-registration) is a liquidity-artifact overshoot-then-reversion
story — both "the specific Asian-session move was unusually large" (H14's own already-established proxy) and
"the market's own priced expectation of volatility was elevated" (GVZ, H50's own already-validated proxy) are
independent proxies for the SAME underlying construct (how much genuine liquidity-driven overshoot likely
occurred), not two unrelated filters combined merely because they happened to look good together. **This is
disclosed as Discovery-phase exploration, not as a blind a priori guess** — the formal test below applies
this project's own exact, already-established cost methodology (not the approximate one used above) to reach
a decisive, honestly-labeled conclusion.

## 1. Novelty check (RESEARCH_RULES.md 0.19/0.22)

Genuinely distinct from H14 (single-variable, move-size-only conditioning, already closed) per H14's own
explicitly-stated criterion for what would constitute a new hypothesis: "conditioning on a different variable
... would be a further new hypothesis." This adds a second variable (GVZ) rather than substituting one for
the other, and combines them jointly — a new, separately-logged variant, not a reopening of H14 or H2.

## 2. Construction — frozen, reuses H2's own already-computed session-pair data plus H50's own GVZ source

1. Reuse H2's own exact session-pairing logic and data (`scripts/xauusd_phase5_h2_session_relationship.py`'s
   `contiguous_blocks`, 2008–2018, n=2,869 raw pairs).
2. Join each pair's own prior-known GVZ value: the most recent GVZ close strictly BEFORE the Tokyo session's
   own start (no lookahead) — pairs without a known prior GVZ value (before GVZ's own 2008-06-03 start) are
   dropped, as with H50 (n=2,758 pairs retain a valid GVZ join).
3. **Both splits at their own sample medians** (round, non-fitted, matching H14's own established convention
   exactly): `|asian_return|` median and `gvz` median, both computed over the n=2,758 GVZ-available sample.
4. **Combined subset**: pairs where BOTH `|asian_return| >= median` AND `gvz >= median`.
5. **Implied trading rule, reusing H2's own already-established sign** (not re-discovered here):
   `trade_side = -sign(asian_return)`; `realized_return = trade_side * london_return`.

## 3. Statistical test and decision rule (RESEARCH_RULES.md's own exact H2/H14 cost methodology)

**Gate 1 (primary, decision-determining)**, within the combined subset only:
`block_bootstrap_mean(realized_return, block_size=5, n_bootstrap=2000, seed=0)` vs. the mean **worst-case**
round-trip spread cost for that exact subset — `round_trip_spread_cost_points` at each pair's own London-entry
spread, doubled (`WORST_CASE_INFLATION = 1.0`, i.e. `worst_case = best_case * 2`), the identical convention
H2's own script already uses (not the rough `mean_spread * 2` approximation used in the exploratory check
above).

- Mean does not clear both significance (p<0.05) and cost → **FALSIFIED** (same disposition class as H14).
- Mean clears both → **CATEGORY C** (an economically tradable, doubly-regime-conditioned version of H2's
  mechanism, restricted to this specific combined subset).

**Reported for context, non-gating**: the single-variable subsets (large-move-only, high-GVZ-only) and the
"neither condition met" subset, for full transparency about where the combined effect actually comes from.

## 4. What would make a further test a new hypothesis rather than a variant (0.19)

A different split threshold (e.g., top tertile instead of median on either variable), a different
combination rule (e.g., OR instead of AND), or extending to other session pairs would each be a further new,
separately-logged variant — not performed here regardless of this trial's own outcome.
