# MNQ_CAA1 — GEX (Dealer Gamma Exposure) Regime Conditioning

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.20)
**Status:** Discovery-phase screen. Budget-free (Part II §II.12) — NOT a pre-registered formal hypothesis, no additional variant budget consumed (MNQ-OHLC ledger, 1/60 used by the already-logged `MNQ_CAA1` trial).
**Script:** `scripts/mnq_caa1_gex_regime_conditioning.py`

## 1. Motivation

A third fresh mechanism-inventory angle on `MNQ_CAA1`, genuinely distinct from the four clustering-ratio attempts (v22.2, v22.5, v22.19, v22.20 — all NULL/REJECTED/contradicted): this uses already-owned **OHLC+options** data (dealer Gamma Exposure, SqueezeMetrics) rather than OHLC+volume, reusing the identical dealer gamma-hedging mechanism and infrastructure already applied to intraday momentum in v20.3 (unconditionally NULL), now paired with a candidate that did not exist when v20.3 was run.

## 2. Pre-registered hypothesis

Stated before any result was seen: `MNQ_CAA1`'s own continuation edge should be **stronger in the NEGATIVE-gamma regime** (dealers are short gamma, must hedge pro-cyclically — buying as price rises, selling as it falls — which should amplify a breakout once a heavily-tested level gives way) **than in the POSITIVE-gamma regime** (dealers hedge counter-cyclically, dampening the move, more likely to cause the level-test to fail to follow through). **A limitation was disclosed up front, not after seeing results**: negative-gamma days are already documented as intrinsically rare on MNQ/Nasdaq-100 in this program's own prior work (v20.3, v20.10), so this test could be underpowered in the negative-gamma cell regardless of the true effect.

## 3. Results

| Block | Regime | n (events) | n (days) | mean_signed_ret | p |
|---|---|---|---|---|---|
| Dev | NEGATIVE gamma | 145 | 119 | +0.000197 | 0.073 (not sig.) |
| Dev | POSITIVE gamma | 567 | 479 | +0.000274 | **0.0300** |
| Val | NEGATIVE gamma | 34 | 27 | +0.000634 | 0.477 (not sig.) |
| Val | POSITIVE gamma | 662 | 560 | +0.000162 | **0.0453** |

## 4. Interpretation

**Genuinely mixed, and the disclosed power limitation materialized exactly as expected.** In development, the pre-registered hypothesis is contradicted on its face — the POSITIVE-gamma regime shows both a larger point estimate and statistical significance, while NEGATIVE-gamma is smaller and non-significant. In validation, the NEGATIVE-gamma point estimate is actually the largest of all four cells (+0.000634) — nominally consistent with the hypothesis — but on only 34 events (27 distinct days), far too few to draw any conclusion; the wide confidence interval implied by that sample size makes this point estimate essentially uninformative.

**No coherent evidence either supports or cleanly refutes the pre-registered hypothesis** — the negative-gamma cell is too small in both blocks to say anything with confidence, exactly the limitation disclosed before running this screen. What *can* be said cleanly is that the POSITIVE-gamma regime (which is also the large majority of the sample, ≈80% of events in both blocks) shows a consistent, independently significant continuation edge in both development (p=0.030) and validation (p=0.045) — but this is not new information; it substantially reproduces `MNQ_CAA1`'s own already-established unconditioned edge (v22.7), since positive-gamma days dominate the pooled sample by construction.

**Classified NULL/inconclusive for the pre-registered regime-discrimination hypothesis**, with the inconclusiveness attributed explicitly to disclosed insufficient statistical power in the negative-gamma cell, not to a clean contradiction. Does not alter `MNQ_CAA1`'s own unconditioned Stage 1 classification (PROMISING/EXPLORATORY), which stands unchanged.

## 5. Where this leaves conditioning attempts on MNQ_CAA1

Five independent attempts to find a conditioning variable that discriminates `MNQ_CAA1`'s own edge have now been made (clustering-ratio level ×2, clustering-ratio acceleration ×1, GEX regime ×1, plus the earlier robustness/replication checks which are a different kind of test) — none has produced a clean, well-powered confirmation of a pre-registered directional hypothesis. This is itself a reasonably informative pattern: `MNQ_CAA1`'s own edge appears fairly uniform across the conditioning variables tried so far, rather than concentrated in an identifiable sub-regime. Further conditioning attempts on this same candidate face genuinely diminishing returns without a materially different, well-motivated variable.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
