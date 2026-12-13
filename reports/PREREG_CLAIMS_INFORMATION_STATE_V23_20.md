# §5.1 test #3: weekly jobless-claims information state → MNQ (pre-registered 2026-09-30, BEFORE fetching or looking at any result)

**Why this test (§29 information value).**
- ALFRED became reachable again on 2026-09-30, which unblocks the claims item recorded as BLOCKED at v23.15.
- Weekly initial claims (ICSA) are the most frequent official labour-market item. They are the natural building block of the pre-payrolls information state (§5.1).
- Novelty vs the Null Ledger:
  - v22.510 tested the 08:30 minute-scale OHLC reaction only, not first-print surprise values or accumulation.
  - v23.16 N1 used naive payroll expectations with no claims information.

**Data (layer K).**
- ALFRED ICSA vintages. Each vintage date V is the actual release day (Thursday, or Wednesday in holiday weeks).
- The first print = the last observation in vintage V.
- First-known = V 08:30 ET (the DOL release time). Items are built as §5.1 items and read only through `engine.pit.information_state`.
- Boundary check (done): vintage 2020-03-26 shows week 2020-03-21 = 3,283,000, the known first print.
- The value is not seasonally adjusted vs SA: ICSA is SA, as first published.

**Definitions (fixed now).**
- Claims surprise s_w = ln(first print_w) − ln(mean of the previous 4 weeks' first prints, each as first printed). This is a naive PIT expectation; consensus is not owned.
- MNQ outcomes use OHLCV bars (the RTH cache):
  - release-day RTH return 09:30→16:00, in points and net 1.5 pt when treated as a trade;
  - release-day RTH range / causal 20-day mean range.

**Family (3 tests, Holm within the family for reporting).**
- **C1 direction.** Spearman(s_w, release-day RTH return). Two-sided; no sign is pre-stated, because the "bad news is good news" sign plausibly flips with the Fed regime.
  - Screen: same sign in both halves (2020-22, 2023-25) and HAC-free (one observation per week, non-overlapping).
- **C2 magnitude.** Spearman(|s_w|, release-day range/ATR). Predicted positive.
- **C3 §5.1 accumulation (the key question).** A = sum of s_w over the claims releases in the 4 weeks before each payrolls release, read via `information_state` at 08:29 ET on the payrolls day.
  - (a) Does A predict the payrolls first-print surprise (v23.16 definition)? Predicted negative, since more claims than expected implies weaker payrolls.
  - (b) Does the payrolls-day RTH return relate more strongly to the residual surprise (payrolls surprise minus its OLS fit on A, fitted expanding and causal) than to the raw surprise? This compares the information state against a final-release-only baseline.

**Samples.**
- Discovery = MNQ 2020-2025 only.
- S2 (2026) is not computed on.
- S3 (2012-19 CFD) is reserved for a one-shot confirmation if anything is selected.

**Robustness (pre-stated).** Every test is repeated excluding the COVID window 2020-03-01..2020-06-30, where claims were in the millions.

**Pass bar for "interesting" (selection, not confirmation).**
- Same sign in both halves;
- robust to the COVID exclusion;
- net magnitude above cost for any trade construction.


## RESULT (2026-09-30, `scripts/claims_information_state.py`): NULL on all three tests
- Data: 736 ICSA first prints 2011-10..2025-12 from ALFRED (first vintage per week; 2 duplicate re-issue vintages dropped). Boundary check passed.
- 302 claims release days in 2020-2025 (16 in the COVID window).
- **C1 direction:** rho +0.005 (p .94); ex-COVID -0.027 (p .64). Halves +0.06 / -0.00. Years flip sign -> NULL.
- **C2 magnitude:** rho +0.005 (p .93); ex-COVID +0.035 (p .56). Halves +0.07 / -0.08 -> NULL.
- **C3a accumulation -> payrolls surprise:** n=68, rho -0.08 (p .54); ex-COVID -0.05. Halves -0.01 / -0.40 (right sign only in 2023-25) -> NULL.
- **C3b information state vs final-only baseline:** payrolls-day RTH vs raw payrolls surprise rho +0.26 (p .06); vs the claims-residual surprise +0.23 (p .11). Removing what claims predicted does not sharpen the payrolls reaction -> the claims information state adds nothing over the final release.
- Holm-adjusted p = 1.0 for every primary test.
- Implementation note: the first run left C2 empty because early 2020 had no prior 20-day range. Those rows were dropped (1 row) and the test re-run. No other change.
