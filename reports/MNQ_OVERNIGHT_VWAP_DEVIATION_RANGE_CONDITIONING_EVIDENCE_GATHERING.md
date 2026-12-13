# MNQ Overnight-VWAP-Deviation — Overnight-Range Conditioning — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.327+)
**Status:** Track B, continuing the systematic application of the "reference-level activity-regime" filter recipe. Budget-free Discovery-phase, no variant budget consumed. **NULL for the discrimination hypothesis — a genuine cross-block ordering instability, not a clean split.**

## 1. Motivation

Applies the proven reference-level activity-regime filter recipe (v22.206-210) to the overnight-VWAP-deviation reversion candidate (v22.49/50) — one of this program's own most thoroughly sign-consistent non-two-gate-passing MNQ candidates (10/10 pooled cells, 9/9 parameter-grid cells, 5/6 individual years, zero sign flips anywhere), never previously conditioned on any activity-regime variable. Uses the overnight session's own raw range (v22.185's own validated magnitude classifier) — the exact reference window the deviation is itself measured against, the same recipe that already sharpened both `MNQ_CAA1` and `XAUUSD_ARLB1`.

**NARROW-range account**: a large deviation on a quiet overnight session more likely reflects a thin-liquidity/stale-quote artifact, reverting more cleanly. **WIDE-range account**: a large deviation on an already-volatile overnight session reflects genuine, still-unresolved price discovery, and the reversion pull should be stronger. Both tested equally.

## 2. Construction

`scripts/mnq_overnight_vwap_deviation_range_conditioning_evidence_gathering.py`. Reuses the frozen overnight-VWAP-deviation event population verbatim (20-day trailing z-score, extreme decile, the candidate's own strongest, most-replicated 60-minute horizon); overnight range terciled within each block.

## 3. Result

| Block | NARROW range | MID range | WIDE range |
|---|---|---|---|
| Dev (n≈50-51 each) | mean −0.0005, p=0.59 (reversion, ns) | mean +0.0007, p=0.65 (continuation, ns) | mean **−0.0032, p=0.0147 (SIG, reversion)** |
| Validation (n=52 each) | mean **+0.0009, p=0.0007 (SIG, continuation)** | mean −0.0007, p=0.36 (reversion, ns) | mean −0.0014, p=0.20 (reversion, ns) |

Development's own only significant cell is WIDE-range/reversion; validation's own only significant cell is NARROW-range/**continuation** — the opposite subgroup, opposite sign, no overlap at all. This is a genuine cross-block ordering instability, not a clean, replicating discrimination in either direction.

## 4. Classification

**NULL for the discrimination hypothesis.** Neither the NARROW nor WIDE account is confirmed consistently across both blocks — a non-generalizing pattern matching the established shape already documented for other regime-split attempts on other candidates (v22.2, v22.74, v22.109). Does not alter the underlying candidate's own MARGINAL classification (v22.49/50), which stands entirely on its own already-established evidence.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched.
