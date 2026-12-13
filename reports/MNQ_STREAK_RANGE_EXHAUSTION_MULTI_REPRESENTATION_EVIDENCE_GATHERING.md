# MNQ Streak Range-Exhaustion → Reversal — Multi-Representation Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.316+)
**Status:** Alternative-sampling directional discovery track, Mechanism family #1 (EXHAUSTION → REVERSAL). Budget-free Discovery-phase screen, no variant budget consumed. **NULL overall — the volume-bar representation's own development-block match to the pre-registered discrimination did not survive validation (a genuine sign flip, both blocks individually significant).**

## 1. Motivation and pre-registration

Within a directional streak (≥3 consecutive same-direction bars, causal-by-design), classify the triggering bar's own range relative to the streak's own prior bars: EXHAUSTION = range smaller than the mean of the preceding (min_streak−1) bars (deceleration); ACCELERATION = range larger or equal. **Pre-registered**: EXHAUSTION should show REVERSAL more than ACCELERATION, which should show CONTINUATION more. Both accounts tested for both subsets with equal seriousness. **Representation is part of the registered hypothesis** — the identical construction is tested on all four sampling representations (1-minute time bars, causal volume bars, causal dollar bars, causal BVC-imbalance bars) in a single run, all results reported together, none selected after seeing results.

## 2. Construction

`scripts/mnq_streak_range_exhaustion_multi_representation.py`. Day-boundary-aware, causal streak detection (fires at the bar that first completes a 3-bar streak). Forward return measured in the representation's own bar units (1/3/5 bars forward), signed onto the streak's own direction.

## 3. Results, all four representations, reported together

**1-minute time bars** (595,330 bars):

| Block | Subset | Horizon | n | mean | p |
|---|---|---|---|---|---|
| Dev | EXHAUSTION | 5m | 18,925 | −0.000030 | **0.0120 (SIG, reversal)** |
| Dev | ACCELERATION | 3m | 17,771 | −0.000022 | **0.0447 (SIG, reversal — opposite of predicted continuation)** |
| Val | EXHAUSTION | all | 18,398 | — | none significant |
| Val | ACCELERATION | all | 16,966 | — | none significant |

No clean discrimination in development (ACCELERATION's own significant cell is wrong-signed relative to its own prediction); nothing survives to validation.

**Volume bars** (83,108 bars):

| Block | Subset | Horizon | n | mean | p |
|---|---|---|---|---|---|
| Dev | EXHAUSTION | 1b | 2,949 | −0.000083 | **0.0067 (SIG, reversal)** |
| Dev | EXHAUSTION | 5b | 2,949 | −0.000139 | **0.0360 (SIG, reversal)** |
| Dev | ACCELERATION | all | 2,180 | — | none significant |
| Val | EXHAUSTION | 1b | 2,896 | +0.000065 | **0.0320 (SIG, continuation — SIGN FLIP)** |
| Val | ACCELERATION | all | 2,220 | — | none significant |

This is the cleanest pre-registered-theory match found anywhere in this family: EXHAUSTION significant at 2 of 3 horizons (reversal, as predicted), ACCELERATION not significant anywhere (correctly discriminated). **But validation's EXHAUSTION subset flips to significantly CONTINUATION at the matching 1-bar horizon** — both blocks individually significant, opposite signs, the same genuine instability signature already documented for the sign-autocorrelation screen (v19.20).

**Dollar bars** (83,414 bars): no cell significant anywhere in either block, either subset — a clean, decisive null.

**BVC-imbalance bars** (79,138 bars): no cell significant anywhere in either block, either subset — a clean, decisive null.

## 4. Classification

**NULL overall for the exhaustion→reversal mechanism family.** The volume-bar representation alone produced a development-block pattern matching the pre-registered theory cleanly (a genuinely informative in-sample result about which representation makes this specific discrimination visible) — but this did not represent a stable, replicated phenomenon: validation's own matching subset flipped to a significantly opposite sign, not merely faded. Dollar and BVC-imbalance bars showed no discrimination signal at all. Time bars showed a weak, wrongly-ordered development pattern that did not survive either.

**Economic-materiality note**: since no representation cleared a genuine two-gate pass (same sign, both blocks significant), no cost-net or MAE/MFE analysis was performed, per this program's own standing discipline that trade-level analysis is reserved for candidates that have first shown a genuine, replicated statistical tendency.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched.
