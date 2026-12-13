# MNQ Prior-Close Heavy-Volume Absorption — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.261)
**Status:** Track B, refocused on genuinely fresh OHLC-native price-structure mechanisms per owner redirect (2026-09-10). Budget-free Discovery-phase screen, no variant budget consumed. **Classified NULL — a full block-level sign reversal, not a real replicated effect.**

## 1. Motivation

A third genuinely distinct static reference level, directly following `MNQ_CAA1`'s own successful heavy-volume-absorption template: YESTERDAY's own RTH CLOSING price — a psychologically and mechanically significant level (the prior day's own final mark, the reference point for overnight gap measurement) — never itself tested as an absorption level. Distinct from `MNQ_CAA1` (prior-day HIGH/LOW) and the just-tested, already-NULL prior-day VWAP absorption screen (v22.261).

**Mechanism, named loser, both tested equally**, mirroring `MNQ_CAA1`'s own two-hypothesis journey: FADE (yesterday's own close is a genuine, widely-referenced anchor attracting mean-reverting flow) vs. CONTINUATION (heavy volume at yesterday's own close reflects the early stage of a genuine directional re-rating away from the prior settlement).

## 2. Construction

`scripts/mnq_prior_close_absorption_evidence_gathering.py`. RTH-only, pure OHLC+volume. Yesterday's own RTH close as the level; tolerance = 10% of yesterday's own RTH range; high volume = top tercile of a causal 20-day volume ratio. Standard dev 2020-2022/validation 2023-2025 split.

## 3. Pooled result — a genuinely mixed shape at first glance

| Block | Horizon | n | CONTINUATION mean | p |
|---|---|---|---|---|
| Development | 5m | 944 | +0.000185 | **0.0020 (SIG)** |
| Development | 10m | 943 | +0.000242 | **0.0040 (SIG)** |
| Development | 15m | 943 | +0.000217 | **0.0100 (SIG)** |
| Validation | 5m | 915 | −0.000110 | **0.0260 (SIG, opposite sign)** |
| Validation | 10m | 915 | −0.000067 | 0.3580 (ns) |
| Validation | 15m | 915 | +0.000015 | 0.6447 (ns) |

Development is decisively significant for CONTINUATION at all three horizons. Validation's own only significant cell (5m) is the OPPOSITE sign (favoring FADE); 10m/15m are null. This mixed shape — not a clean two-gate pass, not a simple fade, but a partial sign contradiction — was escalated immediately to a year-by-year check before drawing any conclusion.

## 4. Year-by-year replication — a clean block-level sign reversal, not a real effect

`scripts/mnq_prior_close_absorption_replication_by_year.py`, 5-minute horizon (the only horizon reaching significance in either block):

| Year | n | mean | p |
|---|---|---|---|
| 2020 | 298 | +0.000280 | **0.0127 (SIG, continuation)** |
| 2021 | 320 | +0.000173 | **0.0053 (SIG, continuation)** |
| 2022 | 326 | +0.000114 | 0.3933 (continuation, ns) |
| 2023 | 315 | −0.000158 | **0.0013 (SIG, fade)** |
| 2024 | 304 | −0.000028 | 0.8167 (fade, ns) |
| 2025 | 296 | −0.000135 | 0.3013 (fade, ns) |

**All three development years (2020-2022) lean CONTINUATION; all three validation years (2023-2025) lean FADE — a clean sign split precisely along the dev/validation boundary itself.** This is the same shape already documented for the XAU/USD multi-day-extreme intraday-hold screen (v22.252): not the usual "pooled significance concentrates in one unusual year" pattern, but a full three-year-block-level sign reversal. The pooled development "significance" reflects a genuine, real relationship that held during 2020-2022 specifically — but it is not a stable, reproducible property of MNQ's own prior-close level, since the immediately following three years show the opposite relationship just as clearly (2023 individually significant in the opposite direction).

## 5. Classification

**NULL.** A real but non-stationary relationship, not a genuinely reproducible edge. Reinforces the interpretation that `MNQ_CAA1`'s own edge is specific to the prior-day extreme levels particularly (which have themselves shown consistent, stable behavior across the full 2020-2025 sample, v22.7-11), not a generic property shared by every objectively-defined prior-day reference price.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
