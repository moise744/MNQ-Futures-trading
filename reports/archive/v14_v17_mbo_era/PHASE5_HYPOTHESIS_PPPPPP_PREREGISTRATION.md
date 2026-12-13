# Phase 5 Pre-Registration — Hypothesis PPPPPP

**MNQ's own overnight (Globex, non-RTH) session TRADED VOLUME predicts the SAME trading day's own forward
RTH range — a genuinely new predictor (volume, not price range) for the same overnight-session concept
Hypothesis NNNNNN already validated, confirmed incremental over it via a joint regression.**

Pre-registered 2026-08-28, before the validation block (2024) is examined in any form by the formal
script. Gate 1's dev-block figure below was already observed during budget-free Discovery-phase evidence-
gathering, explicitly permitted under RESEARCH_RULES.md 0.20 — every rule and threshold below is frozen before
2024 is touched by this hypothesis for the first time.

## 1. Mechanism and named loser (RESEARCH_RULES.md 0.6)

MNQ trades on CME, a real centralized exchange with genuine, consolidated volume data — unlike the FX &
XAU/USD track's own OTC instruments, MNQ's own volume field is legitimate, unrestricted data per RESEARCH_RULES.md
0.3 (the tightened volume-ban policy applies only to the FX & XAU/USD track, explicitly not retroactively
to MNQ). Overnight (Globex) session volume reflects genuine participation intensity distinct from price
range alone: a thin overnight market can still show a wide range via a handful of large orders moving
price with little genuine two-sided interest, while a heavy-volume overnight session indicates broad,
active market engagement — overseas institutional flow, algorithmic participation, or genuine news
digestion by many participants simultaneously. A high-volume overnight session, even holding overnight
range roughly constant, plausibly signals that more market participants have already engaged with
whatever information moved the contract overnight, a distinct predictor of how much further repricing the
subsequent RTH session is likely to need. Named loser: a participant assessing overnight activity by price
range alone, ignoring how much genuine trading volume — a separate, complementary signal of market
engagement — accompanied that range.

## 2. Novelty check (RESEARCH_RULES.md 0.22)

Confirmed via search: no prior MNQ hypothesis has used overnight (Globex) session VOLUME as a predictor
(only H_UUUUU's own OPENING-WINDOW volume, and H_VVVVV's mention of overnight RANGE, distinguishing itself
from that unrelated construction). **Checked directly for redundancy with H_NNNNNN before pre-
registering**: overnight volume and overnight range are correlated (r=+0.6707) but a joint OLS regression
shows both remain independently significant (overnight_range p<0.001, overnight_volume p<0.001), with the
joint model's own R² (0.380) exceeding either individual predictor's own R² (range alone 0.323, volume
alone 0.311) — genuinely incremental, not a restatement of H_NNNNNN's own finding.

## 3. Construction

- **Overnight volume**: sum of MNQ's own 1-minute bar volumes with New-York timestamps strictly between
  the prior trading day's own 16:00 ET (RTH close instant) and the current day's own 09:30 ET (RTH open
  instant) — the identical clock window already verified for H_NNNNNN's own overnight range.
- **Target**: the SAME day's own RTH session range (`build_daily_rth_range`, already verified).
- **Predicted sign**: positive (higher overnight volume predicts a wider same-day RTH range).
- No lookahead: overnight volume is fully observable and complete by 09:30 ET, before the RTH session
  whose range it predicts has even opened.

## 4. Decision gates — frozen before Gate 2 is examined

**Gate 1 (dev block, 2020–2023, already observed during Discovery per RESEARCH_RULES.md 0.20)**: Pearson
correlation between `overnight_volume` and same-day `rth_range` must be correctly signed (positive) and
clear p<0.05.
- Already observed: r=+0.5575, p<0.000001, n=1,031.

**Gate 2 (validation block, 2024, genuinely blind as of this pre-registration)**: the same Pearson
correlation on 2024's own data must be correctly signed (positive) and clear p<0.05, independently of the
dev-block result.

**Overall disposition**: SUPPORTED only if both gates pass. Per RESEARCH_RULES.md 0.7, no threshold will be
adjusted after this pre-registration is written, regardless of the Gate 2 outcome.

## 5. Disclosed context, stated honestly in advance

**Year-by-year dev-block breakdown (already observed) shows a genuinely STABLE relationship, distinct
from H_NNNNNN's own monotonic attenuation**: 2020 r=+0.4340, 2021 r=+0.5818, 2022 r=+0.4063, 2023
r=+0.4518 — no clean decay trend, all four years independently significant (p=0.0000) and of broadly
comparable magnitude, unlike H_NNNNNN's own overnight-range predictor, which roughly halved in strength
from 2020 (r=+0.65) to 2023 (r=+0.35). This is disclosed as a potentially favorable property (a validation
result less likely to be driven by 2020's own exceptional volatility specifically), though not assumed to
guarantee Gate 2's own outcome.

## 6. Data and script

`scripts/phase5_hypothesis_pppppp_overnight_volume_rth_range_mnq.py`, reusing the overnight-window
timestamp-boundary logic already verified in `scripts/overnight_compression_opening_direction_evidence_
gathering.py::build_overnight_ranges` (adapted for volume) and `build_daily_rth_range` unchanged. Trial to
be logged as `H_PPPPPP_overnight_volume_predicts_rth_range_mnq`. MNQ variant budget before this trial: 170
of 175 used, 5 remaining.
