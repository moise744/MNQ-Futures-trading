# MNQ Volume Divergence at N-Bar Extreme — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.173)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. MNQ-OHLC ledger unaffected (3/60 used).

## 1. Motivation

The classical volume-divergence concept (a new high/low set on declining volume as a "waning conviction" warning), tested directly via raw bar volume — genuinely distinct from the already-tested cumulative Accumulation/Distribution-line divergence (v22.29, NULL for discrimination), which compared a close-location-weighted cumulative flow series against price extremes rather than the extreme-setting bar's own raw volume against the prior extreme-setting bar's own raw volume.

**Mechanism, named loser, both tested equally**: WANING-CONVICTION/REVERSAL (a new N-bar extreme on lower volume than the prior extreme suggests fewer participants driving the move — a classic divergence warning, favoring reversal) vs. LOW-RESISTANCE/CONTINUATION (declining volume at a new extreme could instead reflect few counterparties left to absorb the move, an air-pocket-like continuation, echoing v22.172's own alternative account).

## 2. Construction

`scripts/mnq_volume_divergence_at_extreme_evidence_gathering.py`. RTH-only, pure OHLC+volume. Causal rolling 20-bar high/low (shifted, no lookahead) identifies extreme-setting bars; each event's own volume compared against the volume of the immediately prior same-direction extreme-setting event; Divergent = lower volume, Confirmed = equal/higher. Forward return signed onto direction, split by group.

## 3. Result — discrimination fails; both groups behave identically

| Block | Group | n | 5m | 10m | 15m |
|---|---|---|---|---|---|
| Development | Divergent | 38,402 | −0.000035 (p=0.0000) | −0.000049 (p=0.0020) | −0.000044 (p=0.0313) |
| Development | Confirmed | 34,874 | −0.000048 (p=0.0000) | −0.000068 (p=0.0007) | −0.000062 (p=0.0180) |
| Validation | Divergent | 37,736 | −0.000011 (p=0.241) | −0.000007 (p=0.674) | −0.000001 (p=0.980) |
| Validation | Confirmed | 33,856 | −0.000010 (p=0.259) | −0.000006 (p=0.707) | +0.000014 (p=0.513) |

Both Divergent and Confirmed subsets show nearly identical, decisively significant reversal-leaning effects in development (a general "any fresh N-bar extreme mean-reverts a little" phenomenon, independent of volume status) — and both fade to non-significance in validation, in the same direction, with no separation between the groups at any point.

## 4. Classification

**NULL for the discrimination hypothesis.** Volume-divergence status does not distinguish extreme-setting bars' own forward behavior in any way — the underlying "fresh extreme mean-reverts a little in development, fades in validation" shape reproduces the program's own already-established generic-reversal texture, matching the discrimination-fails pattern already found for A/D-line divergence (v22.29) almost exactly. Neither the waning-conviction nor the low-resistance account is supported.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
