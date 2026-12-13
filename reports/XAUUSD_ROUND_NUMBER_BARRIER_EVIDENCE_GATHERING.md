# XAU/USD Round-Number ($25) Barrier Crossings

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.104)
**Purpose:** one of four candidates tried for an independent second XAU/USD-OHLC trial (to make `XAUUSD_ARLB1`'s own DSR calculation meaningful), per owner instruction. Budget-free Discovery-phase screen — not a pre-registered hypothesis.

## 1. Construction

Same classical construction already tested on MNQ (v19.25, MARGINAL), built fresh on XAU/USD. Round levels = multiples of $25 (a comparable granularity to MNQ's own "multiples of 100 index points" relative to each instrument's own price scale). First bar per NY-session day whose own close crosses a round level (relative to the prior bar's own close) defines the event; forward return signed onto crossing direction. Causality verified before testing: a crossing is a genuinely real-time, causally-confirmable event, no retrospective dependency. Standard dev 2020-2022/validation 2023-2025 split, `scripts/xauusd_round_number_barrier_evidence_gathering.py`.

## 2. Result

| Block | n crossings | 5m | 10m | 15m |
|---|---|---|---|---|
| Dev | 7,628 | not sig. | not sig. | **p=0.0467**, continuation |
| Validation | — | not sig. | not sig. | p=0.1587 (sign flips negative) |

Development shows a weak, only-just-significant continuation effect at 15m (positively signed at all 3 horizons, only 1 of 3 cells clears significance). Validation shows no significant cell anywhere and the sign flips negative at 15m. Validation's own MAE/MFE ratio (computed as part of this screen's own diagnostic) lands at essentially exactly 1.000 — the same signature this program has repeatedly read (e.g. v21.4 on MNQ) as consistent with competitive equilibrium pricing a naive pattern down to precisely break-even.

## 3. Classification

**MARGINAL** — a narrow, single-cell development effect that does not survive validation. Does not clear the two-gate standard required to serve as a qualifying second XAU/USD-OHLC trial. Not registered.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget.
