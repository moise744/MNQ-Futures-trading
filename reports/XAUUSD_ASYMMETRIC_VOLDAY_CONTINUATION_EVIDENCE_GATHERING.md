# XAU/USD Asymmetric Volatility-Day × Direction Interaction — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.204)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. XAU/USD-OHLC ledger unaffected (1/60 used).

## 1. Motivation

Cross-instrument test of the asymmetric volatility-day × direction interaction just tested on MNQ (v22.203, MARGINAL for the HIGH-VOL-DOWN capitulation-bounce cell). Built and parameterized independently on XAU/USD's own NY-session data, no assumption the MNQ result transfers.

## 2. Construction

`scripts/xauusd_asymmetric_volday_continuation_evidence_gathering.py`. NY-session-only, identical framing to the MNQ screen: four groups (HIGH/LOW-VOL × UP/DOWN), target = today's own full NY-session return signed onto yesterday's own direction.

## 3. Result — a genuine sign flip, both blocks individually significant

| Block | Group | n | mean | p | Lean |
|---|---|---|---|---|---|
| Development | High-vol up | 137 | +0.000922 | 0.086 | Continuation (ns) |
| Development | High-vol down | 176 | **+0.001211** | **0.0327** | **Continuation (SIG)** |
| Development | Low-vol up | 75 | −0.000472 | 0.618 | Reversal (ns) |
| Development | Low-vol down | 74 | +0.001421 | 0.157 | Continuation (ns) |
| Validation | High-vol up | 171 | −0.000456 | 0.334 | Reversal (ns) |
| Validation | High-vol down | 143 | **−0.000999** | **0.0347** | **Reversal (SIG)** |
| Validation | Low-vol up | 65 | +0.000017 | 0.735 | Continuation (ns) |
| Validation | Low-vol down | 83 | +0.000510 | 0.211 | Continuation (ns) |

The HIGH-VOL-DOWN cell is individually significant in **both** blocks — but with **opposite signs**: development leans continuation (momentum/panic-extends), validation leans reversal (capitulation-bounce). This is a genuine sign flip between two individually-significant results, not a fade of a real effect — and does not replicate MNQ's own development-block lean (which was reversal-leaning, though not significant there).

## 4. Classification

**NULL for the discrimination hypothesis on XAU/USD.** A striking instance of exactly the instability the two-gate discipline exists to catch: two individually "significant" results that directly contradict each other. Does not alter MNQ's own v22.203 classification (MARGINAL), which stands on its own independent record.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
