# MNQ Liquidity-Deterioration Streak (Roll-Spread Acceleration) — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.333+)
**Status:** Track B, a genuinely fresh BASE mechanism, pivoting away from conditioning-variable attempts (both the reference-level activity-regime recipe, 0/4, and Roll-spread illiquidity conditioning, 1/3 partial, now show weak transfer as general levers). Budget-free Discovery-phase, no variant budget consumed. **NULL — no development-block signal to begin with.**

## 1. Motivation

Tests a "liquidity deterioration streak" — a run of 3+ consecutive 1-minute bars over which the intraday Roll (1984) implied illiquidity estimator (already validated as a magnitude classifier, v22.290-291) is monotonically increasing — combined with the concurrent price direction over that same window, as a fresh, self-contained directional candidate (not a conditioning cut of any existing one).

**EXHAUSTION account:** a sustained widening of the effective bid-ask spread reflects deteriorating two-sided participation (liquidity providers stepping back), often the terminal phase of a move before real liquidity returns and the move reverses. **CONTINUATION account:** a sustained widening of the effective spread reflects informed flow actively arriving while liquidity providers back away in response, a genuine early-stage informational move that should continue. Both tested equally.

## 2. Construction

`scripts/mnq_roll_spread_acceleration_streak_evidence_gathering.py`. RTH-only, pure OHLC (no volume). Reuses the already-validated intraday Roll-spread bar-level construction verbatim. A streak event fires the first time roll_spread has been strictly increasing for 3 consecutive bars (fires-at-first-qualifying-bar, fully causal — no later confirmation required, per the discipline learned from `MNQ_SMBR1`'s own confirmed retrospective-lookahead flaw, v22.100); price direction = sign(close[t] − close[t−3]). Forward return signed onto CONTINUATION (with price direction) and REVERSAL (against it).

## 3. Result

| Block | CONTINUATION | REVERSAL |
|---|---|---|
| Dev (n=8,954) | ns at all 3 horizons (5m p=0.80, 10m p=0.53, 15m p=0.73) | mirror image, ns at all 3 |
| Validation (n=10,430) | ns at all 3 (5m p=0.42, 10m p=0.05 near-miss, 15m p=0.16) | mirror image, ns at all 3 |

No cell approaches significance in development at all — no real dev-block signal to be skeptical about in the first place. Validation shows a mild reversal-lean near-miss at 10m (p=0.0513) with no development-block corroboration.

## 4. Classification

**NULL.** A genuinely fresh base mechanism (not a conditioning cut of an existing candidate) with a well-powered sample (~19,600 total events) showing no detectable directional tendency in development, and only a single unconfirmed near-miss in validation.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched.
