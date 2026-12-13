# MNQ Phase 5 — Hypothesis KKK Results: NOT SUPPORTED — Gold and MNQ Are Positively Correlated, Not Inversely

**Result: NOT SUPPORTED — a clean, decisive falsification of the stated direction.** Gold's own return and
MNQ's same-day return are significantly **positively** correlated (r=+0.1399, p=0.0000), the opposite of the
classic "gold as risk-off/safe-haven barometer, inverse to risk assets" narrative this hypothesis was built
on. Executed exactly as pre-registered in `reports/PHASE5_HYPOTHESIS_KKK_PREREGISTRATION.md`. Script:
`scripts/phase5_hypothesis_kkk_gold_risk_appetite_mnq.py`.

## 1. Result

Dev block (2020-2023), n=1,242:

| Metric | Value |
|---|---|
| Correlation | r=+0.1399 (predicted: negative) |
| p-value | 0.0000 |
| Mean edge (as predicted, −sign(gold_return) direction) | −17.67 pts (wrong-signed) |
| vs. 2.0pt floor | Short |

**Gate 1 (dev correlation, predicted negative): FAIL — wrong sign, not lack of significance.** Gate 2 also
fails as a direct consequence. Per the pre-registration, the validation block was correctly never touched.

## 2. Interpretation

This is not a weak or ambiguous result — the relationship is strong and highly significant, just pointing the
opposite direction from the classic narrative. A plausible explanation: during 2020-2023, both gold and
growth-heavy equities (Nasdaq-100) may have been dominated by a **shared real-yield channel** — falling real
yields support both gold (lower opportunity cost of holding a non-yielding asset) and long-duration growth
stocks (lower discount rate on future cash flows) simultaneously, producing positive co-movement rather than
the inverse "flight to safety" rotation the classic narrative assumes. This would connect KKK's own finding to
the rates-channel family already tested this session (FFF/GGG/HHH) — a genuinely interesting link, offered as
a plausible explanation, not proven here.

## 3. Disposition

Closed, not chased with a different specification (e.g., testing the positive-sign direction instead) per
RESEARCH_RULES.md 0.7's discipline against re-specifying after seeing a result — the pre-registration froze a specific,
stated, falsifiable prediction, and it was falsified cleanly. A future hypothesis testing the OPPOSITE,
positive-sign story explicitly (grounded in the shared-real-yield-channel explanation above, not just "the
other sign of KKK") would be a genuinely new, distinctly-motivated candidate, not a retry of this one.

## 4. Variant budget

MNQ trial, spending 1 of 8 remaining. **MNQ track: 88 of 95 used, 7 remaining.**

## 5. CORRECTION NOTE (added 2026-08-14, does not change the disposition above)

This trial's own mean-edge/Gate-2 figure used the same "pooled, every-qualifying-day-independent" P&L
construction later found to silently assume overlapping positions (`reports/MNQ_HYPOTHESIS_JJJ_CRITICAL_
SEQUENTIAL_BACKTEST_CORRECTION.md`). KKK's own signal fires on 99.9% of dev-block days — essentially every
single day, the most severe overlap risk of any candidate tested this session. **This does not change KKK's
own NOT SUPPORTED disposition** — Gate 1 already failed decisively on sign (positive instead of the predicted
negative), and the construction bug cannot turn a wrong-signed result into a correctly-signed one. Flagged
here for completeness, per this project's own standing correction-disclosure discipline.
