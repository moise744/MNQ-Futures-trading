> **⚠ SUPERSEDED, same day**: this report's own figures use the `pine_fixed` (blanket `nyHour>=16`) exit
> convention. A further refinement, `pine_precise` (exits at exact 15:59 whenever it exists, matching the
> original documented design precisely on every normal Monday), was found and implemented shortly after —
> see `reports/PHASE10_MONDAY_RTH_PRECISE_EXIT_REFINEMENT.md` for the currently authoritative figures
> (PSR 0.9946, DSR 0.9071, CPCV 92.9%) and the full reasoning. Kept here as the historical record of this
> specific pass, not deleted.

# MNQ — Phase 10 — Monday-RTH Effect: PSR/DSR/CPCV Re-Validation on the CORRECTED (Bug-Fixed) Trade Construction

**Date:** 2026-08-23
**Status:** Budget-free Stage 2/Phase 10 validation work on an already-validated mechanism (RESEARCH_RULES.md
0.14/0.20) — not a new Stage 1 hypothesis, not logged against the (already exhausted) MNQ variant budget.

---

## 1. Why this exists

`reports/PHASE10_MONDAY_RTH_REPLAY_VALIDATION.md` (2026-08-23, same day) found and fixed two real bugs in
Monday-RTH's own deployed Pine Script: a ~10% fill-timing shortfall (no `process_orders_on_close=true`), and a
genuine correctness bug that left positions stuck open indefinitely on 29 of 313 Mondays (every US-market-
holiday Monday, when CME halts MNQ trading ~13:00–18:00 ET and no bar exists at the exact 15:59 exit-match
time the deployed script required). Both are fixed; the corrected design produces a slightly larger (n=309 vs.
280/306), slightly stronger (mean +22.601pt vs. +22.368pt) sample. That report explicitly named re-running the
full PSR/DSR/CPCV pass on this corrected sample as "a legitimate, named next step... not assumed to help or
hurt without actually checking." This report is that check.

**Honest headline, stated plainly rather than assumed from the stronger mean**: **the corrected sample's
thread-level DSR is *not* better — it is measurably worse** (0.9156 vs. the original construction's 0.9378).
PSR and CPCV both weaken slightly too. This is exactly why the prior report refused to assume the correction
would help — checking, not assuming, was the right call.

## 2. Method

Reused `scripts/phase10_monday_rth_effect_full_validation.py`'s own identical methodology (same `N_GROUPS=8`,
same `ALPHA=0.05`, same `MATERIALITY_FLOOR=2.0`pt, same thread-level DSR trial population — the four raw-edge
hypotheses PP/QQ/RR/UU plus the V1/V2/V3 stop-design comparison, unchanged, since this fix is about entry/exit
*timing*, not stop *design*) via a new script, `scripts/phase10_monday_rth_corrected_full_validation.py`,
pointed at the corrected 309-trade series produced by `monday_rth_replay_validation.py`'s own `pine_fixed`
convention (verified via 5 synthetic boundary tests in that prior report, including a dedicated holiday-gap
reproduction).

**Explicit scope limitation, disclosed rather than glossed over**: this pass does **not** re-run PBO (the
V1-vs-V2-vs-V3 stop-design selection-robustness check). PBO targets stop *design* specifically and needs
V2/V3's own trade logs rebuilt under this same fill-timing/exit-condition fix — not yet done, named as a
separate future step, not silently mixed with corrected V1 data here. The published PBO=0.5429 figure still
refers to the pre-fix construction.

## 3. Results

| Metric | Original construction (280/306 trades, 2026-08-14) | **Corrected construction (309 trades, 2026-08-23)** | Direction |
|---|---|---|---|
| PSR(0) | 0.9970 | **0.9955** | slightly weaker |
| Per-trade Sharpe | (not separately reported) | 0.1538 | — |
| Annualized Sharpe | (not separately reported) | 1.1041 | — |
| Thread-level DSR | 0.9378 (near-miss) | **0.9156** (near-miss, wider gap) | **weaker** |
| CPCV: fraction of paths mean>0 | 96.4% | **92.9%** | slightly weaker |
| CPCV: mean of path means | +25.15pt (full-sample +25.14pt) | +22.63pt (full-sample +22.60pt) | consistent, lower level |
| CPCV: fraction significant+material | (not separately reported in the original pass) | 25.0% | — |
| PBO (stop-design) | 0.5429 (near-miss) | **not re-derived — scope-limited, see §2** | unaffected |

Both PSR and DSR still clear the "genuinely supportive, not a rejection" bar in the same qualitative sense as
before (PSR still comfortably above 0.95; DSR is still a near-miss, not a collapse), but every metric checked
moved in the weaker direction, not the stronger one the corrected sample's own higher mean P&L might have
suggested.

## 4. Why DSR got worse despite a higher mean P&L — CONFIRMED, and a correction to this section's own first draft

**Correction, found and fixed same-day**: this section originally attributed skew −0.347/excess kurtosis
+2.696 specifically to "the 29 recovered holiday-Monday trades." On direct follow-up characterization
(`reports/PHASE10_MONDAY_RTH_HOLIDAY_TRADE_CHARACTERIZATION.md`), those figures turn out to be the **full
309-trade sample's** own skew/kurtosis, not the 29-trade holiday subset's own — the holiday subset in isolation
is actually *less* skewed and *less* fat-tailed (skew +0.115, excess kurtosis +0.415) than the normal-Monday
population alone (skew −0.392, excess kurtosis +2.836). The misattribution is corrected here rather than left
standing.

**The confirmed, quantified driver**: the 29 holiday-Monday trades carry a materially lower **mean** (−4.888pt
vs. +25.448pt for normal Mondays, a −30.34pt gap) and lower **win rate** (51.7% vs. 59.3%) — not a different
tail shape. The mean gap is not itself statistically significant at this small sample size (bootstrap
two-sided p=0.2528, n=29). **Directly confirmed, not merely speculated**: recomputing PSR/DSR/CPCV on the
corrected 280 normal-Monday trades alone (holiday trades excluded, same fixed fill-timing convention
throughout) restores DSR to 0.9440 and CPCV's fraction-positive to 96.4% — both matching or slightly exceeding
the *original* pre-fix figures (0.9378, 96.4%). This directly, quantitatively confirms the 29 holiday trades
are the specific driver of the DSR/CPCV weakening, not a diffuse artifact of the fix itself.

**Explicitly, this does NOT license excluding holiday Mondays from the deployed strategy** — the mean
difference isn't itself significant at n=29, and adopting an exclusion rule after seeing the subset looks worse
would be exactly the post-hoc curve-fitting this project's own standards exist to prevent (RESEARCH_RULES.md 0.7). See
`PHASE10_MONDAY_RTH_HOLIDAY_TRADE_CHARACTERIZATION.md` §5 for the full reasoning. A properly pre-registered,
independently-motivated future test is named there, not performed.

## 5. What this means for deployment readiness — stated honestly, not softened

**The correction was still the right thing to do, unconditionally** — Finding 2 (the stuck-position bug) was a
genuine deployment-blocking correctness defect, not a performance-tuning question; fixing it was never optional
regardless of which way the DSR moved. But this check closes out any implicit hope that fixing it would also
resolve the DSR/PBO near-misses — it does not. **Monday-RTH's evidentiary position, restated with the corrected
figures**: PSR strongly supportive (0.9955); CPCV directionally stable but weaker than previously reported
(92.9% vs. 96.4%); thread-level DSR a genuine, now-slightly-wider near-miss (0.9156, not 0.9378); stop-design
PBO unaffected and still a near-miss (0.5429, pending its own re-derivation). This is a real, material,
disclosed update to Monday-RTH's own validation record — not a reason to abandon it (nothing here is a decisive
rejection), but not a clean pass either.

## 6. What was and was not done

**Done**: corrected 309-trade PSR/DSR/CPCV computed and reported honestly, including the unexpected weaker
direction. `STRATEGY_DETAILS.md` and the deployed `.pine` script's own header both updated to reflect these
corrected figures as the current authoritative record, not the superseded 2026-08-14 figures.

**Not done, disclosed as legitimate future steps**: (1) PBO re-derivation on V1/V2/V3 all rebuilt under the
same fill-timing/exit-condition fix (§2's scope limitation); (2) the holiday-Monday-vs-normal-Monday
characterization named in §4; (3) Operational Deployment Readiness write-up (RESEARCH_RULES.md 0.14) and RTH-open
slippage modeling — both already-named, still-open items from the original completion plan, unaffected by this
report.
