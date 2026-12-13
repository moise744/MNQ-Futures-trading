# XAU/USD SMA Rejection — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.277)
**Status:** Track B, OHLC-native price-structure search per owner redirect (2026-09-10). Budget-free Discovery-phase screen, no variant budget consumed. **NULL — decisively, no significant cell anywhere.**

## 1. Motivation

The plain 20-bar SMA-rejection construction just tested on MNQ (v22.277, NULL), applied fresh to XAU/USD's own NY session. Built and parameterized entirely independently, no assumption of transfer.

**Mechanism, both tested equally**: REJECTION (a failed test of the trailing SMA resumes the pre-existing trend) vs. the comparison group where the rejection carries no incremental information.

## 2. Construction

`scripts/xauusd_sma_rejection_evidence_gathering.py`. NY-session-only, pure OHLC. SMA = rolling 20-bar mean of closes, lagged by one bar. Test event = the bar's own range contains the SMA; rejection = the bar's own close ends up on the same side as the prior bar's close. Forward return signed onto the defended direction. Standard dev 2020-2022/validation 2023-2025 split.

## 3. Result

| Block | Horizon | n | mean_signed_ret | p |
|---|---|---|---|---|
| Development | 5m | 40,746 | −0.000002 | 0.6740 (ns, reversal) |
| Development | 10m | 40,746 | −0.000010 | 0.1927 (ns, reversal) |
| Development | 15m | 40,745 | −0.000014 | 0.1413 (ns, reversal) |
| Validation | 5m | 40,225 | −0.000009 | 0.0693 (ns, reversal) |
| Validation | 10m | 40,225 | −0.000010 | 0.2207 (ns, reversal) |
| Validation | 15m | 40,225 | −0.000004 | 0.6993 (ns, reversal) |

No cell approaches significance anywhere on a very large, well-powered sample (n≈40,000-41,000/block). Both blocks lean weakly REVERSAL (rejections tend to fail slightly, opposite the classical "buy the pullback" prediction), consistent in sign but never close to significant. A decisively cleaner null than the MNQ version, which showed one weak, non-replicating significant cell.

## 4. Classification

**NULL** — no detectable directional content from an SMA-rejection event on XAU/USD. Does not alter MNQ's own NULL classification (v22.277), which stands independently.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (XAU/USD-OHLC ledger, 1/60 used).
