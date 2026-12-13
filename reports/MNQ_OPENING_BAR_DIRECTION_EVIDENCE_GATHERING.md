# MNQ Opening-Bar Direction — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.255)
**Status:** Track B (owner-directed, standing fully autonomous "continue and never stop until you find something" instruction, 2026-09-09). Budget-free Discovery-phase screen, no variant budget consumed. **Classified MARGINAL.**

## 1. Motivation

A minimal, genuinely distinct time-of-day construction never isolated on its own before: the direction of the SINGLE FIRST 1-minute RTH bar (09:30-09:31 ET), predicting the remainder of the session. Distinct from the opening-range breakout (v19.11, 15-minute range, NULL), the Initial Balance bias (v22.52, 60-minute midpoint, NULL), and the midday-lull breakout (v22.125-126, MARGINAL then cost-rejected) — none of these isolate the market's own very first, most immediate directional print.

**Mechanism, named loser, both tested equally**: the first RTH minute reflects the immediate resolution of overnight order imbalance meeting the session's own deepest liquidity for the first time, plausibly the single most information-dense minute of the day (CONTINUATION account) vs. a REVERSAL account (the very first print is disproportionately driven by stop-running/order-imbalance noise specific to the open, corrected once genuine two-sided RTH liquidity establishes).

## 2. Construction

`scripts/mnq_opening_bar_direction_evidence_gathering.py`. RTH-only, pure OHLC. Direction = sign(close−open) of the first RTH bar (09:30-09:31 ET) each day; target = the remainder-of-session return (09:31 close through 16:00 close), signed onto that direction. Standard dev 2020-2022/validation 2023-2025 split.

## 3. Result — a real development-block effect that fades in validation

| Block | n | mean_signed_ret | p |
|---|---|---|---|
| Development | 771 (416 up-open, 355 down-open) | +0.000928 | **0.0047 (SIGNIFICANT, continuation)** |
| Validation | 768 (381 up-open, 387 down-open) | +0.000343 | 0.2720 (continuation, ns) |

Both blocks lean the same direction (continuation) — no sign flip — but only development clears significance; validation fades to a smaller, non-significant point estimate. This is the program's own well-established "real dev effect, fades in validation" shape (the same shape as this program's own very first screen, v19.1), not the suspicious dev-insignificant/validation-significant asymmetry that requires immediate year-by-year escalation.

## 4. Classification

**MARGINAL.** A real, sign-consistent development-block effect, insufficient for SUPPORTED/PROMISING once validation is honestly checked.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
