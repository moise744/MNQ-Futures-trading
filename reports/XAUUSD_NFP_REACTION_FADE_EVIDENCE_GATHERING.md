# XAU/USD — NFP Release Knee-Jerk Reaction Fade

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.104)
**Status:** Discovery-phase screen, designed specifically as a candidate for an independent second XAU/USD-OHLC formal trial (to close `XAUUSD_ARLB1`'s own DSR gap without modifying its registration). Budget-free (Part II §II.12) — no variant budget consumed.
**Script:** `scripts/xauusd_nfp_reaction_fade_evidence_gathering.py`

## 1. Motivation

A deliberately DIFFERENT mechanism family from `XAUUSD_ARLB1`'s own session-liquidity-sweep account: a scheduled-macro-event knee-jerk-reaction fade. The monthly US Non-Farm Payrolls release (8:30am ET) is one of the most-watched scheduled economic releases for gold — the first few minutes of price action immediately following release often reflect algorithmic/panic-driven reaction on thin liquidity before more considered flow partially reverses the initial overshoot.

## 2. Mechanism (named loser, Part II §II.6)

**Fade account**: traders chasing the initial spike are the structurally likely losing counterparty once considered flow arrives. **Continuation account**: the initial move reflects genuine, still-unfolding repricing. Both tested with equal seriousness.

## 3. Construction

NY-session-only. Pre-release reference = the 8:29am ET bar's own close; initial reaction = signed return from 8:29 to 8:35 (6 minutes); forward test window = 8:35 to 9:35 (60 minutes), signed onto the NEGATIVE of the initial reaction's own direction (positive = confirms fade). Disclosed data-coverage limitation: NFP dates cover 2020-2024 only, so validation uses a narrower 2023-2024 window (matching the identical limitation already disclosed for MNQ's own CPI/NFP screen, v22.46). Standard dev 2020-2022 split.

## 4. Results

| Block | n | mean | p |
|---|---|---|---|
| Dev | 35 | −0.000155 | 0.9507 (contradicts) |
| Val | 20 | +0.000017 | 0.7487 (confirms) |

## 5. Interpretation

**A clean null.** No cell approaches significance, and the sign flips between blocks. A genuine, disclosed power limitation applies (only ~8 NFP releases/year, giving very small samples), but the sign instability itself argues against a real effect at this specific construction, not merely low power.

**Classified NULL.** Not pursued further (no threshold/window tweaking to chase significance, per Part I §12's anti-rescue discipline) — this candidate is closed, not registered as the second XAU/USD-OHLC trial. A different, already-vetted candidate (the cross-instrument streak-reversal replication, v22.78) is used instead for that purpose — see the companion formal registration report.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
