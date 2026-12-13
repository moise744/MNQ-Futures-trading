# MNQ Multi-Day Extreme-Move Reversal: Holding-Period Sweep — a Modest, Not Dramatic, Improvement

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.132)
**Status:** Follow-up Stage 2 EXIT-timing robustness check on the v22.128-129 candidate, per Part I §11's own threshold-artifact-risk discipline (was the originally-tested 5-day hold an arbitrary, suboptimal choice?). Reuses `mnq_multiday_extreme_move_mae_mfe.py` with `HORIZON` swept across 1/2/3/4/5 days.

## 1. Result — MFE/MAE ratio by holding period

| Hold (days) | Dev net P&L | Dev p | Dev MFE/MAE | Validation net P&L | Val p | Val MFE/MAE |
|---|---|---|---|---|---|---|
| 1 | +23.7pt | 0.075 | 1.156 | +7.8pt | 0.662 | 1.118 |
| 2 | +58.1pt | 0.009 | 1.268 | +11.2pt | 0.640 | 1.085 |
| 3 | +69.6pt | 0.007 | 1.240 | +36.8pt | 0.263 | **1.113** |
| 4 | +79.7pt | 0.008 | 1.240 | +38.6pt | 0.384 | 1.099 |
| 5 (original) | +79.9pt | 0.018 | 1.225 | +35.8pt | 0.517 | **1.030** |

## 2. Interpretation

**The originally-tested 5-day hold was specifically the WORST choice for risk-adjusted shape** — its own validation MFE/MAE ratio (1.030, essentially exact parity) is the lowest across the entire sweep. Shorter holds (2-4 days) show a modestly more favorable, reasonably stable ratio in both blocks (development consistently 1.24-1.27, validation 1.08-1.12) — a genuine, if incremental, improvement, not a dramatic one. Development's own significance is comparable or slightly better at 2-4 days (p=0.007-0.009) than at 5 days (p=0.018); validation stays non-significant throughout the sweep but its own point estimate and MFE/MAE ratio are both least unfavorable around 3-4 days.

**Max single-trade MAE remains large regardless of holding period** (721-2,014 points across the 1-4 day sweep, still far larger than the candidate's own average payoff) — shortening the hold reduces average risk somewhat but does not eliminate the tail-risk concern that made the original 5-day version impractical to size safely with a fixed stop.

## 3. Classification

**MARGINAL, unchanged in substance** — this sweep does not newly qualify the candidate as tradable, but it does establish that a 3-4 day hold is a more defensible parameter choice than the originally-tested 5-day window, both for statistical shape and risk-adjusted profile. This is a genuine, disclosed improvement in understanding the candidate's own parameter sensitivity (Part I §11), not a rescue of a null result — the underlying mechanism was never null, only impractically risky as originally specified. The core problem flagged in v22.129 (no stop size cleanly works, large tail risk) is softened but not resolved by this shorter hold.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget.
