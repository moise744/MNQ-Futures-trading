# XAU/USD Multi-Day-Extreme Trigger, Intraday-Only Hold — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.251)
**Status:** Track B (owner-directed 2026-09-08/09, "continue and never stop until we found things" standing instruction). Budget-free Discovery-phase screen, no variant budget consumed. **Classified NULL.**

## 1. Motivation

The intraday-only-hold multi-day-extreme trigger construction — MNQ's own strongest Track B lead by magnitude/cost (v22.236-237, MARGINAL, statistically underpowered but cost-surviving) — applied fresh to XAU/USD. Genuinely distinct question from the already-tested multi-day-HOLD predecessor on XAU/USD (v22.130, NULL, no effect at all on gold) — this bounds the hold to a single NY session, a materially different execution structure never itself tested on this instrument.

**Mechanism, named loser, same as the MNQ version**: REVERSAL (an extreme 3-day cumulative move reflects an overshoot beginning to correct once fresh NY liquidity arrives) vs. CONTINUATION (a genuine 3-day extreme reflects a still-unfolding trend continuing into the next session).

## 2. Construction

`scripts/xauusd_multiday_extreme_intraday_reversal_evidence_gathering.py`. NY-session-only. Trigger = 3-day cumulative NY-session return, z-scored against a trailing 60-day distribution, computed strictly using data through yesterday's own NY close; target = today's own NY-session open-to-close return, signed onto the negative of the trigger's own sign (reversal). Standard dev 2020-2022/validation 2023-2025 split.

## 3. Pooled result — a same-signed dev-insignificant/validation-significant asymmetry

| Block | n | mean (reversal) | p |
|---|---|---|---|
| Development | 188 | −0.000502 | 0.4107 (not significant) |
| Validation | 188 | +0.001240 | **0.0107 (SIGNIFICANT)** |

Both blocks lean the same qualitative direction once the sign convention is disentangled (the raw REVERSAL bet's own p-values differ because development's own point estimate is actually negative for the reversal bet — i.e., development leans CONTINUATION, not reversal). Per Part I §10, this dev-insignificant/validation-significant shape (here, in fact, opposite-signed) requires immediate escalation to a year-by-year check before any conclusion is drawn.

## 4. Year-by-year replication — confirms a genuine regime split, not a real effect

| Year | n | mean | p |
|---|---|---|---|
| 2020 | 64 | −0.001072 | 0.3507 (continuation) |
| 2021 | 64 | −0.000809 | 0.1120 (continuation) |
| 2022 | 64 | −0.000424 | 0.6133 (continuation) |
| 2023 | 64 | +0.001680 | 0.0567 (reversal, near-miss) |
| 2024 | 64 | +0.000313 | 0.8153 (reversal) |
| 2025 | 64 | +0.001498 | 0.0720 (reversal, near-miss) |

**All 3 development years lean CONTINUATION; all 3 validation years lean REVERSAL — a clean sign split precisely along the dev/validation boundary itself, with no individual year reaching significance.** This is not the usual "pooled significance concentrates in one unusual year" pattern this program has repeatedly flagged — it is a full three-year-block-level sign reversal. The pooled validation "significance" (p=0.0107) is an artifact of averaging three individually-non-significant years that happen to share a sign, not a genuinely validated, reproducible effect — the opposite three-year block shows the identical shape in the opposite direction.

## 5. Classification

**NULL.** Does not replicate MNQ's own MARGINAL finding for the same construction (which showed 5/6-year sign consistency, not a block-level sign split) — a materially weaker, less trustworthy shape on gold. Does not alter MNQ's own v22.236-237 classification, which stands on its own evidence.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (XAU/USD-OHLC ledger, 1/60 used).
