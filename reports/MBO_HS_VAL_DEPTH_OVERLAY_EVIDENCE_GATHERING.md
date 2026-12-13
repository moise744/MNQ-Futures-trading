# MBO Microstructure Track — H_S Overlay Experiment, Part 2: Real Order-Book Depth at the VAL Level

**Status: pre-registered discrimination test BLOCKED (zero "defended" cases observed at all); one genuine, striking descriptive fact; one exploratory, NOT pre-registered, small-n observation flagged for future work only.** Full order-book reconstruction (`BookBuilder`, not a trade-tape proxy) at the prior day's own value-area-low price, across every one of the 16 H_S signals either MBO window contains. H_S's own entry signal, stop, and trail mechanics remain entirely unmodified.

Script: `scripts/mbo_hs_val_depth_overlay_evidence_gathering.py`. Data: `reports/_mbo_cache/hs_val_depth_features.csv`, `hs_val_depth_merged.csv`.

## 1. What this tests

Part 1 (`reports/MBO_HS_OVERLAY_EVIDENCE_GATHERING.md`) used trade-tape flow as a proxy for "was the level defended." This measures actual resting order-book liquidity directly: how much real bid size sat at the VAL price right before it was tested, how much of that got **filled** (absorbed by real buying) vs. **cancelled** (pulled), and how it looked again 30 minutes later — the QueuePromotionClassifier's own already-established sticky/pulled convention (`engine/features/queue_promotion.py`), applied here to a specific, economically meaningful price level instead of every generic best-price promotion.

**Pre-registered (before results were seen)**: DEFENDED (fill_ratio > 0.5 AND 30-min-later depth > pre-test depth) vs. UNDEFENDED — does either predict H_S's own eventual multi-day outcome?

## 2. A bug caught before reporting anything

The first version's own "replenishment" metric compared 30-minute-window depth against a mid-run cumulative flow — already caught and fixed before any result was trusted (see `reports/MBO_HS_OVERLAY_EVIDENCE_GATHERING.md`'s own session notes). A second, unrelated bug surfaced at the very last step of this run: a pandas dtype mismatch merging string vs. integer "period" columns crashed the script's own final report table — but only after all 17 expensive full-day order-book replays had already completed and saved their own raw results to disk. No re-run was needed; the merge was recomputed directly from the already-saved CSVs, and the script itself is now fixed for future use.

## 3. Full per-signal table (16 of 17 raw signals matched to a known H_S outcome; 2026-05-27 has no Part-1 outcome since its own forward 5-day window runs past the end of currently-available data)

| period | date | outcome (pts) | resting depth before | resting depth +30min | fill ratio | replen. ratio |
|---|---|---|---|---|---|---|
| 2020 | 07-23 | +435.5 | 0 | 0 | — | — |
| 2020 | 08-11 | +512.0 | 0 | 0 | — | — |
| 2020 | 08-19 | +706.8 | 221 | 131 | 0.076 | 0.593 |
| 2020 | 09-03 | −533.7 | 169 | 102 | 0.012 | 0.604 |
| 2020 | 09-10 | −158.3 | 70 | 0 | 0.045 | 0.000 |
| 2020 | 09-17 | −142.3 | 0 | 0 | — | — |
| 2020 | 10-02 | +470.0 | 42 | 82 | 0.178 | 1.952 |
| 2020 | 10-14 | −267.8 | 0 | 68 | 0.320 | — |
| 2020 | 10-21 | −365.5 | 0 | 118 | — | — |
| 2020 | 10-28 | +246.1 | 0 | 0 | — | — |
| 2020 | 11-09 | +279.3 | 49 | 13 | 0.066 | 0.265 |
| 2020 | 11-18 | +337.0 | 0 | 0 | — | — |
| 2020 | 12-09 | +301.5 | 295 | 306 | 0.135 | 1.037 |
| 2026 | 04-28 | +1029.0 | 107 | 0 | 0.133 | 0.000 |
| 2026 | 05-12 | +65.4 | 114 | 0 | 0.205 | 0.000 |
| 2026 | 05-19 | +1201.5 | 74 | 110 | 0.089 | 1.486 |

## 4. The pre-registered test: BLOCKED

**Not one single signal, out of 10 with a computable fill ratio, showed fill_ratio > 0.5.** The full range is 0.012 to 0.320 — every observed case is decisively on the "cancelled/pulled" side, none anywhere close to "absorbed." The DEFENDED bucket (as pre-registered: fill_ratio>0.5 AND replenished>1.0x) is **empty** — n=0. There is nothing to discriminate against; the pre-registered comparison cannot be run.

**This uniformity is itself the genuine finding, reported as a descriptive fact, not escalated into a discrimination claim it cannot support**: at every H_S value-area-low breakdown this data can see, the resting bid liquidity sitting there consistently fled rather than stood in front of the selling. A plausible, disclosed (not tested further here) account: passive liquidity providers at a level a value-area breakdown is actively testing have a structural incentive to pull rather than absorb — standing in front of a directional move that turns out to be real is exactly the adverse-selection risk a market maker is built to avoid. That H_S nonetheless wins more often than not (per its own already-established base rate) implies the eventual reversal is driven by *fresh* buying arriving later, not by the original resting orders holding their ground.

Separately, in 7 of 16 signals the resting depth in the ±2.5-point VAL band was **already zero** at the exact instant of the first sub-VAL trade — the level had no meaningful passive liquidity to test at all at that moment.

## 5. Exploratory-only observation, explicitly NOT pre-registered and NOT claimed as a finding (Part I §12)

Splitting post-hoc by whether ANY resting depth existed at the test moment (not part of the original defended/undefended design, since "defended" turned out to have zero members): the 9 signals with *some* measurable resting liquidity (however thin/pulled) show a numerically higher win rate and larger mean outcome (78%, +373.5pt) than the 7 with zero resting depth (57%, +107.9pt). Raw, small-n, purely descriptive Pearson correlations among the 9: fill_ratio vs. outcome +0.32, replenishment ratio vs. outcome +0.31, raw resting-depth-before vs. outcome −0.11. **None of this is tested for significance, none of it was specified in advance, and none of it is treated as evidence** — it is disclosed exactly because Part I §12 forbids quietly promoting a pattern noticed only after seeing the data into a claim. It is recorded as a candidate for a future, independently pre-registered test if MBO coverage ever expands enough to support one.

## 6. Data-quality note

`n_integrity_violations` per signal day ranged 2–16 out of 9–64 million mutations processed (`BookBuilder(strict=False)`, the same already-documented ~0.5–0.6% corpus-wide "implied matching" residual, here effectively negligible in absolute count within the narrow price band tracked) — consistent with the already-validated reconstruction quality, not a new concern.

## 7. Classification

**BLOCKED** (RESEARCH_RULES.md §23) for the pre-registered defended-vs-undefended discrimination test — the population this data can supply for "defended" is empty; this is a genuine data-coverage limit (MBO's own small window), not a negative result about the mechanism. The uniformly-low-fill-ratio observation stands as a real, disclosed descriptive fact about H_S's own breakdown levels, independent of any discrimination claim.

## 8. Limitations, disclosed

- n=16 total, and the "defended" comparison arm has n=0 — this is the smallest-sample result in the entire MBO track so far, and the most honestly constrained by data coverage rather than by a negative finding.
- Zero resting depth at the exact test instant (7 of 16) could reflect either a genuinely empty book or the ±2.5-point band being too narrow relative to where MNQ's own resting liquidity actually clusters at that price scale — not independently checked with a wider band in this pass.
- The 30-minute replenishment window is a disclosed, reasonable-but-arbitrary choice; not swept for robustness given how little data exists to sweep against.
