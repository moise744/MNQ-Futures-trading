# MNQ Overnight-Return × Overnight-Range Conditioning — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.282)
**Status:** Track B, OHLC-native price-structure search per owner redirect (2026-09-10). Budget-free Discovery-phase screen, no variant budget consumed. **NULL for the discrimination hypothesis.**

## 1. Motivation

A genuinely fresh combination of two already-established but never-jointly-tested constructions: the overnight-return-predicts-first-half-hour-RTH-reaction screen (v19.21, MARGINAL — a real, directionally consistent reversal-at-the-open lean that traced substantially to 2020) conditioned on the already-validated overnight-RANGE magnitude classifier (v22.185, PROMISING/EXPLORATORY for forward RTH realized volatility).

**Mechanism, both tested equally**: does the reversal-at-the-open effect concentrate in the LOW-overnight-range subset (a genuine "gap not backed by real participation" account — more likely a thin, stale move to be corrected) or the HIGH-overnight-range subset (a large overnight move that unfolded over real range/participation — more likely genuine, no reversion expected)?

## 2. Construction

`scripts/mnq_overnight_return_range_conditioning_evidence_gathering.py`. Reuses v22.185's own `build_daily_overnight_range` helper verbatim; reuses v19.21's own overnight-return-vs-prior-close and first-half-hour RTH reaction definitions. Overnight range split into within-block terciles. Forward return from RTH open to 09:30+30min, signed onto the overnight return's own direction. Standard dev 2020-2022/validation 2023-2025 split.

## 3. Result

| Block | Subset | n | mean | p |
|---|---|---|---|---|
| Development | LOW-range | 259 | −0.000194 | 0.3313 (ns, reversal) |
| Development | HIGH-range | 258 | −0.000419 | 0.2273 (ns, reversal) |
| Validation | LOW-range | 258 | −0.000108 | 0.5613 (ns, reversal) |
| Validation | HIGH-range | 258 | −0.000277 | 0.4593 (ns, reversal) |

All 4 cells lean REVERSAL (no sign flip), consistent with v19.21's own already-reported directional lean. Neither cell approaches significance. Notably, the HIGH-overnight-range subset shows a consistently LARGER point estimate than the LOW subset in both blocks — the opposite ordering from either pre-registered prediction (neither the "thin move corrects more" nor the "genuine move corrects less" account is confirmed with significance).

## 4. Classification

**NULL for the discrimination hypothesis** — overnight range does not significantly separate a stronger or weaker reaction; the consistently larger HIGH-range point estimate is disclosed as a mild texture, not escalated (neither cell is remotely significant). Does not alter v19.21's own MARGINAL classification for the underlying unconditioned effect, which stands unchanged.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
