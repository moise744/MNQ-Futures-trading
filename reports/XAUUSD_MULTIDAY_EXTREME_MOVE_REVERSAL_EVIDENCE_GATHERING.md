# XAU/USD: Multi-Day (3-Day-Window) Extreme-Move Reversal

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.130)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. XAU-OHLC ledger unaffected (1/60 used).

## 1. Construction

The multi-day extreme-move reversal construction just tested on MNQ (v22.128, MARGINAL with the largest gross magnitude this session found, but v22.129's own MAE/MFE check found the adverse excursion nearly as large as favorable — no viable stop size), applied fresh to XAU/USD — built independently, not assumed to transfer. `scripts/xauusd_multiday_extreme_move_reversal_evidence_gathering.py`. Identical construction: causal trailing 3-day cumulative return, z-scored against a trailing 60-day rolling std; top/bottom decile defines an extreme event; forward 3d/5d return signed onto direction.

## 2. Result

| Block | 3d | 5d |
|---|---|---|
| Dev (n=176) | not sig. (+1.2 units, continuation) | not sig. (−0.9 units, reversal) |
| Validation (n=185/188) | not sig. (−0.1 units, reversal) | not sig. (+2.8 units, continuation) |

No significance anywhere, and the sign is inconsistent both within and between blocks — essentially no detectable effect on gold, in sharp contrast to MNQ's own real (if MAE/MFE-unfavorable) development effect.

## 3. Classification

**NULL** — does not replicate on XAU/USD. Combined with MNQ's own MAE/MFE-driven rejection (v22.129), this closes out the multi-day extreme-move reversal family on both instruments for now.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget.
