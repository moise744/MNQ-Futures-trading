# MNQ — "Turnaround Tuesday": Does Monday's Own Return Predict Tuesday's?

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.64)
**Status:** Discovery-phase screen. Budget-free (Part II §II.12) — no additional variant budget consumed.
**Script:** `scripts/mnq_turnaround_tuesday_evidence_gathering.py`

## 1. Motivation

A more SPECIFIC day-of-week candidate than the already-tested day-of-week screen (v19.12, MARGINAL for Monday, later traced substantially to a single unusual year). That screen tested each weekday's own UNCONDITIONAL average return, independently, with no cross-day interaction. This screen tests the popular discretionary-trading belief "Turnaround Tuesday" — a CONDITIONAL, cross-day interaction: does Monday's own directional move predict Tuesday's own move (reversal), or does it continue?

## 2. Mechanism (named loser, Part II §II.6)

**Reversal account**: Monday's own move, often driven by weekend news digestion and thinner, gap-prone trading, may overextend; Tuesday's own more considered, higher-participation session corrects the excess, wrong-footing Monday's own late trend-followers. **Continuation account**: Monday's own move instead reflects a genuine, still-unfolding shift that Tuesday's own session continues to price in, wrong-footing Monday's own counter-trend traders instead. Both tested with equal seriousness, neither assumed in advance.

## 3. Construction

RTH-only, pure OHLC. Monday's own full-session (open-to-close) return, signed; the immediately-following Tuesday's own full-session return (skipping any week where the day after Monday isn't a genuine Tuesday, e.g. a Monday holiday), signed onto Monday's own direction. Standard dev 2020-2022 / validation 2023-2025 split from the first run.

## 4. Results

| Block | n pairs | mean (Tuesday signed onto Monday) | p | Lean |
|---|---|---|---|---|
| Dev | 155 | −0.000585 | 0.4173 | Turnaround (reversal) |
| Val | 154 | −0.000066 | 0.9580 | Turnaround (reversal) |

## 5. Interpretation

**A clean null.** Neither block is remotely significant. Both blocks lean the same direction (reversal, consistent with the "Turnaround Tuesday" belief), but the validation-block point estimate is essentially zero (−0.000066), an order of magnitude smaller than development's — a fade, not a confirmed effect. Consistent with the staleness gate (Part II §II.7): a widely-known discretionary pattern name should carry little detectable edge in a modern, algorithmically-competitive market.

**Classified NULL.**

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
