# Phase 5 — Aggregate PSR/DSR Analysis Across All Logged Trials

**Not a new hypothesis, not itself subject to pre-registration** (it makes no market claim of its own) —
a bounded diagnostic over trials already run and closed, in the same spirit as
`reports/PHASE5_POWER_ANALYSIS.md`. Directly implements RESEARCH_RULES.md §0.5 (v15.2)'s explicit requirement:
*"Where multiple variants are compared, report the Probabilistic Sharpe Ratio (PSR) first... then the
Deflated Sharpe Ratio (DSR)."* Script: `scripts/phase5_aggregate_dsr_analysis.py`.

**Updated 2026-08-06, after Hypothesis P** (re-ran `scripts/phase5_aggregate_dsr_analysis.py` with no code
changes needed, since the exclude/annualization fixes below already handle new trials generically): 38
genuine trials, DSR = 0.7682 (up trivially from 0.7664/37 trials below) — same leader (Hypothesis D),
same conclusion. The full trial-by-trial table below was not re-transcribed for this one-trial addition (the
change is immaterial to the table's own shape); re-run the script directly for the exact current per-trial
figures if needed.

**Regenerated 2026-08-06, after Hypothesis O** — the previous version of this report (A–L only, 14 trials,
DSR=0.7246) had gone stale: Hypothesis N's own results doc (`PHASE5_HYPOTHESIS_N_RESULTS.md` §3a) quoted an
updated 36-trial DSR (0.770) computed by re-running this script with an ad hoc, uncommitted duplicate
exclusion, but the standalone report and script were never actually updated to match — a real documentation-
sync gap (RESEARCH_RULES.md §0.11), found and fixed in this pass, not left for a future session to rediscover. Two
fixes were made to the script itself, not just to this report:

1. **Duplicate exclusion is now explicit and reusable**, via `engine.variant_budget.load_all_trials`'s new
   `exclude_trial_ids` parameter and this script's own `KNOWN_DUPLICATE_TRIAL_IDS = {33, 34, 35}` constant
   (the three accidental Hypothesis A re-logs, `PHASE5_HYPOTHESIS_N_RESULTS.md` §3a) — no more manual,
   unrecorded adjustment needed at analysis time.
2. **A real bug was found and fixed**: the prior script hardcoded a single `DEV_BLOCK_YEARS = 4.0` for every
   trial's annualization, correct for every "2020-2023 development block" trial but silently wrong for
   Hypothesis N's own out-of-sample replication trial (`"2024 validation block"`, 1 year, not 4) — understating
   that one trial's annualized bet frequency by 4x and its annualized Sharpe by 2x. This was never caught
   before because N's own results doc only quoted the pool *leader's* (Hypothesis D's, unaffected) DSR, so the
   wrong number for N's own replication trial never surfaced in a reported conclusion. Fixed by keying the
   year count to each trial's own `fold_or_split` string (`YEARS_BY_SPLIT`), which now raises loudly on any
   future, unrecognized split rather than silently defaulting — the exact failure mode that let this go
   undetected for a full hypothesis cycle.

## 1. Why this, and why now

Seventeen Phase 5 hypotheses (A–N, O — ML1/ML2/M are separate multivariate/participant-composition families,
also included in the trial pool below) have now been tested; several produced near-misses rather than clean
nulls (D's 10d p=0.087, I's 20d p=0.050 boundary, L's directionally-positive-but-wide-CI results, N's L=126
nominal pass). `PHASE5_POWER_ANALYSIS.md` addressed the underpowered-vs-nothing question from the *power*
side. This analysis addresses the complementary *multiple-comparisons* side: **given 37 genuine independent
looks at this data, is even the single best-looking result actually distinguishable from what pure chance
alone would produce?**

## 2. Known, disclosed methodological gaps (unchanged from the original analysis, restated)

- **Inconsistent primary-horizon choice for pre-N trials**: each trial's logged `return_series` represents
  only one of that hypothesis's typically 4 pre-registered horizons, chosen without a stated principle at
  logging time for trials 1–35 (A–L, ML1, ML2, M). Fixed going forward starting with Hypothesis N (trial 36
  onward): `return_series_horizon` is now populated at logging time, naming the pre-registered primary
  horizon in advance (per the convention documented in `engine/variant_budget.py`'s `Trial` dataclass).
- **No ONC-based effective trial count**: `return_series` values are not timestamped in the current log
  schema, so a proper effective-trial-count correction for correlated trials (RESEARCH_RULES.md §0.5's stated ideal)
  cannot be computed. This analysis uses the raw (de-duplicated) trial count, the conservative choice for this
  question, since correlated trials would only shrink the effective count and make deflation *less* severe.
- **PSR(0)=1.000 for several Hypothesis N trials (37, 39)** reflects the same "bars, not bets" inflation
  already disclosed in `PHASE5_HYPOTHESIS_N_RESULTS.md` §3a: the per-trial PSR treats each trial's raw
  overlapping signal-day count as if it were that many independent observations, which overstates confidence
  for low-effective-bet-count trials. This is a per-trial PSR caveat, not a flaw in the cross-trial DSR
  calculation below (which uses annualized Sharpe and the cross-trial spread, not PSR, to rank and deflate).

## 3. Method

Standard Bailey & López de Prado PSR/DSR (AFML Ch.14), per trial:
- Per-bet Sharpe `SR_hat = mean/std` of the logged return series (raw MNQ points; scale-invariant).
- Annualized `SR_ann = SR_hat * sqrt(bets_per_year)`, with `bets_per_year = n_bets / years`, `years` now
  looked up per trial from its own `fold_or_split` (4.0 for "2020-2023 development block", 1.0 for "2024
  validation block") rather than a single hardcoded constant (see the bug fix above).
- `PSR(0)` per trial, verified against a known boundary case (`sr_hat=0 → PSR=0.500`) before trusting it.
- Cross-trial `sigma_SR` = standard deviation of all 37 trials' annualized Sharpes.
- `E[max SR]` under a true null across N=37 independent trials, via the Bailey–López de Prado closed-form
  expected-maximum-of-N-Gaussians approximation.
- **DSR** for the single best-observed trial: its own PSR formula, with `SR* = E[max SR]` in place of 0.

## 4. Results — full trial pool (37 genuine trials, trial_ids 33–35 excluded as documented duplicates)

| Rank | Trial | Hypothesis | n | SR/bet | SR (annualized) | PSR(0) |
|---|---|---|---|---|---|---|
| 1 | 6 | D — low-ADX breakout timing | 159 | 0.163 | **1.028** | 0.973 |
| 2 | 11 | I — rejection-tail majority | 397 | 0.089 | 0.893 | 0.960 |
| 3 | 8 | F — pre-FOMC drift | 31 | 0.298 | 0.829 | 0.932 |
| 4 | 39 | N — L=126, 2024 replication | 293 | 0.258 | 0.576 | 1.000* |
| 5 | 12 | J — entropy-conditioned (flawed) | 1213 | 0.031 | 0.546 | 0.861 |
| 6–7 | 25/26 | ML2 — measurement quality check | 800 | 0.036 | 0.514 | 0.847 |
| 8 | 37 | N — L=126, dev block | 1096 | 0.234 | 0.509 | 1.000* |
| 9–10 | 29/30 | ML2 — measurement quality check | 803 | 0.027 | 0.385 | 0.779 |
| 11 | 31 | M — capitulation reversion | 92 | 0.074 | 0.357 | 0.763 |
| 12 | 1 | A — expansion arm | 348 | 0.033 | 0.313 | 0.731 |
| 13 | 38 | N — L=63, 2024 replication | 970 | 0.137 | 0.283 | 1.000* |
| 14 | 2 | A — contraction arm | 185 | 0.041 | 0.278 | 0.707 |
| 15–16 | 17/18 | ML1 — multivariate regime | 828 | 0.018 | 0.256 | 0.695 |
| 17 | 14 | L — VWAP-deviation reversion | 3522 | 0.007 | 0.223 | 0.670 |
| 18 | 10 | H — turn-of-month | 47 | 0.061 | 0.208 | 0.659 |
| 19–20 | 21/22 | ML1 — multivariate regime | 831 | 0.012 | 0.166 | 0.630 |
| 21 | 3 | A — contraction arm | 163 | 0.025 | 0.162 | 0.625 |
| 22–23 | 27/28 | ML2 — measurement quality check | 835 | 0.010 | 0.143 | 0.613 |
| 24 | 40 | **O — fresh-crossing RSI reversal** | 73 | 0.032 | 0.137 | 0.610 |
| 25 | 36 | N — L=252, dev block | 1159 | 0.032 | 0.127 | 0.858 |
| 26 | 9 | G — intraday shock reversal | 170,600 | 0.0006 | 0.120 | 0.595 |
| 27–28 | 15/16 | ML1 — multivariate regime | 862 | 0.007 | 0.108 | 0.585 |
| 29–30 | 19/20 | ML1 — multivariate regime | 858 | −0.003 | −0.043 | 0.466 |
| 31 | 13 | K — entropy-conditioned (corrected) | 1213 | −0.003 | −0.050 | 0.460 |
| 32 | 32 | M — capitulation reversion | 515 | −0.005 | −0.055 | 0.456 |
| 33 | 7 | E — overextension fade | 332 | −0.009 | −0.079 | 0.438 |
| 34–35 | 23/24 | ML2 — measurement quality check | 834 | −0.008 | −0.116 | 0.408 |
| 36 | 5 | C — opening range breakout | 1008 | −0.011 | −0.180 | 0.359 |
| 37 | 4 | B — structural-break continuation | 206 | −0.045 | −0.327 | 0.256 |

*PSR=1.000 for N's trials 37/39 reflects the disclosed "bars, not bets" inflation (§2) — not treated as
genuine near-certainty; see `PHASE5_HYPOTHESIS_N_RESULTS.md` §3a for why this specific figure is not trusted
at face value.

Cross-trial σ(annualized Sharpe) = 0.2973. Expected maximum annualized Sharpe from 37 trials under a **true
null** (pure chance, no real edge anywhere): **0.642**.

**Best-observed trial: Hypothesis D (low-ADX breakout timing), annualized Sharpe 1.028, unchanged from every
prior version of this analysis — D has held the top rank across 14, 36, and now 37 trials.**
**DSR = 0.7664.**

## 5. Interpretation

**Even the single best-looking result among all 37 genuine trials logged to date does not clear the
conventional DSR > 0.95 bar.** As the trial pool has grown (14 → 36 → 37), DSR has moved from 0.7246 → 0.770
→ 0.7664 — a small, expected drift as more independent looks at the data very slightly raise the pure-chance
expected maximum, not a meaningful change in conclusion. D's own annualized Sharpe (1.028) still exceeds the
now-37-trial pure-chance expected maximum (0.642) by a real margin, but not by enough to be confident, at the
standard 95% threshold, that this reflects a genuine effect rather than the best draw among 37 chance-driven
attempts.

**Hypothesis O (trial 40, rank 24 of 37) is unremarkable in this ranking** — its annualized Sharpe (0.137) is
well below the pool's median-to-upper trials and does not come close to challenging D's leading position,
consistent with O's own results doc concluding NOT SUPPORTED per the pre-registered decision rule
independently of this aggregate check.

## 6. What this does and does not resolve

**Does not resolve**: whether a real, modest MNQ edge exists that a larger sample or a different
operationalization of one of these mechanisms (especially D or F, the two next-closest to D in ranking) would
reveal. DSR answers "is the search's best output distinguishable from noise," not "is the underlying
mechanism definitely false."

**Does resolve**: the recurring informal worry that this project might be "talking itself into treating a
near-miss as meaningful" has now been checked directly and quantitatively across the full, current trial
history (not a stale 14- or 36-trial subset) — and the answer remains that none of the accumulated near-misses
currently justify that conclusion. Per RESEARCH_RULES.md's Third Law of Backtesting, this report should be regenerated
again (using this now-corrected script) whenever a meaningfully larger set of trials exists or a genuinely
striking new result appears — not left to silently drift out of sync with the log again.

## 7. Disposition

No hypothesis is promoted or reopened as a result of this analysis. This is a documentation/reproducibility
correction plus a refreshed evidentiary statement on the Phase 5 program as conducted through Hypothesis O,
not a new candidate. Not logged against the variant budget (a diagnostic over existing trials, not a new
trial itself — same treatment as `PHASE5_POWER_ANALYSIS.md`).
