# XAU/USD Phase 5 — Hypothesis H2 Results: Asian→London Session Relationship — CATEGORY B

**Track:** XAU/USD. **Phase:** 5. **Pre-registration:** `reports/XAUUSD_PHASE5_HYPOTHESIS_H2_PREREGISTRATION.md`, frozen before this test ran. **Decision rule:** applied exactly as pre-registered (RESEARCH_RULES.md 0.20).

## Result

**Gate 1 (statistical) PASSES. Gate 2 (economic) FAILS. Final classification: Category B** (RESEARCH_RULES.md 0.17 — a statistically real signal that does not survive realistic transaction costs at minimum size).

| Gate | Statistic | Value |
|---|---|---|
| 1 — correlation(asian_return, london_return) | n | 2,869 pairs |
| | r | **−0.0751** |
| | 95% CI | [−0.1304, −0.0235] |
| | p | **0.0050** (significant) |
| 2 — implied rule return (trade_side = sign(r)·sign(asian_return), applied to london_return) | mean | +0.2075 points |
| | 95% CI | [−0.0062, +0.4468] |
| | p | 0.0550 (reported for context; not the gating criterion) |
| | mean worst-case round-trip cost | 1.4189 points |
| | Exceeds cost? | **No — mean return is ~6.8× smaller than the cost** |

**The correlation's sign is negative** — this supports mechanism **(b), reversal**, not (a) continuation, as stated as an open, two-sided question in the pre-registration (Section 2): Asian-session moves tend to be followed by a small, statistically detectable *opposite* move once London-session liquidity arrives, consistent with a thin-liquidity-artifact story rather than a real-information-being-confirmed story. This is reported as the honest empirical answer to a question the pre-registration deliberately did not presuppose the direction of — it would have been reported identically as "continuation" had the sign come back positive.

**2,869 of 3,444 Tokyo-session blocks (83%) were successfully paired** with a qualifying next London block within the pre-registered 20-hour gap bound; the remaining 575 (mostly weekend/holiday transitions where the next London session is genuinely more than 20 hours away) were correctly excluded by the pre-registered data-hygiene rule, not silently dropped.

## Interpretation — exactly what Category B does and does not mean

This is **not** a null result like H1 — the correlation is real by this project's own statistical standard (p=0.005, comfortably under the 0.05 bar, on a reasonably large n=2,869). But per RESEARCH_RULES.md 0.17, statistical reality and economic tradability are evaluated as separate, sequential questions, and this result cleanly illustrates why that separation exists: the effect is real but small (a mean implied-rule return of ~0.21 points against a worst-case round-trip cost of ~1.42 points is not a marginal miss — the cost is nearly 7× the edge). **No profitability claim is made. This is Category B, not a finding to trade.**

## Disposition

**Closed at Category B, per the pre-registration's own frozen rule** — not falsified (0.17's Category A), but explicitly not economically tradable at minimum size either (0.17's Category C requires cost-net survival, which this does not clear). Per 0.21, this does not close the door on session-transition research generally — a materially different question (a different pairing, e.g. NY→Tokyo or London→NY, a different aggregation window, or combining the signal with a filter) would be a new, separately-logged variant (0.19), not a reopening of this specific result, and would need its own independent justification, not merely "try the other session pairs until one clears cost."

## Variant budget

Trial logged: `hypothesis_id="XAU_H2_asian_london_session_relationship"`, phase 5. **Cumulative XAU/USD trial count: 2 of 50 declared.**

## Next step

Per the Phase 4 queue, candidate #3 — **multi-week/multi-month momentum** — is next; it's also the candidate that most directly exploits this track's unique 23-year regime history.
