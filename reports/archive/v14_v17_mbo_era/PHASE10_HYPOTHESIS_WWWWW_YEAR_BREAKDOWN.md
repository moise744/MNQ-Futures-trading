# Phase 10 — Budget-Free Diagnostic: Hypothesis WWWWW's Dev-Block Signal Is a 2020 Artifact

**Not a new hypothesis test — a year-by-year characterization of the already-closed Hypothesis WWWWW dev-block
result (RESEARCH_RULES.md 0.7/0.20: a diagnostic characterizing a closed result, not a reopening). Not logged against
the MNQ variant budget.**

## Motivation

WWWWW (`reports/PHASE5_HYPOTHESIS_WWWWW_RESULTS.md`) found a strong pooled dev-block mean-reversion signal
(prior-day RTH close vs. own RTH-only VWAP → next-day RTH move; n=1030, r=−0.0897, p=0.0039) that reversed sign
on genuinely blind 2024 validation data (r=+0.0818, p=0.19). This is the second consecutive directional
hypothesis this session (after VVVVV) to show this exact failure shape. Before searching for further new
candidates, checking whether the pooled dev-block signal was itself concentrated in one anomalous year — a
pattern this project has documented repeatedly for other MNQ constructions — is directly useful due diligence.

## Result

| Year | n | r | p |
|---|---|---|---|
| **2020** | 257 | **−0.3018** | **0.0000** |
| 2021 | 257 | −0.1209 | 0.0530 |
| 2022 | 257 | −0.0420 | 0.5026 |
| 2023 | 256 | +0.0644 | 0.3045 |
| (validation) 2024 | 258 | +0.0818 | 0.1904 |

**A clean, monotonic decay, not a stable pooled effect distributed across years.** 2020 alone shows an
enormous, decisive effect (r=−0.30, an order of magnitude larger than any other single year) — plausibly
driven by the COVID-crash period's own extreme, V-shaped whipsaws, where an overextended close relative to the
day's own volume-weighted price was mechanically likely to snap back the next day amid violently oscillating
conditions. The effect decays through 2021 (a near-miss), is essentially gone by 2022, and has already flipped
sign by 2023 — before 2024's own validation block continues that same flipped sign. **The pooled dev-block
statistic (r=−0.0897, p=0.0039) is substantially an artifact of 2020's own extreme, non-representative
conditions being averaged together with three years and a validation year showing no comparable pattern (and
trending toward the opposite sign).**

## Interpretation and disposition

**Does not change WWWWW's own frozen NOT SUPPORTED disposition** (RESEARCH_RULES.md 0.7/0.20) — this diagnostic
explains, rather than reopens, an already-closed result. **A genuinely useful, disclosed lesson for this
session's ongoing directional search**: this is now at least the second time (see also this project's own
already-documented pattern for several other MNQ constructions, e.g. the small-stop/1-minute family's WWW/XXX
Bollinger-touch signal, per `SMALL_STOP_1MIN_FAMILY_CONSOLIDATED_STATUS.md`) that a pooled 2020-2023 dev-block
signal has turned out to be substantially a 2020-specific artifact rather than a stable, cross-regime property
— any future Discovery-phase candidate showing a promising pooled dev correlation should be year-checked
before spending a scarce trial on it, specifically to rule out this exact failure mode in advance rather than
discovering it only after a formal validation-block failure.

**Not pursued further this round**: a "2021-2023-only" or "excluding 2020" version of the WWWWW construction
would be a genuinely new, freshly-motivated hypothesis (RESEARCH_RULES.md 0.19) if tested — not performed here, since
the year breakdown above shows the effect is not merely diluted by 2020 but has actively reversed sign by 2023
and stayed reversed through 2024, meaning a 2020-excluded version would most likely test the OPPOSITE sign
from WWWWW's own original prediction, and doing so in direct response to this exact diagnostic would risk the
same post-hoc re-specification RESEARCH_RULES.md 0.7 exists to prevent.
