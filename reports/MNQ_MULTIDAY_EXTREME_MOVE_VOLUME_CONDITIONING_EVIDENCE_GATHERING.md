# MNQ Multi-Day Extreme-Move Reversal: Volume Conditioning — the Most Promising Refinement of This Family

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.133)
**Status:** Follow-up conditioning on the v22.128/v22.132 candidate (3-day hold, per the holding-period sweep). `scripts/mnq_multiday_extreme_move_volume_conditioning_evidence_gathering.py`. Directly satisfies this session's own accumulated criterion: a candidate needs BOTH adequate per-trade magnitude AND a genuinely favorable (not merely large) MAE/MFE ratio.

## 1. Construction

Does the accompanying 3-day volume distinguish a genuine capitulation/blow-off move (high volume, forced/emotional flow that exhausts) from low-conviction drift (low volume)? Events split into within-block volume terciles (causal, z-scored against a trailing 60-day distribution); MAE/MFE and net P&L compared across terciles at the 3-day hold.

## 2. Result — HIGH volume is decisively the best tercile in BOTH blocks

| Tercile | Dev (n=48) | Validation (n=52) |
|---|---|---|
| LOW volume | MFE/MAE=0.947 (unfavorable), −9.7pt, p=0.927, 37.5% win | MFE/MAE=1.138, +39.0pt, p=0.547, 46.2% win |
| MID volume | MFE/MAE=1.250, +51.5pt, p=0.013, 52.1% win | MFE/MAE=0.769 (unfavorable), −28.1pt, p=0.588, 46.2% win |
| **HIGH volume** | **MFE/MAE=1.514**, **+167.0pt**, **p=0.0000**, **64.6% win** | **MFE/MAE=1.477**, +99.4pt, p=0.204, **59.6% win** |

**The HIGH-volume tercile is the best-performing subset in BOTH blocks independently** — a genuinely favorable MFE/MAE ratio (1.48-1.51, well above the near-parity shapes found throughout this program's other candidates), a high win rate (60-65%), and a decisively significant development result. LOW and MID terciles are noisy and inconsistent between blocks (each shows one favorable and one unfavorable cell), but HIGH is consistently the strongest cell in both.

## 3. Year-by-year check on the pooled HIGH-volume subset (2020-2025)

| Year | n | Mean P&L | Win rate |
|---|---|---|---|
| 2020 | 8 | +116.1pt | 50.0% |
| 2021 | 18 | +251.5pt | 77.8% |
| 2022 | 16 | +85.1pt | 56.2% |
| 2023 | 10 | −39.3pt | 50.0% |
| 2024 | 21 | +81.7pt | 61.9% |
| 2025 | 27 | +170.9pt | 55.6% |

**5 of 6 years positive** (only 2023 dissents, on a small n=10 sample), win rates mostly 50-78% — a genuinely encouraging, if power-limited, sign-consistency profile.

## 4. Classification

**MARGINAL, but the most promising refinement this multi-day family has produced** — does not clear the formal two-gate standard (validation's own HIGH-volume cell does not individually reach significance, n=52), but for the first time in this candidate's own development this session, BOTH the magnitude AND the risk-adjusted shape point the same encouraging direction in both blocks. The mechanism (high accompanying volume marking genuine capitulation vs. noise) is plausible and named-loser-compliant. Recommended as the leading candidate for a future formal MAE/MFE-based Stage 2 stop derivation and a dedicated cost-net check, if the owner wishes to pursue this family further — the small subset size (n≈50/tercile/block) is the main disclosed limitation, not the direction or shape of the result.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget.
