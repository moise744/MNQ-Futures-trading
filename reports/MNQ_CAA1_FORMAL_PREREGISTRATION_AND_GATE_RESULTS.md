# MNQ_CAA1 — Formal Pre-Registration: Continuation After Absorption at an Objective Level

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.10)
**Status:** FORMAL — Trial #1 against the MNQ-OHLC variant-budget ledger (`engine/mnq_ohlc_variant_budget.py`), owner-directed (2026-09-04, chosen via AskUserQuestion: "Proceed to formal pre-registration"). This consumes budget: MNQ-OHLC ledger moves from 0/60 to 1/60 used.
**Hypothesis ID:** `MNQ_CAA1` (Continuation After Absorption, hypothesis 1)

## 1. What this document is, and is not

This is the formal consolidation of Discovery-phase work already completed and reported in full elsewhere (`MNQ_ABSORPTION_NEAR_OBJECTIVE_LEVEL_EVIDENCE_GATHERING.md`, v22.6; `MNQ_CONTINUATION_AFTER_ABSORPTION_EVIDENCE_GATHERING.md`, v22.7–v22.10) — **the construction is frozen exactly as already tested, unmodified, with no new parameter choices made after seeing results** (Part II §II.12). Per this program's own established practice (every Discovery-phase screen since v19.1 has built the dev 2020-2022/validation 2023-2025 split into the construction from the very first run, not withheld it for a separate blind test), the "formal" step here is the explicit pre-registration record, the variant-budget consumption, and — new in this document — the PSR calculation and an honest, evidence-driven classification under the full 7-status taxonomy (§23), not a re-derivation of numbers already reported.

## 2. Pre-registration record (Part I §24)

| Field | Value |
|---|---|
| Hypothesis ID | MNQ_CAA1 |
| Instrument | MNQ (Micro E-mini Nasdaq-100 futures), continuous front-month, roll-adjusted |
| Dataset | Databento DBN 1-minute OHLCV (`data/ohlcv-1m/`) |
| Data period | 2020-01-01 to 2025-12-31, RTH only (09:30–16:00 America/New_York) |
| Development period | 2020-01-01 to 2022-12-31 |
| Validation period | 2023-01-01 to 2025-12-31 |
| Timeframe | 1-minute bars |
| MARKET STATE | Prior RTH day's own high/low (an objectively-defined, widely-watched level) |
| EVENT | A bar's high (low) comes within 10% of the prior day's own range of the level, on causal top-tercile 20-day trailing volume (threshold computed within each block's own distribution), WITHOUT the level actually breaking |
| MICROSTRUCTURE REACTION | "Absorption" signature: heavy volume tests the level without an immediate break |
| ENTRY | At the test bar's own close, in the SAME direction as the test (continuation) |
| Forecast horizon | 15 minutes forward |
| Direction | Continuation (breakout-anticipation), not fade |
| Entry/exit assumptions | Entry at test bar's own close (next-tick approximation, Part II §II.4); exit at the close of the bar 15 minutes later (a fixed time-based exit — NOT yet optimized; stop methodology and exit optimization are explicitly Stage 2 work, Part II §II.9, not undertaken in this Stage 1 test) |
| Costs | $3.00 round-turn = 1.5 MNQ index points ($2/point), a disclosed, deliberately conservative engineering-judgement estimate (Part VI), not independently broker-verified |
| Market-behavior mechanism, named loser (§II.6) | Heavy volume pressing a well-known level without an immediate breakthrough more often reflects early-stage accumulation/distribution ahead of an eventual break than a successfully defended level; traders fading the test (expecting the level to hold) are the structurally wrong-footed counterparty once the level subsequently gives way |
| Evaluation criteria, frozen before this document | Both development and validation must independently clear conventional significance (p<0.05) on the gross signed forward return at the 15-minute horizon for Gate 1/Gate 2 to pass; net-of-cost, replication, and robustness are evaluated and reported honestly regardless of the Gate 1/Gate 2 outcome |

## 3. Gate 1 (development) / Gate 2 (validation) results — gross

Reproduced from v22.7, construction unmodified:

| Block | n | mean_signed_ret | p | MAE/MFE ratio |
|---|---|---|---|---|
| Development | 712 | +0.000259 | **0.0473** | 1.142 |
| Validation | 696 | +0.000185 | **0.0187** | 1.086 |

**Both gates pass** on the gross signed return, same sign, at the pre-registered 15-minute horizon.

## 4. Statistical evidence, formal standard (Part II §II.5: "report PSR first, then DSR")

Real point-value forward returns per event ("bet," per §14 — one absorption-test occurrence per level per day, matching this program's own established convention), gross and net of the disclosed 1.5-point cost:

| Block | n | Gross Sharpe | Gross PSR (vs 0) | Net Sharpe | Net PSR (vs 0) | Skew | Excess kurtosis |
|---|---|---|---|---|---|---|---|
| Development | 712 | 0.0815 | **0.9878** | 0.0509 | **0.9174** | +1.024 | 10.475 |
| Validation | 696 | 0.0669 | **0.9498** | 0.0417 | **0.8541** | −1.693 | 36.477 |
| Pooled (reference) | 1,408 | 0.0759 | 0.9967 | 0.0483 | 0.9612 | −0.722 | 29.275 |

**PSR reads more favorably than the block-bootstrap net-of-cost test already reported in v22.10** (dev net p=0.244, validation net p=0.139, neither individually significant at α=0.05). This is not a contradiction — PSR and the moving-block bootstrap are different, both legitimate tests: PSR corrects for the return series' own skewness/kurtosis but assumes no serial dependence between observations, while the block bootstrap explicitly resamples contiguous runs to account for possible autocorrelation between nearby events (Part I §9.4's own stated reason for using block-resampling throughout this program). Both results are reported here honestly, side by side — neither is allowed to silently override the other. The very high excess kurtosis in both blocks (10.5 dev, 36.5 validation) indicates a fat-tailed return distribution, plausibly a small number of large-MFE/MAE outlier events exerting disproportionate influence; this is disclosed as a genuine limitation, not resolved here.

**DSR is NOT computed in this document.** Bailey & Lopez de Prado's DSR requires a distribution of Sharpe ratios from the actual population of trials attempted, to estimate the expected-maximum-Sharpe achievable by chance alone. This is the first trial ever logged against the MNQ-OHLC formal ledger (0/60 used prior to this document) — while more than 45 Discovery-phase screens preceded it, those screens' own results were not recorded in a directly comparable per-trial Sharpe-ratio format, and fabricating a plausible-looking trial-Sharpe distribution to produce a DSR number would be worse than reporting none. **This is disclosed as an explicit, open limitation** of this formal test, to be revisited once a second and subsequent formal trial exist and a genuine trial-level Sharpe distribution can be estimated honestly.

## 5. Replication and robustness (already reported, restated for the formal record)

- **Year-by-year replication** (v22.8, 15-minute horizon): 6 of 6 individual years 2020–2025 positively signed, zero sign flips, MAE/MFE at or above parity in every year (only 2023 essentially exactly at parity, 0.997; no year unfavorable). Only 2 of 6 years individually clear conventional significance, unsurprising given ~230 events/year, but no dissenting year anywhere.
- **Parameter-robustness grid** (v22.9, 12 cells: tolerance fraction × volume tercile): all 12 cells positively signed, 11 of 12 individually significant (the one miss at exactly p=0.0500), MFE/MAE favorable and stable across the whole grid (1.073–1.118). The pre-registered combination sits comfortably within this stable region, not at an isolated peak.

## 6. What has NOT yet been done (explicit, honest gaps)

- **PBO and CPCV** (Part II §II.5's own required complementary anti-overfitting tools) have not been run for this candidate.
- **DSR** is not computable with a properly-estimated null distribution at this time (§4 above).
- **Net-of-cost significance is established at the pooled level (p=0.044) but not independently in each of development and validation** (p=0.244, p=0.139) via the block-bootstrap test — a genuine, disclosed power limitation at the current per-block sample size (~700 trades), not a sign-instability or magnitude-degradation problem (the net point estimate is stable at ≈2.5 points across all three cuts).
- **Stage 2 work** (stop methodology derived from the MAE distribution, exit optimization, position sizing) has not been undertaken — this document evaluates only the raw Stage 1 mechanism with a fixed, unoptimized time-based exit.
- **The single disclosed cost assumption (1.5 points round-turn) is not independently broker-verified and is not a sensitivity sweep.**

## 7. Classification (Part I §23)

**PROMISING/EXPLORATORY.** Not SUPPORTED: SUPPORTED requires the candidate to "survive the full formal framework, robust enough to proceed to strategy engineering" — PBO and CPCV, both explicitly required by Part II §II.5, have not yet been applied, and the net-of-cost signal, while directionally and materially stable, does not independently clear conventional significance in each of development and validation via this program's own standard block-bootstrap test. This classification is unchanged from the Discovery-phase reports that preceded this formal registration — **formally pre-registering and logging the trial does not, by itself, manufacture a stronger evidentiary outcome than the evidence already supported**, and this document does not inflate the classification to satisfy the instruction to proceed formally. What has changed is that this candidate is now genuinely the program's own most thoroughly-evidenced result, on record as MNQ-OHLC Trial #1, with an explicit, itemized list of exactly what remains before SUPPORTED could honestly be claimed: PBO, CPCV, and a resolution (either a larger combined sample, a materially cheaper realistic cost assumption, or acceptance of the PSR-based reading) of the net-of-cost individual-block power question.

## 8. Addendum (2026-09-04) — CPCV and PBO, per Part II §II.5

Owner-directed: proceed with the two remaining complementary anti-overfitting checks. Both are diagnostics accompanying the already-logged Trial #1, not separate budget-consuming trials, matching this project's own established convention.

### 8.1 CPCV (`scripts/mnq_caa1_cpcv_check.py`)

Pooled sample (2020–2025, n=1,408) split into 8 chronological groups; all C(8,2)=28 combinatorial 2-group paths tested independently on the frozen, net-of-cost construction.

- Full-sample estimate: +2.620 pts, p=0.0440.
- **26 of 28 paths (92.9%) correctly signed** — consistent with, and reinforcing, this candidate's own recurring "sign-robust" shape (6/6 years, 12/12 parameter cells).
- **Only 2 of 28 paths (7.1%) both correctly signed and independently significant** — expected given the small per-path sample (~350 events, roughly half of a single dev/validation block), a power limitation consistent with the pattern already seen at every other granularity this candidate has been tested at, not a new or different failure mode.
- Worst path: groups (0,4), mean −0.593 pts (not significant). Best path: groups (2,6), mean +5.178 pts, p=0.05.

**Reads as a clean pass on sign-stability, an expected (not alarming) miss on per-path significance given the sample sizes involved.**

### 8.2 PBO (`scripts/mnq_caa1_pbo_check.py`) — an explicitly disclosed "as-if" adaptation

**Important scope caveat, stated before the result**: PBO's classical purpose is to measure the overfitting risk created by *selecting* the best-looking of several candidate variants based on in-sample performance. MNQ_CAA1's own parameters (10% tolerance, top-tercile volume) were chosen *a priori*, as reasonable defaults, before the v22.9 parameter-robustness grid was ever run — not selected by comparing the grid's own 12 cells and picking the best. A literal PBO therefore does not strictly apply to how MNQ_CAA1's parameters were actually chosen. What follows is instead an "as-if" diagnostic using the v22.9 grid's 12 variants as a stand-in candidate set, asking: if parameters *had* been chosen this way, how susceptible would that selection process have been to overfitting?

Method: 8 equal-length chronological blocks (2020–2025, shared across all 12 variants); C(8,4)=70 combinatorial in-sample/out-of-sample splits; for each split, the in-sample-best variant's own out-of-sample rank (among the 12) is converted to a logit; PBO = fraction of splits where that logit is ≤0 (the IS-best variant lands at or below the OOS median).

- **PBO = 0.6143 (43/70)** — notably above the 0.50 "no selection skill" baseline, indicating that *if* selection-by-backtest had been used across this parameter family, it would have been somewhat *worse* than chance at picking a genuinely OOS-strong variant. This is a real, disclosed caution about the parameter family's own general overfitting susceptibility.
- **A partially tempering observation**: the actual MNQ_CAA1 parameters (tol=0.10, vol_tercile=0.667) were the single most frequently in-sample-best variant across all 70 splits (21/70, 30%), and together with its immediate neighbor (tol=0.10, vol_tercile=0.750, 19/70) account for 57% of all in-sample-best selections — i.e., the actual chosen combination is not an isolated, fragile lucky peak within the family; it is among the most consistently strong performers across historical sub-periods, on this same as-if measure.

**This PBO result should not be read as a literal indictment of MNQ_CAA1's own real, non-selected parameter choice** — but it is a genuine, disclosed signal that the broader parameter family carries real overfitting susceptibility, which is itself relevant context precisely because MNQ_CAA1's own robustness case (v22.9) rested partly on this same grid's own apparent stability. The two readings (broad sign-robustness across the grid, elevated PBO for the family) are not contradictory — a parameter family can be broadly sign-consistent while still carrying real risk that any one selected cell's own apparent edge is partly a product of the specific historical sample, which is exactly the kind of risk PBO is designed to surface.

### 8.3 Revised classification

**Still PROMISING/EXPLORATORY. The CPCV/PBO evidence does not move this candidate toward SUPPORTED — if anything, the elevated as-if PBO reinforces the existing caution rather than resolving it**, while CPCV's own sign-robustness is a genuine positive that adds no new concern. The specific, itemized gaps from §7 are updated as follows: CPCV is now complete (a qualified pass — sign-robust, power-limited); PBO is now complete in its disclosed as-if form (a genuine caution, not a clean pass, tempered by the actual parameters' own strong showing within the family); DSR remains not computable (still only one formally logged trial); net-of-cost per-block significance remains unresolved. Given the elevated as-if PBO specifically, any future decision to proceed further with this candidate should weigh that caution explicitly, not treat the CPCV pass alone as sufficient reassurance.

Full pytest suite reconfirmed 270 passed. **MNQ-OHLC variant budget: 1/60 used, 59 remaining** (per the log at `reports/mnq_ohlc_variant_budget_log.jsonl`) — CPCV/PBO are diagnostics accompanying Trial #1, not additional trials.
