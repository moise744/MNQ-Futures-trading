# FX & XAU/USD Track — Cross-Pair Phase 5 — Hypothesis JJ Pre-Registration: RSAFS Retail Sales, Pooled 3-Pair Stouffer Meta-Analysis

**Track:** FX & XAU/USD, logged against USD/JPY's own ledger by this track's own established convention
(Hypotheses T and DD). **Phase:** 5, trial 35 of USD/JPY's own declared 40. **Status:** FROZEN before any
result is seen (RESEARCH_RULES.md 0.20). A genuinely distinct statistical design (RESEARCH_RULES.md 0.19) — a meta-analysis of
three already-closed, individually pre-registered results (USDJPY-II, EURUSD-EE, GBPUSD-FF), not a new price-
data test — named as the well-motivated next step directly in GBPUSD-FF's own results, given this family's own
unusually consistent cross-pair validation-block signature (all three pairs' own validation correlations
correctly signed, monotonically ordered, one independently significant).

## 1. Candidate and rationale

USDJPY-II, EURUSD-EE, and GBPUSD-FF (RSAFS retail-sales growth vs. forward monthly return) each individually
failed Gate 1 (development block) under this track's own frozen two-gate rule, so none is individually
SUPPORTED. But the *pattern* across the three closed results is genuinely unusual for this track: every single
pair's own validation-block correlation is correctly signed, with EUR/USD's own independently clearing
significance (p=0.0121) — a materially more internally consistent cross-pair signature than most other macro-
predictor families tested this session (which typically show a genuine three-way divergence with no shared
direction at all). This hypothesis formally tests whether the *combined* evidence across all three pairs
clears significance as a whole, using the same Stouffer weighted Z-score method already established by this
track's own precedent (Cross-Pair Hypothesis T, FOMC decision-vs-minutes; Cross-Pair Hypothesis DD, DFII10 real
yield).

**A methodological correction relative to those two precedents, made explicit and frozen here before any
number is computed**: Hypotheses T and DD each combined already-reported **two-sided** p-values directly via
`z_i = norm.ppf(1 − p_two_sided)`, a shortcut valid only because every one of their own individual inputs was
already correctly signed in its own predicted direction. **This hypothesis's own inputs are NOT uniformly
correctly signed on the development block** (USDJPY-II's own dev result was correctly signed; EURUSD-EE's and
GBPUSD-FF's own dev results were both wrong-signed) — feeding a wrong-signed result's own two-sided p-value
directly into that same shortcut would silently treat it as supporting evidence, since a two-sided p-value
carries no information about direction on its own. **This hypothesis therefore uses a properly signed
one-tailed p-value for each input before combining**: for a correctly-signed result, `p_one_tailed =
p_two_sided / 2`; for a wrong-signed result, `p_one_tailed = 1 − p_two_sided / 2` (i.e., the one-tailed p-value
in the *predicted* direction, whichever way the raw correlation actually pointed) — then `z_i =
norm.ppf(1 − p_one_tailed)` as before. This is the standard, correct way to combine directional evidence via
Stouffer's method when input signs differ, and is disclosed here explicitly as a refinement of, not a
contradiction to, the T/DD precedent (whose own inputs happened to make the shortcut and the fully-correct
method numerically identical).

## 2. Construction — frozen

Reuses the three already-closed results verbatim (RESEARCH_RULES.md 0.11 — no new price data, no re-analysis of the
underlying correlations):

| | Gate 1 (dev, n) | Gate 2 (validation, n) |
|---|---|---|
| USDJPY-II | r=+0.0375 (correct), p₂=0.6308, n=167 | r=+0.2610 (correct), p₂=0.1299, n=35 |
| EURUSD-EE | r=+0.0812 (WRONG), p₂=0.2966, n=167 | r=−0.4194 (correct), p₂=0.0121, n=35 |
| GBPUSD-FF | r=+0.1287 (WRONG), p₂=0.0975, n=167 | r=−0.3062 (correct), p₂=0.0736, n=35 |

Per-pair signed one-tailed p-values computed per §1's frozen rule, converted to z via `norm.ppf(1 − p_one)`,
combined via Stouffer's weighted method: `Z_combined = Σ(wᵢ·zᵢ) / √(Σwᵢ²)`, weights `wᵢ = √nᵢ` — identical
weighting convention to Hypotheses T and DD.

## 3. Statistical test and decision rule

Gate 1 (pooled dev): `p_combined = 1 − Φ(Z_combined)` from the three dev-block inputs, α=0.05. Gate 2 (pooled
validation): identical method on the three validation-block inputs, run and reported regardless of Gate 1's
outcome for transparency, decisive only if Gate 1 first passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED — a raw-edge, cross-pair-pooled finding only (0.2), with the same Stouffer-independence
  caveat already disclosed for Hypotheses T and DD (the three pairs are not fully independent samples, since US
  retail sales is the identical predictor for all three — the combined p-value should be read as suggestive,
  not a rigorously independent combined test).

## 4. Variant-budget logging

`hypothesis_id="FXGOLD_CROSSPAIR_JJ_rsafs_pooled_stouffer"`, phase 5, trial 35 of USD/JPY's own declared 40
(logged against USD/JPY's own ledger, matching the T/DD convention — RESEARCH_RULES.md 0.24 pt.8's never-pooled-budget
rule is unaffected, a single trial logged to one ledger, not a merge).

## 5. What this pre-registration explicitly does not claim

If SUPPORTED, this is a pooled, cross-pair raw-edge finding only (0.2) — no entry timing, execution modeling,
cost analysis, or position sizing. Does not reopen or change any of USDJPY-II's, EURUSD-EE's, or GBPUSD-FF's
own individually frozen dispositions (RESEARCH_RULES.md 0.7/0.20) — new, additional cross-pair evidence, distinct from
each individual claim.
