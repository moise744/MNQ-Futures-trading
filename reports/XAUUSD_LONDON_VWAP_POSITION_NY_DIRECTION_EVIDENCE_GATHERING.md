# XAU/USD London VWAP Position → NY Direction — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.405)
**Track:** Track B, autonomous continuation, under the v22.385 conditional-directional-probability objective
**Status:** Discovery-phase screen — NOT a pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC ledger, 1/60 used, unaffected). `MNQ_CAA1`/`MNQ_SMBR1`/`MNQ_MDEHV1`/`XAUUSD_ARLB1` entirely untouched (`XAUUSD_ARLB1` remains ARTIFACT per v22.373).

## 1. Motivation

A genuinely fresh XAU/USD base mechanism: the London session's own VWAP POSITION within its own range — a close-location-value analogue applied to the entire session's own volume-weighted average, not a single bar's own close — predicting the immediately-following New York session's own direction. Mirrors MNQ's own overnight-VWAP-position screen (v22.343, NULL) but built and parameterized entirely fresh on XAU/USD's own London/NY session pair. Genuinely distinct from every prior XAU/USD London-NY construction: the level-break screen (v22.70, NULL, uses London's own high/low as a breakout LEVEL) and the direction-alignment screen (v22.393, NULL, uses London's own open-to-close return sign) — neither tests this specific pressure-positioning measure.

Mechanism, both tested with equal seriousness: HIGH position (VWAP near the session's own high, genuine buying pressure absorbed and held) favoring CONTINUATION vs. REVERSAL (London's own comparatively thin liquidity makes such concentration more likely a temporary dislocation, correcting once NY's own deeper liquidity reasserts).

## 2. Construction

Causal-ordering verified first (London's own last bar strictly precedes NY's own first bar on the same UTC date, per the v22.373 standing discipline) — 2,380 dates checked, 0 violations, PASS. London VWAP position = (vwap − low) / (high − low), computed once per session, fully known before NY begins. Top/bottom tercile defines the event; forward return = NY's own open-to-close return, signed onto CONTINUATION (matching implied direction) and REVERSAL. Standard dev 2020-2022/validation 2023-2025 split.

## 3. Result — a decisive null

| Block | Group | n | P(continuation) | prob p | mean signed NY return | ret p |
|---|---|---|---|---|---|---|
| Dev | LOW-position | 258 | 0.4806 | 0.6027 | −0.40bp | 0.9293 |
| Dev | HIGH-position | 259 | 0.4942 | 0.7647 | +3.71bp | 0.4733 |
| Val | LOW-position | 258 | 0.4884 | 0.8087 | −2.50bp | 0.6113 |
| Val | HIGH-position | 258 | 0.5349 | 0.1880 | +0.49bp | 0.7220 |

No cell in either block approaches significance on either metric. No sign consistency across blocks for either group.

**Year-by-year, HIGH-position group:** all 6 years hover within a narrow 0.44-0.58 band; the closest is 2025 at p=0.088, still not significant.

## 4. Classification

**NULL, decisively.**

## 5. Interpretation

Mirrors MNQ's own already-NULL result for the identical underlying idea (overnight VWAP position, v22.343) — the specific pressure-positioning measure (where within a session's own range its VWAP settles) carries no detectable forward information on either instrument tested so far, in contrast to the session's own realized range or swing-density (both validated magnitude classifiers on both instruments). Consistent with London's own deep, continuous liquidity showing no comparable internal discontinuity to the MNQ overnight/RTH transition.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
