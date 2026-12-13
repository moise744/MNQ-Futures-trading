# MNQ: Does an Extreme Gold Move Predict MNQ's Own Forward Return? (Risk-Off Contagion)

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.140)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. MNQ-OHLC ledger unaffected (2/60 used). Tested on independent merit only — the mirror direction of v22.139's own SPX-drawdown-to-gold screen.

## 1. Construction

Does a multi-day extreme move in gold (specifically a sharp flight-to-safety RALLY) predict MNQ weakness shortly after — a risk-off-contagion account? `scripts/mnq_xau_extreme_move_riskoff_evidence_gathering.py`. GOLD RALLY (top decile) and GOLD DECLINE (bottom decile) tested separately, since the risk-off account specifically predicts a directional outcome following a rally, not a magnitude-only relationship.

## 2. Result

| Event | Dev 3d | Dev 5d | Val 3d | Val 5d |
|---|---|---|---|---|
| GOLD RALLY | not sig. (MNQ up) | not sig. (MNQ up) | not sig. (MNQ up) | not sig. (MNQ down) |
| GOLD DECLINE | not sig. (MNQ up) | not sig. (MNQ up) | not sig. (MNQ up) | **p=0.0400 (MNQ up)** |

**The primary risk-off-contagion hypothesis (gold rally → MNQ weakness) is decisively NOT supported** — no cell is even correctly signed consistently, let alone significant; MNQ leans UP (the opposite of predicted) in 3 of 4 rally cells. The GOLD DECLINE subset shows one significant cell (validation, 5d) but with no corresponding development-block support (p=0.376, same direction but far from significant) — per this program's own established practice, a single significant cell without dev-block agreement is not escalated.

## 3. Classification

**NULL.** No genuine forward relationship from gold's own extreme moves to MNQ's own return in either direction tested. Closes out this cross-asset direction as a candidate.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget.
