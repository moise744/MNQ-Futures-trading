# XAU/USD Continuation-After-Absorption — GVZ Regime Conditioning — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.252)
**Status:** Track B (owner-directed 2026-09-08/09, "continue and never stop until we found things" standing instruction). Budget-free Discovery-phase screen, no variant budget consumed. **Classified NULL for the discrimination hypothesis.** `MNQ_CAA1` itself remains entirely frozen and untouched — this only re-examines the already-NULL XAU/USD sibling construction (v22.38).

## 1. Motivation

A fresh conditioning of the continuation-after-absorption mechanism (`MNQ_CAA1`'s own sibling construction on XAU/USD, v22.38, NULL — did not transfer from MNQ) using the just-validated GVZ magnitude classifier (v22.249) — a genuinely new regime dimension never used as a conditioning variable on this base candidate. Not a rescue of the closed NULL — an independently-motivated new question about regime dependence, both regimes reported regardless of outcome.

**Mechanism, named loser, both tested equally**: HIGH-GVZ (elevated fear/hedging demand) plausibly favors the continuation account (heavy-volume tests reflecting genuine, information-driven pressure building toward an eventual break); LOW-GVZ (calm conditions) plausibly favors the fade/no-effect account already found.

## 2. Construction

`scripts/xauusd_continuation_after_absorption_gvz_conditioning_evidence_gathering.py`. Reuses the identical frozen construction from the parent screen (v22.38) verbatim; GVZ terciled within each block.

## 3. Result — a single isolated cell, no corroboration

| Block | Regime | Horizon | n | mean | p |
|---|---|---|---|---|---|
| Development | LOW-GVZ | 5/10/15m | 179 | +0.000093/+0.000120/+0.000122 | 0.133/0.344/0.565 (ns) |
| Development | HIGH-GVZ | 5/10/15m | 179 | +0.000020/+0.000047/+0.000001 | 0.764/0.601/0.662 (ns) |
| Validation | LOW-GVZ | 5/10/15m | 184 | −0.000038/−0.000008/+0.000073 | 0.589/0.617/0.208 (ns) |
| Validation | HIGH-GVZ | 5/10/15m | 182 | **−0.000183**/−0.000115/−0.000087 | **0.0020 (SIG)**/0.123/0.303 |

Development shows no significance in either regime (weak, continuation-favoring leans throughout, consistent with `MNQ_CAA1`'s own predicted direction but far too weak). Validation's HIGH-GVZ tercile shows one significant cell (5m, negative — favoring fade, the opposite direction) that does not hold at 10m/15m within the same regime and has no supporting development-block signal at any horizon in any regime.

## 4. Classification

**NULL for the discrimination hypothesis.** A single isolated significant cell with no cross-horizon or cross-block corroboration is consistent with noise at this sample size (n≈180/cell), not a genuine regime-dependent effect. Does not alter v22.38's own pooled NULL classification for the underlying (unconditioned) mechanism, which stands unchanged.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (XAU/USD-OHLC ledger, 1/60 used).
