# Phase 5 — Hypothesis V Results: Pre/Post-FOMC Volatility Regime on MNQ — SUPPORTED, DESCRIPTIVE ONLY

**Result: SUPPORTED, decisively — descriptive only, no Category B/C.** Executed exactly as pre-registered in
`reports/PHASE5_HYPOTHESIS_V_PREREGISTRATION.md` — no definition, threshold, or decision rule was changed
after seeing output. Full console output and script: `scripts/phase5_hypothesis_v_fomc_vol_regime.py`. First
new MNQ hypothesis tested under the v17.3-raised, owner-explicitly-authorized 55-trial budget.

## 1. What was tested

Difference-in-differences: (post-14:00-ET-minus-pre-14:00-ET realized volatility on FOMC statement days) vs.
(the same construction on ordinary non-FOMC weekdays), 2020–2023 development block. All 31 of 31 verified
FOMC dates (the same, already-confirmed calendar used by the closed Hypothesis F) had valid pre/post windows.
Reuses XAU/USD Hypothesis H12's own proven construction — this project's single strongest statistical result
across either track — applied to MNQ for the first time.

## 2. Result

**Diff-in-diff = +0.000778, 95% CI = [+0.000507, +0.001124], p = 0.0000.** Mean post-pre volatility change on
FOMC days (+0.000793) is roughly **50× larger** than on ordinary weekdays (+0.000016) — a decisive, cleanly
significant compression-then-expansion pattern around the scheduled 14:00 ET FOMC statement, matching the
predicted direction exactly.

**Decision, applied exactly per the frozen rule: SUPPORTED, DESCRIPTIVE ONLY** (RESEARCH_RULES.md 0.17 — no Category
A/B/C classification applies; a volatility-regime fact is not itself a directional trading edge, and this
project does not currently own MNQ options data to monetize a volatility-only view, exactly as stated upfront
in the pre-registration).

## 3. DSR note

MNQ's own DSR checking is performed via periodic aggregate batch analysis (`reports/
PHASE5_AGGREGATE_DSR_ANALYSIS.md`), not inline per-trial the way the XAU/USD track's newer scripts do — this
trial's logged series (`diff_fomc`, the FOMC-day post-minus-pre volatility differences) will be incorporated
into the next such batch run. **The same caveat already established for XAU/USD's own H12 and H30 applies here
in advance, disclosed now rather than only if and when a future DSR run surfaces it**: this is a
volatility-difference statistic, not a return series — any Sharpe/DSR computed on it is not comparable to a
genuine strategy-return trial's Sharpe, and should not be read as evidence this is (or is not) a validated,
multiple-testing-corrected tradeable edge. It is not a tradeable edge at all, for the more basic reason already
stated in §2: no options data exists to monetize it.

## 4. Interpretation

This is a clean, mechanistically well-motivated finding, not a surprising one: MNQ, as a real-time-priced
Nasdaq-100 derivative, is if anything more directly and immediately sensitive to Fed policy repricing than gold
is — the same "participants withdraw ahead of a known information event, then rapidly reprice once it
resolves" mechanism that produced XAU/USD's single strongest result (H12) and generalized cleanly to a second
event type there (NFP, H30) now shows up decisively on this track's own primary instrument as well. This
closes a genuine gap in MNQ's own research history: Hypothesis F tested FOMC *drift* (falsified) but no MNQ
hypothesis had tested FOMC *volatility regime* specifically, despite it being this project's own
best-validated event-driven mechanism type on the sibling track.

## 5. Disposition

**Closed as supported, descriptive only (RESEARCH_RULES.md 0.17, not classified A/B/C)** — same category as XAU/USD's
H12 and H30. Not eligible for deployment. A future MNQ options-data acquisition (per RESEARCH_RULES.md 0.18's
stop-and-report protocol) would be required before this could be re-evaluated as a genuine tradeable volatility
edge — not pursued or proposed here.

## 6. Variant budget

Trial logged: `hypothesis_id="H_V_fomc_vol_regime"`, raw trial_id 49, phase 5, fold "2020-2023 development
block". Per `config/project_config.yaml`'s reconciled accounting: genuine MNQ trial count now **46 of the
raised 55-trial budget — 9 remaining.**
