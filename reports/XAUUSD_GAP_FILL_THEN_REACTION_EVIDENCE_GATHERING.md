# XAU/USD Gap-Fill-Then-Reaction — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.270)
**Status:** Track B, OHLC-native price-structure search per owner redirect (2026-09-10). Budget-free Discovery-phase screen, no variant budget consumed. **NULL — decisively, no significant cell anywhere.**

## 1. Motivation

The gap-fill-then-reaction construction just tested on MNQ (v22.269, NULL — a sign flip between blocks), applied fresh to XAU/USD's own NY session. Built and parameterized entirely independently, per Part I §2/22's own cross-asset-independence requirement — no assumption the MNQ result transfers.

**Mechanism, both tested equally**: EXHAUSTION-OF-FILL (the fill represents capitulation/completion of the corrective move; price reasserts the original gap direction) vs. FILL-AND-EXTEND (the fill was not resistance; price continues past the touched level, against the original gap direction).

## 2. Construction

`scripts/xauusd_gap_fill_then_reaction_evidence_gathering.py`. NY-session-only, pure OHLC. Gap = today's own NY-session open minus the immediately preceding NY-session trading day's own close (DST-aware, reusing the already-verified `build_ny_session`). Fill event = the first bar (after the open bar) whose own [low, high] touches the prior day's own close, fully causal. Forward return from the fill bar's own close, signed onto the original gap direction. Standard dev 2020-2022/validation 2023-2025 split.

## 3. Result

860 gap-fill events found out of 1,878 gap days (46% fill rate).

| Block | Horizon | n | mean_signed_ret | p |
|---|---|---|---|---|
| Development | 5m | 442 | +0.000016 | 0.7207 (ns, exhaustion) |
| Development | 10m | 442 | +0.000098 | 0.2040 (ns, exhaustion) |
| Development | 15m | 442 | +0.000094 | 0.3313 (ns, exhaustion) |
| Development | 30m | 442 | +0.000073 | 0.5167 (ns, exhaustion) |
| Validation | 5m | 418 | +0.000048 | 0.6187 (ns, exhaustion) |
| Validation | 10m | 418 | +0.000003 | 0.9300 (ns, exhaustion) |
| Validation | 15m | 418 | −0.000025 | 0.7947 (ns, fill-and-extend) |
| Validation | 30m | 418 | +0.000055 | 0.7760 (ns, exhaustion) |

No cell approaches significance anywhere. Both blocks lean weakly EXHAUSTION-OF-FILL (no sign flip at 3 of 4 horizons), but the magnitude is negligible throughout — a decisively cleaner null than the MNQ version, which at least showed a real, validation-significant (if opposite-signed) effect at two horizons.

## 4. Classification

**NULL** — no detectable directional reaction from the gap-fill event on XAU/USD. Does not alter MNQ's own v22.269 NULL classification, which stands on its own evidence.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (XAU/USD-OHLC ledger, 1/60 used).
