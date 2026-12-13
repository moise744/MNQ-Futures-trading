# MNQ: Weekend Position-Unwind — Does the Week's Own Trend Reverse into Friday's Final Hour?

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.111)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. MNQ-OHLC ledger unaffected (2/60 used).

## 1. Construction

The "weekend position-unwind" construction already tested on XAU/USD (v22.71, NULL, sign flips between blocks), never before tested on MNQ. Genuinely distinct from the already-tested weekend-GAP family (v22.43/v22.46, which tests the gap itself) — this tests whether the week's own accumulated trend (Monday through Thursday) predicts a reversal specifically in Friday's own final RTH hour. `scripts/mnq_friday_close_unwind_evidence_gathering.py`.

**Mechanism, named loser**: traders carrying a directional position accumulated over the week may reduce or square it ahead of the weekend to avoid gap risk — a reversing flow relative to the week's own prevailing direction. Alternatively, genuine information driving the week's own trend could simply continue — both tested with equal seriousness.

Week return = cumulative RTH return from Monday's own open through Thursday's own close; target = Friday's own final 60 minutes of RTH, signed onto the week return's own direction. Standard dev 2020-2022/validation 2023-2025 split.

## 2. Result

| Block | n Fridays | mean | p |
|---|---|---|---|
| Dev | 149 | +0.000035 | 0.9160 (not significant, continuation-leaning) |
| Validation | 148 | +0.000138 | 0.5067 (not significant, continuation-leaning) |

Both blocks lean continuation (not unwind/reversal), neither remotely significant.

## 3. Classification

**NULL** — mirrors XAU/USD's own already-NULL result for the same mechanism (though XAU/USD's own version showed a sign flip between blocks, while MNQ's own is sign-consistent but non-significant in both). Two independently-earned nulls for the same idea on two different instruments.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget.
