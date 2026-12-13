# D2N-T: a price-only (TPO) proxy of D2N for an independent-era check (pre-registered 2026-09-30, before computing)

**Why.**
- D2N is the lead session-scale candidate: Level 1, VALIDATION PENDING.
- Its value area uses exchange volume over the NY calendar day. The only independent era set (S3, Dukascopy USATECH CFD 2012-2019) has no usable volume: its `v` column is fractional quote volume, and it is mostly flat after 16:00.
- A proxy is the only way to get era evidence on the D2N idea before forward data exists.
- **A proxy result is evidence about the proxy, labelled DATA-LIMITED. It never formally confirms or rejects D2N itself.**

**D2N-T definition (fixed now).**
- Session = RTH 09:30-15:59 ET bars (≥ 380 bars).
- Value area = TPO: count one-minute closes per price bucket, then take the 70% value area expanding from the modal bucket (the same algorithm as `compute_value_area`, with minute counts in place of volume).
- Bucket = 3.14 bp of the session's first open (5 pt at the mean MNQ price 15,928), so the bucket is scale-free across eras.
- Signal on day D: RTH close_D < VAL_TPO(D-1) AND CLV_D = (close - low)/(high - low) over RTH > 1/3.
- Trade: long at the close of the 10:00 bar (the bar stamped 10:00, as in the NDC2 S3 script) on the next valid session; exit at the 15:59 close. Net of 1.5 pt (MNQ) or 0.942 bp (S3).

**Step 1: calibration on MNQ 2020-2025 (inspected data; allowed).**
- Compare D2N-T with the D2N research trade log (`reports/mbo_d2n_trade_log_full_2020_2026.csv`, 2020-2025 rows).
- **Proceed to S3 only if BOTH hold:**
  - (a) ≥ 50% of D2N-T signal days are D2N signal days, or ≥ 50% of D2N signals are D2N-T signals;
  - (b) D2N-T mean net per trade on MNQ 2020-25 is > 0 and at least half of D2N's mean.
- Otherwise the proxy is not faithful. S3 stays unspent for D2N, and the result is recorded as BLOCKED (DATA-LIMITED).

**Step 2 (only if step 1 passes): one-shot S3 test.**
- Frozen D2N-T on Dukascopy USATECH 2012-2019 RTH.
- Pass = mean net > 0, one-sided t-test p < .05. Also reported: years, the baseline (all other days, same 10:00→close long), and win rate.
- A proxy FAIL is recorded as "the D2N idea does not appear in 2012-19 in price-only form": a strong caution, not a formal rejection. A proxy PASS supports the idea's era-robustness; formal confirmation still needs forward MNQ data.
- S3 is recorded as USED for D2N either way.


## RESULT step 1 (2026-09-30): CALIBRATION FAIL -> S3 NOT spent; D2N era check BLOCKED (DATA-LIMITED)
- D2N-T 213 trades vs D2N 157 (2020-2025). Overlap 98 = 46% of D2N-T, 62% of D2N (criterion (a) met).
- D2N-T mean net **+7.3 pt** (median +35.5, win 60%, p .55) vs D2N +37.1 -> criterion (b) failed (< half).
- D2N-T by year: +32.9, +45.3, -8.5, -7.2, -13.6, -2.8 (2020..2025): negative every year from 2022.
- Decomposition (descriptive): the 98 D2N trades that D2N-T also flags average +34.1 pt; the 59 D2N-only trades +42.2. D2N-T's ~115 extra signals average about -15 pt.
- **Reading:** the volume-weighted, full-day value area does real selection work that a price-only RTH value area cannot reproduce. Either volume carries the information (consistent with layer B), or D2N is sensitive to its exact construction. Both are a caution on D2N's robustness. Neither is a rejection.
- Consequence: D2N cannot be era-tested on the CFD. It stays Level 1, VALIDATION PENDING (forward MNQ data, or purchased NQ 2012-19 bars with volume).
