# MNQ Daily Lag-1 Return, Roll-Spread Illiquidity Conditioning — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.365+)
**Status:** Track B, a fresh conditioning of the daily lag-1 return autocorrelation candidate (v22.364, MARGINAL). Budget-free Discovery-phase, no variant budget consumed. **NULL for the discrimination hypothesis.**

## 1. Motivation

Conditions the daily lag-1 return autocorrelation candidate (v22.364, MARGINAL for REVERSAL) on yesterday's own DAILY-AGGREGATE Roll-implied illiquidity — the same intraday estimator already validated as a magnitude classifier (v22.290-291), here averaged across an entire trading day for the first time. A genuinely new combination, not a rescue of v22.364's own already-classified result.

**HIGH-illiquidity account:** a mechanical dislocation, more likely to mean-revert. **LOW-illiquidity account:** genuine, still-unfolding information, more likely to continue. Both tested equally.

## 2. Construction

`scripts/mnq_daily_lag1_roll_spread_conditioning_evidence_gathering.py`. Reuses the identical intraday Roll-spread estimator already validated (v22.290) verbatim; day_roll_illiquidity = the average intraday reading across all RTH bars in a given day, terciled. Reuses the daily lag-1 direction/session-return construction from v22.364 verbatim.

## 3. Result

| Tercile | Dev | Validation |
|---|---|---|
| LOW_illiquidity | **SIG REVERSAL** (p=0.0460) | ns, wrong-signed (continuation, p=0.7960) |
| MID | ns REVERSAL (p=0.1020) | ns, wrong-signed (p=0.8520) |
| HIGH_illiquidity | ns REVERSAL (p=0.0927) | ns, correctly signed, largest magnitude (p=0.4347) |

Development leans reversal across all three terciles (no clean discrimination — LOW is significant, not HIGH as the illiquidity-dislocation account would predict most strongly). Validation mostly flips to continuation, except HIGH_illiquidity, which stays correctly signed but not significant.

## 4. Classification

**NULL for the discrimination hypothesis** — no tercile clears the two-gate standard, and the ordering does not cleanly match either predicted account. Does not alter v22.364's own MARGINAL classification for the unconditioned candidate, which stands on its own evidence.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched.
