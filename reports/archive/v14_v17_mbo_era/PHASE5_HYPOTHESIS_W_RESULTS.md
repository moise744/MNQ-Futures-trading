# Phase 5 — Hypothesis W Results: Pre/Post-NFP Volatility Regime on MNQ — SUPPORTED, DESCRIPTIVE ONLY

**Result: SUPPORTED, decisively — descriptive only, no Category B/C.** Executed exactly as pre-registered in
`reports/PHASE5_HYPOTHESIS_W_PREREGISTRATION.md` — no definition, threshold, or decision rule was changed
after seeing output. Full console output and script: `scripts/phase5_hypothesis_w_nfp_vol_regime.py`.

## 0. A real data-coverage bug caught and fixed before producing this result

The pre-registration's own §0 asserted, without actually checking, that "the NFP calendar's own 2004–2018
coverage extends well past this [MNQ's 2020-2023 sample]" — **this was simply wrong**: the calendar built for
XAU/USD Hypothesis H30 only covered 2004-01 through 2018-12, with zero temporal overlap with MNQ's own
2020-2023 data (MNQ's corpus starts in 2020-01, a year after the calendar's own end date). The first run of
this script correctly failed loudly (`ValueError: both samples must be non-empty`, 0 NFP dates matched) rather
than silently producing a spurious result. **Fix**: extended `scripts/download_nfp_calendar.py`'s date range
from 2004–2018 to 2004–2023 and re-ran it — 240 of 240 months found (100% success), with the original 180
pre-2019 rows verified byte-for-byte unchanged (a strict extension, not a revision — XAU/USD H30's own already-
closed result is unaffected, since it only ever used the 2008–2018 subset). This is disclosed here in full
rather than silently corrected, per this project's own standing practice for every prior data-acquisition
issue this session (the BLS blockers, the CFTC formatting inconsistencies, etc.).

## 1. What was tested

Difference-in-differences: (post-08:30-ET-minus-pre-08:30-ET realized volatility on NFP release days) vs. (the
same construction on ordinary non-NFP weekdays), 2020–2023 development block. All 48 of 48 NFP release dates
falling within the MNQ sample window had valid pre/post windows. A generalization check on Hypothesis V (MNQ
FOMC volatility regime, SUPPORTED decisively) — mirroring exactly how XAU/USD's own H12 (FOMC) generalized to
H30 (NFP).

## 2. Result

**Diff-in-diff = +0.000272, 95% CI = [+0.000207, +0.000350], p = 0.0000.** Mean post-pre volatility change on
NFP days (+0.000326) is roughly **6× larger** than on ordinary weekdays (+0.000054) — smaller in relative
magnitude than Hypothesis V's own ~50× FOMC effect, but still a decisive, cleanly significant
compression-then-expansion pattern.

**Decision, applied exactly per the frozen rule: SUPPORTED, DESCRIPTIVE ONLY** (RESEARCH_RULES.md 0.17 — no
Category A/B/C classification; no MNQ options data owned to monetize a volatility-only view).

## 3. Interpretation

This confirms, on MNQ, exactly the same generalization pattern XAU/USD's own track already established: the
scheduled-information-arrival volatility-regime mechanism is not specific to central-bank policy decisions —
it shows up around a routine monthly macro-data release too, at a smaller but still highly decisive magnitude.
MNQ's FOMC effect (~50× the baseline) is proportionally larger than its NFP effect (~6× the baseline), which
itself mirrors the relative ordering XAU/USD found between its own H12 (FOMC) and H30 (NFP) results — a
genuinely reassuring cross-track, cross-instrument consistency check on the underlying mechanism, achieved
using two structurally different instruments (a centralized CME equity-index future and an OTC spot metal)
tested completely independently per RESEARCH_RULES.md 0.12's non-transfer discipline, not by assumption.

## 4. Disposition

**Closed as supported, descriptive only (RESEARCH_RULES.md 0.17, not classified A/B/C)** — same category as Hypothesis
V and XAU/USD's H12/H30. Not eligible for deployment without MNQ options data this project does not own.

## 5. Variant budget

Trial logged: `hypothesis_id="H_W_nfp_vol_regime"`, raw trial_id 50, phase 5. Genuine MNQ trial count now **47
of the raised 55-trial budget — 8 remaining.**
