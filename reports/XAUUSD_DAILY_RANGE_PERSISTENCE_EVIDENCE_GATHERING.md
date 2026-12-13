# XAU/USD Daily NY-Session Range Persistence — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.380)
**Track:** Track B, cross-instrument replication (of MNQ's own v22.379 daily range-persistence classifier)
**Status:** Discovery-phase screen — NOT a pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC ledger, 1/60 used, unaffected). `MNQ_CAA1` entirely untouched; `XAUUSD_ARLB1` remains ARTIFACT per v22.373 (unaffected by this screen, no `session_label` tokyo+london combination used here).

## 1. Motivation

Cross-instrument test of the daily RTH range-persistence magnitude classifier just validated on MNQ (v22.379, decisive two-gate pass, 6/6-year replication): does a NY session's own full-day range predict the FOLLOWING NY session's own full-day range? Distinct from the already-tested Asian-range/London-volatility screen (v22.73, NULL, a different session-pair construction) and the pre-NY-range/NY-volatility screen (v22.186, PROMISING/EXPLORATORY, one session predicting a different session same calendar day) — this tests one full NY session predicting the immediately following full NY session, the direct XAU/USD analogue of MNQ's own same-session, cross-day construction. Built and parameterized independently, no assumption the MNQ result transfers.

## 2. Construction

NY-session-only (reusing the already-verified `build_ny_session` infrastructure). Daily NY-session range causally normalized by a trailing 20-day rolling average (shifted, no lookahead), terciled within each block; forward target = the FOLLOWING NY trading day's own range. Question A (magnitude) only.

## 3. Result

| Block | n LOW-range days | n HIGH-range days | LOW mean next-day range | HIGH mean next-day range | diff | p |
|---|---|---|---|---|---|---|
| Dev | 313 | 313 | 17.2437 | 17.6659 | +0.4222 | 0.743 |
| Val | 313 | 314 | 22.9302 | 24.4015 | +1.4712 | 0.469 |

Both blocks lean the same (persistence) direction, but neither approaches significance — a genuine, clean non-replication, not a fade of a strong effect.

## 4. Classification

**NULL for the cross-instrument replication.** Does not alter MNQ's own v22.379 classification (PROMISING/EXPLORATORY for magnitude), which stands entirely on its own evidence.

## 5. Interpretation

Genuinely informative about scope: unlike the already-tested 30-minute range-persistence classifier (which DID replicate cleanly on XAU/USD, v22.167, matching MNQ's own equally clean 6/6-year shape), the coarser full-daily-resolution version of the same underlying idea does not transfer to gold. A plausible, disclosed explanation (reasonable hypothesis, not tested further): XAU/USD's own near-24-hour trading structure may dilute a full-daily-resolution volatility-clustering signal relative to MNQ's own single, clearly-bounded RTH session, whereas the much shorter 30-minute window is short enough that this structural difference matters less.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
