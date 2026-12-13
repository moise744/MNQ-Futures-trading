# MNQ Doji-Cluster Breakout — Cluster Volume Conditioning — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.328+)
**Status:** Track B, continuing the systematic filter-recipe application. Budget-free Discovery-phase, no variant budget consumed. **NULL for the discrimination hypothesis — the already-known dev-null/validation-significant shape persists across both LOW and HIGH volume, undiscriminated.**

## 1. Motivation

Applies the reference-level activity-regime filter recipe to the Doji-cluster breakout candidate (v22.273/282, MARGINAL — real, gross continuation effect that does not clear cost-net significance in either block). Distinct from the already-tried Roll-spread liquidity conditioning on this same candidate (v22.293, NULL) — this uses the cluster's own accompanying **volume** directly. HIGH-volume (genuine, heavily-contested standoff, favoring a stronger continuation once resolved) vs. LOW-volume (thin, low-conviction lull, favoring a weaker/reverting breakout) tested equally.

## 2. Construction

`scripts/mnq_doji_cluster_volume_conditioning_evidence_gathering.py`. Reuses the frozen Doji-cluster-breakout event population verbatim; each event tagged with the mean volume of its own cluster's own bars, terciled within each block.

## 3. Result

| Block | LOW volume | MID volume | HIGH volume |
|---|---|---|---|
| Dev (n≈302-303 each) | ns at all 3 | ns at all 3 | ns at all 3 (continuation lean) |
| Validation (n=295 each) | ns 5m; **SIG 10m (p=0.0133), SIG 15m (p=0.0333)**, continuation | ns at all 3 | ns 5m/10m; **SIG 15m (p=0.0173)**, continuation |

Development shows no significant cell in any tercile. Validation shows significant continuation in **both** LOW and HIGH volume (but not MID) — essentially the identical dev-null/validation-significant pattern already documented for the unconditioned pooled candidate (v22.273), now visible in two of the three volume terciles rather than concentrated in either extreme.

## 4. Interpretation

Neither the HIGH-volume account nor the LOW-volume account is cleanly confirmed — the pattern (present in LOW and HIGH, absent in MID) does not match either account's own predicted monotonic ordering. Cluster volume does not discriminate the candidate's own already-known dev-null/validation-significant instability; the underlying effect (already checked via year-by-year replication at v22.273, finding 3 of 6 years individually significant spanning both blocks — not a single-year artifact) appears largely independent of the volume regime at the cluster itself.

## 5. Classification

**NULL for the discrimination hypothesis.** Does not alter the underlying candidate's own MARGINAL classification (v22.273/282), which stands on its own already-established evidence.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched.
