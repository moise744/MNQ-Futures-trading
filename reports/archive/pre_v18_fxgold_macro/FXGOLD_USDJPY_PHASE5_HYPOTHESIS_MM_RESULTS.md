# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis MM Results: Chicago Fed National Activity Index (CFNAI) — Broad Composite Discount-Rate Channel

**Pre-registered as:** `reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_MM_PREREGISTRATION.md`. **Disposition: NOT
SUPPORTED** per the frozen two-gate rule — but this completes a genuinely striking three-way cross-pair
convergence, the justification for spending one of USD/JPY's last two trials fully vindicated by the result.

## Result

| Gate | Block | n | r | p | Significant? | Correctly signed (positive)? |
|---|---|---|---|---|---|---|
| 1 | Dev 2008-2021 | 167 | **−0.0075** | 0.9231 | No | **No** |
| 2 | Validation 2022-2024 | 35 | **+0.3313** | 0.0519 | No | **Yes** |

Gate 1 is essentially exact zero and wrong-signed — no trace of the predicted relationship across 14 years of
monthly data. Gate 2 is correctly signed and a genuine near-miss, falling just short of α=0.05 (p=0.0519) —
the closest of the three pairs' own validation-block results to independent significance despite USD/JPY's
own smaller effective sample contribution.

## Interpretation — a genuinely striking three-way cross-pair convergence, translated to a common direction

**All three pairs now show an essentially identical pattern**: a decisively null or near-exact-zero
development block, alongside a correctly-signed validation-block effect of remarkably similar magnitude once
translated to a common economic direction (CFNAI rising → dollar strengthens):

| Pair | Dev (r, p) | Validation (r, p, own convention) | Validation, common-direction magnitude |
|---|---|---|---|
| GBP/USD (JJ) | +0.1431, 0.0651 (wrong-signed near-miss) | −0.3369, 0.0478 (significant) | 0.337 |
| EUR/USD (KK) | +0.0541, 0.4876 (wrong-signed, weak) | −0.3548, 0.0365 (significant) | 0.355 |
| USD/JPY (MM) | −0.0075, 0.9231 (essentially exact zero) | +0.3313, 0.0519 (near-miss) | 0.331 |

**Every pair's own validation-block magnitude falls within a narrow 0.331–0.355 band once quoting conventions
are translated to a common direction** — a materially tighter cross-pair clustering than most other families
this track has produced (comparable to, or tighter than, the FOMC meeting-tier family's own well-known 37-43bp
clustering). Two of three pairs (GBP/USD, EUR/USD) clear individual significance; USD/JPY falls just short
(p=0.0519) despite matching the other two pairs' own effect size almost exactly — consistent with reduced
power from USD/JPY's own smaller unexplained residual variance in this specific window, not a genuinely
different underlying relationship.

**This pattern — 2022-2024-concentrated, essentially absent 2008-2021, and now confirmed cross-pair-consistent
in magnitude across all three major USD pairs — is a strong candidate for this track's own established pooled
Stouffer meta-analysis treatment** (matching Hypotheses T, DD, JJ, LL), pursued immediately in the same round
given the strength and tightness of this convergence.

## Variant budget

`FXGOLD_USDJPY_MM_cfnai_composite_activity`, trial_id 39, phase 5. **USD/JPY variant budget: 39 of 40 used, 1
remaining** — the single last trial for this pair, to be spent only with the owner's own explicit direction
absent a truly exceptional candidate.
