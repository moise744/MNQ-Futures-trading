# MNQ: Plain Daily-Close Streak Persistence — Searching for a Genuine Momentum Edge

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.137)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. MNQ-OHLC ledger unaffected (2/60 used). Directly motivated by the search for a mechanism that does NOT share the mean-reversion-adjacent exposure of the project's own two star candidates.

## 1. Construction

A genuinely fresh daily-resolution streak construction, distinct from every prior intraday streak screen and from the magnitude-based multi-day extreme-move construction (v22.128, which requires an extreme z-scored move): plain daily-close direction persistence, no magnitude requirement at all. `scripts/mnq_daily_streak_continuation_evidence_gathering.py`. Event = the first day a same-direction streak reaches length 3 (fully causal); forward 3-day and 5-day return signed onto streak direction.

**Mechanism, named loser**: CONTINUATION (a sustained, still-unfolding trend under-reacting participants chase) vs. REVERSAL (an overextended run vulnerable once trend-followers are fully positioned), both tested equally — this program has repeatedly found most of its own directional constructions lean mean-reverting whenever they lean anywhere at all (v22.31); this screen specifically hoped to find the opposite, a genuine momentum edge, but did not assume one in advance.

## 2. Result

| Block | 3d | 5d |
|---|---|---|
| Dev (n=99) | not sig., reversal | not sig., reversal |
| Validation (n=94/95) | not sig., reversal | not sig., essentially flat |

No significance anywhere; the sign leans reversal (not the hoped-for momentum) in 3 of 4 cells, essentially flat in the fourth.

## 3. Classification

**NULL.** Once again, no genuine momentum/continuation signal emerges even in a construction with no magnitude requirement at all — consistent with this program's own repeated cross-cutting finding that directional constructions on MNQ lean mean-reverting whenever they lean anywhere. This does not itself supply the genuinely diversifying, non-mean-reversion-adjacent mechanism the current search is looking for; that search continues.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget.
