# Drawdown-Triggered De-Risking Overlay on the 3-Way Portfolio — Same Negative Pattern as the Volatility Overlay

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.147)
**Status:** Follow-up risk-management test after the volatility-sizing overlay's own negative result (v22.146). `scripts/portfolio_drawdown_derisking_overlay_evidence_gathering.py`. A fundamentally different, classic equity-curve-based technique (react to REALIZED underperformance on a leg's own running drawdown, not a market-wide volatility forecast) — not a new directional hypothesis, Stage 2 risk-engineering on the same three already-tested candidates.

## 1. Design and a disclosed calibration fix

Each leg's own position size is cut to 0.5x once its own cumulative equity (on its own $50,000 risk-parity notional) draws down more than a threshold from its own running peak, restored to full size on a new equity high. **A calibration issue was caught and disclosed before any comparison was run**: the originally-planned 10% trigger ($5,000) was checked against each leg's own actual historical max drawdown (MNQ_CAA1 −$1,335, XAUUSD_ARLB1 −$1,798, HIGH-VOL −$1,487) and found it would never have triggered even once — the test would have been meaningless by construction. Lowered to 2% ($1,000), within each leg's own observed drawdown range, a genuine calibration fix made before seeing any comparative result, not a search for a favorable threshold.

## 2. Result — the same negative pattern as the volatility overlay

| | Baseline | With drawdown overlay | Change |
|---|---|---|---|
| Losing months (of 72) | 24 (33.3%) | 25 (34.7%) | **+1 (worse)** |
| Total portfolio P&L | $30,751.62 | $22,260.01 | **−27.6%** |
| Worst single month | −$1,011.86 | −$817.34 | improved |

Each leg spent a substantial fraction of its own trades de-risked (58.2% for `MNQ_CAA1`, 37.1% for `XAUUSD_ARLB1`, 25.0% for the high-volume candidate) across only 2-3 distinct episodes each. Losing months got marginally worse, total profitability fell by more than a quarter, and only the single worst month improved — the same shape as the volatility overlay (v22.146).

## 3. Interpretation — a consistent, mechanistically coherent finding across two different overlay designs

**Both a forward-looking (volatility-forecast) and a backward-looking (realized-drawdown) risk-reduction trigger produce the same result on this specific portfolio**: modestly worse losing-month count, substantially worse total profitability, and a real but small improvement to tail risk. This is not a coincidence of two failed designs — it points at a real, disclosed property of this specific set of candidates: their own underlying mechanisms (capitulation/absorption on `MNQ_CAA1` and the high-volume candidate, a liquidity-overreaction fade on `XAUUSD_ARLB1`) plausibly produce their own BEST trades precisely during and immediately after periods of elevated stress or drawdown — exactly the conditions both overlay designs are built to reduce exposure during. De-risking after a drawdown, in particular, risks cutting off the very "reversion after stress" dynamic these candidates are designed to capture.

## 4. Conclusion

**Naive risk-overlay approaches (whether volatility- or drawdown-triggered) are not a promising lever for this specific portfolio**, given its own underlying mechanisms. This is a genuinely useful negative finding, not a wasted test — it redirects effort back toward the other standing option: continuing to hunt for a genuinely independent 4th/5th mechanism (per the already-established independent-merit-first discipline), since risk-overlay engineering on the current three candidates has now been tried twice with a consistent, mechanistically-explained negative result both times.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget.
