# MNQ_SMBR1 — Formal Pre-Registration: Streak Monotonic-Body Reversal

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.94)
**Status:** FORMAL — Trial #2 against the MNQ-OHLC variant-budget ledger (`engine/mnq_ohlc_variant_budget.py`), owner-directed ("dive into those found ones, continue to them"). This consumes budget: MNQ-OHLC ledger moves from 1/60 to 2/60 used.
**Hypothesis ID:** `MNQ_SMBR1` (Streak Monotonic-Body Reversal, hypothesis 1)

## 1. What this document is, and is not

This is the formal consolidation of Discovery-phase work already completed and reported in full elsewhere (`MNQ_STREAK_MONOTONIC_BODY_REVERSAL_EVIDENCE_GATHERING.md`, v22.76–v22.82) — **the construction is frozen exactly as already tested, unmodified, with no new parameter choices made after seeing results** (Part II §II.12). This candidate's own Discovery-phase record already includes a CPCV diagnostic and a cross-instrument replication (unlike `MNQ_CAA1`, which required those as a post-formal-registration addendum) — the "formal" step here is the pre-registration record, variant-budget consumption, and a new PSR calculation, consolidating the existing evidence under the full classification taxonomy (§23).

## 2. Pre-registration record (Part I §24)

| Field | Value |
|---|---|
| Hypothesis ID | MNQ_SMBR1 |
| Instrument | MNQ (Micro E-mini Nasdaq-100 futures), continuous front-month, roll-adjusted |
| Dataset | Databento DBN 1-minute OHLCV (`data/ohlcv-1m/`) |
| Data period | 2020-01-01 to 2025-12-31, RTH only (09:30–16:00 America/New_York) |
| Development period | 2020-01-01 to 2022-12-31 |
| Validation period | 2023-01-01 to 2025-12-31 |
| Timeframe | 1-minute bars |
| MARKET STATE | A run of 3 or more consecutive same-direction 1-minute closes (a "streak") |
| EVENT | The streak's own candle bodies (\|close−open\|) progress MONOTONICALLY — either strictly non-decreasing (accelerating) or strictly non-increasing (decelerating) across the streak, with at least one genuine change in either case |
| MICROSTRUCTURE REACTION | A directional push whose own candle-body shape has resolved into a monotonic pattern (either building or fading momentum) tends to exhaust and reverse |
| ENTRY | At the streak's own final bar close, in the FADE direction (opposite the streak's own direction) |
| Forecast horizon | 15 minutes forward |
| Direction | Reversal/fade |
| Entry/exit assumptions | Entry at the streak's own final bar close (next-tick approximation, Part II §II.4); exit at the close of the bar 15 minutes later (a fixed time-based exit — stop methodology and exit optimization are explicitly Stage 2 work, not undertaken in this Stage 1 test) |
| Costs | $3.00 round-turn = 1.5 MNQ index points ($2/point), the same disclosed, conservative engineering-judgement estimate used throughout this program (Part VI), not independently broker-verified |
| Market-behavior mechanism, named loser (§II.6) | A monotonic candle-body progression (whether expanding or shrinking) reflects a directional push that has run its own natural course — late entrants extrapolating the streak's own continuation are the structurally wrong-footed counterparty once the push exhausts and reverses |
| Evaluation criteria, frozen before this document | Both development and validation must independently clear conventional significance (p<0.05) on the gross signed forward return at the 15-minute horizon for Gate 1/Gate 2 to pass; net-of-cost, replication, robustness, CPCV, and cross-instrument/cross-session generalization are evaluated and reported honestly regardless of outcome |

## 3. Gate 1 (development) / Gate 2 (validation) results — gross

Reproduced from v22.76 (discrimination test's own pooled monotonic-body population):

| Block | n | mean_signed_ret | p |
|---|---|---|---|
| Development | 8,190 | −0.000341 | **0.0000** |
| Validation | 7,651 | −0.000250 | **0.0000** |

**Both gates pass decisively** on the gross signed return, same sign, at the pre-registered 15-minute horizon.

## 4. Statistical evidence, formal standard (Part II §II.5: "report PSR first, then DSR")

Real point-value forward returns per event ("bet"), gross and net of the disclosed 1.5-point cost:

| Block | n | Gross Sharpe | Gross PSR (vs 0) | Net Sharpe | Net PSR (vs 0) | Skew | Excess kurtosis |
|---|---|---|---|---|---|---|---|
| Development | 8,190 | 0.1364 | **1.0000** | 0.0968 | **1.0000** | +0.048 | 21.229 |
| Validation | 7,651 | 0.1088 | **1.0000** | 0.0756 | **1.0000** | +0.263 | 51.767 |
| Pooled (reference) | 15,841 | 0.1214 | 1.0000 | 0.0853 | 1.0000 | +0.180 | 42.504 |

PSR reads decisively (≈1.0000 in every cut, gross and net) — **consistent with, not contradicting, the already-reported block-bootstrap net-of-cost result** (v22.76: dev +3.6696pt p=0.0000, validation +3.4131pt p=0.0000, both individually significant) — unlike `MNQ_CAA1`, where PSR and the block-bootstrap gave meaningfully different individual-block readings, here both methods agree decisively. The very high excess kurtosis in both blocks (21.2 dev, 51.8 validation) indicates a fat-tailed return distribution — disclosed as a genuine feature of this candidate's own return shape (large favorable outliers consistent with its own favorable MAE/MFE ratio), not resolved further here.

**DSR — computed for the first time in this program's own history**, now that a second formally-logged trial exists (Trial #1 `MNQ_CAA1`, Sharpe 0.0417; Trial #2 `MNQ_SMBR1`, Sharpe 0.0756):

| Metric | Value |
|---|---|
| Trial Sharpe ratios used | [0.0417 (`MNQ_CAA1`), 0.0756 (`MNQ_SMBR1`)] |
| n_trials | 2 |
| Expected max Sharpe under null | 0.0125 |
| DSR (PSR vs. expected-max-under-null) | **0.99999996** |

**An explicit, disclosed limitation, stated plainly rather than allowed to imply more than it should**: with only 2 trials ever logged, the "expected maximum Sharpe achievable by chance alone" is estimated from the dispersion of just two numbers — a statistically thin basis. The two trial Sharpes happen to be fairly close together (0.0417, 0.0756), which mechanically produces a *small* estimated null dispersion and therefore an *easy* bar for DSR to clear — this DSR value should be read as "not yet a meaningful correction for multiple testing," not as strong independent confirmation. A genuinely informative DSR requires a larger trial population; this is disclosed as an open item, to be revisited as more trials accumulate, exactly as `MNQ_CAA1`'s own report disclosed the absence of any DSR at all when it was the ledger's only trial.

## 5. Replication and robustness (already reported in Discovery phase, restated for the formal record)

- **Year-by-year replication** (v22.76, 15-minute horizon): 6 of 6 individual years 2020–2025 individually significant, zero dissent (p≤0.0073 worst case) — the cleanest replication this program has produced on any candidate.
- **Parameter-robustness grid** (v22.77, minimum streak length 3/4/5): 5 of 6 cells significant, same sign; the one miss (validation, length=5) is a low-power n=88 edge case (development's own length=5 cell, comparably small at n=129, stays solidly significant), not a genuine contradiction.
- **"Bets" reframing** (v22.76, Part I §14): collapsing same-direction events within the 15-minute test horizon into non-overlapping bets shows only a modest 1.15–1.16× reduction factor (8,190→7,044 dev, 7,651→6,655 validation); bets-based significance remains decisive in both blocks (p=0.0000).
- **Timing-concentration check** (v22.80): the effect holds evenly across the entire RTH session (opening/midday/closing), all 6 cells significant, same sign — not an artifact of a specific time-of-day window.
- **CPCV** (v22.81): pooled 2020-2025 sample (n=15,847) split into 8 chronological groups; **all C(8,2)=28 combinatorial 2-group paths correctly signed AND individually significant (100%)** — the cleanest CPCV result this program has produced on any candidate, decisively cleaner than `MNQ_CAA1`'s own (26/28 signed, only 2/28 also significant).
- **Cross-instrument/cross-session generalization** (v22.78, v22.82): the identical mechanism holds on MNQ's own overnight/Globex session (both blocks p=0.0000, smaller magnitude) and on XAU/USD's own NY session (6/6 years EACH at p=0.0000 gross — though not independently tradable on XAU/USD net of its own real spread cost) — strong evidence of a genuine, general microstructure phenomenon rather than an artifact specific to one session or instrument.

## 6. What has NOT yet been done (explicit, honest gaps)

- **PBO** has not been run for this candidate. Unlike `MNQ_CAA1`, whose qualifying parameters were checked against a 12-cell grid that could support an "as-if" PBO reading, `MNQ_SMBR1`'s own robustness check (streak length 3/4/5) is a smaller, 1-dimensional grid — a PBO-style diagnostic here would be an even thinner adaptation than `MNQ_CAA1`'s own already-disclosed-as-limited version, and is not attempted in this document to avoid manufacturing a false sense of rigor from too small a variant family.
- **DSR is computed but disclosed as not yet statistically meaningful** given the current 2-trial population (§4).
- **Stage 2 work** (stop methodology, exit optimization, position sizing) has not yet been undertaken for this specific candidate as of this document — planned as an immediate next step, mirroring `MNQ_CAA1`'s own Stage 2 arc (v22.15–v22.33).
- **The single disclosed cost assumption (1.5 points round-turn) is not independently broker-verified.**

## 7. Classification (Part I §23)

**PROMISING/EXPLORATORY.** This is, by a meaningful margin, the most thoroughly-evidenced Discovery-phase record this program has produced for any single candidate — a two-gate pass, 6/6-year replication with zero dissent, favorable and strong MAE/MFE, net-of-cost significance individually in both blocks (not merely pooled), a "bets"-based reframing ruling out overlap inflation, streak-length robustness, a timing-concentration check, a decisive 28/28 CPCV pass, and cross-instrument/cross-session generalization. **It is nonetheless not classified SUPPORTED**: PBO has not been run in any form, and DSR — while computed for the first time in this program's history — rests on too thin a trial population (n=2) to be treated as a meaningful multiple-testing correction yet. Formally pre-registering and logging the trial does not, by itself, manufacture a stronger evidentiary outcome than the evidence already supported; this document does not inflate the classification beyond what the record honestly supports.

Full pytest suite reconfirmed 270 passed. **MNQ-OHLC variant budget: 2/60 used, 58 remaining** (per the log at `reports/mnq_ohlc_variant_budget_log.jsonl`, trial_id=2).
