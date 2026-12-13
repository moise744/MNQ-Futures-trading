# Volatility-Based Position-Sizing Overlay on the 3-Way Portfolio — Does NOT Reduce Losing Months

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.146)
**Status:** Owner-directed risk-management test (2026-09-06), following the monthly-consistency bar's own relaxation. `scripts/portfolio_volatility_sizing_overlay_evidence_gathering.py`. Not a new directional hypothesis — Stage 2 risk-engineering on three already-tested/registered candidates (`MNQ_CAA1`, `XAUUSD_ARLB1`, the multi-day high-volume MNQ candidate), combined in the same 3-way risk-parity portfolio already tested in v22.138.

## 1. Design

For each leg, a causal trailing 20-day realized volatility of its own underlying instrument (MNQ for `MNQ_CAA1`/high-vol candidate, XAU/USD for `XAUUSD_ARLB1` — each leg sized against its OWN instrument's own regime, since the volume-conditioning trick was already found not to transfer cross-instrument, v22.136). Days in the top volatility tercile (of the full trailing-vol distribution) get position size cut to 0.5x; all other days trade at full size. A simple, disclosed, non-tuned 50%-derisking rule.

## 2. Result — the overlay does NOT help, and slightly hurts the primary metric

| | Baseline (no overlay) | With volatility overlay | Change |
|---|---|---|---|
| Losing months (of 72) | 24 (33.3%) | 26 (36.1%) | **+2 (worse)** |
| Total portfolio P&L | $30,751.62 | $21,216.00 | **−31.0%** |
| Worst single month | −$1,011.86 | −$817.34 | improved (smaller) |

**Losing months got slightly WORSE, not better, and total profitability fell by nearly a third.** The one genuine improvement is the worst single month's own severity (−$1,012 → −$817) — a real, if modest, tail-risk reduction.

## 3. Interpretation — an honest, informative negative result

The overlay's own core assumption — that high measured volatility coincides with this portfolio's own worst trades — does not hold. Roughly 28-34% of each candidate's own trades occurred in the high-volatility regime, and cutting size indiscriminately during those periods removed large WINNING trades along with losing ones. This is mechanistically plausible in hindsight: `XAUUSD_ARLB1`'s own Judas-swing mechanism and the multi-day MNQ candidate's own capitulation-based edge are both plausibly larger, not smaller, during genuinely volatile conditions (a bigger overreaction to fade, a bigger capitulation to catch) — so a blanket volatility-based de-risking rule cuts into the source of the edge itself, not merely its risk.

## 4. Conclusion

**This specific overlay design does not achieve its own goal.** A more targeted approach — conditioning de-risking specifically on each candidate's own historically-measured performance BY volatility regime, rather than a blanket "cut all exposure when volatility is high" rule — was considered but explicitly not pursued in this pass, since doing so would risk exactly the portfolio-level overfitting the owner has already flagged (fitting a risk rule to the very historical months it is meant to fix). Any future refinement of this idea should be pre-registered and tested with the same discipline as a new hypothesis, not tuned against this result.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget.
