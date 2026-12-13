# XAU/USD Phase 10 — H47 Assembled-Series PBO: Was Selecting the 2.0x Stop Itself an Overfitting Artifact?

**Status: pre-registered, frozen before any result is computed.** Closes the one remaining open diagnostic
flagged in `reports/XAUUSD_BREAKEVEN_INFLATION_CONSOLIDATED_STATUS.md` §9 — PBO has been run on the
entry-threshold escalation (H43-H45) but not yet on the execution-layer stop-design choice itself.

## 1. Motivation

The stop-loss comparison (`XAUUSD_PHASE7_HYPOTHESIS_H47_STOP_LOSS_RESULTS.md`) tested 4 designs (no-stop,
1.0x, 1.5x, 2.0x realized-vol) and selected 2.0x as best by Sharpe on the full 2008-2022 sample. This is
itself a form of parameter search across 4 candidates — the same structural concern PBO was built to test for
the entry-threshold sequence (H43→H44→H45). Fair question, asked honestly rather than assumed away: is "2.0x
is best" a genuine, stable property, or does it merely happen to be the best-in-sample choice among 4 options
that would not hold up out-of-sample?

## 2. Construction, fixed in advance

- **Variants (4)**: the exact 4 execution designs already tested — no-stop, 1.0x, 1.5x, 2.0x realized-vol
  stop, all applied to H47's own frozen entry signal (`|breakeven_change| ≥ 0.0300`).
- **Data**: full combined 2008-2022 period (same scope as the stop-loss comparison).
- **Partition**: 8 contiguous chronological blocks, matching this project's own established CPCV/PBO
  convention.
- **Combinatorial splits**: all `C(8,4)=70` IS/OOS combinations.
- **Per split**: compute each variant's Sharpe on the IS blocks and OOS blocks separately (using each
  variant's own stop-adjusted signed return series, restricted to that split's dates). Rank by IS Sharpe;
  identify the IS-best variant's OOS rank; compute the logit and PBO exactly as in the entry-threshold PBO
  check.

## 3. What is reported

PBO (fraction of splits where the IS-best execution design is OOS-below-median), and which variant is
IS-best most often. No new pass/fail decision rule — a robustness diagnostic on an execution-design choice
already made, not a new claim about the entry signal.

## 4. Variant budget

Not logged against the variant budget — Phase 10 diagnostic on an already-tested candidate's own execution
design, matching every other diagnostic this session.
