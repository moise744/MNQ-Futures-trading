# MNQ Daily Return Skewness — Direction Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.378)
**Track:** Track B, autonomous continuation (fresh base mechanism)
**Status:** Discovery-phase screen — NOT a pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger, 3/60 used, unaffected). `MNQ_CAA1` entirely untouched.

## 1. Motivation

A genuinely fresh construction: the within-day realized SKEWNESS of a session's own 1-minute log returns, tested directly as a standalone next-day directional predictor. Distinct from v19.23's own use of a trailing 20-day realized skewness of *daily* returns as a conditioning variable on an already-existing candidate (NULL, contradicted the crash-character hypothesis) — this measures a genuinely different quantity (a single session's own intraday return-distribution shape, pure OHLC, no volume) and tests it as its own standalone predictor for the first time. Also distinct from v22.377's own just-closed volume-profile skew (a price-location-of-volume measure, not a statistical moment of the return distribution).

## 2. Mechanism, both tested with equal seriousness

- **CONTINUATION**: a day dominated by generally calm/trending 1-minute bars punctuated by a few sharp opposite-direction moves (the source of the skew) reflects genuine, still-unfolding informed activity that continues into the next session.
- **REVERSAL**: the sharp moves generating the skew were a one-off liquidity shock/overreaction the market promptly corrects.

## 3. Construction

RTH-only, pure OHLC (no volume). For each trading day, the sample skewness of that day's own 1-minute log returns (day-boundary jump excluded); top/bottom decile defines POSITIVE-skew and NEGATIVE-skew event days; forward return = the FOLLOWING trading day's own full RTH-session return, signed onto the skew's own implied direction for both accounts. Standard dev 2020-2022 / validation 2023-2025 split from the first run.

## 4. Result

| Block | Event | n | CONTINUATION mean | CONTINUATION p | REVERSAL mean | REVERSAL p |
|---|---|---|---|---|---|---|
| Dev | POSITIVE-skew | 78 | −0.001944 | 0.0347 (SIG, opposite of continuation) | +0.001944 | **0.0347** |
| Dev | NEGATIVE-skew | 78 | +0.000592 | 0.700 | −0.000592 | 0.700 |
| Val | POSITIVE-skew | 78 | +0.002692 | 0.0647 (near-miss, favors continuation) | −0.002692 | 0.0647 |
| Val | NEGATIVE-skew | 78 | −0.000513 | 0.485 | +0.000513 | 0.485 |

NEGATIVE-skew shows nothing in either block. POSITIVE-skew shows a real, significant development-block REVERSAL effect (a positive-skew day is followed by a negative next-day return, on average) — but validation's own POSITIVE-skew cell leans the *opposite* way, toward CONTINUATION (a near-miss, p=0.0647, positive next-day return), not merely fading toward zero. Development and validation disagree on the SIGN of the next-day return following a positive-skew day, not merely on its significance.

## 5. Classification

**NULL** — a real development-block effect on the POSITIVE-skew subset that does not merely fail to confirm in validation but leans the opposite direction (a near-significant opposite lean, not a clean fade). Does not meet even this program's own MARGINAL bar, which requires validation to stay at least correctly signed. NEGATIVE-skew shows no development-block signal to begin with.

## 6. Interpretation

Within-day return-distribution shape (skewness) does not show a stable, cross-block-consistent directional relationship on MNQ at the next-day horizon — a genuinely fresh, pure-OHLC construction closing cleanly negative, joining the program's own broader record that most fresh daily/cross-day constructions this segment show either sign instability or a fading-without-flipping development effect.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
