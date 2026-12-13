# MNQ Pre-Lull/Post-Lull Direction Alignment — Conditional Directional Probability

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.392)
**Track:** Track B, autonomous continuation, under the owner's own v22.385 refined objective (conditional directional probability as primary output, no thresholds/entries/stops/filters).
**Status:** Discovery-phase screen — NOT a pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger, 3/60 used, unaffected). `MNQ_CAA1` entirely untouched. A genuinely NEW base mechanism.

## 1. Motivation

A genuinely fresh session-transition construction, mirroring the overnight-gap alignment logic but at an intraday scale: does the direction of the 15 minutes immediately BEFORE MNQ's own lowest-volume midday lull (11:45-12:00 ET, preceding the already-established "lunch doldrums" window, v22.125-126) predict the direction of the 15 minutes immediately AFTER it (13:15-13:30 ET)? Distinct from the overnight close-to-open gap (v22.26 family) and from the midday-lull BREAKOUT construction itself (v22.125-126, tests a breakout of the lull's own range, not alignment across it).

## 2. Construction

RTH-only, pure OHLC. `pre_lull_direction` = sign of the log return from 11:45-12:00 ET; target = sign of the log return from 13:15-13:30 ET. Primary output: P(post-lull direction matches pre-lull direction) vs. null 0.5. CONTINUATION vs. EXHAUSTION/REVERSAL tested with equal seriousness.

## 3. Result

| Block | n | P(continuation) | p (vs 0.5) | mean signed return | p (return) |
|---|---|---|---|---|---|
| Dev | 742 | 0.512 | 0.5253 | −0.000070 | 0.2627 |
| Val | 732 | 0.485 | 0.4413 | +0.000027 | 0.6407 |

**Year-by-year:**

| Year | n | P(continuation) | p |
|---|---|---|---|
| 2020 | 244 | 0.533 | 0.3340 |
| 2021 | 249 | 0.522 | 0.4633 |
| 2022 | 249 | 0.482 | 0.5760 |
| 2023 | 243 | 0.494 | 0.9800 |
| 2024 | 245 | 0.514 | 0.5667 |
| 2025 | 244 | 0.447 | 0.1120 |

## 4. Classification

**NULL, decisively.** P(continuation) sits essentially at chance in both blocks (0.512, 0.485), and every individual year stays within a narrow 0.45–0.53 band with no year approaching significance.

## 5. Interpretation

Momentum immediately preceding MNQ's own lowest-volume midday window does not carry through the low-liquidity gap to reassert itself afterward — the intraday midday lull behaves like genuine noise-introducing dead time rather than a brief pause in an otherwise-persistent trend. Consistent with this program's own repeated finding (v22.390, and now this) that MNQ's own directional persistence, where it exists at all, is concentrated at coarser (daily/multi-day) rather than finer intraday granularities.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
