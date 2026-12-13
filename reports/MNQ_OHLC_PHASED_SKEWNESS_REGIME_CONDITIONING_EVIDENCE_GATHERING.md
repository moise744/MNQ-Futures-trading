# OHLC-Based Technical Edge Discovery Program — MNQ Phase D, Third Screen: Skewness-Regime Conditioning

**RESEARCH_RULES.md v19.22. Discovery-phase screen — NOT a pre-registered hypothesis, no variant budget consumed.**
A direct, pre-specified test of the refined hypothesis from the yearly volatility diagnostic
(`MNQ_OHLC_YEARLY_VOLATILITY_REGIME_DIAGNOSTIC.md`): that 2020's own specific *character* — a sharp,
negatively-skewed crash followed by a fast recovery — rather than volatility *level* alone, might explain why
2022 (more volatile than 2020 by every simple measure) never showed up as the year individually driving any of
this session's own six incidental findings.

## Pre-specified reason (Part I §6, §19, §25)

If the diagnostic's own refined account is correct, Phase A screen 1's own extreme-move-reversal mechanism
should concentrate more cleanly in negative-skew (crash-like) regimes than in high-magnitude regimes generally
(Phase D screen 1 already tested magnitude alone and found a real, if not validation-surviving, effect there).
This screen uses trailing realized **skewness** of daily returns — a shape/asymmetry measure, genuinely distinct
from the volatility-magnitude conditioning used in both prior Phase D screens.

## Construction

`scripts/mnq_phaseD_skewness_regime_conditioning_evidence_gathering.py`. Reuses Phase A screen 1's identical
frozen extreme-move mechanism. Adds a trailing 20-trading-day realized skewness of the RTH daily (open-to-close)
return, shifted by one day (causal), median-split within each block into NEGATIVE-skew (crash-like) and
POSITIVE-skew regimes. Same dev 2020-2022 / validation 2023-2025 split.

## Result — the refined hypothesis is contradicted, not confirmed

| Block | Regime | Horizon | n | r | Lean | p |
|---|---|---|---|---|---|---|
| Dev | NEGATIVE-skew | 5m | 29,050 | -0.0240 | reversal | **0.0447** |
| Dev | NEGATIVE-skew | 10m | 29,050 | -0.0014 | reversal | 0.8907 |
| Dev | NEGATIVE-skew | 15m | 29,050 | -0.0016 | reversal | 0.8907 |
| Dev | POSITIVE-skew | 5m | 29,034 | -0.0477 | reversal | **0.0007** |
| Dev | POSITIVE-skew | 10m | 29,034 | -0.0601 | reversal | **0.0000** |
| Dev | POSITIVE-skew | 15m | 29,034 | -0.0480 | reversal | **0.0007** |
| Val | NEGATIVE-skew | 5m | 29,734 | -0.0066 | reversal | 0.6713 |
| Val | NEGATIVE-skew | 10m | 29,734 | -0.0005 | reversal | 0.9973 |
| Val | NEGATIVE-skew | 15m | 29,734 | +0.0005 | continuation | 0.9580 |
| Val | POSITIVE-skew | 5m | 29,692 | -0.0099 | reversal | 0.3560 |
| Val | POSITIVE-skew | 10m | 29,692 | -0.0077 | reversal | 0.4940 |
| Val | POSITIVE-skew | 15m | 29,692 | -0.0076 | reversal | 0.5607 |

**The refined "crash-character" hypothesis predicted the effect would concentrate in the NEGATIVE-skew
(crash-like) regime. It does not.** Development's POSITIVE-skew regime shows a decisively significant reversal
effect at all three horizons (p≤0.0007), materially *stronger* than the NEGATIVE-skew regime, which is barely
significant at 5m (p=0.045) and not significant at all at 10m/15m. This is the **opposite** of what the refined
hypothesis predicted. Validation shows neither regime significant anywhere, consistent with every other
volatility/skew-conditioned screen this session.

## Classification (Part I §23)

**NULL for the refined hypothesis specifically** — the skewness-based refinement does not merely fail to
confirm the crash-character account, it points the other way. **MARGINAL for the underlying extreme-move
mechanism itself**, unchanged from its own original Phase A screen 1 classification — this screen adds no new
support for it either.

## Honest interpretation — the working account needs further revision, disclosed as such

This is a valuable, disconfirming result. The sequence of findings this session — volatility magnitude
(Phase D screens 1-2, real but not validation-surviving), year-level concentration (six incidental instances,
mostly implicating 2020 or 2023), a direct volatility diagnostic (showing 2022 was *more* volatile than 2020,
complicating the simple story), and now this skewness test (contradicting the refined "crash-character"
account) — collectively suggest that **no single, simple conditioning variable (magnitude, or now skewness)
cleanly explains which specific years or regimes carry this program's own scattered development-block effects.**
The honest, current state of this working account: something about certain periods in this 2020-2025 sample
correlates with weak reversal-type signals in development data, but neither realized volatility level nor
realized skewness, tested directly and reported honestly regardless of outcome, isolates it cleanly. This is
reported as an open question, not resolved by continuing to add conditioning variables one at a time — a more
systematic multivariate characterization (or accepting the honest "no clean explanation found" conclusion)
would be the more disciplined next step, per Part I §12's own caution against endlessly adding post-hoc
conditions.

## Next steps

- This specific conditioning variable (realized skewness) is closed for now, having been directly and honestly
  tested rather than assumed.
- Given three attempts now to isolate a single conditioning variable (magnitude, year, skewness) without a
  clean explanation, further single-variable regime-conditioning of this same base mechanism is not
  recommended as a next step — continuing to test one variable after another risks exactly the "adding
  conditions after seeing results" pattern Part I §12 warns against, even when each individual test is
  honestly pre-specified and reported regardless of outcome.
