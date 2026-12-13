# MNQ — CFTC Dealer/Intermediary Net Positioning → Forward Weekly Direction

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.41)
**Status:** Discovery-phase screen, OHLC+options-adjacent (Part I §3). Budget-free (Part II §II.12) — no variant budget consumed.
**Script:** `scripts/mnq_cot_dealer_positioning_direction_evidence_gathering.py`

## 1. Motivation

A genuinely fresh CFTC Commitment-of-Traders category never tested in this program: Dealer/Intermediary net positioning in the full-size E-mini Nasdaq-100 futures contract, distinct from the already-tested Asset Manager and Leveraged Fund categories (v20.4, both NULL). Dealers/Intermediaries (banks, broker-dealers) are a structurally different participant type — predominantly market-makers and options-book hedgers facilitating client flow, not directional, conviction-driven position-takers.

## 2. Mechanism and named loser (Part II §II.6)

**Mirroring account**: since dealers largely take the other side of client flow, their own net position substantially reflects mechanical hedging demand — extreme dealer positioning could itself proxy for extreme, potentially crowded *client* positioning in the opposite direction, a genuinely different causal story from Asset Manager/Leveraged Fund positioning (which is itself the client-side conviction position). **Informed-flow account**: if dealer positioning shifts instead reflect dealers' own informed adjustment to changing conditions, a rising net-long could predict continued strength. Both tested with equal seriousness.

## 3. Construction

NQ (full-size E-mini) used as a disclosed proxy for MNQ's own institutional positioning, per the already-established convention (v20.4). Reuses the exact publish-lag/panel-construction infrastructure from that screen verbatim (`next_monday_strictly_after`, `build_panel`, `run_block`) — only the data source (Dealer, not Asset Manager/Leveraged Fund) differs. Standard dev 2020-2022 / validation 2023-2025 split.

## 4. Results

| Block | n | r | p |
|---|---|---|---|
| Dev | 156 | +0.0194 | 0.8100 |
| Val | 155 | −0.0010 | 0.9902 |

## 5. Interpretation

**A decisive, clean null.** Both correlations sit essentially at zero (r=0.019 and r=−0.001) — not merely non-significant, but genuinely uninformative, with no lean in either direction in either block. Unlike most null results in this program, there is no development-block effect of any kind to be skeptical about; dealer/intermediary positioning simply shows no detectable relationship with MNQ's own forward weekly return in either the mirroring or informed-flow direction.

**Classified NULL.** Closes out the third and final major CFTC COT participant category available for NQ E-mini futures (Asset Manager, Leveraged Fund, and now Dealer/Intermediary — all three NULL).

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
