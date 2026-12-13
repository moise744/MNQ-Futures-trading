# XAU/USD BVC Signed Order-Flow Imbalance Direction — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.224)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. XAU/USD-OHLC ledger unaffected (1/60 used).

## 1. Motivation

The directional companion to the XAU/USD VPIN magnitude finding (clean fade/flip, does not replicate MNQ's own VPIN magnitude result) — tests the natural Question B (direction) companion on XAU/USD for the first time, using the identical Bulk-Volume-Classification (BVC) machinery already used for MNQ's own directional companion (v22.160, NULL). Built independently, no assumption of transfer.

**Mechanism, named loser, identical framing to the MNQ screen**: a strongly buy-imbalanced bucket reflects informed buying pressure that market makers must either continue trading against (CONTINUATION, adverse selection) or have already absorbed and re-priced (no effect, or a mild REVERSAL).

## 2. Construction

`scripts/xauusd_bvc_signed_imbalance_direction_evidence_gathering.py`. Reuses the identical volume-clock bucket construction from the XAU/USD VPIN script verbatim. Signed imbalance = (V_buy − V_sell)/V per bucket; causal; extreme decile (top and bottom) defines an event; forward return at 5/10/15 minutes signed onto the imbalance's own direction.

## 3. Result

| Block | Horizon | n | mean | p | Lean |
|---|---|---|---|---|---|
| Development | 5m | 8,916 | +0.000015 | 0.1040 | Continuation (ns) |
| Development | 10m | 8,916 | +0.000041 | **0.0027** | Continuation (SIG) |
| Development | 15m | 8,916 | +0.000025 | 0.0813 | Continuation (ns) |
| Validation | 5m | 9,118 | −0.000000 | 0.9627 | Reversal (ns) |
| Validation | 10m | 9,118 | +0.000001 | 0.9673 | Continuation (ns) |
| Validation | 15m | 9,118 | +0.000009 | 0.5733 | Continuation (ns) |

Development shows a real but narrow effect (significant only at 10m); validation fades to essentially indistinguishable from zero at every horizon.

## 4. Classification

**NULL.** A real, narrow development-block effect that does not survive validation — consistent with MNQ's own already-NULL directional-companion result (v22.160). VPIN's own genuine magnitude content on both instruments does not translate into a directional signal on either.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
