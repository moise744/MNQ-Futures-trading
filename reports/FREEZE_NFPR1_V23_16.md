# FREEZE RECORD: NFPR1 (payrolls pre-open reaction, faded in RTH). Frozen 2026-09-30, v23.16

**Status:** PROMISING / UNRESOLVED. Reasons: MECHANISM UNRESOLVED, UNDERPOWERED, VALIDATION PENDING.
**Level:** 1. **Branch:** G (news/events) × L (event × reaction). **Data layers:** `OHLC` (MNQ 24h 1-min bars) + event calendar (BLS release dates).

## Exact rule (no silent changes after this point; any change = new candidate)
| Item | Definition |
|---|---|
| Event days | BLS Employment Situation release dates (08:30 ET), from the BLS archive file names (PIT: schedule known in advance) |
| Feature | reaction = MNQ 1-min close at 09:29 ET − close at 08:29 ET (24h continuous bars) |
| Entry | MNQ RTH open (09:30 ET open price), direction = −sign(reaction); no trade if reaction = 0 |
| Exit | MNQ close of the 15:59 ET bar (same day). No stop. No overnight |
| Cost | 1.5 pt round turn (market orders); sizing 1 MNQ contract |
| Data version | Databento MNQ 1-min 2020-2025 (roll-adjusted) + 2026 bars (OHLCV only); code `scripts/nfp_first_print_information_state.py` (N3) |
| Filters | Sessions with ≥ 390 RTH bars |

## Discovery evidence (inspected data 2020-2025, EXPLORATORY; not confirmation)
- n = 68.
- Net +62.8 pt, **+31.2 bp** per trade (p .030), median +34.5 bp, win 56%.
- By year (bp): −7.8, +6.8, +41.2, +19.6, +45.6, +88.5.
- Baseline (same construction on 1,418 non-NFP days): −7.7 pt, p .11. The NFP-vs-baseline difference has p .007.
- Robust to trimming the 3 best and worst (+45 pt); entry 09:40 +54, 10:00 +45.
- MAE median −71 pt, p90 −226; MFE median +152; best point ~172 min after the open.
- No dose-response in reaction size (rho −0.06).
- Came from a 3-test family (Holm-adjusted p ≈ .03 for this cell).

## Mechanism investigation (§17)
- Stage E prediction ("thin pre-open markets overreact to 08:30 releases; RTH corrects") tested on **CPI days: NOT supported** (n=59, +11.9 bp mean, −14.4 median, p .50).
- The effect appears NFP-specific; the cause is unknown → MECHANISM UNRESOLVED → **two independent sealed confirmations are required** before deployment (§14).

## Falsification conditions (fixed now)
1. Non-release days must not show the fade (holds in discovery).
2. The fade should not depend on one or two years: recent-year concentration (2024-25) is a warning, to be re-checked on independent data.
3. A sealed test with mean ≤ 0 → REJECTED.

## Sealed-set plan (§13)
- **S2 (MNQ 2026 Jan-May):** clean for this family (it never computed on 2026), but holds only ~5 releases. Used as a **pre-declared sign check only**; it cannot confirm.
- **Confirmation #1:** an independent futures era with pre-market bars (purchased NQ 2012-2019 ≈ 96 releases) **or** S1 forward data (≈ 12 releases/yr; ~60 needed for 80% power at this effect size).
- **Confirmation #2:** the other of the two. Test: one-sided t-test on net bp per trade, α = .05 each (anomaly rule: two independent confirmations).
- None is available now → VALIDATION PENDING.

## Addendum (2026-09-30, written BEFORE running): confirmation #1 on S3, specified exactly
- **Data:** Dukascopy USATECHIDXUSD 1-min BID (Nasdaq-100 CFD, broker quotes). Evidence is weaker than MNQ futures (§13), so it is labelled as such. Pre-market activity verified before the test (08:00-09:29 flat-minute share 0.25 vs 0.74 after 16:00).
- **Event days:** the 94 BLS Employment Situation release dates in 2012-2019 (BLS archive file names), at 08:30 ET.
- **Rule (unchanged):**
  - reaction = CFD close 09:29 − close 08:29;
  - entry at the 09:30 bar open, direction −sign(reaction);
  - exit at the close of the 15:59 bar;
  - no stop.
  - Days without valid 08:29/09:29/09:30/15:59 bars, or with fewer than 380 RTH minutes, are skipped (reported).
- **Cost translation (disclosed; the instrument's price level differs):** the frozen cost of 1.5 pt on MNQ = 1.5 / mean MNQ RTH open 2020-2025 in bp, computed and printed by the script, applied as bp. The gross result is also reported.
- **Pass (pre-specified):** one-sided t-test on net bp per trade, mean > 0 with p < .05.
- **Also reported:** year-by-year, the non-NFP-day baseline in the same era, and win rate. A FAIL → REJECTED (falsification condition 3).
- **One shot:** S3 is recorded as USED for NFPR1 regardless of the outcome.


## RESULT of confirmation #1 on S3 (run once, 2026-09-30): FAIL → **REJECTED**
- Script `scripts/nfpr1_confirm_s3.py`; cost 0.942 bp (1.5 pt / mean MNQ open 15,928).
- Valid events: 75 of 94. Skipped 19: 2012 to early-2013 have no valid pre-market bars in the CFD, plus 2 other dates.
- Net **−1.03 bp** per trade, median −7.72, win 45%, one-sided p .53; gross −0.09 bp.
- Years: 2013 −16.1, 2014 +14.3, 2015 +20.5, 2016 −30.3, 2017 0.0, 2018 +45.5, 2019 −56.1.
- Baseline non-NFP days −2.90 bp; NFP vs baseline p .89.
- **Falsification condition 3 met (mean ≤ 0).** The 2020-2025 effect did not exist in 2012-2019. Like HVM, it is a 2020s-era pattern, not a structural edge.
- Caveat (disclosed, not a rescue): S3 is a CFD proxy.
- Any future revisit must be a NEW candidate with an independent, pre-stated reason (e.g. a stated post-2020 market-structure mechanism), tested on S1.
