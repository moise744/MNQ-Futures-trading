# MNQ Breakout-Absorption-Failure — Intraday Roll-Spread Illiquidity Conditioning — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.335+)
**Status:** Track B, fifth application of the Roll-implied illiquidity conditioning variable. Budget-free Discovery-phase, no variant budget consumed. **NULL for the discrimination hypothesis — a real development-block effect that fails entirely in validation.**

## 1. Motivation

Applies the intraday, bar-resolution Roll (1984) implied illiquidity estimator (v22.290-291) as a conditioning variable on the breakout-absorption-failure candidate (v21.4, MARGINAL — a real, well-powered development effect, p≤0.005 at all 3 horizons, that shows literally zero effect in validation, MAE/MFE ratio at exact parity 1.000).

**HIGH-illiquidity account:** a high-volume breakout that fails to extend while the effective spread is genuinely wide is more likely a real passive counterparty absorbing flow in a thin market, a mechanically forced, decisive signature — favoring a stronger fade. **LOW-illiquidity account:** the same absorption pattern occurring in an efficient, liquid environment is less mechanically forced and more likely incidental, favoring a weaker fade. Both tested equally.

## 2. Construction

`scripts/mnq_breakout_absorption_roll_spread_conditioning_evidence_gathering.py`. Reuses the frozen breakout-absorption event population verbatim (v21.4); illiquidity measured at the confirmation bar (breakout bar + 3, the same bar the original screen's own forward-return window starts from, per the causal-measurement-point discipline learned at v22.260); terciled within each block.

## 3. Result

| Block | LOW illiquidity (n=1,467/1,161) | MID illiquidity (n=813/1,049) | HIGH illiquidity (n=1,140/1,106) |
|---|---|---|---|
| Dev | ns at all 3 | ns at all 3 (near-miss all 3, p=0.06-0.09) | **SIG all 3 (p=0.0080/0.0067/0.0007)**, fade |
| Validation | ns at all 3 | ns at all 3 | ns at all 3 (10m/15m flip to slightly wrong-signed) |

Development's HIGH-illiquidity subgroup decisively confirms the mechanism's own prediction at all 3 horizons. Validation's matching subgroup shows nothing — not merely non-significant but flipping to a slightly wrong sign at the two longer horizons.

## 4. Classification

**NULL for the discrimination hypothesis.** A textbook instance of the program's own recurring "real dev effect, fails validation" shape — the exact same shape the base unconditioned candidate itself already showed (v21.4). Does not alter v21.4's own pooled MARGINAL classification, which stands unchanged.

**Roll-spread conditioning segment tally, final: 5 candidates tried (v22.331 NULL, v22.332 MARGINAL/one-cell, v22.333 NULL, v22.335 MARGINAL/full-sign-consistency, this screen NULL) — 2 of 5 partial/encouraging, 3 of 5 clean nulls.** A moderately more productive lever than the exhausted reference-level activity-regime recipe (0/4), but still no genuine two-gate pass on any candidate tried.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched.
