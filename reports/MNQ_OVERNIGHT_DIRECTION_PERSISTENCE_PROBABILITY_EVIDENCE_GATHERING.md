# MNQ Overnight-Session Direction Persistence — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.397)
**Track:** Track B, autonomous continuation, under the v22.385 conditional-directional-probability objective
**Status:** Discovery-phase screen — NOT a pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger, 3/60 used, unaffected). `MNQ_CAA1`/`MNQ_SMBR1`/`MNQ_MDEHV1`/`XAUUSD_ARLB1` entirely untouched.

## 1. Motivation

The directional (Question B) companion to the now-established overnight MAGNITUDE-persistence chain: overnight range persists night-to-night (v22.382, PROMISING/EXPLORATORY, decisive two-gate pass, 6/6-year replication) and overnight swing-point density persists night-to-night (v22.381, same shape). Does the overnight session's own net DIRECTION (open-to-close sign) also persist from one night to the next, or is direction — unlike magnitude — memoryless at this timescale? Directly mirrors the already-closed intraday analogue at a coarser granularity: v22.390 asked the identical question at the 30-minute RTH-block scale and found a decisive, well-powered NULL (P(continuation) essentially exactly 0.50 in both blocks and every individual year). This screen asks whether that same "magnitude persists, direction doesn't" texture holds one level up, at the full overnight-session scale.

## 2. Construction

Reuses the already-verified `build_daily()` overnight-session infrastructure from `mnq_overnight_swing_count_rth_evidence_gathering.py` verbatim (the K=3 fractal-swing overnight-window slicer, 16:00 ET prior close through 09:30 ET RTH open) — only `overnight_ret` is used here. Primary output, per the v22.385 refinement: the conditional directional probability P(night t+1's own overnight return has the same sign as night t's own overnight return) tested against null 0.5, with the mean signed forward return reported alongside as effect-size context, never as the primary test. Standard dev 2020-2022/validation 2023-2025 split.

## 3. Result — a genuine sign flip, not a near-miss

| Block | n | P(continuation) | 95% CI | prob p | mean signed next-night return | ret p |
|---|---|---|---|---|---|---|
| Dev (2020–2022) | 772 | 0.4858 | [0.452, 0.522] | 0.4980 | −4.91bp | 0.1093 |
| Val (2023–2025) | 771 | 0.5344 | [0.499, 0.569] | 0.0587 | +3.24bp | 0.2613 |

Development leans slightly toward reversal, validation leans toward continuation — the two blocks disagree in sign on both the probability metric and the mean-return metric (internally consistent within each block, but opposite across blocks). This is not the dev-insignificant/validation-significant same-sign asymmetry Part I §10 flags for escalation (the signs differ), so no year-by-year replication exception was warranted — a full year-by-year check was run anyway for completeness.

**Year-by-year:**

| Year | n | P(continuation) | p |
|---|---|---|---|
| 2020 | 258 | 0.5155 | 0.741 |
| 2021 | 257 | 0.4786 | 0.495 |
| 2022 | 257 | 0.4630 | 0.203 |
| 2023 | 256 | 0.5273 | 0.431 |
| 2024 | 259 | 0.5174 | 0.597 |
| 2025 | 256 | 0.5586 | 0.124 |

No individual year approaches significance; the years themselves split roughly 3-3 around 0.50 with no discernible trend across the 6-year window.

## 4. Classification

**NULL, decisively.** No conditional directional probability detected at the overnight-to-overnight scale — the closest thing to a signal (validation's own P=0.534, p=0.0587) is a near-miss in the *opposite* direction from development's own lean, not a fading real effect.

## 5. Interpretation

This is now the second timescale (after the 30-minute intraday RTH block, v22.390) at which MNQ shows the identical decoupling: **magnitude persists, direction does not.** The overnight session's own realized range and swing-point complexity both carry genuine forward information about the *next* night's own range and complexity — but the overnight session's own net direction carries essentially none about the next night's own net direction. This reinforces the program's own repeated cross-cutting finding (v22.31, v22.390) that MNQ's genuinely persistent structure lives specifically in the volatility/activity dimension, not the directional one, and that this decoupling is not an artifact of any one sampling resolution — it now holds at both a 30-minute intraday scale and a full overnight-session scale.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
