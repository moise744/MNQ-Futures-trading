# MNQ Daily Surprise-Expansion-After-Compression Direction — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.402)
**Track:** Track B, autonomous continuation, under the v22.385 conditional-directional-probability objective
**Status:** Discovery-phase screen — NOT a pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger, 3/60 used, unaffected). `MNQ_CAA1`/`MNQ_SMBR1`/`MNQ_MDEHV1`/`XAUUSD_ARLB1` entirely untouched.

## 1. Motivation

Directly extends Part I §5's own explicitly-flagged open question: "whether the *preceding* structure carries information about the *direction* of the eventual expansion, or only its magnitude." Already tested once at 30-minute RTH-block resolution (v22.168, NULL — a mild, non-significant continuation lean in both blocks). This screen asks the identical question one scale coarser, at full-trading-day resolution, built on the already-validated daily range-persistence classifier's own range_ratio (v22.379, PROMISING/EXPLORATORY for magnitude).

## 2. Construction

RTH-only, pure OHLC. Causal range_ratio = day's own RTH range divided by a trailing 20-day rolling average (shifted one day, matching v22.379's own convention exactly). Day t is COMPRESSED if its own range_ratio sits in the bottom tercile of the trailing distribution (computed within each block separately, this program's own established convention); day t+1 is a SURPRISE EXPANSION if its own range_ratio sits in the top tercile AND day t was compressed. Forward target = day t+2's own full-session return, signed onto day t+1's own net direction (CONTINUATION = positive, EXHAUSTION/REVERSAL = negative). Standard dev 2020-2022/validation 2023-2025 split.

**A genuine construction-adequacy correction disclosed before any result was seen**: the originally-specified decile thresholds (bottom 10%/top 90%) produced only n=2 events per block — the double-decile conjunction is simply too rare to test at all. Loosened once, before any test statistic existed to be rescued (both blocks read "too few observations, skipping"), to tercile thresholds (bottom/top 33%), yielding n≈57-58 events per block.

## 3. Result — a real, decisive development-block effect, opposite sign from the 30-minute version, that fades in validation

| Block | n | P(continuation) | prob p | mean signed next-day return | ret p |
|---|---|---|---|---|---|
| Dev (2020–2022) | 57 | 0.3333 | **0.0240** | −25.08bp | **0.0300** |
| Val (2023–2025) | 58 | 0.5172 | 0.8273 | +4.79bp | 0.3967 |

Development is decisively significant on **both** metrics, in the EXHAUSTION/REVERSAL direction — a surprise expansion following a compressed regime tends to reverse the next day, not continue. Validation fades to essentially exactly chance on both metrics — not a sign flip, a genuine fade to noise.

**Year-by-year:**

| Year | n | P(continuation) | p |
|---|---|---|---|
| 2020 | 12 | 0.1667 | **0.0000** |
| 2021 | 18 | 0.4444 | 0.602 |
| 2022 | 28 | 0.3571 | **0.0450** |
| 2023 | 23 | 0.5652 | 0.398 |
| 2024 | 27 | 0.5185 | 0.798 |
| 2025 | 14 | 0.3571 | 0.315 |

Both individually significant years (2020, 2022) are development-block years — the classic pattern this program has repeatedly documented of a real pooled dev-block effect being concentrated in a subset of its own years. 4 of 6 years lean reversal overall (2020, 2021, 2022, 2025), 2 lean continuation (2023, 2024) — a majority lean, not a clean sweep.

## 4. Classification

**MARGINAL** — a genuine, decisively significant development-block effect on both the probability and mean-return metrics simultaneously (a stronger showing than most MARGINAL candidates in this program's own record, which typically clear only one metric or neither), that does not survive validation. Not escalated further.

## 5. Interpretation

This daily-resolution version shows a materially stronger and more decisive development-block signal than its already-tested 30-minute cousin (v22.168, no significant cell anywhere, only a mild non-significant continuation lean) — and, notably, the opposite qualitative direction: at daily resolution the development-block evidence favors EXHAUSTION (the expansion day was itself a climactic release, leaving little further directional energy), whereas the 30-minute version's own (non-significant) lean favored continuation. This is a genuinely informative scale-dependence, consistent with the broader account that a violent single-day range expansion is closer to a true capitulation/climax event than a 30-minute intraday burst, which more often reflects ordinary, still-unfolding intraday flow. The underlying mechanism does not, however, survive out-of-sample validation at either scale.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
