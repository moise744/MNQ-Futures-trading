# Evidence-Gathering: Fractional Differentiation (Optimal d) — A Clean, Underpowered Null, Plus a Disclosed Duplicate-Finding Catch

**Not a pre-registered hypothesis test. No variant-budget cost.** The third and final AFML technique flagged
in this project's own reading notes as read-but-never-empirically-applied to real MNQ data (Chapter 5,
Fractional Differentiation) — directly per the owner's own "be dynamic in all angles" direction. Reused this
project's own already-implemented, already-tested `engine.features.frac_diff.frac_diff_ffd` module (Fixed-
Width Window FFD, built earlier in this project's history, never yet used in an actual Phase 5+ test).

## Design

AFML's own standard procedure: raw log prices (d=0) preserve all memory but are non-stationary; simple returns
(d=1) achieve stationarity but destroy almost all memory/information about the price level. Search a d-grid
(0.0 to 1.0, step 0.1) for the MINIMUM d that achieves stationarity (Augmented Dickey-Fuller test, 95%
critical value −2.8623), maximizing preserved correlation with the original price level. Raw-edge test
(RESEARCH_RULES.md 0.2's own sequencing — the signal itself before any classifier): does the resulting fractionally-
differenced series, known at day t's close, correlate with day t+1's forward return?

## Result

`scripts/fracdiff_optimal_d_direction_evidence_gathering.py`. MNQ daily bars, full available range 2020-2024
(1,291 bars). **Minimum d achieving stationarity: d=0.5** (ADF stat=−7.25, well past the −2.86 critical value;
correlation with the original log-price level 0.433 — a genuine middle ground between d=0's full memory/no
stationarity and d=1's full stationarity/minimal memory).

**A real, disclosed power limitation**: at d=0.5, the FFD algorithm's own fixed window (weights decay below
the 1e-5 threshold only after many lags at this d) consumes most of the sample as warmup — only 364 of 1,291
days have a valid frac-diff'd value, concentrated in 2023-2024 only (2020-2022 are entirely warmup). **Raw-edge
result on this thinner sample**: n=364, Pearson r=−0.0492, p=0.3496 — not significant, a clean but genuinely
underpowered null. Year-by-year: 2023 (n=106) r=+0.0028, essentially exactly zero; 2024 (n=258) r=−0.0725,
weak, not significant.

## A caught duplicate-finding, disclosed rather than silently presented as new

The script's own comparison baseline (simple d=1 daily return vs. next-day return, the classic AR(1) test)
produced n=1,289, r=−0.1324, p=0.0000 on the naive Pearson computation — a striking, seemingly strong number.
**This is NOT a new finding — it duplicates this project's own already-closed Hypothesis EEEEEEE**
(`reports/PHASE5_HYPOTHESIS_EEEEEEE_RESULTS.md`), which tested the identical relationship on the 2020-2023
dev block and found NOT SUPPORTED specifically because **the naive Pearson correlation overstates this
pattern's significance relative to this project's own more rigorous `block_bootstrap_mean`/`_correlation`
tool** (EEEEEEE's own dev-block naive r=−0.0645/p=0.0770 vs. its own block-bootstrap result, which failed
Gate 1). The larger-magnitude, seemingly more significant r=−0.1324/p=0.0000 shown here — on a larger,
overlapping 2020-2024 sample computed with plain `scipy.stats.pearsonr`, not the block-bootstrap tool — is very
plausibly subject to the exact same overstatement EEEEEEE's own results already documented, and is
**explicitly NOT treated as new or trustworthy evidence** — recorded here only as a disclosed comparison
baseline for the frac-diff series' own correlation, not as a re-opened or newly-validated claim.

## Interpretation

The frac-diff'd, "just barely stationary" price-level feature does not show a significant raw relationship
with next-day returns at its own natural (minimum-stationary) d=0.5 — a clean, if underpowered, null. This
closes out the third and final flagged-but-unapplied AFML technique in this project's own reading notes,
alongside MDI/MDA/SFI/PCA discovery (ml4) and meta-labeling (ml5) earlier this session — **all three now
empirically tested on real MNQ data for the first time.** A materially different, larger d (which would
shorten the FFD window and recover a larger usable sample at the cost of some preserved memory) is a
legitimate, distinct future candidate — not tried here, per RESEARCH_RULES.md 0.7's discipline against chasing a
different parameter after seeing this result.

## Disposition

Closed. **MNQ variant budget unaffected: 191 of 205 used, 14 remaining.**
