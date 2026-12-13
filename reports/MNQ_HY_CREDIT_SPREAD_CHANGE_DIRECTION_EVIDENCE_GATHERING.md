# MNQ High-Yield Credit-Spread Change Direction — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.240)
**Status:** Track B (owner-directed 2026-09-08/09, "continue and never stop until we found things" standing instruction). Budget-free Discovery-phase screen, no variant budget consumed. **Classified NULL.**

## 1. Motivation

A genuinely fresh, fundamentally-grounded conditioning variable never tested as a direct MNQ predictor in this program: the day-over-day change in the ICE BofA US High Yield Option-Adjusted Spread (FRED BAMLH0A0HYM2, already-owned data). Distinct from every options/volatility-surface series already tested (GEX, DIX, VIX9D, VIX-futures positioning, SKEW) and from the already-tested rates-adjacent screens (real yield, nominal yield, yield-curve slope) — this is a genuine credit-market signal, a structurally different risk channel.

**Disclosed coverage limitation**: FRED's own copy of this ICE BofA series is blocked to ~2023-08-onward only (already documented, `reference_ice_bofa_fred_blocked.md`), unlike DGS10/DFII10/DGS2/VIXCLS. Does not support the standard 2020-2022/2023-2025 split — a narrower within-window split used instead: dev 2023-08 through 2024-12, validation 2025-01 through 2026-08.

**Mechanism, named loser, both tested equally**: WIDENING spreads reflect deteriorating risk appetite and tightening financial conditions among the most credit-sensitive borrowers, a classic early-warning signal for broader risk-asset weakness ("credit leads equity"). A CONTRARIAN/already-priced-in account (credit spreads are professionally, continuously monitored — the staleness gate's own expectation) was disclosed with equal seriousness up front.

## 2. Construction

`scripts/mnq_hy_credit_spread_change_direction_evidence_gathering.py`. Reuses the already-verified DFII10 screen's own lag/reindex/signed-correlation pattern verbatim (v22.87). BAMLH0A0HYM2's own day-over-day change, using a 1-business-day-lagged value (avoiding same-day lookahead); MNQ's own forward 1/3/5-trading-day RTH close-to-close return, signed onto the NEGATIVE of the spread change's own direction (so a positive result confirms the credit-leads-equity account).

## 3. Result — sign-consistent, but no cell approaches significance

| Block | Horizon | n | mean | p |
|---|---|---|---|---|
| Development | 1d | 317 | +0.000221 | 0.7200 |
| Development | 3d | 317 | +0.000755 | 0.4400 |
| Development | 5d | 317 | +0.000574 | 0.5733 |
| Validation | 1d | 225 | +0.001101 | 0.3333 |
| Validation | 3d | 223 | +0.000545 | 0.6980 |
| Validation | 5d | 221 | +0.002472 | 0.2027 |

All 6 cells confirm the credit-leads-equity account (no sign flip anywhere), but none individually approaches significance — the closest, validation's own 5-day horizon, sits at p=0.2027, well short of even a near-miss. Following this program's own established precedent (e.g. v22.201's morning-efficiency screen, also full sign-consistency with no significant cell), this does not meet the MARGINAL bar — a real development-block effect that fades in validation is required for that classification, and here there is no cell with real significance to fade from.

## 4. Classification

**NULL.** Consistent with the disclosed staleness-gate expectation for a widely-monitored, professionally-arbitraged credit-market relationship. The sign-consistency is disclosed honestly as texture, not escalated.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
