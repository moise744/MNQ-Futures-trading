# XAU/USD: NY-Range → Asian-Session Breakout — Does the Judas-Swing Mechanism Generalize to the Mirror Session Pair?

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.124)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. XAU-OHLC ledger unaffected (1/60 used). **Directly motivated by the current search** for a candidate firing in a genuinely different time window than the project's own two existing star candidates (`MNQ_CAA1`, `XAUUSD_ARLB1`) — a mechanism specific to the Asian session would be maximally time-separated from both, potentially reducing the shared-regime correlation already found to limit portfolio diversification (v22.117).

## 1. Construction

The mirror-image session pair to `XAUUSD_ARLB1`'s own registered mechanism (Asian-range/London-open breakout fade): does the New York session's own range, broken during the FOLLOWING Asian/Tokyo session, also tend to fade? `scripts/xauusd_ny_range_asian_breakout_evidence_gathering.py`. NY is gold's own deepest, most information-rich session (COMEX); Tokyo is the thinnest of the three — arguably an even larger liquidity gap than the Asian-to-London pair `XAUUSD_ARLB1` already exploits. This is the mirror of the already-tested (and NULL) London-range/NY-breakout generalization (v22.70, where both sessions are already high-participation, a weaker precondition).

**UTC-date handling**: follows the exact same established convention already accepted for `XAUUSD_ARLB1` itself (a full Tokyo local trading session splits across two UTC calendar dates; this screen matches date D+1's own Tokyo-tagged bars against date D's own NY range, accepting the same small approximation already precedented).

## 2. Result

| Block | 15m | 30m | 60m |
|---|---|---|---|
| Dev (n=540) | not sig., continuation | not sig., continuation | not sig., fade (p=0.067, near-miss) |
| Validation (n=563) | not sig., fade | **p=0.0067, fade** | not sig., continuation |

No consistent sign across horizons within either block, and the one significant cell (validation, 30m) has no corresponding significant or even consistently-signed cell in development at the same horizon.

## 3. Classification

**NULL** — unlike `XAUUSD_ARLB1`'s own Asian-to-London pair (clean, sign-consistent, two-gate-passing at every horizon), the mirror NY-to-Asian pair shows no coherent, replicated fade pattern. Combined with the already-NULL London-to-NY pair (v22.70), this now bounds `XAUUSD_ARLB1`'s own mechanism scope further: the Judas-swing session-transition-fade does NOT generalize to either of the other two session-pair combinations tested — it appears specific to the Asian-to-London handoff particularly, not a general "any session transition with a liquidity gap" phenomenon. This sharpens, rather than weakens, the interpretation of `XAUUSD_ARLB1`'s own registered finding (unchanged, unmodified).

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget.
