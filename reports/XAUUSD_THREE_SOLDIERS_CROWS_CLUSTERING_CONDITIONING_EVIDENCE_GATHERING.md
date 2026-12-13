# XAU/USD Three Soldiers/Crows: Does the Clustering-Ratio Classifier Rescue the Cost-Rejected Candidate?

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.149)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. XAU-OHLC ledger unaffected (1/60 used). Tested on independent merit.

## 1. Motivation

The Three White Soldiers/Black Crows candidate on XAU/USD (v22.121, MARGINAL with 6/6-year sign consistency) was decisively REJECTED on realistic cost (v22.122, both blocks significantly negative net of real spread). Directly motivated by the same lever that rescued the MNQ multi-day extreme-move candidate (v22.133: volume-conditioning selected a larger, cost-surviving subset) — and by the clustering-ratio classifier's own just-completed, decisive validation on XAU/USD (v22.148) — this tests whether conditioning on the HIGH-clustering tercile (predicting larger forward moves) recovers enough magnitude to survive cost here too. `scripts/xauusd_three_soldiers_crows_clustering_conditioning_evidence_gathering.py`.

## 2. Result — no rescue, decisively

| Tercile | Dev | Validation |
|---|---|---|
| LOW clustering | net −0.274, p=0.0000, 36.8% win | net −0.359, p=0.0000, 36.9% win |
| MID clustering | net −0.206, p=0.0000, 41.8% win | net −0.386, p=0.0000, 38.8% win |
| HIGH clustering | net −0.363, p=0.0000, 38.5% win | net −0.313, p=0.0000, 43.8% win |

**Every single tercile in both blocks remains decisively net-negative** — clustering-ratio conditioning provides no rescue whatsoever, unlike the MNQ multi-day candidate's own volume-conditioning result. The original gross edge (1-2bp) was simply too small relative to real transaction costs regardless of which volatility regime it occurred in.

## 3. Classification

**REJECTED, confirmed robustly** — this closes the Three Soldiers/Crows family on XAU/USD conclusively; no conditioning variable tried (volume in the original construction's own spirit, now clustering-ratio) rescues it. A useful contrast to the MNQ multi-day candidate: magnitude-conditioning rescues a candidate only when the underlying occurrences have genuinely heterogeneous magnitude to begin with — here, apparently, they do not (all three terciles show broadly similar, uniformly-too-small net returns).

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget.
