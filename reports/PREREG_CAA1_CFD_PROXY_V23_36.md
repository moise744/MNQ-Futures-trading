# CAA1-C: CAA1 on the free Dukascopy CFD (broker quote volume) for an era test (pre-registered 2026-10-02, before building)

**Why.**
- CAA1 (the frozen control scalp) needs volume. The owner decided no data purchases (v23.35).
- The free S3 CFD has a quote-volume column `v`. It was dismissed earlier without testing.
- 2020 overlap check (this session, descriptive):
  - CFD v vs MNQ volume, minute Spearman 0.55 (0.52 after removing the time-of-day pattern), daily 0.59;
  - about half of MNQ's heavy minutes are also CFD-heavy;
  - prices correlate 0.997.
- So a proxy is plausible, but it must be calibrated first.
- **Label:** a CAA1-C result is evidence about the proxy (DATA-LIMITED, broker-specific volume). It is never a formal confirmation of CAA1 itself.

**CAA1-C (fixed now).** CAA1-filtered applied verbatim to the CFD bars, through the engine functions `engine/live_signals.py` (`find_absorption_tests_causal`, the causal volume threshold with 40 days at the 2/3 quantile, the causal overnight-range LOW-tercile filter over 90 days):
- RTH = 09:30-15:59 ET; prior-day high/low from the CFD RTH.
- vol_ratio = v / mean of v over the prior 20×390 bars.
- Overnight range = CFD high−low over (16:00 previous day, 09:30), divided by its prior 20-day mean.
- Trade: continuation in the test direction, entry at the event bar close, exit 15 bars later.
- Cost 1.5 pt (MNQ) or 0.942 bp (CFD).

**Step 1: calibration on 2020 (inspected; both datasets exist; warm-ups from 2020 data only, so no 2019 / S3 data is read).**
- Compare against the MNQ CAA1-filtered trade log for 2020 (`reports/mnq_caa1_filtered_trade_log_2020_2025.csv`).
- **Pass only if BOTH hold:**
  - (a) ≥ 40% of MNQ CAA1 2020 trades have a CAA1-C event on the same day, same direction, within ±2 minutes;
  - (b) CAA1-C's 2020 mean gross return in bp is > 0 and ≥ half of MNQ CAA1's 2020 mean gross in bp.
- Otherwise the proxy is not faithful, S3 is not spent for CAA1, and the era check stays BLOCKED.

**Step 2 (only if step 1 passes): one-shot S3 test.**
- CAA1-C on the CFD 2012-2019 (warm-ups from 2012 data).
- One-sided t-test, mean net bp > 0, α .05. Years reported.
- PASS supports CAA1's era-robustness (proxy-labelled). FAIL is recorded as "the CAA1 mechanism does not appear in 2012-19 via broker volume" (a strong caution).
- S3 is recorded as USED for CAA1 either way.


## RESULT step 1 (2026-10-02, `scripts/caa1_cfd_proxy.py calibrate`): CALIBRATION FAIL -> S3 NOT spent; CAA1 era check stays BLOCKED
- MNQ CAA1-filtered 2020: 51 trades, mean gross +0.31 bp. CAA1-C (CFD) 2020: 29 events, mean gross -0.16 bp (net -1.10).
- (a) Matched within 2 minutes, same direction: 20/51 = **39%** (bar 40%).
- (b) CAA1-C mean is not > 0.
- -> FAIL as pre-registered.
- **Caveat (disclosed, not a rescue):** MNQ CAA1 was itself nearly flat in 2020 (+0.3 bp gross), so criterion (b) compares near-zero numbers and the match rate is borderline. The rule stands as written.
- Implementation note: the RTH cache lacks a few 2020 days (e.g. 2020-06-30). Those log trades get no bp price; they still count in the match denominator (conservative).
- **Consequence:** with no data purchases (v23.35), CAA1 has no available era test. It stays Level 1, VALIDATION PENDING. The only remaining confirmation route is forward MNQ data (S1), which needs a live feed.
