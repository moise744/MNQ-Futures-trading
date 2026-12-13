# MNQ: Mega-Cap Constituent Earnings-Reaction Spillover

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.143)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. MNQ-OHLC ledger unaffected (2/60 used). Tested on independent merit.

## 1. Construction

A genuinely fresh construction never tested in this program: does an individual mega-cap constituent's own earnings-reaction return (AAPL, AMZN, GOOGL, META, MSFT — already-owned data, full 2020-2023 coverage) predict MNQ's own forward return — an index-level "spillover/read-through" effect. `scripts/mnq_megacap_earnings_spillover_evidence_gathering.py`. Disclosed coverage limitation: narrower split used (dev 2020-2021, validation 2022-2023). Reaction day correctly identified from each earnings date's own BMO/AMC timing.

**Mechanism, named loser**: SPILLOVER/READ-THROUGH (a large earnings beat/miss carries genuine sector-wide information other constituents/the index haven't digested) vs. NO-RELATIONSHIP (idiosyncratic, company-specific news), both tested equally.

## 2. Result

| Block | 1d | 3d | 5d |
|---|---|---|---|
| Dev (n=40) | not sig. (spillover) | not sig. (contradicts) | not sig. (contradicts, p=0.065 near-miss) |
| Validation (n=40) | not sig. (contradicts) | not sig. (spillover) | not sig. (spillover) |

No significance anywhere; the sign is inconsistent between blocks at every horizon except 1d (where both also disagree).

## 3. Classification

**NULL** — no detectable earnings-reaction spillover from individual mega-cap constituents into MNQ's own forward return, at least at this sample size (n=40/block, a genuine, disclosed power limitation given only ~16-17 earnings dates per stock over the covered window).

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget.
