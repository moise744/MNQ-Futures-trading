# FSV1 freeze record (2026-10-01): high mega-cap FINRA short-volume ratio → long the next MNQ RTH session

**Origin.** FSV-EXP (v23.25) and the I1 checks (v23.26).
- Discovery family size: 6 (v23.25) + 3 (v23.26) = 9.
- The construction was chosen as the simplest form after inspecting 2020-2025, so it is post-hoc. **That is a reason for the strict confirmation bar below.**

**Rule (frozen).**
- AGG ratio = Σ ShortVolume / Σ TotalVolume over AAPL, MSFT, NVDA, AMZN, GOOGL, META, AVGO, TSLA, COST (FINRA CNMS file of day d).
- z = (AGG − mean of the prior 60 days) / std of the prior 60 days (at least 50 days).
- High = z > the 2/3 quantile of the prior 250 z values (at least 120).
- If high on day d: **long at the next session's 09:30 open, exit at the 15:59 close.** No stop. Cost 1.5 pt (MNQ) / 0.942 bp (S3).
- Code path: `scripts/finra_short_volume_state.py` (state) + `scripts/fsv_interactions.py` (cut). Data layer: OHLC + FINRA Reg SHO.

**Discovery numbers (inspected 2020-2025, descriptive):**
- high days ≈ +22 pt net (A+B combined); other days ≈ -10;
- the top-tercile & overnight-down subset: +33.2 (n=218).

**Status.** EXPLORATORY; PROMISING / UNRESOLVED (MECHANISM UNRESOLVED, UNDERPOWERED, VALIDATION PENDING), Level 1.

**Sealed sets available (never computed on for this family):**
- **S3-FINRA era:** FINRA 2018-08 → 2019-12 with the Dukascopy USATECH CFD (RTH).
  - After warm-up, about 230 sessions → about 77 signals.
  - Power about 45% for the observed effect. **Not spent now.**
- **S2:** MNQ 2026 Jan-May (~100 sessions, ~33 signals). 2026 FINRA files are deliberately not fetched.

**Pre-specified confirmation** (to be run only when the owner wants it, or when S1 adds enough sessions):
- Statistic: one-sided t-test, mean net per FSV1 trade > 0.
- As an anomaly (MECHANISM UNRESOLVED), it needs **two** independent passes at α .05 (S3-FINRA era and S2/S1), or α ≤ .01 on one.

**Falsification** (stated now):
- the same rule on LOW-tercile days should be ≤ 0;
- the effect should not appear for the QQQ-only ratio with the opposite sign.

**Sealed-data handling.** The 2018-19 FINRA files are downloaded to `data/finra_short_volume_sealed/` (fetch only, not read by any analysis).
