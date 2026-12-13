# MNQ Multi-Day Extreme-Move Reversal: Trade-Level MAE/MFE — the "Large Magnitude" Was Illusory

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.129)
**Status:** Follow-up on the v22.128 MARGINAL candidate, flagged as the largest-magnitude candidate this session had found. Per Part I §15/§6, magnitude alone is never sufficient — the trade-level MAE/MFE distribution must be checked before treating a candidate's own gross return as economically meaningful. `scripts/mnq_multiday_extreme_move_mae_mfe.py`. (Daily high/low used as the intraday extreme within each day of the 5-day hold — a reasonable approximation at daily resolution, not true intrabar MAE/MFE.)

## 1. Result — a sobering correction to v22.128's own "large magnitude" framing

| Block | n | Mean MAE | Mean MFE | MFE/MAE ratio | Mean net P&L | Win rate | Max single-trade MAE |
|---|---|---|---|---|---|---|---|
| Dev | 144 | 306.0pt | 374.9pt | 1.225 | +79.9pt (p=0.018) | 52.8% | **1,340.2pt** |
| Validation | 156 | 393.8pt | 405.9pt | **1.030** | +35.8pt (p=0.517) | 51.9% | **2,733.5pt** |

**The average adverse excursion (MAE) is nearly as large as the average favorable excursion (MFE)** — the MFE/MAE ratio is only 1.225 in development and essentially at PARITY (1.030) in validation, the same "no real edge in the excursion shape" signature this program has repeatedly read as a sign of a naive pattern priced to equilibrium (e.g. v21.4's own exact-1.000 ratio). **The maximum single-trade adverse excursion reached 1,340 points in development and 2,734 points in validation** — for a single MNQ Micro contract ($2/point), that is a $2,680-$5,468 open drawdown on ONE trade, dwarfing the entire candidate's own average net payoff (+$160 to +$36 per trade at $2/point).

## 2. Interpretation

**v22.128's own "largest-magnitude candidate this session" framing is corrected here, not retracted but sharpened**: the gross AVERAGE return is indeed large in absolute point terms — but so is the risk taken to get it. A candidate is not economically attractive merely because its own average payoff is big; §6's own seven-question framework requires checking the adverse-excursion distribution specifically (item 3) and the MFE/MAE relationship (item 4) BEFORE treating magnitude as meaningful, and both checks here are unfavorable. Any research-derived stop tight enough to meaningfully cap the risk (say, 300-400 points, matching the mean MAE) would be hit on roughly half of all trades before the reversal ever plays out, converting many eventual winners into realized losses — while a stop wide enough to avoid this (multiple thousands of points) exposes a single MNQ Micro contract to a loss of $2,000-$5,000+ on one trade, an unacceptable tail risk relative to the candidate's own ~$36-$160 average payoff.

## 3. Classification

**The underlying statistical-existence finding (v22.128, MARGINAL) is unchanged** — development's own real, significant reversal-leaning effect and the 5/6-year sign consistency both stand as valid research. **But the candidate is NOT viable for conversion into a practical trade as specified** — the risk/reward shape (MAE comparable to or exceeding MFE) rules out both a tight stop (whipsaws out of eventual winners) and a wide stop (unacceptable single-trade tail risk) for a retail-scale one-contract position. This closes out the multi-day extreme-move reversal as a near-term deployable candidate, though it remains a legitimate, disclosed Discovery-phase research result. A genuinely different execution approach — e.g., a much smaller position size specifically to absorb the wide MAE, or a volatility-scaled stop derived properly from this same MAE distribution — could in principle be explored in future Stage 2 work, but is not pursued further in this session's own search for a smoothly-deployable candidate.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget.
