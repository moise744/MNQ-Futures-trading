# XAU/USD Open vs. Prior-Day VWAP — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.215)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. XAU/USD-OHLC ledger unaffected (1/60 used).

## 1. Motivation

Cross-instrument replication of the MNQ open-vs-prior-VWAP screen just tested (v22.214, NULL) — built and parameterized fresh on XAU/USD's own NY-session data, no assumption the MNQ result transfers (Part I Sec 2/22). Labeled `OHLC+volume(broker-specific)` per Part I Sec 3 (Dukascopy tick-derived volume).

**Mechanism, named loser, identical framing to the MNQ screen**: CONTINUATION (opening above yesterday's own NY-session VWAP reflects genuine incremental buying interest since yesterday's own average transaction price) vs. REVERSION (an open far from yesterday's own VWAP reflects an overnight overreaction that partially reverts).

## 2. Construction

`scripts/xauusd_open_vs_prior_vwap_evidence_gathering.py`. NY-session-only. Yesterday's own NY-session VWAP (volume-weighted typical price); today's gap-from-VWAP causally normalized by a trailing 20-day average; full NY-session return signed onto the gap's own direction.

**A real data-quality issue caught and fixed before trusting any result**: the first run returned 0 usable trading days across the entire 2020-2025 corpus. Diagnosis found degenerate thin/stub days (zero traded volume — Sunday-reopen prints, holiday stubs, the same class of artifact already documented at v20.15/v22.104/v22.114) producing a NaN/inf VWAP on those days; left in, this NaN poisoned every 20-day rolling window that happened to contain one such day, making `gap_ratio` NaN for the entire sample. Fixed by dropping zero-volume days before computing VWAP/gaps (matching the established fix pattern), disclosed here rather than silently patched.

## 3. Result

| Block | n | mean | p | Lean |
|---|---|---|---|---|
| Development (2020-2022) | 754 | +0.000297 | 0.3007 | Continuation (ns) |
| Validation (2023-2025) | 774 | +0.000275 | 0.2967 | Continuation (ns) |

Both blocks lean the same direction (continuation, extending away from prior VWAP), no sign flip, but neither approaches significance.

**Note, disclosed but not escalated**: XAU/USD leans continuation while MNQ's own version of this identical construction (v22.214) leaned reversion — both non-significant in both blocks on both instruments, so this sign difference is not itself evidence of anything; simply noted for completeness.

## 4. Classification

**NULL.** Does not clear this program's own bar for MARGINAL (no significant cell in either block).

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
