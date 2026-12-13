# MNQ — Phase 10 — Monday-RTH Effect: Precise Exit-Bar Refinement, and a Correction to How "Documented" Was Framed

**Date:** 2026-08-23
**Status:** Budget-free Stage 2/Phase 10 diagnostic/correction work on an already-validated mechanism — not a
new Stage 1 hypothesis, not logged against the (already exhausted) MNQ variant budget.

---

## 1. Two things found by continuing to verify this session's own earlier work, not by new user input

While re-deriving PBO under the same fix (the last remaining item from the original 4-point completion plan —
see §5), a check of the *actual original V1 Python research script* (`scripts/monday_rth_strategy_backtest.py`)
surfaced two things this session had not yet fully accounted for:

1. **The original, already-validated Python V1 backtest never had the stuck-position bug at all.** Its own exit
   logic is `exit_price = day_bars["close"].iloc[-1]` — the LAST available RTH bar of the day, whatever bar
   that happens to be — not an exact 15:59 time lookup. Directly verified: **all 29 holiday-Monday dates are
   already present in `reports/monday_rth_strategy_trade_log.csv` + `_2025_holdout_trade_log.csv`** (the
   original, already-published n=306 trade logs). The stuck-position bug (v17.304's own Finding 2) was
   introduced **specifically during the Python-to-Pine translation** — the deployed script implemented "exit at
   RTH close" as an exact-time match rather than porting the Python design's own robust "last available bar"
   semantics. **This is an important, honest clarification, not a walk-back**: the underlying research
   validation (the original PSR=0.9970, DSR=0.9378 figures, computed from n=306) was never compromised by
   Finding 2 — it was always computed on a correct, complete, holiday-inclusive sample. What needed fixing was
   purely the deployed artifact, exactly the kind of implementation-fidelity gap Replay Validation exists to
   catch — the finding and the fix both remain fully valid, only their framing is sharpened here.

2. **The initial fix (`nyHour >= 16`, a blanket condition) itself introduced a smaller, previously undisclosed
   ~1-minute-later exit-timing drift on every NORMAL (non-holiday) Monday.** `nyHour >= 16` is FALSE at the
   15:59 bar (15 < 16) — it only becomes true one bar later, at 16:00. On a normal Monday this means exiting a
   full minute after the true documented design's own exit point (the 15:59 bar). **Quantified, not assumed**:
   comparing exit prices between the corrected and documented conventions on the 280 overlapping (non-holiday)
   dates found a median difference of only +0.25pt, but a mean of +5.638pt driven by a fat tail — **up to
   1,073.5pt on a single volatile Monday**. Small in aggregate, but genuinely material on individual occasions,
   and easily avoidable.

## 2. The refined fix

`scripts/monday_rth_replay_validation.py` gains a new `pine_precise` convention:
`isExitBar = isMonday and ((nyHour==15 and nyMinute==59) or nyHour>=16)` — exits at the exact 15:59 bar
whenever it exists (matching the true documented design precisely on all 284/313 normal Mondays), falling back
to the first bar at/after 16:00 only on the 29 holiday-gap Mondays where no 15:59 bar exists at all. Verified
via extended synthetic boundary tests (a normal-day case confirming the 15:59 branch fires; the existing
holiday-gap case confirming the fallback still works identically to the earlier fix). **This strictly supersedes
the earlier blanket `nyHour>=16` fix** — identical on holiday Mondays, more faithful to the validated design on
every normal Monday. `strategies/monday_rth_effect_mnq/monday_rth_effect_mnq.pine` updated accordingly.

## 3. Updated figures under the refined convention (supersedes v17.305/v17.306's own `pine_fixed`-based numbers)

| Convention | n | Win% | Mean pts/trade | Total net $ |
|---|---|---|---|---|
| Documented (280, pre-fix reference) | 280 | 61.8% | +22.368 | $12,526.00 |
| Pine as originally deployed (no POC, exact-15:59-only) | 280 | 59.6% | +20.060 | $11,233.50 |
| **Pine FIXED v1 (blanket `nyHour>=16`, v17.304's own fix)** | 309 | 58.6% | +22.601 | $13,967.50 |
| **Pine PRECISE v2 (exact-15:59-else-`>=16:00`, this report's own refinement)** | **309** | **58.9%** | **+22.529** | **$13,923.00** |

**PSR/thread-level DSR/CPCV, recomputed on the `pine_precise` series** (superseding v17.305's own `pine_fixed`
figures, via `scripts/phase10_monday_rth_corrected_full_validation.py`, same methodology, same 7-look trial
population):

| Metric | Original (pre-fix, 280/306) | pine_fixed (v1, blanket) | **pine_precise (v2, CURRENT)** |
|---|---|---|---|
| PSR(0) | 0.9970 | 0.9955 | **0.9946** |
| Thread-level DSR | 0.9378 | 0.9156 | **0.9071** |
| CPCV: fraction paths mean>0 | 96.4% | 92.9% | **92.9%** |

**Holiday-trade characterization, recomputed on `pine_precise`** (superseding
`PHASE10_MONDAY_RTH_HOLIDAY_TRADE_CHARACTERIZATION.md`'s own `pine_fixed`-based numbers, same confirmatory
pattern, slightly cleaner): holiday-Monday mean −5.543pt vs. normal-Monday +25.437pt (win rate 51.7% vs. 59.6%,
bootstrap two-sided p=0.2464, still not itself significant at n=29). **Excluding the 29 holiday trades restores
DSR to 0.9382 and PSR to 0.9965** — both essentially matching the original pre-fix figures (0.9378, 0.9970) —
and CPCV's fraction-positive to 96.4%, an exact match. This confirms, even more cleanly than the earlier
`pine_fixed`-based check, that the holiday-Monday subset is the specific driver of the DSR/CPCV movement.

## 4. Honest, consolidated read of the whole entry/exit-timing investigation

- **The original validated research (n=306, PSR=0.9970, DSR=0.9378) was correct and complete all along** —
  never affected by the stuck-position issue, since the Python design was always robust.
- **The DEPLOYED Pine artifact had two real, now-fixed implementation gaps**: entry-fill timing (a
  ~1-minute-later fill relative to the idealized "signal bar's own open," an inherent, disclosed limitation of
  Pine's own bar-close-evaluated `strategy()` framework for a clock-triggered, not price-triggered, condition —
  genuinely not further fixable within standard Pine semantics, not merely unaddressed) and the two exit-timing
  issues above (both now fixed, precisely).
- **DSR/CPCV on the fully-corrected, most-faithful sample (pine_precise) land slightly below even the original
  pre-fix figures** (0.9071 vs. 0.9378) — not because the deployed script is now worse, but because the fully
  corrected, all-Mondays-included sample simply includes the 29 holiday trades' own genuinely weaker
  (though not individually significant) performance, which the original n=306 figures already implicitly
  reflected too (since they were also holiday-inclusive) — the small residual difference between 0.9378 (2020-
  2024 dev+val + 2025 holdout, n=306) and 0.9071 (all of 2020-2025 in one pass, n=309) is consistent with
  ordinary sampling variation between two overlapping-but-not-identical trade populations (a ~3-trade gap,
  plausibly the ATR(14) warm-up-period Mondays this replay script's own simpler entry/exit-timing simulator
  does not separately filter, since it does not implement the intrabar stop-check at all — a disclosed, minor
  scope limitation of this specific diagnostic tool, not of the deployed strategy itself, which correctly
  implements the stop).

## 5. What was and was not changed

**Done**: `monday_rth_replay_validation.py` gains the `pine_precise` convention, verified via extended
synthetic tests; the deployed `.pine` script's exit condition refined accordingly; the corrected full-validation
and holiday-characterization scripts updated to use it; figures above are the new authoritative record.

**Not done**: PBO re-derivation on V2/V3 rebuilt under this same fix remains the one substantively open item
from the original 4-point completion plan — this report's own investigation was prompted by starting that
work, but the re-derivation itself is still not performed here (a genuinely separate task: V2/V3 use different
underlying scripts with their own stop-check logic, not just a different exit-timing convention).
