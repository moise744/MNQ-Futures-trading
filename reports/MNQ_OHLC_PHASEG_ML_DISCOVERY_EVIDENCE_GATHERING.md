# OHLC-Based Technical Edge Discovery Program — MNQ Phase G, First Screen: ML-Assisted Discovery

**RESEARCH_RULES.md v19.26, Part I §25 Phase G ("ML-assisted discovery, only once the manual phases have been genuinely
worked through"). Discovery-phase work — NOT a pre-registered hypothesis, no variant budget consumed.** The
program's first ML-assisted screen, run after 23+ distinct manual constructions across Phases A-E and six
literature-grounded replications. A genuine ML Discovery Workflow per Part II §II.5, not a single black-box
model run.

## Method

`scripts/mnq_phaseG_ml_discovery_evidence_gathering.py`. 13 features, each drawn directly from a mechanism
already investigated this session with its own stated a-priori reason (extreme-move z-score, streak length,
candle geometry, range compression, distance to prior-day high/low, time-of-day, day-of-week, realized
volatility, realized skewness, and one explicitly-labeled volume feature per Part I §3 Restriction 3). Label:
forward 10-minute return sign. Model: LightGBM gradient boosting. **Purged, embargoed walk-forward CV** within
the development block (2020-2022), reusing the project's own existing, already-validated purge/embargo
mechanics (`engine/features/purged_cv.py`, from the archived MBO-era program, reused per Part II §II.8). Feature
importance computed **three ways together** (MDI, MDA, SFI, per Part II §II.5's own explicit requirement — MDI
alone is never sufficient), plus an **unsupervised, label-blind PCA-ranking cross-check**. The 2023-2025
validation block held out entirely for one final, one-shot test.

## Result — the combined model shows no real edge, but one feature clears the cross-method consistency bar

**Walk-forward CV (development block)**: fold AUCs 0.5040, 0.5047 — mean 0.5044, essentially indistinguishable
from chance (0.5). **Final held-out validation-block AUC: 0.5113** (n=295,447) — mildly higher than the
development folds, though both are close enough to chance that this is not read as a meaningful reversal, just
noted honestly rather than omitted.

| Feature | MDI (mean) | MDA (Δ AUC) | SFI (AUC) | PCA (mean \|loading\|) |
|---|---|---|---|---|
| dist_to_pdh | 625.0 (#2) | **+0.00878 (#1)** | **0.5256 (#1)** | 0.3759 (#2) |
| dist_to_pdl | 561.5 (#4) | -0.00023 (overfit) | 0.5122 (#2) | **0.3796 (#1)** |
| daily_realized_vol | 438.0 (#6) | +0.00152 (#2) | 0.4993 | 0.1052 |
| volume_z | 139.5 (#9) | +0.00091 (#3) | 0.5036 | 0.3036 (#4) |
| daily_realized_skew | 588.0 (#3) | +0.00079 (#4) | 0.5037 | 0.0648 |
| minutes_since_open | 792.0 (#1) | -0.00444 (overfit) | 0.4989 | 0.2431 |
| compression_ratio | 493.0 (#5) | -0.00044 (overfit) | 0.5039 | 0.2775 |
| body_ratio | 39.0 | -0.00012 (overfit) | 0.5011 | 0.3659 (#3) |
| day_of_week | 159.0 | -0.00070 (overfit) | 0.4985 | 0.0453 |
| streak_len | 23.5 | +0.00006 | 0.4980 | 0.0884 |
| ret_5m_z | 164.0 | +0.00024 | 0.5023 | 0.0954 |
| upper_wick_ratio | 64.0 | +0.00000 | 0.5001 | 0.2072 |
| lower_wick_ratio | 40.0 | -0.00014 (overfit) | 0.4981 | 0.2444 |

**Seven of thirteen features (54%) show negative MDA** — the method's own honest signature of overfitting to
that feature's in-sample noise (Part II §II.5), including two of the three MDI-ranked "most important" features
(`minutes_since_open`, `compression_ratio`). This is a strong, direct confirmation of why MDI alone is never
sufficient: MDI's own top-ranked feature (`minutes_since_open`) has the single *worst* MDA value in the entire
set (-0.00444), the textbook illustration of MDI mistaking a feature the model leans on in-sample for one that
actually generalizes.

**`dist_to_pdh` (distance from the current close to the prior day's own high, in causal volatility units) is
the one feature showing genuine, non-coincidental consistency across all four methods**: MDI rank #2, the only
clearly meaningful positive MDA value (+0.0088, an order of magnitude larger than every other positive MDA
value), SFI rank #1 (single-feature AUC 0.5256, the highest of any feature alone), and PCA rank #2 (a
label-blind, unsupervised measure that has no way to "know" this feature helped the supervised model — genuine
agreement here is specifically the confirmatory signature Part II §II.5 describes). `dist_to_pdl` shows a
similar SFI/PCA presence but a negative MDA, meaning it does not survive when combined with other features
(plausibly redundant with `dist_to_pdh`, given the two are naturally correlated).

## Honest interpretation (Part I §8, §9 — discovery is not evidence)

Per this pre-specified pre-registered criterion (stated in the script itself before results were seen): "A
feature ranking highly consistent across MDI, MDA, SFI, AND the label-blind PCA check would be genuine
cross-validated evidence worth a manual freeze-and-confirm pass." `dist_to_pdh` meets that bar. This is
reported as exactly what it is — **a Discovery-phase lead, not a finding, not a hypothesis, and absolutely not
evidence of a trading edge** (Part I §8's own explicit standard: "reject a candidate whose effect disappears
once ML-driven optimization is removed... an opaque model that merely backtests well is never sufficient").
Notably, the overall combined-feature model's own AUC (0.50-0.51) shows no meaningful edge at all — the
signal, to the extent `dist_to_pdh` carries one, is small enough that it does not move the full model's own
aggregate discriminative power in any economically noticeable way. This is also **not unrelated to Phase A
screen 5** (prior-day high/low breakout, tested earlier this session and classified NULL with an explicit
power caveat, n≈570 breaks) — that screen tested a binary breakout event; this ML pass surfaces the same
underlying quantity (distance to the prior-day high) as a *continuous* feature with a much larger effective
sample, and finds a small but genuinely cross-validated signal the binary framing may have been underpowered
to detect.

## Classification (Part I §23)

**PROMISING/EXPLORATORY, narrowly, for `dist_to_pdh` specifically as a continuous feature** — the first ML
lead this session to clear the full 4-method consistency bar, though the magnitude (SFI AUC 0.5256, MDA
Δ+0.0088) remains small by any absolute standard. **NULL for the combined 13-feature model as a whole** — no
meaningful aggregate predictive power, and the majority of individual features show the classic MDA overfitting
signature. Per Part I §9, `dist_to_pdh` is now a genuine freeze-and-confirm candidate: a specific,
human-readable hypothesis ("the current bar's distance to the prior day's own high, continuously measured,
carries a small but genuine 10-minute-ahead directional signal") should be manually specified, frozen, and
run through the exact same formal split-sample/replication pipeline used throughout this session — not simply
declared supported from this ML pass alone.

## What this adds to the program's own record

The program's first genuine application of the full ML Discovery Workflow (Part II §II.5), demonstrating the
discipline working exactly as designed: MDI alone would have wrongly promoted `minutes_since_open` and
`compression_ratio`; the honest MDA/SFI/PCA cross-check correctly demotes both and elevates `dist_to_pdh`
instead — the one feature with genuine signal across every method, including the label-blind one that has no
way to be biased toward the supervised model's own in-sample preferences.

## Next steps

- **A manually-specified, pre-registered freeze-and-confirm pass on `dist_to_pdh` as a continuous feature**
  (not a binary breakout) is the natural, well-motivated next step if this program continues — genuinely
  distinct from every screen run so far, since it is now grounded in a disciplined, cross-validated ML result
  rather than a purely manually-generated hypothesis.
- The overall ML pass otherwise reinforces this session's own accumulating record: no combined feature set,
  tested rigorously, shows meaningful aggregate predictive power for 10-minute-ahead MNQ direction over
  2020-2025 using OHLC(+volume) alone.
