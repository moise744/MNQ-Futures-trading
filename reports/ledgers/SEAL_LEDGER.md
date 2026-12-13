# Seal ledger (created v23.0, 2026-09-30)

A sealed set is used ONCE per frozen candidate. Recording usage here is mandatory (RESEARCH_RULES.md §12).

## Sealed sets
| Set | Coverage | Status |
|---|---|---|
| S1 Forward MNQ | After 2026-05-29 | **Fully sealed**; needs a live or extended feed (none yet) |
| S2 MNQ 2026 Jan-May (prices reconstructed from the MBO feed) | 2026-01-02..05-29 | Sealed per candidate; opened by the uses below |
| S3 Independent era, Dukascopy USATECH Nasdaq-100 CFD | 2012-2019, RTH only (flat after 16:00) | Sealed per candidate; opened by the uses below |
| (Inspected) MNQ 2020-2025 | — | **Not sealed** for any candidate created after v22.10 (hundreds of screens) |

## Usage (one line per candidate × set)
| Candidate | Set | Version | Result |
|---|---|---|---|
| MDEHV1 (causal) | S2 | v22.482 | +157 pt, n=4 (uninformative) |
| CAA1 filtered | S2 | v22.483 | +2.0 pt, n=31, p .95 |
| D2N | S2 | v22.46x/474 | +78 pt, n=13 |
| NDC2 | S2 | v22.491 | +40.5 pt, n=15 |
| Capitulation family / 3-down-days / confluence | S2 | v22.505 | mixed (-5.6 to +78) |
| HVM | S2 | v22.512 | +55 pt, n=29 (seen before freeze; not a clean confirmation) |
| EARN | S2 | v22.510 | 6 trades inside the sample (seen before freeze) |
| NQ-vs-S&P jump P1 | S2 + 2023-25 | v22.521 | FAIL (-0.72) |
| v22.5xx screens (matrix, WSGTA, events, gamma, overnight, auction, cross-market, midday, closing-hour) | S2 inspected as part of each screen | v22.508-531 | Recorded in each row |
| HVM | S3 | v22.530 | FAIL (+1.2 bp) |
| EARN | S3 | v22.530 | INVALID (no after-hours prices) |
| ICOR1 family (implied correlation) | S3 | v23.80 | SPENT at two-era discovery (C1 passed, all 4 sub-periods) |
| ICOR1 | S2 | v23.80 | NOT SPENT, still sealed (about 5% power; 2026 COR3M joined to no return) |
| ICOR family | S4 (2007-11 NDX closes, FRED) | v23.81 | FAIL (rho +0.039, one-sided p .082); spent |


## S2 contamination by discovery families (v23.2 rule: descendants of these families cannot use S2)
These discovery screens computed or printed 2026 Jan-May results, so S2 is inspected for them and anything derived from them:
- intraday setup matrix and time-of-day (v22.508); WSGTA (v22.509);
- capitulation family / prior-day states / entry timing (v22.491-505, v22.514);
- event scalps families 1-2 (v22.510-511); intraday momentum / HVM (v22.512);
- gamma regime (v22.515); overnight opens (v22.516); NQ-vs-S&P minute (v22.513/517/521);
- auction minutes (v22.519); gold/FX shocks (v22.520); midday states (v22.527);
- NQ-S&P morning relative (v22.528); closing-hour carry (v22.529); stock jumps NVDA/AAPL (v22.531, v23.1).

S2 remains sealed only for genuinely new families that never computed on it.

| NFPR1 | S2 | v23.17 sign check (pre-declared, cannot confirm) | 4 valid releases (Apr-3 Good Friday: no session): +84, +55, -8, +159 bp; mean +73 bp, 3/4 positive -> sign consistent; S2 now USED for NFPR1 |
| NFPR1 | S3 | v23.18 one-shot confirmation #1 | 75 events 2012-2019: net -1.03 bp, p .53 -> FAIL; S3 now USED for NFPR1 |
| NDC2 | S3 | v23.19 one-shot confirmation | 351 signals 2012-2019: net -5.13 bp, p .84 -> FAIL; S3 now USED for NDC2 |
| FSV family (v23.25-27) | S2 2026, S3-FINRA 2018-08..2019 | Never computed on. 2026 FINRA files not fetched; 2018-19 files fetched to data/finra_short_volume_sealed/ (fetch only) | Both CLEAN for FSV1 |
| VXO1 | S3 | v23.33 one-shot confirmation | 91 VIX expiries 2012-2019: +0.58 bp, p .44 -> FAIL; S3 now USED for VXO1 |
| HVMOM (v22.512 family) | S3 | v23.37 one-shot | 212 VIX>20 days 2012-19: +0.30 bp, p .48 -> FAIL; S3 now USED for HVMOM |
| V1DM1 / VIX1D family (v23.40) | S2 | one-shot confirmation | 102 sessions 2026: rho +0.127, p .10 -> FAIL; S2 now USED for this family (S3 predates VIX1D) |
| CPIR1 | S3 | v23.58 one-shot | 76 CPI days 2013-19: -8.91 bp, p .84 -> FAIL; S3 USED for CPIR1 |
| Monday-RTH | S3 | v23.60 one-shot | 418 Mondays 2012-19: +0.21 bp, p .48 -> FAIL; S3 USED |
| EDLH family (v23.65) | S3 | used at two-era discovery | 2012-19 sub-periods +4.1/+6.0 bp; S2 not spent (about 10 events) |
| EDLH1 | S2 | v23.71 pre-declared sign check | 10 events 2026: -17.1 pt, 5/10 -> sign NOT consistent; S2 USED |
| OER1 (overnight EOD reversal family) | S3 | descriptive at v23.97 (R1 overnight, CFD 2012-19: 2012-15 −0.03, 2016-19 +0.003) | Era consistency NOT met (disclosed); S3 USED for this family |
| OER1 | S2 | v23.99 pre-declared one-shot sign check (roll window 2026-03-10..20 excluded) | 64 trades +9.17 pt, rho −0.165 (p .12) → sign consistent; S2 USED |
| NQES1 | S2 | v23.112 pre-declared one-shot (roll guard 2026-03-10..20) | 39 trades +7.84 bp, win 56% → PASS (sign check); S2 USED |
| NQES1 | S3-pair (USATECH + USA500 CFD 2012-19) | v23.113 pre-registered one-shot | 634 trades +2.69 bp, p .0527 → FAIL (by a hair); 2012-15 negative; S3 USED |
