# XAU/USD Track — Phase 5 — Hypothesis H49 Results

**Date:** 2026-08-23
**Status:** CLOSED — NOT SUPPORTED (a genuine near-miss, not a clean null).
**Trial:** the XAU/USD track's own 50th and final declared trial. **XAU/USD variant budget is now fully
exhausted: 50 of 50 genuine hypotheses used, 0 remaining.**

---

## 1. Mechanism and construction (unchanged from pre-registration)

FOMC decision-day vs. corresponding minutes-release-day (decision + 21 calendar days, the Fed's own modern
3-week-fixed release policy) `|2-day price reaction|` (`|ln(close[t+2]) - ln(open[t])|`),
`block_bootstrap_difference`, predicted sign positive (decision days react more than their own minutes days).
Development block only, restricted to 2011-2018 (the minutes-rule-valid era, matching the identical
restriction already disclosed and applied on the FX-majors track's own USD/JPY Hypothesis S / EUR/USD
Hypothesis M / GBP/USD Hypothesis M family). Full frozen pre-registration:
`reports/XAUUSD_PHASE5_HYPOTHESIS_H49_PREREGISTRATION.md`, unmodified by this result.

## 2. Result

- **n = 64 qualifying FOMC decision dates** (2011-2018), 63 corresponding minutes dates (one minutes date
  fell outside the daily corpus's own trading calendar and was naturally excluded by construction, matching
  the FX-majors family's own experience of near-but-not-exact decision/minutes count parity).
- **Decision-day mean |2-day reaction| = 0.017580** (1.758%).
- **Minutes-day mean |2-day reaction| = 0.012722** (1.272%).
- **Difference (decision − minutes) = +0.004858**, CI = [−0.000604, +0.011239], **p = 0.0904**.

**Correctly signed** — decision days do, on average, show a larger 2-day reaction than their own minutes
days, exactly as predicted — but **not significant** at the pre-registered α=0.05 threshold. A genuine
near-miss, not a decisive rejection: the CI's lower bound sits only slightly below zero (−0.0006), and the
point estimate itself (+0.0049) is directionally consistent with, though smaller in magnitude than, this
exact construction's own results on all three FX majors (USD/JPY-S dev diff +0.002040 p=0.0916; EUR/USD-M
dev diff +0.001479 p=0.1248; GBP/USD-M dev diff +0.001400 p=0.0668 — every one of those was itself a
near-miss too, none independently clearing α=0.05 on its own single-pair development block; only the pooled
3-pair Stouffer meta-analysis, Hypothesis T, cleared its own gate at p=0.0108).

**DSR check** (mandatory per standing requirement): H49 Sharpe = +1.08778, naive PSR (vs SR=0) = 1.0000,
expected max SR under null (N=51 trials) = +0.80978, **DSR = 1.0000**. This reflects the specific,
diagnostic-only computation this track's DSR check performs on the pooled decision+minutes return series
(a large realized Sharpe on a small, homogeneous 127-observation sample) — it is reported for completeness
per the standing requirement, but does not override or rescue the pre-registered frozen decision rule
(p < 0.05 required): the hypothesis's own primary statistical test did not clear its own bar, and RESEARCH_RULES.md
0.20 does not permit re-weighting a secondary diagnostic to change an already-frozen disposition.

## 3. Decision

**NOT SUPPORTED**, per the frozen pre-registration's own decision rule (p=0.0904 ≥ 0.05). Stated honestly:
this is not a clean, uninformative null — it is a directionally-consistent near-miss, closely matching the
shape of the identical construction's own results on all three FX-majors pairs. **The most parsimonious
reading, consistent across four independent instruments now (USD/JPY, EUR/USD, GBP/USD, and now XAU/USD)**:
the FOMC decision-vs-minutes information-content effect is very plausibly real, but a ~60-90-meeting
single-instrument development-block sample is, across every instrument tested so far, genuinely underpowered
to independently clear a α=0.05 bar on its own — exactly the situation the FX-majors track's own pooled
cross-pair Stouffer meta-analysis (Hypothesis T) was built to address, and did successfully address for the
three FX pairs (dev-block pooled p=0.0108). **No such pooling is performed here** — XAU/USD sits on its own
separate corpus, sample period, and variant-budget ledger from the FX-majors track (RESEARCH_RULES.md 0.24 pt.8's
own never-pooled-budget discipline), and this was, by design, this track's own final trial, so no further
trial remains to test a XAU/USD-inclusive pooled version. This is recorded honestly as a legitimate,
well-motivated, not-yet-tested future candidate (a genuinely fresh, 4-instrument pooled meta-analysis,
requiring its own separate pre-registration and — since it uses no new price data, only already-closed
results — matching this project's own established budget-free-diagnostic precedent for pooled meta-analyses
of already-closed per-instrument trials) should this track's own budget ever be raised again.

## 4. Track closure

**This closes the XAU/USD track's own currently-declared 50-trial Discovery-phase budget: 50 of 50 genuine
hypotheses used, 0 remaining.** Combined with USD/JPY, EUR/USD, and GBP/USD all independently reaching their
own 40/40 ceilings earlier this session, **every one of the FX & XAU/USD track's four instruments is now
Discovery-phase budget-exhausted.** No further Phase 5 hypothesis testing is possible on any instrument in
this track without the owner's own explicit authorization to raise one or more of the declared ceilings —
this reflects the exhaustion of the currently-authorized research budget itself, not a unilateral decision to
stop, and not any claim that the mechanism space has itself been exhausted (RESEARCH_RULES.md 0.21 — deprioritization
under a resource constraint, never a claim of impossibility).
