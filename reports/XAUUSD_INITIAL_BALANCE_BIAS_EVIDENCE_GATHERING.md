# XAU/USD — Initial Balance Bias (Auction Market Theory "Trend Day" Test)

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.79)
**Status:** Discovery-phase screen. Budget-free (Part II §II.12) — no variant budget consumed (XAU/USD-OHLC ledger, 0/60 used).
**Script:** `scripts/xauusd_initial_balance_bias_evidence_gathering.py`

## 1. Motivation

A fresh test of the Auction Market Theory "Initial Balance" (IB) concept, already tested on MNQ (v22.52, NULL) but never tested on XAU/USD. Built and parameterized entirely fresh for this instrument, per Part I §2/§22's own cross-asset-independence requirement — no assumption the MNQ null transfers.

## 2. Mechanism (named loser, Part II §II.6)

**Continuation account** (the classic Market Profile "trend day" reading): the IB reveals a genuine early imbalance that persists through the rest of the session. **Reversal account**: the IB forms during a comparatively thin opening window and overreacts, correcting as later, higher-volume flow reasserts fair value. Both tested with equal seriousness.

## 3. Construction

NY-session-only. IB = first 60 minutes of the NY session's own high/low; bias = +1/−1 by which side of the IB midpoint price sits on at minute 60; forward return = remainder of the NY session, signed onto bias. Standard dev 2020-2022 / validation 2023-2025 split.

## 4. Results

| Block | n days | mean (signed onto IB bias) | p |
|---|---|---|---|
| Dev | 939 | −0.000156 | 0.4560 (reversal-leaning) |
| Val | 940 | −0.000071 | 0.6880 (reversal-leaning) |

## 5. Interpretation

**A clean null.** Both blocks lean weakly toward reversal (sign-consistent, unlike several other screens this session), but neither approaches significance. No detectable Initial-Balance "trend day" or reversal effect on XAU/USD's own NY session, mirroring MNQ's own already-NULL result for the same concept (v22.52) — two independently-earned nulls for the same general idea on two different instruments.

**Classified NULL.**

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout (XAU/USD-OHLC ledger, 0/60 used).
