# XAU/USD: Does Volume-Conditioning Rescue the Multi-Day Extreme-Move Reversal?

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.136)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. XAU-OHLC ledger unaffected (1/60 used).

## 1. Motivation

The volume-conditioning refinement that turned MNQ's own multi-day extreme-move reversal candidate into this program's own strongest MARGINAL lead (v22.133-135: HIGH accompanying volume decisively the best subset in both blocks, 10/10 CPCV paths correctly signed) is tested fresh on XAU/USD — even though the UNCONDITIONED base construction was already NULL on gold (v22.130). `scripts/xauusd_multiday_extreme_move_volume_conditioning_evidence_gathering.py`. Disclosed: XAU/USD's own volume is broker-specific (Dukascopy tick-count), used for exploratory conditioning only.

## 2. Result — clean null across every tercile

| Tercile | n | MFE/MAE | Mean gross P&L | p | Win rate |
|---|---|---|---|---|---|
| LOW volume | 121 | 1.032 | −0.907 | 0.973 | 48.8% |
| MID volume | 119 | 0.953 | −0.773 | 0.923 | 50.4% |
| HIGH volume | 121 | 0.990 | −1.339 | 0.526 | 51.2% |

No discrimination whatsoever — every tercile hovers at almost exact parity (0.95-1.03), all three show small negatively-signed, non-significant mean returns. Volume does NOT rescue the multi-day construction on XAU/USD, consistent with the base construction already being NULL there.

## 3. Classification

**NULL for the volume-discrimination hypothesis on XAU/USD.** This confirms the MNQ finding's own volume-conditioning mechanism is not a generic, trivially-transferable cross-instrument phenomenon — it appears specific to MNQ's own capitulation/liquidation dynamics (equity index futures, subject to margin-call and forced-deleveraging flows) rather than a universal "high volume marks genuine capitulation" law applicable to any instrument. Closes out this specific cross-instrument replication attempt; does not alter MNQ's own MARGINAL/strong-lead classification (v22.133-135), which stands entirely on its own evidence.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget.
