# Evidence-Gathering: Treasury Yield Curve Slope (10yr − 3mo) vs. MNQ — Inconclusive, Likely Underpowered for This Mechanism's Real Horizon

**Not a pre-registered hypothesis test.** Genuinely new to this project (confirmed via grep — only mentioned
in book-reading notes, never tested). Real, extremely well-documented academic mechanism (Estrella & Mishkin
1998 and descendants; the NY Fed's own preferred recession-probability input uses exactly this 10yr-3mo
spread). Caught and fixed a real data-construction assumption error before proceeding: assumed Yahoo's ^TNX/
^IRX were scaled ×10 (matching some other providers' convention); the boundary check caught this immediately
(observed minimum of 0.499 matches the actual August 2020 record-low 10yr yield of ~0.50% directly, not
×10) — corrected before any test ran.

## 1. The claim

An inverted curve (short rates above long rates, spread<0) signals tightening financial conditions and
elevated recession risk, historically preceding equity weakness — but with a lag measured in **months to
years**, not days (the literature's own documented lag for the 2000, 2006-07, and 2019 inversions was
12-24 months before the subsequent equity/economic downturn). Tested both curve level and recent change,
against MNQ forward returns at horizons from 1 day to 120 days.

## 2. Results — genuinely surprising, not a clean story either way

**Check 1 (curve level vs. forward return)**: correlation strengthens and flips increasingly negative with
horizon — 1d r=−0.044 (p=0.13), 5d r=−0.098 (p=0.08), 20d r=−0.148 (p=0.22), 60d r=−0.284 (p=0.12), **120d
r=−0.483 (p=0.006)**. **This is wrong-signed relative to the classic theory** — the theory predicts inversion
(low spread) precedes *weakness* (positive spread-return correlation expected); this data shows inversion
preceding *strength* instead.

**Check 2 (inverted-regime vs. normal-regime, 60d forward)**: inverted regime shows a strikingly large,
significant mean forward return (**+909.64pt, p=0.0092**) vs. normal regime's weak, non-significant +219.57pt
(p=0.466).

**Check 4 (year breakdown, curve level, 60d)**: 2020 r=**+0.476** (p<0.0001, matching the classic theory's
direction), 2021 flat, **2022 r=−0.382** (p<0.0001, directly contradicting 2020's sign), 2023 r=+0.194
(p=0.007, theory-consistent again). **2020 and 2022 are both strongly, individually significant, and point in
opposite directions.**

**Check 5 (does the 120d pooled result survive excluding 2022, the likely driver of the wrong-signed pooled
effect via the rate-hiking-cycle-bottom-then-2023-rally episode)**: **it does survive** — 120d correlation
excluding 2022 is still r=−0.332 (naive p<0.0001), and the inverted-regime 60d mean is still significant
excluding 2022 (+942.93pt, p=0.039). My working hypothesis that this was simply a 2022-specific artifact (the
now-familiar pattern from weekend gap, DAX spillover, HYG/IEF credit proxy, and both ADX/VIX-regime tests)
turned out to be **wrong** — the result is more robust to that specific exclusion than expected.

## 3. Interpretation — why this is not simply reported as a finding

Despite surviving the 2022-exclusion check, two things prevent treating this as a real, actionable signal:

1. **2020 and 2022 directly contradict each other in sign, both strongly significant.** A genuinely stable
   mechanism shouldn't flip sign between the two most extreme years in the sample.
2. **This is fundamentally a multi-month macro mechanism being tested against a 4-year corpus.** At the
   120-day horizon where the effect is strongest, there are only roughly 7-8 genuinely independent,
   non-overlapping 120-day windows in the entire 2020-2023 development block — an extremely small effective
   sample for a signal whose own literature describes a 12-24 month lag. The block-bootstrap's p-values
   account for within-window autocorrelation, but cannot manufacture independent long-horizon episodes that
   don't exist in a 4-year sample. This is the same category of limitation that closed the earlier
   fundamental-valuation/CAPE candidate this session (`FUNDAMENTAL_VALUATION_MECHANISM_v16_CHECK.md`) —
   corpus-length-blocked, not cleanly falsified or confirmed.

## 4. Disposition

**Inconclusive, not closed as a clean null or elevated as a finding.** The wrong-signed pooled correlation and
striking Check 2 regime result are genuinely surprising and did not collapse the way a first-pass artifact
check predicted — but the year-level sign instability (two individually strong, opposite-signed years) and
the small effective sample size at the horizon where the effect concentrates mean this project's current
2020-2023 corpus cannot reliably settle whether yield-curve inversion has predictive value for MNQ. Longer
data (this project owns 2020-2025, six full years — the 2024-2025 out-of-sample/holdout block was not touched
here per this project's discipline) or a genuinely different macro-cycle sample would be needed to resolve
this properly. Flagged as a candidate that could be revisited if this project's corpus is ever extended, or as
part of a dedicated out-of-sample check once 2024 policy/validation-block data is appropriately used — not
pursued further here. No variant-budget cost.
