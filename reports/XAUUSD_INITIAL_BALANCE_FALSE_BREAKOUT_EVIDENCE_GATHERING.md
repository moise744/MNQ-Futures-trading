# XAU/USD Initial-Balance False Breakout — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.223)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. XAU/USD-OHLC ledger unaffected (1/60 used).

## 1. Motivation

The Initial-Balance failed-breakout construction just tested on MNQ (v22.222, NULL), applied fresh to XAU/USD's own NY session, no assumption of transfer (Part I Sec 2/22). Mirrors the already-tested XAU/USD Initial-Balance-bias screen (v22.79, NULL) the same way the MNQ version mirrors v22.52.

**Mechanism, named loser, identical framing to the MNQ screen**: FAILED-BREAKOUT-REVERSAL vs. CONTINUATION, both tested equally.

## 2. Construction

`scripts/xauusd_initial_balance_false_breakout_evidence_gathering.py`. NY-session-only. IB = first 60 minutes' own high/low; breakout = first subsequent bar closing beyond the IB; failure = within 15 minutes, a bar closes back inside the IB range; forward target = the remainder of the NY session's own return, signed onto the negative of the original breakout's own direction.

## 3. Result

| Block | n | mean | p | Lean |
|---|---|---|---|---|
| Development (2020-2022) | 560 | +0.000026 | 0.8347 | Reversal (ns, matches) |
| Validation (2023-2025) | 575 | −0.000338 | **0.0147** | Continuation (SIG, contradicts) |

Development is essentially flat and weakly matches the reversal prediction, not significant. Validation is significant but CONTRADICTS the reversal prediction (leans continuation) — the opposite sign from development, not the same-sign asymmetry Part I Sec 10 requires escalating.

## 4. Classification

**NULL for the failed-breakout-reversal hypothesis.** Only one block (validation) reaches significance, and it contradicts rather than confirms the mechanism; development shows no real effect to be skeptical about in the first place. Does not meet this program's REJECTED bar (which requires both blocks significant in the wrong direction, as with v22.6).

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
