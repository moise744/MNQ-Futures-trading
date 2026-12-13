# MNQ — Initial Balance Directional Bias → Remainder-of-Session Return

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.51)
**Status:** Discovery-phase screen. Budget-free (Part II §II.12) — no additional variant budget consumed.
**Script:** `scripts/mnq_initial_balance_bias_evidence_gathering.py`

## 1. Motivation

A candidate grounded in Auction Market Theory's own "Initial Balance" (IB) concept, distinct from the already-tested opening-range breakout screen (v19.11, NULL, which tested a specific 15-minute breakout event). This tests a directional-bias-persistence framing instead: after the first 60 minutes establish a range, which side of that range's own midpoint does price sit on — and does that bias predict the remainder of the session's own net direction?

## 2. Mechanism and named loser (Part II §II.6)

**Continuation account** (the classic Market Profile "trend day" reading): the IB is the market's own first auction of the day, revealing a genuine early order-flow imbalance that persists as more participants join the apparent early trend. **Reversal account**: the IB forms during a comparatively thin, volatile opening hour and could represent an overreaction that reverts once the day's own higher-volume midday/afternoon flow reasserts a fairer value. Both tested with equal seriousness.

## 3. Construction

IB = high/low of the first 60 RTH minutes (09:30–10:29 ET). At minute 60 (10:30 ET), bias = +1 if price sits above the IB's own midpoint, −1 if below. Forward return = the remainder of the session (10:30 ET close to 16:00 ET close), signed onto the bias. Standard dev 2020-2022 / validation 2023-2025 split.

## 4. Results

| Block | n | mean signed ret | p |
|---|---|---|---|
| Dev | 771 (438 bullish / 333 bearish) | +0.000058 | 0.8713 |
| Val | 772 (406 bullish / 366 bearish) | +0.000429 | 0.0887 |

## 5. Interpretation

**A weak, inconsistent shape.** Both blocks lean continuation, but development shows essentially no effect at all (p=0.87, a near-zero point estimate) while validation shows a modest near-miss (p=0.089) — the reverse of this program's own usual "real development effect fades in validation" pattern, but not a stronger result for it: there is no genuine development-block signal underpinning the validation-block near-miss, so this does not reach the standard set for MARGINAL (a real, often-significant development effect that does not survive validation).

**Classified NULL.** The classic Market Profile "trend day" account is not supported by this construction on MNQ's own 2020-2025 data.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
