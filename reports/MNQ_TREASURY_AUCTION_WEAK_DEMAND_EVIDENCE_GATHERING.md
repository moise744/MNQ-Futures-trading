# MNQ Reaction to Weak Treasury Auction Demand — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.163)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. MNQ-OHLC ledger unaffected (2/60 used).

## 1. Motivation

Continuing the fourth-independent-edge search with a genuinely fresh, never-used data source: US Treasury note auction results (`data/treasury_auctions/notes_raw.json`). A weak auction (low bid-to-cover ratio relative to that tenor's own recent history) signals soft demand for government debt — a well-documented bond-market-stress channel that macro commentary links to rate/inflation-concern spillover into high-duration growth equities.

**Mechanism, named loser:** weak demand forces primary dealers to absorb more supply at a higher yield, a real balance-sheet cost plausibly preceding broader de-risking (predicting MNQ weakness); a contrarian/no-information account (already telegraphed via pre-auction trading) tested equally.

## 2. Construction

`scripts/mnq_treasury_auction_weak_demand_evidence_gathering.py`. Bid-to-cover ratio causally z-scored within each tenor's own auction history (avoiding mixing structurally different tenor levels); bottom-decile (pooled by date across tenors) defines a weak-auction event; forward MNQ return from the auction day's own RTH close (results announced ~1pm ET, genuinely known before the close) at 1/3/5 trading days. Disclosed coverage limitation: auction data ends 2024-12-26, narrowing the validation window.

## 3. Result — a genuine, disclosed power limitation

Only 32 total weak-auction event dates across the full 2020-2024 sample (19 development, 12 validation) — auctions are inherently infrequent (roughly monthly per tenor), and the bottom-decile filter further thins an already-small population.

| Block | Horizon | n | mean | p |
|---|---|---|---|---|
| Dev (2020-2022) | 1d | 19 | −0.002167 | 0.6915 |
| Dev | 3d | 19 | −0.004448 | 0.4946 |
| Dev | 5d | 19 | +0.000889 | 0.9303 |
| Validation (2023-2024) | all | 12 | — | too few, skipped |

Development shows no significant cell and an inconsistent sign across horizons (weakness at 1d/3d, strength at 5d); validation has too few events (n=12) to test at all.

## 4. Classification

**BLOCKED** (Part I §23) — cannot be reliably tested given the genuine rarity of both auctions themselves and the bottom-decile filter applied to them. Not classified NULL, since development's own small sample does not represent an adequately-powered test. A less restrictive threshold (e.g., bottom quartile rather than decile) or pooling all tenors' auctions without the weak-demand filter (testing every auction date, not just weak ones) are reasonable future refinements, not pursued here to avoid a post-hoc search for a threshold that produces enough events (Part I §12).

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
