# XAU/USD Asian Late Extreme → London Direction — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.219)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. XAU/USD-OHLC ledger unaffected (1/60 used).

## 1. Motivation

A fresh cross-session application of the "late extreme" idea just tested on MNQ (overnight-to-RTH version, v22.218, NULL) — within the Asian/Tokyo session, did the session's own high or its own low occur later (closer to the London open)? Genuinely distinct from the already-validated Asian-range/London-breakout fade (v22.67-69, `XAUUSD_ARLB1`), which uses the Asian range's own LEVEL as a reference for a subsequent breakout; this screen never checks whether London actually breaks the range at all — only whether the ORDER in which the Asian extremes formed carries information.

**Mechanism, named loser, both tested equally**: CONTINUATION (a late-forming Asian extreme reflects genuine, still-building directional pressure carrying into London) vs. EXHAUSTION (a late-forming extreme in the thinner Asian session reflects an unsustainable, illiquidity-driven push that reverses once London's own deeper liquidity resumes price discovery — the same "Judas swing"-style logic already validated for the range-based version, applied here to the order-based version instead).

## 2. Construction

`scripts/xauusd_asian_late_extreme_london_direction_evidence_gathering.py`. Reuses `build_labeled` from the already-validated Asian-range/London-breakout screen verbatim. Direction = +1 if the Tokyo session's own high occurred later than its own low, −1 otherwise; forward target = the same UTC date's own full London-session return, signed onto that direction.

## 3. Result

| Block | n | mean | p | Lean |
|---|---|---|---|---|
| Development (2020-2022) | 771 | −0.000307 | **0.0413** | Exhaustion (SIG) |
| Validation (2023-2025) | 769 | +0.000191 | 0.1640 | Continuation (ns) |

Development is significant (exhaustion-leaning); validation is not significant and fully sign-flips to a continuation lean.

## 4. Classification

**NULL.** A real development-block effect that does not survive validation — a full sign flip, not merely a fade, is a materially weaker outcome than the recurring "real dev effect, correctly-signed but non-significant validation" shape and does not warrant escalation.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
