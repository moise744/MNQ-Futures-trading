# MNQ Cross-Market Lead-Lag: Nikkei 225 and DAX — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.164)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. MNQ-OHLC ledger unaffected (2/60 used).

## 1. Motivation

Continuing the fourth-independent-edge search: does an independent foreign index's own session return — Nikkei 225 (Asian session) or DAX (European session) — predict MNQ's own next RTH-session return? Genuinely distinct from every prior overnight construction (all of which use MNQ's own overnight price action, not an independent foreign market's).

**Mechanism, named loser:** risk-sentiment transmission across time zones (Asia → Europe → US), with slow-to-react local participants the losing side if a global shift continues (CONTINUATION); vs. a REVERSION account (foreign-session moves are idiosyncratic and correct by the time the US session opens) — both tested. Disclosed coverage limitation: data covers 2020-2023 only, narrowing dev (2020-2021)/validation (2022-2023).

## 2. Construction

`scripts/mnq_nikkei_dax_leadlag_evidence_gathering.py`. Daily resolution. Causal (already-closed) foreign-index daily return → MNQ's own forward 1-day RTH return.

## 3. Result

| Index | Block | n | r | p |
|---|---|---|---|---|
| Nikkei 225 | Dev (2020-2021) | 514 | +0.0570 | 0.1967 |
| Nikkei 225 | Validation (2022-2023) | 514 | +0.0769 | 0.0814 |
| DAX | Dev (2020-2021) | 516 | **−0.2116** | **0.0000** |
| DAX | Validation (2022-2023) | 514 | −0.0226 | 0.6097 |

**Nikkei 225**: both blocks lean continuation, same sign, neither individually significant (validation is the closer near-miss, p=0.081) — a directionally consistent but statistically inconclusive lean.

**DAX**: development is decisively significant (reversion-leaning) but validation fades to near-zero — the program's own recurring "real dev effect, fails validation" shape.

## 4. Classification

**Nikkei 225: NULL** — neither block clears significance; the sign-consistent lean is disclosed honestly but does not meet this program's bar for MARGINAL (which requires at least one block to actually clear significance).

**DAX: MARGINAL** — a real, decisive development effect that does not survive validation.

Neither index supplies the fourth independent directional edge. Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
