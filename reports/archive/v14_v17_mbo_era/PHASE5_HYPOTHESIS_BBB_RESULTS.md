# Phase 5 — Hypothesis BBB Results: First-Trading-Day-of-Month RTH Effect — NOT SUPPORTED

**Result: NOT SUPPORTED — the RTH-decomposition insight does not generalize to turn-of-month.** Script:
`scripts/phase5_hypothesis_bbb_month_start_rth.py`.

## 1. Result

n=58 (of 60 expected — 2 dropped for thin RTH sessions), mean=+12.49pt (clears materiality), **p=0.5552** — not
significant, wide CI [−29.66, +51.63]. Regime breakdown flips sign across years (2020 +52.89, 2021 −41.02, 2022
+18.90, 2023 +48.77, 2024 −16.09) — the same instability signature OO's own daily-close test already showed.

## 2. Interpretation — an important negative methodological result, not just another null

The Monday-RTH thread's own central insight was that decomposing a pooled daily return into pre-market and RTH
components could reveal a real effect a coarser, non-decomposed test misses. **This hypothesis tested whether
that same technique reveals a hidden effect in OO's own turn-of-month candidate — it does not.** The RTH
component's own result (p=0.56) is, if anything, weaker than OO's original 4-day-window result (p=0.39). This
is genuinely useful to know: the RTH-decomposition technique is not a general-purpose trick that reveals a
signal in any calendar candidate — it worked for Monday because Monday's own pre-market/gap component was
specifically diluting a real RTH signal (confirmed directly, RR/UU); turn-of-month shows no comparable
structure. OO's own original null is corroborated, not undermined, by this more granular re-examination.

## 3. Disposition

**Closed as NOT SUPPORTED (RESEARCH_RULES.md 0.17 Category A).** Confirms turn-of-month has no real signal at either the
coarse (OO) or fine (BBB) resolution tested. No further granularity variants planned for this candidate.

## 4. Variant budget

Trial logged: `hypothesis_id="H_BBB_month_start_rth_effect"`, trial_id 82, phase 5. Genuine MNQ trial count now
**79 of 85, 6 remaining.**
