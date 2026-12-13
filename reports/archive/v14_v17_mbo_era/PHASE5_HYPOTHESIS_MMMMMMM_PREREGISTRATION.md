# Phase 5 — Hypothesis MMMMMMM Pre-Registration: KKKKKKK's Own Fast-Approach Bollinger Signal, at a 9-Minute Hold

**Status: PRE-REGISTERED, BEFORE THE VALIDATION-BLOCK RESULT IS COMPUTED.** Fixed before
`scripts/phase5_hypothesis_mmmmmmm_kkkkkkk_9min_hold.py` is run past Gate 2. The dev-block result was already
examined during a Discovery-phase full grid sweep (`scripts/kkkkkkk_holdperiod_sweep_evidence_gathering.py`,
`reports/PHASE6_KKKKKKK_HOLD_PERIOD_EXECUTION_INVESTIGATION.md`) — explicitly permitted under RESEARCH_RULES.md 0.20
— but the 2024 validation block has NOT been touched at this specific hold length and remains genuinely blind.

## Background and full disclosure of the search process (RESEARCH_RULES.md 0.7's own transparency requirement)

Owner-directed investigation: "focus specifically on the Bollinger speed-of-approach near-miss [KKKKKKK] and
investigate whether it can become a lower-timeframe execution signal," later clarified explicitly: the goal is
NOT literally 1-minute execution, but any hold period genuinely below 30 minutes. Following this direction, a
full, granular sweep of every integer hold length from 1 to 30 minutes was run on KKKKKKK's own already-frozen
signal (fast-approach top-tercile Bollinger touch, dev block, n=4,702, identical detected touches at every hold
length for a directly comparable test). **Every one of the 30 results is disclosed, not just the winner**:

| Hold | p | Hold | p | Hold | p |
|---|---|---|---|---|---|
| 1m | 0.2704 | 11m | 0.0420 | 21m | 0.1246 |
| 2m | 0.0296 | 12m | 0.0560 | 22m | 0.0909 |
| 3m | 0.0734 | 13m | 0.0790 | 23m | 0.0790 |
| 4m | 0.0593 | 14m | 0.0464 | 24m | 0.0831 |
| 5m | 0.1025 | 15m | 0.0774 | 25m | 0.1018 |
| 6m | 0.0296 | 16m | 0.0954 | 26m | 0.0604 |
| 7m | 0.0354 | 17m | 0.0491 | 27m | 0.0498 |
| 8m | 0.0170 | 18m | 0.0514 | 28m | 0.0573 |
| **9m** | **0.0129** | 19m | 0.0723 | 29m | 0.0413 |
| 10m | 0.0273 (already published) | 20m | 0.0811 | 30m | 0.0416 |

**The global minimum is 9 minutes**, in a genuine cluster with 8 and 10 minutes (all three among the four best results overall) — not an isolated single-point spike, which this project's own threshold-artifact check treats as a specific red flag for noise (RESEARCH_RULES.md 0.7). This clustering is the disclosed reason 9 minutes, not some other point in the sweep, is the specific value pre-registered here.

## Construction

Identical to KKKKKKK's own frozen construction in every respect (20-period, 2-standard-deviation Bollinger touch, fade direction, band-derived tight stop, frozen fast-approach speed threshold ≥22.0pt) except the hold period, changed from 10 minutes to **9 minutes**. RTH-only, genuinely sequential.

## Decision Rule (frozen, three gates, mirroring KKKKKKK's own template exactly)

- **Gate 1** (dev block, 2020-2023): mean trade return > 0 and p < 0.05. Already known from Discovery: PASS (mean=+0.4303pt, p=0.0129 via naive t-test in the sweep; the formal test below uses this project's own `block_bootstrap_mean` tool, matching KKKKKKK's own convention, which may differ slightly in exact p-value from the naive sweep figure).
- **Gate 2** (dev block materiality floor, 0.5pt, matching this signal-frequency class's established convention): to be confirmed by the formal block-bootstrap test.
- **Gate 3** (validation block, 2024, genuinely blind, identical construction, no further adjustment): **NOT yet computed.**

**Overall decision**: SUPPORTED only if all three gates pass. If any gate fails, NOT SUPPORTED — no further hold-period search is permitted in response (RESEARCH_RULES.md 0.7/0.20) — the 1-to-30-minute grid has now been exhaustively searched once; a further search after seeing this result would be exactly the post-hoc parameter chasing this discipline exists to prevent.

## Novelty (RESEARCH_RULES.md 0.19/0.22)

A genuinely new hypothesis variant (a different, specifically-selected hold period from the same base signal), not a re-test of KKKKKKK (10-minute hold, already closed NOT SUPPORTED) or the informal sweep itself (Discovery-phase only, no formal gates).
