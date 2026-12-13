# XAU/USD Two-Sided Rejection Breakout — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.279)
**Status:** Track B, OHLC-native price-structure search per owner redirect (2026-09-10). Budget-free Discovery-phase screen, no variant budget consumed. **NULL.**

## 1. Motivation

The two-sided-rejection-bar breakout construction just tested on MNQ (v22.279, NULL — decisively), applied fresh to XAU/USD's own NY session. Built and parameterized entirely independently, no assumption of transfer.

**Mechanism, both tested equally**: CONTINUATION (the eventual breakout reflects already-consumed resting liquidity on that side) vs. REVERSAL (the breakout is a fakeout on the same bar's own exhausted liquidity).

## 2. Construction

`scripts/xauusd_two_sided_rejection_breakout_evidence_gathering.py`. NY-session-only, pure OHLC. Two-sided rejection bar: both upper- and lower-wick ratios ≥ 0.30. Breakout = first subsequent bar (same day) closing beyond that bar's own high/low. Forward return signed onto breakout direction. Standard dev 2020-2022/validation 2023-2025 split.

## 3. Result

| Block | Horizon | n | mean_signed_ret | p |
|---|---|---|---|---|
| Development | 5m | 34,483 | −0.000011 | **0.0393 (SIG, reversal)** |
| Development | 10m | 34,483 | −0.000012 | 0.0920 (ns, reversal) |
| Development | 15m | 34,483 | −0.000007 | 0.3767 (ns, reversal) |
| Validation | 5m | 34,339 | −0.000005 | 0.2353 (ns, reversal) |
| Validation | 10m | 34,338 | −0.000006 | 0.3153 (ns, reversal) |
| Validation | 15m | 34,337 | −0.000006 | 0.4533 (ns, reversal) |

All 6 cells lean REVERSAL — no sign flip anywhere — but only one cell (development 5m) clears significance, with a negligible magnitude, and it fades by 10m/15m within the same block. Validation shows nothing. Sign-consistent but economically negligible throughout.

## 4. Classification

**NULL** — no meaningful, replicated directional effect, despite the sign consistency. Consistent with MNQ's own decisive NULL for the same construction (v22.279).

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (XAU/USD-OHLC ledger, 1/60 used).
