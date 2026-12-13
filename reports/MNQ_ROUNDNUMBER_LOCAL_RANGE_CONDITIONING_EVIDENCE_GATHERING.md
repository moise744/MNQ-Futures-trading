# MNQ Round-Number Crossing: Local-Range Conditioning — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.212)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. MNQ-OHLC ledger unaffected (3/60 used).

## 1. Motivation

Applying the "reference-level activity-regime" filter pattern (v22.206-210) to a fresh level and timescale: the already-tested round-number barrier crossing (v19.25/v22.24, MARGINAL), conditioned on the *local* price-activity regime (preceding 30 minutes) rather than a session-level regime — testing the same structural principle at much finer, intrabar-adjacent granularity than the two successful applications.

**Mechanism, named loser, both tested equally**: NARROW-LOCAL-RANGE (a calm approach to the level makes the test cleaner/more informative) vs. WIDE-LOCAL-RANGE (an already-volatile approach reflects an actively-contested level, a break more decisive).

## 2. Construction

`scripts/mnq_roundnumber_local_range_conditioning_evidence_gathering.py`. Reuses the identical round-number crossing definition from v19.25 verbatim. Local range = high-low over the preceding 30 one-minute bars, causally normalized by a trailing 20-day average, terciled.

## 3. Result — a real development effect that fades entirely in validation

| Block | Group | n | 5m | 10m | 15m |
|---|---|---|---|---|---|
| Development | Narrow local range | 5,544 | −0.000003 (p=0.744) | −0.000005 (p=0.678) | −0.000005 (p=0.785) |
| Development | Wide local range | 5,546 | −0.000036 (p=0.179) | **−0.000085 (p=0.0093)** | **−0.000142 (p=0.0000)** |
| Validation | Narrow local range | 5,916 | +0.000007 (p=0.572) | −0.000009 (p=0.537) | −0.000012 (p=0.547) |
| Validation | Wide local range | 5,916 | +0.000001 (p=1.000) | +0.000013 (p=0.685) | −0.000013 (p=0.714) |

Development's wide-local-range group shows a real, significant fade effect at 10m/15m — but validation's own wide-local-range group is essentially flat and inconsistent, with no significance anywhere. The narrow group shows nothing in either block.

## 4. Classification

**NULL.** Unlike the two successful session-level applications of this filter pattern (v22.206, v22.208), the same idea does not survive at intraday/intrabar granularity here — a real development effect fades completely rather than replicating. Does not alter v19.25/v22.24's own MARGINAL classification for the underlying round-number crossing candidate.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
