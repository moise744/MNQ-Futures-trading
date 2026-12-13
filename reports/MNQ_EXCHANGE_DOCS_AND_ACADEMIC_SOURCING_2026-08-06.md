# Discovery-Phase Sourcing Pass: Exchange Documentation and Fresh Academic Research (2026-08-06)

**Status: Discovery only (RESEARCH_RULES.md §0.20) — no hypothesis proposed, no profitability claim made.** Prompted by
this session's own Post-Closure Evaluation conclusion (`config/project_config.yaml`'s `post_closure_evaluations`
field, 2026-08-06 entry) that the two exhausted mechanism-discovery sources (`books/`, `video_transcripts/`)
should give way to the two RESEARCH_RULES.md §0.15-named sources this project has drawn on least directly: **exchange
documentation and rulebooks**, and **fresh academic research** not already cited in prior survey work. This
report documents a genuine attempt at both, using `WebSearch`/`WebFetch` (confirmed usable this session, unlike
the domain-level blocks that stopped the Category 6 CPI/NFP data-acquisition attempts — see
`MNQ_EDGE_DISCOVERY_PHASE_SURVEY.md` Category 6), and its honest result: **no new candidate mechanism**.

## 1. What was checked

**CME Group exchange documentation** (contract specs, FAQ, rule filings) for MNQ/NQ:
- Contract specs and price-limit structure (7%/13%/20% bands, 8:30am–3:00pm CT) — standard, publicly known,
  and would produce far too few events in the 2020–2025 sample to test with any power (comparable to, or worse
  than, the already-disclosed small-n problems in Hypotheses F/H).
- CME's Micro E-mini market maker program (introduced to assure continuous two-sided on-screen quoting) — an
  execution-quality/liquidity-provision mechanism, not a directional signal. Its likely effect (tighter,
  more competitive quoting) is consistent with, not a challenge to, this project's own already-closed v14.0
  finding that MNQ's touch is structurally dominated by fast, competitive liquidity provision — testing it
  further would most likely reconfirm a closed finding, not surface a new one.
- Block trade minimum thresholds and EFP mechanics for E-mini/Micro E-mini equity index products — genuine
  market-structure detail, but concerns options blocks and large institutional delta-hedging mechanics with
  no clear, MNQ-observable, retail-accessible directional implication.
- Nasdaq-100 quarterly rebalancing (Mar/Jun/Sep) and annual December reconstitution (coinciding with
  quadruple witching) — confirmed the precise scheduling mechanics, but this candidate (index
  rebalancing/witching-day order-flow effects) was **already explicitly considered and rejected** during the
  Johnson DMA book reading (`PHASE1_JOHNSON_DMA_KNOWLEDGE_MAP_AND_MECHANISM_CATALOG.md` §2.8): the mechanism
  is real, but its named "loser" (arbitrageurs closing cash positions against derivative settlement prices) is
  itself a professionally-arbitraged population, not a retail-accessible one, and the book's own account of
  arbitrageur behavior on witching days was described as the mechanism's undoing as a retail edge, not a
  reason to expect one. Nothing found this pass changes that assessment — per RESEARCH_RULES.md §0.22, confirming
  scheduling mechanics is not new evidence about tradability or a previously-missed loser, so this is **not**
  reopened.

**Fresh academic/practitioner research** (2025–2026 publications, arXiv q-fin.TR listings):
- Retail futures participation and Micro E-mini liquidity have both grown substantially (MNQ ~2.2M
  contracts/day as of late 2025, spreads now 1–2 ticks, liquidity "rivaling full-sized contracts" per industry
  commentary) — this is a market-structure *trend*, not a mechanism, and if anything reinforces rather than
  challenges the existing closed finding that MNQ's touch is a highly competitive, speed-dominated market
  (more liquidity and tighter spreads make a retail-speed edge at the touch less plausible, not more).
- No new arXiv q-fin.TR paper specific to MNQ, Nasdaq-100 futures, or Micro E-mini microstructure was found
  beyond the already-cited and already-tested arXiv:2607.01550 (small-tick trend decay, informed Hypothesis
  N's staleness disclosure) and arXiv:2606.12872 (event-calendar option pricing, already checked and found
  unusable for the blocked Category 6 candidate). Adjacent papers found (a MACD-sensitivity-calibration
  strategy paper, an ETF/futures-arbitrage-liquidity paper during market crashes, a Polymarket
  microstructure paper) were reviewed by title/abstract only and are either not mechanism-relevant to MNQ's
  own structure, restate already-closed technical-analysis ground, or concern an unrelated market — none
  warranted a full read.

## 2. Disposition: no new candidate

This is a genuine, if modestly-scoped, Discovery-phase attempt at RESEARCH_RULES.md §0.15's two least-used sourcing
categories, not a superficial check — and it produced no new candidate, honestly reported rather than forced.
This **reinforces**, via a fifth largely-independent discovery pass, the same convergent conclusion this
project's prior mechanism-discovery work has reached repeatedly: `MNQ_MECHANISM_DISCOVERY_RESEARCH_MAP_V1/V2`,
the `ACCESSIBLE_TRADING_EDGE_RESEARCH_MAP`, the Johnson DMA book reading, and now this pass all land on
**"(B) interesting mechanisms exist, none currently justify testing"** given this project's own accepted
constraints (MNQ-only single-instrument scope, $400/3%-equity affordability ceiling, no owned options data,
6.7-point-tick-adjacent liquidity now genuinely competitive). Two real, named mechanisms remain **blocked, not
rejected**, exactly as already disclosed: options-dealer gamma/pinning (blocked on unowned options
open-interest data) and pooled scheduled-macro-announcement drift (blocked on unverifiable CPI/NFP calendar
data, `MNQ_EDGE_DISCOVERY_PHASE_SURVEY.md` Category 6) — this pass did not attempt to re-solve either blocker,
since nothing about this session's tooling changes what was already established about those specific data
sources.

## 3. What would change this

Per RESEARCH_RULES.md §0.21, this is a resource-allocation observation, not a claim the search space is exhausted:
a genuinely new mechanism source (a specific academic paper this search didn't surface, a discretionary
trader's account not yet read, a newly-published CME market-structure change) or new evidence for either of
the two blocked candidates above would justify picking this back up. Absent that, per this session's own
Post-Closure Evaluation conclusion, further unprompted searching along this exact path is not obviously more
productive than the categories already checked and found clear this session (engineering, reproducibility,
validation methodology).
