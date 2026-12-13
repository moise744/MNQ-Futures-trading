# FX & XAU/USD Track (Kathy-Lien-Informed) — Consolidated Synthesis

**Track:** FX & XAU/USD (active, RESEARCH_RULES.md v17.270). **Purpose:** single-document entry point for this track's
Phase 5 hypothesis-testing work to date — read this first, not the 100+ scattered per-hypothesis reports and
RESEARCH_RULES.md revision-log entries, unless a specific hypothesis's own full detail is needed. Covers USD/JPY,
EUR/USD, and GBP/USD (the three pairs onboarded so far under RESEARCH_RULES.md 0.24); XAU/USD's own pre-v17.47 findings
are a separate, already-consolidated body of work (`reports/XAUUSD_EDGE_HUNTING_SESSION_CONSOLIDATED_SYNTHESIS.md`)
and are not restated here.

**STAGE TRANSITION, 2026-08-23**: per the owner's own explicit direction, Discovery-phase hypothesis hunting
(Phase 5) is now **paused** in favor of **Stage 2 (Strategy Engineering, RESEARCH_RULES.md 0.14)** — scoped, at the
owner's own confirmed choice, to the track's two formally SUPPORTED findings (Hypothesis AA primary, Hypothesis
I secondary), since the five pooled meta-analyses below all fail their own development-block gate and are not
yet eligible for Stage 2 under 0.14's own rule. The first Stage 2 step is complete: see
`reports/FXGOLD_PHASE6_HYPOTHESIS_AA_STAGE2_TRANSLATION.md` (Hypothesis AA's DTWEXBGS-based edge does not
cleanly translate into a tradable proxy built from the 3 owned pairs). This document's own §1 stats were
frozen as of the pause and have been updated once since, for one further Discovery-phase trial run
same-session after Stage 2 work reached a natural stopping point (§11 below).

## 1. Where the track stands

| Item | Status |
|---|---|
| Phase 1 — Kathy Lien Research Foundation (mechanism discovery) | **Complete.** 102/102 `video-trascripts-2/` transcripts read, 262 candidate mechanism seeds cataloged in `reports/FXGOLD_PHASE1_KATHY_LIEN_METHODOLOGY_STUDY.md`. |
| Phase 2 — Corpus audit / split / budget, per pair | **Complete for USD/JPY, EUR/USD, GBP/USD.** Standard split: dev 2008-01-01→2021-12-31, validation 2022-01-01→2024-12-31, holdout 2025-01-01→2026-08-16. **The holdout has now been SPENT** (2026-08-23, on Stage 2 Hypothesis I Variant C — see §10) — permanently unavailable for any future candidate on this track. |
| Phase 5 — Hypothesis testing | **124 hypotheses tested** across the three pairs plus 5 cross-pair pooled meta-analyses, logged to three separate, never-pooled ledgers (RESEARCH_RULES.md 0.24 pt.8). |
| Phase 10 — Budget-free diagnostics | 12 run so far (see Section 5). |

**Variant budgets (never pooled across pairs, RESEARCH_RULES.md 0.24 pt.8):**

| Pair | Used | Remaining | Status |
|---|---|---|---|
| USD/JPY | 40/40 | **0** | **Fully exhausted** |
| EUR/USD | 40/40 | **0** | **Fully exhausted** |
| GBP/USD | 40/40 | **0** | **Fully exhausted** |

**All three FX pairs on this track have now reached their currently declared 40-trial variant budgets.** Any
further Discovery-phase hypothesis testing on any of the three requires the owner's own explicit authorization
to raise one or more of the declared ceilings, matching this track's own established precedent (and the MNQ
track's own extensive history of owner-authorized raises). XAU/USD's own separate budget (48/50, 2 remaining)
is unaffected.

**2 SUPPORTED hypotheses** (both USD/JPY, both raw-edge findings only per RESEARCH_RULES.md 0.2/0.20 — no entry/execution/cost work done on either), **3 diagnostic/split-outcome results**, **5 pooled cross-pair meta-analyses** (all technically NOT SUPPORTED per the frozen two-gate rule, but each produced strong single-gate evidence — ranked by validation-block strength: LL p=0.0000, NN p=0.0003, JJ p=0.0004, T p=0.0108, DD p=0.0245 — note this "LL" is the cross-pair CPI meta-analysis, logged to the USD/JPY ledger, distinct from EUR/USD's own separate per-pair Hypothesis LL on monthly momentum, §11 below — a coincidental letter collision across two different ledgers, not a duplicate).

## 2. The two SUPPORTED hypotheses — full detail

### USD/JPY Hypothesis I — FOMC meeting-tier volatility impact (`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_I_RESULTS.md`)

Does the market's own 2-day reaction to a scheduled FOMC decision differ in magnitude between quarterly
Summary-of-Economic-Projections (SEP) meetings and ordinary intermeeting decisions? **Both gates independently
clear α=0.05**: dev (2008-2016, 36 SEP vs. 36 intermeeting meetings) diff=+0.43pp, p=0.0276; validation
(2017-2020, 15 vs. 16 meetings) diff=+0.26pp, p=0.0448, CI barely excluding zero (a disclosed fragility, not
glossed over). Says nothing about direction — only that SEP meetings move price further than intermeeting
ones. Cross-pair replicated on EUR/USD (Hypothesis E, dev significant p=0.0272 nearly identical to I's own,
validation fell short) and GBP/USD (Hypothesis E, the strongest dev-block result of the three pairs at
p=0.0116, validation also fell short) — the development-block effect is remarkably consistent across all three
structurally different pairs (37-43bp, all independently significant), the single most consistent cross-pair
signature this track has produced for any family.

### USD/JPY Hypothesis-ledger AA — VIX vs. broad dollar index (DTWEXBGS) (`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_AA_RESULTS.md`)

A direct test of "USD as dominant safe haven": does a VIX change predict the broad trade-weighted dollar
index's own forward return? **This track's strongest, most stable result.** Dev (2008-2021, n=3,201):
r=+0.1571, p=0.0000. Validation (2022-2024, n=704): r=+0.1561, p=0.0000 — a near-identical point estimate
across blocks, the most cross-block-stable pass anywhere in this track. Motivated by, and directly resolving
(in the "dollar strengthens" direction, not the classic "yen is the safe haven" direction), the puzzle raised
by Hypotheses C and Z (below) both showing USD/JPY's own VIX relationship wrong-signed relative to textbook
expectations.

## 3. The five pooled cross-pair meta-analyses

Both use Stouffer's weighted Z-score method to combine already-closed, individually-reported per-pair results
— a genuinely distinct statistical design (RESEARCH_RULES.md 0.19), not a new price-data test, logged to USD/JPY's own
ledger by convention.

- **Hypothesis T** (FOMC decision-vs-minutes magnitude, pooling USDJPY-S/EURUSD-M/GBPUSD-M): Gate 1 (dev)
  **PASSES** (Z=+2.2980, p=0.0108); Gate 2 (validation) a near-miss (Z=+1.0978, p=0.1362). NOT SUPPORTED per
  the frozen rule (both gates required), but the combined development-block evidence is statistically real.
  **A leave-one-meeting-out jackknife (Section 5) confirms this dev-block pass is the most robust finding of
  any pooled family checked this session** — 100% sign-stable across all ~83-86 individual FOMC meetings per
  pair (USDJPY-S 85/85, EURUSD-M 86/86, GBPUSD-M 83/83), no single meeting driving the result.
- **Hypothesis DD** (DFII10 10yr real yield, pooling USDJPY-CC/EURUSD-AA/GBPUSD-AA): Gate 1 (dev) FAILS
  (Z=+0.9709, p=0.1658); Gate 2 (validation) **PASSES** on its own (Z=+1.9684, p=0.0245). NOT SUPPORTED,
  Gate 2's own strength not rescuing Gate 1's own failure.
- **Hypothesis JJ** (RSAFS retail sales, pooling USDJPY-II/EURUSD-EE/GBPUSD-FF): Gate 1 (dev) decisively FAILS
  (Z=−1.2819, p=0.9001, 2 of 3 inputs wrong-signed); Gate 2 (validation) decisively **PASSES**
  (Z=+3.3560, **p=0.0004**) — the strongest single-gate pooled result this track has produced, stronger than
  either T or DD. NOT SUPPORTED, not rescued. Required a genuine methodological correction over the T/DD
  precedent: since 2 of 3 dev-block inputs were wrong-signed, a properly SIGNED one-tailed p-value was used
  per input rather than T/DD's own shortcut (feeding two-sided p directly into the Stouffer transform), which
  would have silently treated wrong-signed evidence as supportive.
- **Hypothesis LL** (CPI release-day volatility impact, pooling USDJPY-GG/EURUSD-II/GBPUSD-HH): Gate 1 (dev)
  FAILS (Z=+0.2335, p=0.4077, a genuine directional disagreement -- EUR/USD's own dev leg was wrong-signed, not
  merely weak); Gate 2 (validation) **PASSES OVERWHELMINGLY** (Z=+4.5005, **p=0.0000**) -- the strongest single-
  gate pooled result this track has produced, exceeding T, DD, and JJ. NOT SUPPORTED, not rescued. A follow-up
  budget-free diagnostic (Section 5) found this validation-block effect is genuinely distributed across two of
  the three validation years for each pair (not a single-year artifact), with 2023 the one year both pairs
  agree on decisively.
- **Hypothesis NN** (CFNAI composite activity, pooling GBPUSD-JJ/EURUSD-KK/USDJPY-MM): Gate 1 (dev) decisively
  FAILS (Z=-1.5215, p=0.9359, ALL THREE inputs wrong-signed); Gate 2 (validation) PASSES STRONGLY
  (Z=+3.4724, **p=0.0003**) -- the second-strongest single-gate pooled result this track has produced, with
  the most evenly-balanced individual pair contributions of any pooled test (z-scores 1.94-2.09 across all
  three pairs). NOT SUPPORTED, not rescued. Spent USD/JPY's own final variant-budget trial, deliberately --
  justified by the tightest cross-pair magnitude convergence this track has found (all three pairs' own
  validation-block effect sizes within a 0.331-0.355 band once translated to a common economic direction).
  Third mechanism family (after RSAFS/JJ and CPI/LL) showing a dev-null/validation-strong shape, and the
  cleanest yet since all three pairs' own dev-block inputs were uniformly wrong-signed rather than merely
  mixed or weak.

## 4. Closed mechanism families — full 3-pair replications

Every family below was tested on all three pairs (except where noted) and is now fully closed. Grouped by
mechanism, not chronology — see each hypothesis's own report or the RESEARCH_RULES.md revision log for full numeric
detail.

| Family | Predictor(s) | Pairs | Outcome |
|---|---|---|---|
| Nominal yield differentials | DGS10, DGS2 | All 3 | 5/5 clean nulls; USD/JPY-A alone showed a dev-fail/validation-pass pattern later explained by the 2022-2024 regime anomaly |
| Yield curve slope | DGS10−DGS2 | All 3 | 3-way divergence, no shared pattern |
| Real yield | DFII10 | All 3 individually + pooled (DD) | 6-of-6 directionally consistent (all 3 pairs, both blocks) despite no individual significance — closed pooled (§3). **A CPCV check on all 3 pairs (Section 5) found the validation-block near-miss genuinely fragile everywhere** -- 0.0%/3.6%/3.6% of combinatorial sub-samples both significant and correctly signed (USD/JPY/EUR/GBP), GBP/USD's own same-sign rate barely above chance (53.6%) -- a materially less robust profile than the CFNAI/RSAFS families' own near-perfect leave-one-out stability |
| VIX / risk sentiment | VIXCLS | All 3 | USD/JPY-C decisively WRONG-signed (led to AA); EUR/USD-C, GBP/USD-B mixed/weak |
| AAII retail sentiment | AAII Bull-Bear Spread | All 3 | 3-way divergence; USD/JPY-Z replicated C's own wrong-signed direction |
| Oil (terms-of-trade) | WTI (DCOILWTICO) | All 3 | 3-way divergence, no two pairs sharing a shape |
| FOMC meeting-tier magnitude | FOMC calendar | All 3 | **SUPPORTED on USD/JPY (I)**; strong dev-block replication on EUR/USD & GBP/USD, validation underpowered on both |
| FOMC decision-vs-minutes | FOMC + computed minutes dates | All 3 + pooled (T) | Each individually a near-miss-or-better in both blocks; pooled dev PASSES (§3) |
| NFP magnitude | NFP calendar | All 3 | USD/JPY-O decisive null; EUR/USD-Q, GBP/USD-Q both showed a 2-of-3 wrong-signed-and-significant dev pattern (NFP days smaller reaction, not larger) |
| CPI magnitude | CPI calendar (extended this session after a 2-round data blocker) | USD/JPY only | Decisive null, joins NFP not FOMC |
| Gold lead-lag | XAU/USD own corpus | All 3 | USD/JPY-K clean null; EUR/USD-G and GBP/USD-G both showed an unregistered 5-day secondary-horizon signal that failed to replicate in validation — a genuine quoting-convention-aligned (EUR+GBP vs. JPY) pattern noted several times across families |
| Extreme single-day move reversal | Own price data | All 3 | 3-way divergent (USD/JPY near-miss, EUR/USD weak, GBP/USD wrong-signed) |
| Equity-selloff / risk-currency (MNQ proxy) | MNQ corpus (data reuse, not result-transfer) | All 3 | 3-way divergent, monotonic dev-block strengthening (JPY→EUR→GBP) but 2 of 3 validation blocks reversed sign |
| Equity-index co-movement (unconditional) | MNQ corpus | All 3 | EUR/USD and GBP/USD both dev-significant/validation-reversed; USD/JPY showed the opposite dev sign entirely |
| CFTC positioning — level/extremity | CFTC TFF | All 3 | 3-way divergent; **GBP/USD-U the strongest result in this whole family** — Gate 1 (dev) actually PASSES decisively (r=−0.4809, p=0.0012), Gate 2 (validation) a razor-thin near-miss with an almost identical effect size (r=−0.4749, p=0.0524) — still NOT SUPPORTED per the frozen two-gate rule, but the closest this track has come to a fully-passing individual hypothesis outside I and AA |
| CFTC positioning — tail extremity \|z\|>2 | CFTC TFF | All 3 | USD/JPY inconclusive-underpowered; EUR/USD decisive clean null; GBP/USD a decisive PASS on dev with a validation near-miss |
| CFTC positioning — flow (week-over-week) | CFTC TFF | All 3 | All 3 correctly-signed-but-weak, one sign flip (GBP/USD validation) |
| CFTC tail, relaxed \|z\|>1.5 (GBP/USD-U follow-up) | CFTC TFF | GBP/USD only | Effect COLLAPSES when relaxed — genuinely concentrated at the most extreme tail specifically |
| Day-of-week (Monday effect) | Own price data | All 3 | Clean null family-wide |
| Turnaround Tuesday (Mon→Tue reversal) | Own price data | All 3 | Only USD/JPY correctly signed and strengthening (still NOT SUPPORTED); EUR/USD and GBP/USD both wrong-signed — USD/JPY-specific, not generalizable |
| Turn-of-month | Own price data | All 3 | Clean null, quoting-convention-aligned split (EUR+GBP vs. JPY) |
| April seasonality | Own price data | All 3 | Reversed-direction pattern found (dollar WEAKNESS in April, not strength), strongest and significant on GBP/USD (p=0.0032) — disclosed, not adopted as a new claim |
| Election-year seasonality | Own price data | All 3 | 3-way divergence, no support anywhere |
| Monthly pivot "magnet" | Own price data | All 3 | 3-way divergence, no support anywhere |
| Dollar-index momentum (broad, DTWEXBGS) | FRED DTWEXBGS | All 3 individually + a 3-way OLS-decomposition family | USD/JPY-F a genuine near-miss; EUR/USD and GBP/USD both showed a striking pooled validation-block SIGNIFICANT REVERSAL with near-identical coefficients — a genuine cross-pair convergence, USD/JPY the "quiet" outlier. **Two year-by-year diagnostics (§5) later completed the picture across all 3 pairs**: **2020 alone shows an identical, powerful, p=0.0000 dollar-momentum-persists relationship on ALL THREE pairs** (once translated to a common economic direction — USD/JPY r=+0.32, EUR/USD r=−0.31, GBP/USD r=−0.30 — opposite raw signs are actually the SAME underlying dollar-strengthens-further story, given USD/JPY's own opposite quoting convention), the single dominant driver of every pair's own dev-block near-miss; the pooled EUR/USD+GBP/USD validation reversal is concentrated specifically in **2023** (both pairs r≈+0.148, p≈0.02, near-identical) — a year USD/JPY does NOT share (r=−0.03, p=0.59, not close to significant), sharply localizing why USD/JPY is the "quiet" outlier |
| Dollar-index momentum (G10-targeted, DTWEXAFEGS) | FRED DTWEXAFEGS (new this session) | EUR/USD + GBP/USD | GBP/USD genuinely ambiguous (2 near-misses, opposite directions — see Phase 10 diagnostic, §5); EUR/USD reinforces the broad-index reversal pattern, smaller magnitude |
| VIX-vs-broad-dollar OLS decomposition (does AA explain C/Z?) | VIXCLS + DTWEXBGS | All 3 | USD/JPY split (dev residual, validation explained); EUR/USD and GBP/USD both show a residual VIX effect confirmed in BOTH blocks — the most cross-block-stable decomposition result |
| Discount-rate channel — consumer sentiment (UMCSENT) | FRED UMCSENT | All 3 | 3-way divergent, no two pairs sharing a shape |
| Discount-rate channel — jobless claims (ICSA) | FRED ICSA (data reused from MNQ-PPP) | All 3 | Clean uninformative null family-wide, weaker than MNQ's own comparable result |
| Discount-rate channel — retail sales (RSAFS) | FRED RSAFS | All 3 + pooled (JJ) | **Strongest family this session** — all 3 pairs' own validation correlations correctly signed, monotonically ordered; EUR/USD independently significant (p=0.0121); closed pooled (§3) |
| Discount-rate channel — industrial production (INDPRO) | FRED INDPRO | USD/JPY only | Sign flip, weaker than RSAFS; cross-pair replication deliberately skipped given weak result + scarce budget |
| Discount-rate channel — housing starts (HOUST) | FRED HOUST | EUR/USD only (tested EUR/USD-first given USD/JPY's own budget) | Wrong-signed both blocks, clean uninformative null; no further replication pursued |
| Discount-rate channel — labor confidence (JOLTS quits rate, JTSQUR) | FRED JTSQUR | EUR/USD only | Clean, unremarkable wrong-signed null on both gates; no near-miss anywhere, replication skipped |
| Scheduled-event magnitude — CPI release-day volatility impact | `cpi_release_dates.csv` (extended this session, see Section 6) | All 3 + pooled (Cross-Pair Hypothesis LL) | USD/JPY (GG) a decisive null both gates; EUR/USD (II) and GBP/USD (HH) both a genuine split -- wrong-signed/near-miss on dev, both PASS validation decisively (p=0.0004, p=0.0008, near-identical point estimates) -- closed pooled (Section 3), the strongest single-gate pooled result this track has produced |
| Trade-flow/capital-account channel — US Trade Balance (BOPGSTB) | FRED BOPGSTB (new this session) | EUR/USD only | Clean, unremarkable wrong-signed null on both gates, consistent with the predictor's own theoretically contested status ("twin deficits" literature); replication skipped -- note: this is a distinct hypothesis from Cross-Pair Hypothesis JJ (RSAFS, above) despite sharing the letter "JJ" on a different pair's own independent ledger |
| CFTC positioning — Asset Manager (real-money/institutional), trend-confirmation | `data/cftc_cot/*_tff_weekly_assetmgr.csv` (extracted from already-owned raw files, new this session) | GBP/USD only | Clean, essentially exact-zero null on dev; weak correctly-signed lean on validation. A genuinely different participant class from the already-closed Leveraged Money family, predicting the opposite (continuation, not contrarian) direction -- also not supported, no replication pursued |
| Discount-rate channel — broad composite activity (CFNAI) | FRED CFNAI (new this session) | All 3 individually + pooled (Cross-Pair Hypothesis NN) | **Tightest cross-pair magnitude convergence this track has found** -- all 3 pairs' own validation-block correlations fall within a 0.331-0.355 band once translated to a common direction, 2 of 3 individually significant; pooled Gate 2 clears p=0.0003 (2nd-strongest pooled result in the track); pooled Gate 1 decisively fails (all 3 dev-block inputs wrong-signed) -- closed pooled (Section 3). **A leave-one-out jackknife (Section 5) confirms this validation-block cluster is genuinely robust**, not outlier-driven -- 35/35 leave-one-out folds correctly signed for every pair |
| Own-price time-series momentum (weekly) | Own price data (first raw-price-based mechanism tested this track) | GBP/USD only | Wrong-signed both blocks, a modest lean toward short-horizon reversal rather than momentum -- consistent with FX-specific reversal literature (bid-ask bounce, dealer inventory effects) rather than the classic monthly-to-quarterly time-series-momentum effect; cross-pair replication skipped given the unremarkable result and both other pairs' own scarce budgets |

## 5. Budget-free Phase 10 diagnostics run

- **USD/JPY Hypotheses A/D CPCV** (`FXGOLD_USDJPY_PHASE10_HYPOTHESIS_AD_CPCV_VALIDATION_BLOCK.md`): checked
  whether A's and D's own validation-block correlations were genuinely stable across combinatorial sub-periods
  or concentrated in one narrow slice — D's own result showed more path-stability than A's (39.3% vs. 10.7%
  of paths both significant and correctly signed), partially countering the "shared dollar-uptrend artifact"
  concern.
- **USD/JPY Hypothesis CC CPCV** (`FXGOLD_USDJPY_PHASE10_HYPOTHESIS_CC_CPCV_VALIDATION_BLOCK.md`): completes
  the comparison above by checking DFII10 (the real yield, Hypothesis CC/AA/AA) with the identical methodology
  — **the real-yield family's own validation-block near-miss is even less robust than the nominal-yield
  family's own already-fragile one**: 0.0% of combinatorial sub-samples both significant and correctly signed
  (vs. A's own 10.7%), and a lower same-sign rate (78.6% vs. 85.7%). Consistent with DFII10's own full-sample
  validation correlation never itself clearing significance, unlike DGS10's.
- **EUR/USD + GBP/USD Hypothesis AA CPCV** (`FXGOLD_EURUSD_GBPUSD_PHASE10_HYPOTHESIS_AA_CPCV_VALIDATION_BLOCK.md`):
  completes the 3-pair real-yield robustness picture. EUR/USD-AA: 67.9% same-signed, 3.6% sig+correct-sign.
  GBP/USD-AA: 53.6% same-signed (barely above chance) 3.6% sig+correct-sign. **All three pairs (with USD/JPY-CC's
  own 0.0%) now show the DFII10 family's own validation-block near-miss is genuinely fragile everywhere** — a
  materially different, less reassuring profile than the CFNAI/RSAFS families' own near-perfect leave-one-out
  stability.
- **FOMC decision-vs-minutes family (S/M/M) leave-one-meeting-out jackknife**
  (`FXGOLD_CROSSPAIR_PHASE10_FOMC_S_M_M_JACKKNIFE.md`): checks Cross-Pair Hypothesis T's own development-block
  pass (the only one of the five pooled families whose DEV block, not validation, clears significance) —
  a genuinely different jackknife design (paired-meeting removal from a group-difference test, not a
  correlation). **Result: the strongest robustness finding of any pooled family this session** — 100%
  sign-stable across every leave-one-meeting-out fold for all three pairs (USDJPY-S 85/85, EURUSD-M 86/86,
  GBPUSD-M 83/83). No single FOMC meeting drives the pooled development-block effect.
- **USD/JPY 2022-2024 regime characterization** (`FXGOLD_USDJPY_PHASE10_2022_2024_REGIME_CHARACTERIZATION.md`):
  motivated by three unrelated predictors (a yield, an oil price, a pure calendar classification) all showing
  the identical dev-fail/validation-pass pattern. **Confirmed**: 2022-2024 lands at the 93.1st percentile for
  trend magnitude and 88.5th for volatility across 217 overlapping 3-year windows spanning 2008-2024 — a
  genuine statistical outlier window, materially sharpening how any future 2022-2024-concentrated result should
  be read.
- **GBP/USD Hypothesis GG year-by-year breakdown** (`FXGOLD_GBPUSD_PHASE10_HYPOTHESIS_GG_YEAR_BREAKDOWN.md`):
  GG's own genuinely ambiguous two-near-misses-opposite-directions result decomposed by calendar year. The
  development-block near-miss is substantially a single-year (2020) artifact (r=−0.3076, p=0.0000, by far the
  strongest year; 2008-2019 otherwise scattered); the validation-block near-miss is a genuine, consistent,
  strengthening 3-year pattern (+0.0210→+0.1121→+0.1505), not an outlier-year artifact.
- **EUR/USD + GBP/USD Hypotheses BB/CC year-by-year breakdown**
  (`FXGOLD_EURUSD_GBPUSD_PHASE10_HYPOTHESIS_BB_CC_YEAR_BREAKDOWN.md`): the broad-index (DTWEXBGS) counterpart
  to the GG diagnostic above, run on both pairs together. Confirms the same 2020-dominates-the-development-
  block pattern with a second predictor (EUR/USD r=−0.3098 p=0.0000, GBP/USD r=−0.2965 p=0.0000, both in 2020
  alone) — but **refines** the earlier "clean 3-year strengthening" framing of the pooled validation-block
  reversal: the reversal is genuinely concentrated in **2023 specifically** (near-identical for both pairs,
  r≈+0.148, p≈0.02 each), with 2024 contributing more weakly and **2022 itself showing almost no relationship
  at all** (the two pairs even disagree on sign that year). The synthesis's own table entry for this family
  (§4) has been updated to reflect this more precise picture.
- **USD/JPY Hypothesis F year-by-year breakdown** (`FXGOLD_USDJPY_PHASE10_HYPOTHESIS_F_YEAR_BREAKDOWN.md`):
  completes the 3-pair DTWEXBGS-momentum picture. USD/JPY's own 2020 result (r=+0.3168, p=0.0000) is, once
  translated for its own opposite quoting convention, the **identical underlying economic relationship** found
  on EUR/USD and GBP/USD that same year — all three pairs showed a powerful, p=0.0000 dollar-momentum-persists
  effect in 2020 specifically, a genuinely important cross-pair convergence only visible by comparing all three
  pairs' own 2020 results in a common direction. USD/JPY does NOT share the EUR/USD+GBP/USD reversal in 2023
  (r=-0.0341, p=0.5928, nowhere near significant) -- sharply localizing why USD/JPY was already known as the
  family's own "quiet" outlier.
- **EUR/USD + GBP/USD Hypotheses II/HH year-by-year breakdown**
  (`FXGOLD_EURUSD_GBPUSD_PHASE10_HYPOTHESIS_II_HH_YEAR_BREAKDOWN.md`): checks whether the striking, nearly-
  identical CPI-magnitude validation-block passes (Hypotheses II/HH, pooled as LL) are a single-dominant-year
  artifact like the dollar-momentum family's own 2020 finding. **They are not** -- EUR/USD shows significant
  effects in 2022 (p=0.0324) and 2023 (p=0.0000); GBP/USD shows significant effects in 2023 (p=0.0000) and
  2024 (p=0.0104). 2023 is the one year both pairs agree on decisively (both p=0.0000, closely comparable
  effect sizes), plausibly the ECB's own continued aggressive tightening and persistent core-inflation
  stickiness across both the Eurozone and UK. A materially more reassuring pattern than the dollar-momentum
  family's own single-year concentration -- the pooled result reflects a genuinely recurring effect, not one
  extreme year inflating a flat average.
- **CFNAI family (JJ/KK/MM) leave-one-out jackknife**
  (`FXGOLD_CROSSPAIR_PHASE10_CFNAI_JJ_KK_MM_JACKKNIFE.md`): checks whether the tightly-clustered CFNAI
  validation-block correlations (Section 3, Hypothesis NN) are driven by a handful of outlier months -- a
  year-by-year breakdown was judged a poor fit given the thin 35-month validation sample. **Result: every pair
  stays correctly signed across all 35 leave-one-out folds**, with a tight range that never approaches zero
  (GBP/USD [-0.41,-0.27], EUR/USD [-0.44,-0.28], USD/JPY [+0.27,+0.41]) -- a materially more reassuring
  robustness profile than several of this track's other results under similar scrutiny (e.g. USD/JPY
  Hypothesis A's own CPCV check on its DGS10-nominal-yield validation-block correlation found only 10.7% of
  combinatorial sub-samples both significant and correctly signed). The validation-block effect is genuinely
  stable across the full sample, not an artifact of a few unusual months.
- **RSAFS family (II/EE/FF) leave-one-out jackknife**
  (`FXGOLD_CROSSPAIR_PHASE10_RSAFS_II_EE_FF_JACKKNIFE.md`): extends the same jackknife method to RSAFS's own
  pooled validation-block finding (Cross-Pair Hypothesis JJ, p=0.0004) — a genuinely different test since
  RSAFS's own three individual results showed more cross-pair heterogeneity than CFNAI's (a real significance
  gradient: EUR/USD p=0.0121, GBP/USD p=0.0736, USD/JPY p=0.1299) rather than a tight three-way convergence.
  **Result: also robust** — every pair stays correctly signed across all 35 leave-one-out folds. Two families
  now checked with this method, two robust results — when this track's own dev-fail/validation-pass pattern
  appears, the validation-block signal itself tends to be a genuinely stable feature of that window, even
  though the development-block failure remains the reason neither family is judged regime-general.

## 6. Data infrastructure built this track

- `engine/fx_corpus.py` — generalized, symbol-parameterized Dukascopy loader (all 3 pairs).
- `engine/fxgold_usdjpy_variant_budget.py`, `engine/fxgold_eurusd_variant_budget.py`,
  `engine/fxgold_gbpusd_variant_budget.py` — three dedicated, never-pooled ledgers.
- `data/cftc_cot/`, `scripts/build_cftc_cot_corpus.py` — CFTC "Traders in Financial Futures" positioning data,
  a new primary-source data pipeline (2010-present, JPY/EUR/GBP).
- FOMC calendar extended from 103 (2008-2020) to 148 meetings (2008-2026) via `scripts/extend_fomc_calendar_2021_2025.py`.
- NFP calendar extended through 2024-12 via `scripts/extend_nfp_calendar_2024.py`.
- **CPI calendar**, originally an MNQ-track artifact (2020-2023 only), extended to 183/204 months (2008-2024,
  90% coverage, 100% of the validation block) via `scripts/extend_cpi_calendar_batch.py` — required resolving
  a genuine data blocker (an initial full-sweep attempt hung 9+ hours under sustained BLS-archive-probing
  load; the successful retry used caller-scoped date ranges, a shorter per-request timeout, and jittered
  delays, run as a properly-tracked background job).
- `data/external_macro/` FRED series: DGS10, DGS2, DFII10, VIXCLS, DTWEXBGS, **DTWEXAFEGS** (new), ICSA,
  **UMCSENT, RSAFS, INDPRO, HOUST, JTSQUR, BOPGSTB, CFNAI** (all new this session), DCOILWTICO, BAMLH0A0HYM2
  (blocked past ~2023).
- AAII weekly sentiment survey data (reused from a prior source).
- **CFTC Asset Manager positioning** (`data/cftc_cot/*_tff_weekly_assetmgr.csv`, `scripts/extend_cftc_asset_mgr_corpus.py`)
  -- a second trader classification extracted from the already-owned raw TFF files (no new download), alongside
  the already-existing Leveraged Money extraction.

## 7. What's actually real, stated precisely (RESEARCH_RULES.md 0.6 claim-type discipline)

- **AA**: the broad dollar index genuinely, robustly strengthens on days VIX rises — a direct, strongly
  cross-block-stable confirmation of "USD as dominant safe haven." Raw edge only, no entry/execution/cost work.
- **I**: FOMC SEP-tier meetings genuinely produce larger 2-day price reactions than intermeeting decisions,
  replicated (development-block only) across all three pairs with striking consistency. Says nothing about
  direction. Raw edge only.
- **RSAFS's own validation-block signal** (Hypotheses II/EE/FF, pooled as JJ): genuinely the most internally
  consistent cross-pair pattern this track has found short of a formal SUPPORTED result — every pair's own
  validation correlation correctly signed, one independently significant, the pooled Gate 2 clearing p<0.001.
  Not SUPPORTED because the development block decisively fails — most plausibly a 2022-2024-regime-specific
  relationship (or an artifact of that window's own confirmed statistical extremity) rather than a stable,
  regime-general edge.
- **The CPI-magnitude family's own validation-block effect** (Hypotheses II/EE, pooled as LL): the second
  most internally consistent cross-pair pattern this track has found, alongside RSAFS -- EUR/USD and GBP/USD
  both show a strong, nearly-identical validation-block CPI-magnitude effect (p=0.0004, p=0.0008), genuinely
  distributed across two of three validation years each (not a single-year artifact, per the follow-up
  diagnostic), while USD/JPY shows nothing. The pooled Gate 2 (p=0.0000) is the strongest single-gate result
  this entire track has produced. Not SUPPORTED because the pooled development block decisively fails --
  most plausibly a 2022-2024-regime-specific relationship (historically aggressive, closely-watched ECB/BoE
  tightening specifically) rather than a stable, regime-general edge, echoing the same interpretive caveat
  already applied to RSAFS/JJ.
- **The CFNAI composite-activity family's own validation-block effect** (Hypotheses JJ/KK/MM, pooled as NN):
  the tightest cross-pair magnitude convergence this track has found -- all three pairs' own validation
  correlations cluster within a narrow 0.331-0.355 band, two independently significant, the pooled Gate 2
  clearing p=0.0003. Not SUPPORTED because the pooled development block decisively fails (all three pairs'
  own dev-block inputs wrong-signed, not merely mixed) -- the cleanest evidence yet in this track that a
  validation-block-only effect reflects something specific to the 2022-2024 window rather than a stable,
  regime-general relationship.
- **A cross-family robustness contrast, established by this session's own systematic diagnostic survey**: of
  the four pooled families given a leave-one-out/CPCV robustness check (CFNAI/NN, RSAFS/JJ, DFII10/DD, and
  FOMC decision-vs-minutes/T — LL/CPI was instead characterized via a year-by-year breakdown, §5), three
  (CFNAI, RSAFS, FOMC decision-vs-minutes) are internally very stable — every leave-one-out fold correctly
  signed, for all three pairs, on each — even though none is fully regime-general (each fails its own frozen
  two-gate rule for a different reason). The fourth (DFII10 real yield) is the clear outlier: genuinely
  fragile on all three pairs (at most 3.6% of combinatorial sub-samples both significant and correctly
  signed; GBP/USD's own same-sign rate barely beats a coin flip). This distinguishes which of the track's
  several "not supported but interesting" findings most plausibly reflect something real within their own
  specific window, versus which may be noise that happened to correlate over a pooled sample.
- **Everything else tested — the large majority of this track's 114 hypotheses — is a clean, honest null**,
  including several well-motivated mechanisms (nominal yield differentials, oil, most calendar effects, both
  CFTC positioning trader classes now tested, US trade balance, JOLTS quits rate, and the track's first
  raw-price-based mechanism — weekly own-return momentum) that did not replicate despite plausible reasoning
  and, in some cases, strong precedent from the MNQ track, the general literature, or explicit disclosure of
  the mechanism's own theoretical contestedness in advance.

## 8. Methodology catches this track (recorded in full in RESEARCH_RULES.md's own revision log)

1. **Cross-Pair Hypothesis JJ**: caught, before running anything, that the T/DD pooled-Stouffer shortcut
   (feeding two-sided p-values directly into the Z-transform) silently assumes every input is already
   correctly signed — invalid here since 2 of 3 dev-block inputs were wrong-signed. Fixed with a properly
   signed one-tailed conversion per input before this specific hypothesis was pre-registered.
2. **CPI-calendar extension**: an initial full-sweep attempt hung 9+ hours under sustained request load and
   was manually terminated without completing (`FXGOLD_CPI_CALENDAR_EXTENSION_DATA_BLOCKER.md`) — resolved two
   rounds later with a more conservative, properly backgrounded retry.
3. **Config-propagation bugs** (all caught and fixed, documented in `feedback_fx_config_propagation_hygiene.md`):
   a nested-double-quote break in a YAML status string, caught TWICE across the session (most recently the
   phrase "twin deficits" nested inside an already-double-quoted string, caught immediately via the routine
   post-edit `yaml.safe_load` verification -- the verification habit, not memory of the earlier instance alone,
   is what actually prevents this from reaching a broken committed state); a copy-pasted "See reports/..."
   citation left pointing at the wrong pair's own results after being used as a template for a new paragraph;
   a revision-log entry's own bold header sentence left as a near-verbatim copy of a structurally similar
   precedent, wrongly naming the wrong pair in an otherwise-correct entry (also caught twice before being
   avoided by writing entries fully fresh and immediately grep-verifying them).
4. **A mislabeled cross-reference**: a robustness-diagnostic report cited "the DFII10 family's own CPCV
   check... for USD/JPY's own Hypothesis A" — self-contradictory, since Hypothesis A is the DGS10 *nominal*
   yield, not DFII10 (the *real* yield, Hypothesis CC/AA/AA). Found by re-reading the original CPCV diagnostic
   directly rather than trusting a remembered label; corrected in all four locations it had already propagated
   to. Directly prompted the DFII10-specific CPCV work that surfaced the real-yield family's own genuine
   fragility (§4, §5, §7) — a case where fixing a citation error led to a materially useful new finding.

## 9. What's left — and why this document treats the discovery phase as substantially complete for now

**All three pairs' own variant budgets are now critically low: USD/JPY 0/40 remaining (fully exhausted),
EUR/USD 3/40, GBP/USD 3/40.** No further USD/JPY-specific hypothesis can be tested without the owner's own
explicit authorization to raise the declared 40-trial ceiling, matching the MNQ track's own established
precedent for handling this situation — this is deliberately not a decision this document or any session makes
unilaterally. EUR/USD and GBP/USD retain only a small amount of headroom each, and the readily-available,
well-motivated macro-predictor space is now very thoroughly mined: yield differentials (nominal and real),
VIX, oil, three scheduled-event-magnitude types (FOMC, NFP, CPI), gold lead-lag, extreme-move reversal, equity
co-movement, five calendar/seasonality constructions, CFTC positioning across two trader classifications and
three transformations each, two dollar-index-momentum constructions, seven distinct real-economy discount-
rate-channel predictors including a broad composite index, a trade-flow/capital-account predictor, and — as of
this session's own final round — the track's first raw-price-based (own-return momentum) mechanism.

**Given this, further discovery-style testing on EUR/USD or GBP/USD's own remaining budget should be reserved
for a genuinely compelling, well-motivated candidate — not pursued reflexively to keep the count moving.**
Three directions remain named but deliberately not yet pursued, each requiring either new data, a materially
different mechanism story, or owner input before proceeding: **DTWEXBGS constituent-currency decomposition**
beyond DTWEXAFEGS (likely still data-blocked); a **CFTC Dealer/Intermediary positioning** test (data already
available, but its own theoretical direction is genuinely harder to state cleanly than Leveraged Money's or
Asset Manager's own — deliberately not forced); and a **monthly-horizon version of the own-return-momentum
test** (matching the academic time-series-momentum literature's own more typical window, distinct from the
weekly construction already tested and found null). Continuing to mine the 262-seed Kathy Lien catalog for any
remaining tractable mechanism not requiring paywalled data also remains available. Budget-free Phase 10
diagnostics on other genuinely ambiguous already-closed results remain the lower-risk default activity given
how little hypothesis-testing budget remains anywhere — a full leave-one-out/CPCV robustness check across four
of the five pooled families (CFNAI, RSAFS, DFII10, FOMC decision-vs-minutes) was completed this session (§5),
but individual (non-pooled) results in the family table (§4) have not all received this treatment and could
still yield further insight without spending any budget.

**This section's own conclusion was overtaken, 2026-08-23, by an explicit owner decision to pause Discovery
and move to Stage 2** — see §10 below and the note at the top of this document. The three named directions
above remain valid future Discovery-phase candidates for when hunting resumes; none is invalidated by the pause.

## 10. Stage 2 (Strategy Engineering) — progress since the 2026-08-23 pause

**Scoping (owner-confirmed)**: Stage 2 work is **AA-focused** — Hypothesis AA (USD/JPY, VIX vs. DTWEXBGS) is
the primary engineering target, with Hypothesis I (USD/JPY, FOMC meeting-tier magnitude) as a secondary,
magnitude-only overlay candidate. The five pooled cross-pair meta-analyses (T, DD, JJ, LL, NN) are explicitly
**not** in scope for Stage 2 at this time — each fails its own development-block gate under the frozen two-gate
rule, and RESEARCH_RULES.md 0.14 requires a mechanism to have "survived Stage 1" before Stage 2 engineering begins.
They remain a documented watch-list, re-evaluated if Discovery-phase work (or the owner) later strengthens
their status.

**Step 1 — edge-to-instrument translation (complete, three constructions tested).** Hypothesis AA's own
validated relationship is measured on DTWEXBGS, a Federal Reserve research index with no tradable form.
`reports/FXGOLD_PHASE6_HYPOTHESIS_AA_STAGE2_TRANSLATION.md` tested whether the edge survives translation into
(1) an equal-weight 3-pair proxy, (2) a real-world ICE DXY-methodology-weighted 3-pair proxy, and (3) the REAL,
directly tradable DXY index itself (DX-Y.NYB, full history sourced via Yahoo Finance, extending the MNQ track's
own pre-existing 2020-2023 DXY dataset). **⚠ CORRECTED 2026-08-30** (`reports/DXY_DATE_MISLABELING_BUG_CORRECTION_2026-08-30.md`):
the original "real DXY reverses sign" finding below was traced to a confirmed date-mislabeling bug in the DXY
dataset (every date uniformly one day early) — **withdrawn**. **Corrected result**: none of the three
constructions reproduces DTWEXBGS's own full strength, but real DXY is directionally CONSISTENT with, not
reversed from, the original relationship — dev r=+0.0758, p=0.0068 (correctly signed and significant);
validation r=+0.0591, p=0.1012 (correctly signed, a genuine near-miss). The two 3-pair proxies are
directionally consistent on validation (weak near-misses, p≈0.097), same as before, unaffected by this bug.
**The EM-currency-composition explanation offered below is no longer supported by this corrected evidence** —
real DXY does not actively reverse the relationship, so the "channel structurally outside what this track can
trade" conclusion is also withdrawn; the corrected picture across all three constructions is a real, if weaker
and not-yet-independently-confirmed, signal, not a compositional contradiction. *(Original, now-corrected text
preserved below for context, per this project's append-only documentation convention — read the correction
above as authoritative.)* Two honest paths remain, neither pursued yet: treat **Hypothesis I** (already directly
tradable, no translation problem) as the primary
Stage 2 engineering target going forward; or use the VIX→broad-dollar relationship strictly as a regime/context
filter for another pair's own future signal/entry work, never as a standalone tradable position.

**Step 2 — pivot to Hypothesis I, first signal/entry + execution design (complete, inconclusive).** With AA's
own translation path closed on all three tested constructions, Stage 2 pivoted to Hypothesis I — already
directly tradable on USD/JPY, no translation problem. Since Hypothesis I is a magnitude-only edge (SEP meetings
move more, direction unspecified) and this project owns no FX options data, the natural execution structure is
an **OCO straddle** (symmetric buy-stop/sell-stop around a pre-meeting reference price). Construction fixed
before any result (breakout=0.5×ATR(20), spread-aware bid/ask-crossing costs, Hypothesis I's own before/after
reference prices reused verbatim). **Result**: USD/JPY n=48 traded, mean net +0.211% after costs, p=0.196 (not
significant); cross-pair replicated with the identical, unmodified construction on EUR/USD (n=49, +0.240%,
p=0.167) and GBP/USD (n=46, -0.035%, essentially flat); pooled across all 3 pairs (n=143, mean +0.142%, p=0.178,
still not significant, with the same pooled-calendar independence caveat this track already applies to its
Stouffer meta-analyses). **Two of three pairs show a similarly-sized positive lean after real costs; GBP/USD
tempers rather than reinforces the case.** Honestly disclosed as a promising-but-inconclusive first execution
design, not chased further by tuning parameters (RESEARCH_RULES.md 0.7) — SEP meetings occur only 4×/year, making this
design inherently sample-starved regardless of pair count. See
`reports/FXGOLD_PHASE7_HYPOTHESIS_I_OCO_STRADDLE_EXECUTION.md`.

**Step 3 — owner-directed sample-size extension (complete): pooled result improves to a genuine near-miss.**
Asked to choose the best next step, the owner directed extending Hypothesis I's own sample rather than tuning
the design. The FOMC calendar was already extended to 2026 by prior Discovery-phase work; 2021-2024 had never
been used by this specific execution design before, making the extension legitimate (RESEARCH_RULES.md 0.7) — the
track's own reserved 2025-present one-shot holdout was deliberately left untouched (0.8). **Result**: the
pooled point estimate across all 3 pairs stayed essentially stable (+0.142% → +0.143%, n=143→191) while
`block_bootstrap_mean`'s p-value improved from 0.1784 to **0.0972** — a genuine near-miss now, still short of
α=0.05, but the stable-point-estimate/improving-p signature is consistent with a real, underpowered effect
rather than one fading with more data. Per pair: USD/JPY's own extension sub-block was flat (weakest of its
three sub-blocks); EUR/USD strengthened slightly; GBP/USD converged to almost exactly zero. Not chased further
by tuning parameters in this same step (0.7).

**Step 4 — a second, structurally different execution variant: same-day exit (complete): converges on a
similar near-miss, not a clean winner.** Per RESEARCH_RULES.md 0.2's own explicitly sanctioned "trailing vs. fixed
target, tested head-to-head" question — not a tune of the entry parameters (breakout width, reference price,
cost model all unchanged) — this tests exiting at the meeting day's own close instead of holding into the next
day. Motivated by an MNQ-track Discovery-phase finding (explicitly NOT transferable to FX per 0.12, cited only
as the reason to test the alternative) that large FOMC reactions on MNQ showed no continuation, if anything a
mean-reversion lean. **Result**: pooled n=191, mean +0.092% (weaker than the next-day design's +0.143%), win
rate 60.7% (higher than the next-day design's 58.1%), p=0.0876 (marginally better than 0.0972). EUR/USD's own
same-day result is individually significant on its own (p=0.0392), disclosed as one pair's result, not
elevated to the pooled picture. **Two structurally different, independently-motivated exit designs — sharing
only the identical entry logic — both landing in the same p≈0.09-0.10 range, rather than one collapsing, is a
mildly reassuring (not decisive) sign that Hypothesis I's own edge is doing real work regardless of the exit
chosen.** Not chased further by tuning either design's own parameters (0.7).

**Step 5 — a third, materially different variant: an explicit, mechanism-derived stop-loss (complete): the
closest yet to conventional significance, judged a disciplined stopping point.** Both prior variants had no
stop-loss at all, an explicitly disclosed gap. Per RESEARCH_RULES.md 0.2's own "natural invalidation condition, derived
from the mechanism itself" principle — not a new free parameter tuned to optimize this test's own result (0.7)
— this adds a symmetric stop-loss at the straddle's own opposite, unused trigger level (a fixed 2×breakout-
width distance derived directly from the entry construction, added to Variant A's own base): if a long position
round-trips all the way back to the short trigger before the scheduled exit, the "big move" thesis has been
directly contradicted. **Result**: pooled n=191, 45 stopped early (23.6%), mean +0.145% (essentially unchanged
from Variant A's +0.143% — the stop-loss trimmed variance, not expected value), `block_bootstrap_mean`
**p=0.0616 — the closest of any construction tested to date**, lower CI bound just barely below zero. **Three
independently-motivated execution variants — identical entry logic throughout, only exit/risk-management
varied, each time for a stated independent reason — converge on a similar encouraging band (A p=0.097, B
p=0.088, C p=0.062) rather than diverging**, a mildly reassuring but still not decisive pattern. **Explicitly
judged a disciplined stopping point for this thread**: Variant C sits close enough to α=0.05 that further
variant-hunting would risk crossing into the search-for-significance behavior RESEARCH_RULES.md 0.7 exists to prevent.

**Step 6 — budget-free robustness check on Variant C before any holdout decision (complete): confirms Variant
C is genuinely stable, not fragile.** Matching this track's own established due-diligence standard (CFNAI,
RSAFS, and FOMC-decision-vs-minutes all received a leave-one-out jackknife before being treated as meaningful;
DFII10's own CPCV check, by contrast, exposed real fragility) — a leave-one-meeting-out jackknife was run on
Variant C's own pooled result (all 3 pairs share the identical 67 FOMC dates, so the meeting, not the trade, is
the correct robustness unit). **Result**: 67/67 folds (100%) stay correctly signed; LOO mean range
[+0.00106, +0.00170] against a full-sample mean of +0.00145 — tight, no single meeting drives the result;
21/67 folds (31.3%) independently significant on their own reduced sub-sample. **Places Variant C in this
track's "genuinely stable" tier (matching CFNAI/RSAFS/FOMC-T), not the fragile DFII10 tier.** Does not make
p=0.0616 significant, but rules out the specific concern that the near-miss is propped up by a handful of
outlier meetings — materially strengthens, without resolving, the case for Variant C.

**Step 7 — the one-shot holdout has been spent, owner-authorized (complete): Variant C did NOT replicate.**
Applied the identical, unchanged construction to the track's own reserved 2025-present window, never before
touched by this thread — a genuine one-time test, reported exactly as it came out (RESEARCH_RULES.md 0.7). Only 6 SEP
FOMC meetings fall in this window, a disclosed thin sample. **Result**: USD/JPY n=6, mean **−0.418%**, 1 win in
6 (the worst single-pair result anywhere in this thread); EUR/USD n=6, mean +0.166%; GBP/USD n=6, mean +0.092%.
**Pooled n=18, mean −0.053%, p=0.7304 — wrong-signed, not significant** (though n=18 is too thin for this to be
a decisive rejection either — an honest non-confirmation). Combined across all data 2008-present (n=209): mean
+0.128%, p=0.0800 — the holdout pulled the combined result *away* from significance (pre-holdout was p=0.0616).
**Honest final disposition: Variant C is NOT a validated execution design.** The encouraging near-miss and
clean robustness profile found across 2008-2024 did not carry through to the genuinely out-of-sample window —
exactly what a one-shot holdout exists to be capable of showing. **This track's own one-shot holdout is now
permanently spent — it cannot be used again for this or any future FX & XAU/USD candidate, ever**
(`config/project_config.yaml`'s `fx_gold_track.holdout_status: spent`).

**Not yet started**: position sizing and a capital estimate for any execution design (moot for now, since none
is validated). **No further one-shot confirmation is available for any future Hypothesis I variant, or any other
candidate on this track, ever** — any future execution-design work here proceeds without that specific tool.
This track carries no
intraday-only requirement (RESEARCH_RULES.md 0.24 point 2, unlike the MNQ track) — multi-day holding periods are fully
valid outcomes for this mechanism's own eventual execution design, decided by research, not assumed in either
direction.

## 12. AA-as-regime-filter, explored (complete): the simplest version does not add value

With all three FX pairs' Discovery-phase budgets exhausted (§11), Stage 2 work returned to the one remaining
honest path named for Hypothesis AA back in §10 — using VIX as a regime/context filter for another signal
rather than as its own standalone tradable construction. The natural candidate to condition on VIX is
Hypothesis I's own execution infrastructure (Variant C, the strongest of the three tested designs).

**A disclosed hard limitation stated up front**: this track's own one-shot holdout was already permanently
spent on Variant C itself (§11's precursor, unconditioned). **No out-of-sample data remains to formally
validate any pattern found here** — this is explicitly a descriptive, exploratory split of the already-
examined 2008-2024 sample, not a fresh hypothesis test, and cannot be validated the way this project's own
standard two-gate discipline requires.

**Construction**: Variant C's own already-computed pooled trade series (n=191, unchanged) split via a simple
median pre-meeting-VIX split (17.55) into high-VIX and low-VIX subsets. **Result**: high-VIX (n=98) mean
+0.123%, p=0.317; low-VIX (n=93) mean +0.168%, p=0.055 — full pooled (unconditioned) mean +0.145%, p=0.062.
**The split does not discriminate in the direction the motivating story predicted** (elevated pre-meeting
stress producing a cleaner post-decision resolution) — if anything the low-VIX half is marginally the
stronger, cleaner one, though both halves are individually weaker than the pooled sample (expected from
halving it) and neither is itself significant.

**Honest conclusion: this specific, simple attempt to connect AA to Hypothesis I's own execution design does
not add value.** This closes out this one version of the idea — not the broader concept of using AA as a
context filter in general, which remains open for a genuinely different construction in a future session.
See `reports/FXGOLD_PHASE6_HYPOTHESIS_AA_VIX_REGIME_FILTER_ON_HYPOTHESIS_I.md`.

**What does not change**: neither Hypothesis AA's nor Hypothesis I's own frozen dispositions are affected —
exploratory Stage 2 engineering on already-closed findings, not a re-test (RESEARCH_RULES.md 0.7/0.20). Not logged
against any variant budget.

---

**Where this track stands at the end of this session's work**: Discovery-phase hunting is exhausted on all
three FX pairs (40/40 each) without owner authorization to raise a ceiling. Stage 2 engineering on both
SUPPORTED findings (AA, I) has been pursued to a genuine dead end for now — AA's edge does not translate into
anything tradable via three constructions and does not usefully condition Hypothesis I's own execution design;
Hypothesis I's own best execution variant failed its one-shot holdout test. XAU/USD's own separate budget (2
remaining) is untouched. The track is not closed — every finding here is preserved, disclosed, and available
to build on — but this specific session's own avenues of unilateral progress are exhausted; what comes next
needs the owner's own fresh direction.

## 11. Discovery-phase resumed briefly, same session, after Stage 2 reached a natural stopping point

With Stage 2 work on both eligible SUPPORTED hypotheses (AA, I) each reaching an honest, disclosed endpoint —
AA's translation path closed on all 3 tested constructions, I's own execution design tested against the
track's genuine holdout and not replicated — the user asked to continue, and Discovery-phase hypothesis
hunting on the remaining EUR/USD/GBP/USD budget was resumed as the most clearly well-defined available next
step (rather than inventing a fourth, untestable execution variant for Hypothesis I with no holdout left to
check it against).

**EUR/USD Hypothesis LL (monthly own-return time-series momentum)**, pre-registered and tested, **NOT
SUPPORTED** — a clean, unremarkable null on both gates. `reports/FXGOLD_EURUSD_PHASE5_HYPOTHESIS_LL_PREREGISTRATION.md`
/ `_RESULTS.md`. Distinct from the already-closed GBP/USD Hypothesis KK (weekly own-return momentum, also NOT
SUPPORTED), motivated by the academic time-series-momentum literature's own more typical monthly-to-quarterly
horizon (Moskowitz/Ooi/Pedersen 2012) rather than KK's own weekly construction (more consistent with
short-horizon FX reversal than momentum). Reused KK's own exact methodology, only the resampling horizon
changed. **Result**: Gate 1 (dev 2008-2021, n=166 months): r=−0.0541, p=0.4886 — wrong-signed, not
significant. Gate 2 (validation 2022-2024, n=34 months, reported for transparency): r=+0.1498, p=0.3979 —
correctly signed but weak, not significant. **Combined with GBP/USD-KK, no within-instrument momentum
construction tested on this track — either horizon, either pair tested — shows a real effect**, consistent with
the FX-microstructure literature's own finding that short-to-medium-horizon currency returns more often show
reversal or no serial dependence than momentum. Cross-pair replication on GBP/USD deliberately **not** pursued
given the weak, unremarkable result on both gates and GBP/USD's own now-scarce remaining budget (RESEARCH_RULES.md
0.21). This closes the within-instrument-momentum family (weekly and monthly, both tested) as a
thoroughly-explored, consistently null mechanism type for this track.

EUR/USD variant budget: 38 of 40 used, 2 remaining (before the trials below). GBP/USD: unchanged at 37 of 40
used, 3 remaining (before the trials below).

**EUR/USD Hypothesis MM and GBP/USD Hypothesis LL (complete): the CFTC-positioning-family trio is closed.**
With Leveraged Money (contrarian) and Asset Manager (continuation) already tested across all three pairs, the
third and final major CFTC TFF trader classification — **Dealer/Intermediary** — was tested for the first
time this round. New reusable data: `data/cftc_cot/<symbol>_tff_weekly_dealer.csv` (all 3 pairs), extracted
via new `scripts/extend_cftc_dealer_corpus.py` from the raw CFTC TFF files already owned, no new download.

**EUR/USD-MM** (`reports/FXGOLD_EURUSD_PHASE5_HYPOTHESIS_MM_PREREGISTRATION.md`/`_RESULTS.md`): predicted
continuation (positive), a mechanical-hedging-flow story. NOT SUPPORTED — dev (n=547 weeks): r=−0.0597,
p=0.1220, wrong-signed, a genuine near-miss in magnitude; validation (n=157): r=−0.0914, p=0.3036, same
direction, weaker. **Both gates lean consistently the wrong way, not a flat null** — a plausible alternative
dealer-inventory/gamma-hedging story (extreme dealer positioning predicts reversal once dealers have absorbed
as much client flow as they're willing to warehouse) is named, not chased in the same step (RESEARCH_RULES.md 0.7).

**GBP/USD-LL** (`reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_LL_PREREGISTRATION.md`/`_RESULTS.md`): a **freshly,
independently pre-registered hypothesis — explicitly not a re-opening of MM (0.7/0.22)** — tests the same
predictor on a different pair's own data with a **contrarian** (negative) sign, justified by the same
independent dealer-inventory/gamma-hedging mechanism story, motivated by but not assuming MM's own result.
NOT SUPPORTED, and did **not** replicate MM's own pattern — dev (n=547): r=+0.0175, p=0.7368, wrong-signed,
essentially exactly flat; validation (n=157): r=−0.0512, p=0.5368, correctly signed but weak.

**This completes this track's full exploration of all three major CFTC TFF trader classifications**
(Leveraged Money, Asset Manager, Dealer/Intermediary) across multiple transformations and, for
Dealer/Intermediary specifically, both plausible directional stories — no participant class, transformation,
or directional story tested anywhere on this track shows a clean, reliably cross-pair-consistent predictive
signal. A genuinely thorough, now-closed mechanism family.

EUR/USD variant budget: 39 of 40 used, **1 remaining**. GBP/USD variant budget: 38 of 40 used, 2 remaining
(before the trial below).

**GBP/USD Hypothesis MM — EUR/USD vs. GBP/USD cross-pair relative-value mean reversion, a genuinely new
mechanism CLASS for this track (pairs-trading/statistical-arbitrage, testing the relationship *between* two
pairs directly, never done before on this track) — pre-registered and tested, NOT SUPPORTED, but with a real
validation-block pass.** `reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_MM_PREREGISTRATION.md`/`_RESULTS.md`.
Construction: 20-day trailing relative return (EUR/USD − GBP/USD), 252-day rolling z-score, vs. 20-day forward
relative return, predicted negative (mean reversion) — no new data, logged to GBP/USD's own ledger as the
"home" pair (more remaining budget at pre-registration time), explicitly a standalone new raw-edge test, not a
pooled meta-analysis of two already-separate results. **Result**: Gate 1 (dev 2008-2021, n=4065): r=+0.0076,
p=0.8820 — wrong-signed, essentially exact zero. Gate 2 (validation 2022-2024, n=931, reported for
transparency): r=−0.2082, **p=0.0060 — correctly signed and independently significant**, but per the frozen
two-gate rule this does not rescue Gate 1's own decisive failure — **overall NOT SUPPORTED.**

**This is the same dev-fail/validation-pass shape already extensively documented for USD/JPY across multiple
predictor families, and already independently traced (via this track's own regime-characterization
diagnostic) to 2022-2024's own confirmed statistical-outlier character** (93rd percentile trend magnitude,
88th percentile volatility across USD/JPY's own 17-year history) — the first time this pattern has appeared in
a genuinely new mechanism class rather than a single-pair-vs-predictor construction, consistent with, not
independent confirmation of, the already-established explanation, since EUR/USD-vs-GBP/USD relative
performance is itself substantially a function of the same broad-dollar factor already implicated for
USD/JPY. Not chased further in this same step (RESEARCH_RULES.md 0.7) — a budget-free Phase 10 CPCV diagnostic on
this validation-block result is named as a legitimate future step, not performed here.

**This exhausted GBP/USD's own second-to-last trial — both EUR/USD and GBP/USD now sit at their very last
trial each (1 remaining apiece).** Any further hypothesis on either pair requires the owner's own explicit
authorization to raise the declared 40-trial ceiling, matching this track's own established precedent.

EUR/USD variant budget: 39 of 40 used, 1 remaining (before the trial below). GBP/USD variant budget: 39 of 40
used, 1 remaining (before the trial below).

**EUR/USD and GBP/USD Hypothesis NN — JOLTS Job Openings Rate (JTSJOR), the employer-side labor-demand
counterpart to the already-closed worker-side Quits Rate — both pairs' own absolute final trials under the
currently declared budget, both NOT SUPPORTED.** `reports/FXGOLD_EURUSD_PHASE5_HYPOTHESIS_NN_PREREGISTRATION.md`/`_RESULTS.md`,
`reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_NN_PREREGISTRATION.md`/`_RESULTS.md`. New data:
`data/external_macro/fred_jtsjor.csv` (FRED, no key). Identical methodology to the already-closed JTSQUR
hypothesis, only the underlying series changed (employer-side demand rather than worker-side confidence).
**EUR/USD**: dev (n=167 months) r=−0.0044, p=0.9549 — correctly signed, essentially exact zero; validation
(n=35) r=−0.1752, p=0.3141 — correctly signed, larger point estimate, still not significant. **GBP/USD**: dev
(n=167) r=−0.0021, p=0.9785 — correctly signed, an even cleaner null; validation (n=35) r=−0.0669, p=0.7024 —
correctly signed but weak. Neither side of the JOLTS survey shows a real forward-predictive relationship for
either pair, closing out this specific channel of the track's own real-economy discount-rate-channel family.

**With these two results, USD/JPY (40/40), EUR/USD (40/40), and GBP/USD (40/40) have all reached their
currently declared 40-trial variant budgets — every currently-declared trial on this track has now been
used.** No further Discovery-phase hypothesis testing on any of this track's three FX pairs is possible
without the owner's own explicit authorization to raise one or more of the declared ceilings. This reflects
the exhaustion of the currently-authorized research budget itself, not a unilateral decision to stop.

EUR/USD variant budget: **40 of 40 used, 0 remaining.** GBP/USD variant budget: **40 of 40 used, 0
remaining.**
