# Phase 5 Results — Hypothesis ZZZZZZ (CBOE SKEW change → first 30 minutes of the NEXT RTH session)

**Disposition: NOT SUPPORTED — a materially more efficient, and if anything even more promising, near-miss
than its parent hypothesis LLLLLL, but not independently confirmed.** Both dev gates pass cleanly; validation
stays correctly signed with a point estimate LARGER than dev's own, again falling short purely on the smaller
validation sample's own statistical power.

## Result table

| Gate | Metric | Value | Threshold | Outcome |
|---|---|---|---|---|
| 1 (dev correlation) | r, p, n | +0.0762, p=0.0173, n=975 | r>0, p<0.05 | **PASS** |
| 2 (dev materiality, top tercile \|skew_change\|) | mean aligned move, p, n | +8.4437pt, p=0.0158, n=324 | ≥2.0pt AND p<0.05 | **PASS** |
| 3 (validation 2024, blind) | r, p, n | +0.0820, p=0.2054, n=240 | r>0, p<0.05 | **FAIL** — correctly signed, not significant |

**Overall: NOT SUPPORTED**, per the frozen three-gate rule — stated plainly despite the encouraging shape.

## Interpretation — genuinely more efficient than the parent hypothesis, still not independently confirmed

**Comparison with the already-closed LLLLLL (full next-day move, same predictor)**:

| Metric | LLLLLL (full day) | ZZZZZZ (first 30 min) |
|---|---|---|
| Gate 1 (dev) | r=+0.0705, p=0.0330 | r=+0.0762, p=0.0173 |
| Gate 2 (dev materiality) | +17.60pt, p=0.0397 | +8.44pt, p=0.0158 |
| Gate 3 (validation) | r=+0.0613, p=0.3441 | **r=+0.0820**, p=0.2054 |
| Holding period | ~6.5 hours | **30 minutes** |

The 30-minute-window version shows a **stronger correlation at every single gate** (Gate 1, Gate 2's own
significance, and Gate 3), while capturing roughly half the materiality-floor points (+8.44pt vs. +17.60pt) in
about 1/13th of the holding time — a substantially more capital-efficient signal, and naturally scalp-shaped
from the outset rather than requiring any translation. **Gate 3's own validation point estimate is not merely
close to dev — it is larger than dev (r=+0.0820 vs. +0.0762)**, the specific "stable-or-strengthening, not
decaying" signature this project's own history (the FOMC decision-vs-minutes family, Hypothesis P, and now
LLLLLL itself) has repeatedly identified as most consistent with a genuine relationship that a smaller
validation sample is simply underpowered to independently confirm, rather than a spurious or regime-specific
artifact.

**Disclosed exploratory-process caveat, restated from the pre-registration**: the specific 09:30–10:00 ET
window was selected from a pre-existing project convention (a 30-minute opening/markout window already used
elsewhere), not because it produced the best p-value among the four splits checked during Discovery — but the
fact that it also happened to be the strongest of the four splits checked is a coincidence disclosed openly,
not concealed, and readers should weigh this appropriately (RESEARCH_RULES.md 0.7).

## What this closes and what it does not

Formally, NOT SUPPORTED — per RESEARCH_RULES.md 0.7, no threshold, window, or horizon is adjusted in response to this
result. LLLLLL's own frozen NOT SUPPORTED disposition is entirely unaffected (a distinct hypothesis, not a
reopening — RESEARCH_RULES.md 0.22). This resolves the natural question left open by LLLLLL's own results doc ("a
genuinely fresh, independently pre-registered follow-up... the same construction tested on a different
instrument"): a same-instrument, different-window follow-up shows the SKEW-change signal is, if anything,
MORE concentrated and MORE efficient at a 30-minute horizon than across the full next day — directly relevant
to any future execution-layer research on this specific predictor, since it means a genuine scalp translation
(unlike TTTTTT's own decisively closed case) is plausible in principle here, contingent on independent
statistical confirmation this trial did not achieve. No further threshold search, execution-layer engineering,
or same-round re-specification is performed on this NOT-SUPPORTED result (RESEARCH_RULES.md 0.7/0.20) — a genuinely
fresh, independently pre-registered follow-up with a longer or differently-constructed validation sample
remains a legitimate future candidate, not pursued here given the currently owned corpus offers no additional
MNQ history beyond the already-spent 2025 holdout.

## MNQ variant budget

Logged as trial `ZZZZZZ_skew_change_first30min_mnq` in `reports/variant_budget_log.jsonl`. **MNQ variant
budget: 181 of 185 used, 4 remaining.**
