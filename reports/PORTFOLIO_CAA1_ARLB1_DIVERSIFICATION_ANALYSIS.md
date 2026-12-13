# Portfolio Diversification Test: MNQ_CAA1 + XAUUSD_ARLB1 — Does Combining Them Fix the Monthly-Consistency Problem?

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.117)
**Motivation:** the owner's own explicit new deployment bar (2026-09-06, [[feedback_require_monthly_consistency]]): "we can allow to lose days but at the end on the month make profits." `XAUUSD_ARLB1` alone has 28/72 (38.9%) losing months and was declined for deployment on that basis. The natural next question, per standard portfolio theory: does combining it with the OTHER already-validated, independent candidate (`MNQ_CAA1` — different instrument, different mechanism, different session/timezone) smooth out enough of each other's own losing months to clear the bar?

**Neither candidate's own registered hypothesis or research classification is modified by this analysis** — a pure portfolio-construction exercise on the two already-simulated trade logs. `scripts/portfolio_caa1_arlb1_diversification_analysis.py`.

## 1. Method

Two capital-allocation conventions tested for robustness:
- **Risk-parity**: $50,000 notional allocated to each strategy, scaled from each one's own already-published implied-capital-per-unit (MNQ_CAA1: $55,200/contract; XAUUSD_ARLB1: $22,427/mini lot).
- **Naive equal-units**: 1 MNQ contract + 1 XAU/USD mini lot, no capital normalization, as a sanity check.

## 2. Result — the honest answer is disappointing: diversification barely helps

| | MNQ_CAA1 alone | XAUUSD_ARLB1 alone | Combined (risk-parity) |
|---|---|---|---|
| Losing months | 28/72 (38.9%) | 28/72 (38.9%) | **27/72 (37.5%)** |
| Winning months | 44/72 (61.1%) | 44/72 (61.1%) | 45/72 (62.5%) |

The naive equal-units cross-check is even flatter: **exactly 28/72 losing months for the combined portfolio too** — identical to either standalone.

**Why diversification isn't doing its job here**: the two candidates' own monthly returns are **positively correlated (r=0.248)**, not independent or negatively correlated. Of the 28 months MNQ_CAA1 lost money, XAUUSD_ARLB1 ALSO lost money in 14 of them (50%) — well above the ~10.9 months a pure-independence coin-flip model would predict. Only 15 of the 42 months where at least one strategy lost money (36%) were "rescued" by the other being positive enough to offset it.

**A plausible, disclosed explanation, not independently tested here**: both candidates may be more exposed than expected to shared risk-off/volatility-regime months — MNQ_CAA1's own continuation-after-absorption mechanism and XAUUSD_ARLB1's own London-open breakout-fade mechanism could both underperform during unusually volatile, gap-prone, or illiquid periods that hit both major asset classes simultaneously (e.g. macro shock days). This is a reasonable hypothesis, not a proven mechanism-level linkage.

## 3. Conclusion

**A simple two-asset combination of this project's own two best candidates does NOT clear the owner's own monthly-consistency bar.** This is an honest, disclosable negative result, not a discouraging one to hide — it sharpens the search going forward: what's needed is not just "another instrument," but either (a) a genuinely LOW- or NEGATIVELY-correlated third mechanism to combine with these two, or (b) a fundamentally different kind of candidate — one with an inherently smoother own monthly P&L profile (e.g., much higher trade frequency for statistical averaging, or a construction whose own edge doesn't concentrate in the same volatility regimes these two share). Both angles are now active considerations for continued hunting.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — a portfolio-construction diagnostic on two already-registered trials, not a new hypothesis test.
