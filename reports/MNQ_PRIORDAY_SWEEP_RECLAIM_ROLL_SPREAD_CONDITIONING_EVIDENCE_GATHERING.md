# MNQ Prior-Day-Level Sweep-Failure-Reclaim — Intraday Roll-Spread Illiquidity Conditioning — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.332+)
**Status:** Track B, third application of the intraday Roll-spread illiquidity conditioning variable. Budget-free Discovery-phase, no variant budget consumed. **NULL for the discrimination hypothesis — no cross-block match, does not generalize the swing-break candidate's own partial finding.**

## 1. Motivation

Directly motivated by v22.332's own genuinely interesting (though non-monotonic) result on the structurally similar swing-structure-break candidate — does the same HIGH-illiquidity/stronger-reclaim account appear on the prior-day-level liquidity-sweep-failure-reclaim candidate (v21.3, NULL, pooled)? A different reference level (a fixed daily boundary, not a locally-adaptive fractal swing point) but the identical sweep/reclaim mechanism shape, testing whether the swing-break candidate's own finding is specific to that construction or reflects a more general illiquidity-driven reclaim account.

**HIGH-illiquidity account:** a sweep/reclaim occurring while the effective bid-ask spread is genuinely wide is more likely a mechanical stop-hunt/liquidity-grab, favoring a stronger reclaim/fade. **LOW-illiquidity account:** a sweep in a genuinely liquid environment is more likely a real breakout attempt, favoring continuation (or a weaker reclaim). Both tested equally.

## 2. Construction

`scripts/mnq_priorday_sweep_reclaim_roll_spread_conditioning_evidence_gathering.py`. Reuses the frozen prior-day-level sweep/reclaim event population verbatim (v21.3); reuses the already-validated intraday Roll-spread bar-level construction verbatim; terciled within each block.

## 3. Result

| Block | LOW illiquidity | MID illiquidity | HIGH illiquidity |
|---|---|---|---|
| Dev (n=108/49/79) | ns at all 3 (continuation lean) | **SIG all 3 (p=0.0000), FADE** | ns at all 3 |
| Validation (n=90/46/69) | ns at all 3 (continuation lean) | ns at all 3 | ns 10m/15m; **SIG 5m (p=0.0233), FADE** |

Development's only significant subgroup is MID-illiquidity (decisively so, all 3 horizons); validation's only significant cell is HIGH-illiquidity, but at just one horizon (5m). No subgroup/horizon combination matches across both blocks — unlike the swing-break candidate's own HIGH-illiquidity/15m cell (v22.332), which independently cleared both gates at the same horizon.

## 4. Classification

**NULL for the discrimination hypothesis.** The event population here is much smaller (n=236 dev / 205 validation, vs. swing-break's own ~19,600/18,800) — a genuine power limitation — but more decisively, there is no cross-block agreement at any subgroup/horizon combination at all, unlike the swing-break candidate. The swing-break candidate's own partial HIGH-illiquidity finding does NOT generalize to this structurally similar but reference-level-different candidate. Does not alter v21.3's own pooled NULL classification, which stands unchanged.

**Segment observation on Roll-spread conditioning specifically:** tried on 3 candidates this segment — multi-day-extreme intraday (v22.331, NULL, ordering flip), swing-structure-break (v22.332, MARGINAL at one cell), prior-day-level sweep-reclaim (this screen, NULL, no match at all). Net: 1 of 3 partial, 2 of 3 clean nulls — a weak, inconsistent lever overall, not obviously more productive than the already-exhausted reference-level activity-regime filter recipe.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched.
