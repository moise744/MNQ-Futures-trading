# MNQ Overnight Gap-Fill — Prior-Day-Close Roll-Spread Illiquidity Conditioning — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.334+)
**Status:** Track B, a fourth application of the Roll-implied illiquidity estimator. Budget-free Discovery-phase, no variant budget consumed. **MARGINAL for the HIGH-illiquidity discrimination account — full 10/10-cell sign consistency, one significant cell per block, but at different horizons.**

## 1. Motivation

Conditions the already-established overnight RTH-to-RTH gap-fill tendency (v22.26/43, MARGINAL) on the prior trading day's own final valid intraday Roll-spread reading (the last ~20-bar illiquidity estimate available before that session closed) — genuinely distinct from the two conditioning variables already tried on this exact candidate (overnight efficiency, v22.187/200, NULL; gap magnitude, v22.123, NULL), and a different resolution/use of Roll's estimator than any prior application this segment (v22.290-291 intraday magnitude, v22.331 daily-resolution on a different candidate, v22.332-333 intraday on other level candidates).

**HIGH prior-close-illiquidity account:** a gap forming after a session that closed in a genuinely thin, wide-effective-spread environment is more likely a mechanical, less information-laden jump, favoring a stronger fill. **LOW prior-close-illiquidity account:** a gap forming after an efficient, liquid close more likely reflects genuine overnight information, favoring a weaker fill (or gap-and-go). Both tested equally.

## 2. Construction

`scripts/mnq_gap_fill_roll_spread_conditioning_evidence_gathering.py`. Reuses the frozen overnight-gap event population verbatim (v22.26); reuses the already-validated intraday Roll-spread bar-level construction verbatim, taking each day's own last valid reading as that day's own closing illiquidity value, terciled within each block.

## 3. Result

| Block | LOW illiquidity (n=317/283) | MID illiquidity (n=197/232) | HIGH illiquidity (n=258/258) |
|---|---|---|---|
| Dev | ns at all 5 horizons, sign inconsistent (fill at 5/10/30m, go at 15/60m) | ns at all 5 (near-miss 5m p=0.079, 15m p=0.062), all fill | **all 5 fill-signed; SIG 5m (p=0.0493)** |
| Validation | ns at all 5, all gap-and-go (opposite lean from dev) | ns at all 5, mixed sign | **all 5 fill-signed; SIG 60m (p=0.0400)** |

The HIGH-illiquidity subgroup is fill-signed (matching its own prediction) at **all 10 cells** (5 horizons × 2 blocks) — no sign flip anywhere — with one individually significant cell in each block, though at different horizons (5m in development, 60m in validation). LOW-illiquidity shows no consistency at all (inconsistent within development, fully opposite-signed in validation). MID shows a mild fill-lean in development that does not replicate.

## 4. Interpretation

The HIGH-illiquidity account is the most internally consistent conditioning result found on the gap-fill candidate to date — a full sign-consistency record across every cell tested, plus at least one significant cell in both blocks — but the significant cells fall at different horizons in each block (5m vs. 60m), so this is not a clean same-horizon two-gate pass. This is a materially cleaner signature than the two prior conditioning attempts on this same candidate (overnight efficiency, gap magnitude — both NULL, no comparable consistency).

## 5. Classification

**MARGINAL for the HIGH-illiquidity discrimination account.** Does not clear the two-gate standard at any single horizon, but the full 10/10-cell sign consistency is genuinely more corroborated than a typical NULL discrimination result. Does not alter v22.26's own pooled MARGINAL classification for the underlying unconditioned candidate, which stands unchanged. Not escalated further this session (no year-by-year replication or robustness work) given the horizon mismatch between the two significant cells.

**Segment tally on Roll-spread conditioning, updated:** 4 candidates tried (v22.331 NULL, v22.332 MARGINAL/one-cell, v22.333 NULL, this screen MARGINAL/full-sign-consistency) — 2 of 4 partial/encouraging, 2 of 4 clean nulls. A moderately more productive lever than the now-exhausted reference-level activity-regime recipe (0/4), though still short of a genuine two-gate pass anywhere.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched.
