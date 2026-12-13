# MNQ_CAA1: VPIN Order-Flow Toxicity Conditioning — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.213)
**Status:** Stage 2 (entry-mechanism) work on an already-registered Trial #1 candidate (`MNQ_CAA1`). Not a new hypothesis. No variant budget consumed (MNQ-OHLC ledger unaffected, 3/60 used).

## 1. Motivation

Another genuinely new conditioning of `MNQ_CAA1` using VPIN (order-flow toxicity, v22.160, PROMISING/EXPLORATORY for magnitude) — conceptually well-suited to this specific candidate, whose own mechanism concerns whether heavy-volume level-tests reflect genuinely informed participation or noise. Never before tried on `MNQ_CAA1` (distinct from the already-tried clustering-ratio, acceleration, and GEX-regime attempts, all NULL).

**Mechanism, named loser, both tested equally**: HIGH-VPIN (elevated order-flow toxicity at the absorption event suggests genuinely informed flow, strengthening continuation) vs. LOW-VPIN (calmer, balanced order flow makes the eventual resolution cleaner — mirroring the "calm precedes a clean signal" account behind the successful overnight-range filter).

## 2. Construction

`scripts/mnq_caa1_vpin_conditioning_evidence_gathering.py`. Reuses `MNQ_CAA1`'s own frozen event population and VPIN's own volume-clock/BVC construction both verbatim. Each absorption event matched to the most recently available (causal, backward-looking as-of join) VPIN reading; events split into within-block terciles.

## 3. Result — real discrimination in development, lost in validation

| Block | Group | n | 5m | 10m | 15m |
|---|---|---|---|---|---|
| Development | High VPIN | 230 | +0.000093 (p=0.132) | **+0.000222 (p=0.0433)** | **+0.000389 (p=0.0007)** |
| Development | Low VPIN | 230 | −0.000037 (p=0.924) | −0.000095 (p=0.915) | −0.000164 (p=0.845) |
| Validation | High VPIN | 232 | +0.000092 (p=0.265) | +0.000079 (p=0.358) | +0.000212 (p=0.175) |
| Validation | Low VPIN | 232 | +0.000162 (p=0.163) | +0.000210 (p=0.0847) | +0.000260 (p=0.0687) |

Development shows a genuine, directionally sensible discrimination (high VPIN significant and continuation-leaning, low VPIN flat/opposite) — but validation loses this discrimination entirely, with both groups converging to a similar, weakly-continuation-leaning, non-significant magnitude. No horizon in validation is individually significant for either group.

## 4. Classification

**NULL for the discrimination hypothesis.** A real development-block effect that does not replicate — VPIN does not reliably discriminate `MNQ_CAA1`'s own edge the way the overnight-range classifier did. Does not alter `MNQ_CAA1`'s own unconditioned base classification (PROMISING/EXPLORATORY), which stands unchanged.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Stage 2 work on an already-registered Stage 1 trial.
