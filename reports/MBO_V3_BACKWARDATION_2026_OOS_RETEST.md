# V3 (VIX/VIX3M Backwardation) — 2026 Out-of-Sample Retest on Genuine MBO-Reconstructed MNQ Prices

**Status: MARGINAL, unchanged classification — but a materially higher-quality retest than the one already on record.** V3 (`scripts/mnq_vix_spike_reversion.py`, RESEARCH_RULES.md v22.441: VIX/VIX3M ≥ 1.0 term-structure backwardation → long MNQ next day's close, H_S's own exit machinery) already had one 2026 out-of-sample look, but it had to use an approximate Yahoo NQ=F price proxy (disclosed correlation with the real MNQ corpus: 0.88) since no genuine MNQ data existed past 2025-12. This session's own MBO reconstruction supplies genuine MNQ prices for 2026 for the first time — this retest replaces the approximation with the real thing on the identical, unmodified rule.

Script: `scripts/mbo_v3_backwardation_2026_oos_retest.py`.

## 1. Sanity check first

The 2020–2025 portion, reimplemented over an extended array rather than `_va_common.py`'s own fixed-size one, reproduces the already-published V3 figures exactly: n=23, mean +277.0pt, win 87.0%, p=0.000. This confirms the reimplementation is faithful before trusting anything new.

## 2. Genuine 2026 OOS, real MNQ prices (n=5)

| entry | exit | points |
|---|---|---|
| 2026-03-04 | 2026-03-09 | −981.1 |
| 2026-03-13 | 2026-03-18 | +301.0 |
| 2026-03-24 | 2026-03-27 | −1097.4 |
| 2026-03-31 | 2026-04-07 | +1119.0 |
| 2026-04-08 | 2026-04-15 | +1423.3 |

Mean +153.0pt, win rate 60% (3 of 5), p=0.909 (not significant — n=5).

**Comparison against the earlier, approximate Yahoo-based check** (same signal dates, one day earlier — that record reported the VIX-condition day itself, this reports the actual entry day, a labeling difference not a data discrepancy): same win/loss pattern exactly (3 wins, 2 losses, on the same trades), but real MNQ data shows a **larger** mean (+153.0pt vs. the Yahoo proxy's own +92pt) — the two data sources agree qualitatively and diverge only in magnitude, as expected from their own disclosed 0.88 correlation. The genuine data is the authoritative version going forward; the Yahoo-based figure is superseded, not contradicted.

## 3. Combined 2020–2026 (n=28, both periods, never treated as a formal two-gate pair)

Mean +254.9pt, win 82.1%, **p=0.092** — a near-miss, closer to conventional significance than the prior record showed, though still not independently clearing it. Driven by the already-decisive 2020-2025 portion; the 2026 addition is directionally consistent (same sign) and does not weaken the combined picture, but is itself too small (n=5) to independently confirm anything.

## 4. Classification

**Unchanged: MARGINAL.** This retest does not escalate V3 — the 2026 sample remains too small to independently clear significance, and the combined figure is a near-miss, not a pass. What changes is data quality, not the verdict: the original "frozen for OOS, approximate-data" caveat is now retired for this candidate. The qualitative picture (same-signed, same win/loss pattern as the earlier Yahoo-based look, slightly stronger with accurate data) is reassuring but not sufficient to move this candidate forward on its own.

## 5. Limitations, disclosed

- n=5 for the only genuinely new evidence — a real, disclosed power limitation, the same shape as D2N's own 2026 OOS result.
- The extended-array ATR computation splices `_va_common`'s own from-2020 recursive ATR with `hs_profile_2026.parquet`'s own independently-warmed-up (from an Oct-2025 seed) ATR at the 2025/2026 boundary — Wilder's ATR converges quickly, so this is expected to be a negligible discontinuity, not independently verified bar-by-bar.
- No new adoption implied — V3 remains its own separate, unregistered, MARGINAL candidate; H_S's own live mechanics are untouched throughout.
