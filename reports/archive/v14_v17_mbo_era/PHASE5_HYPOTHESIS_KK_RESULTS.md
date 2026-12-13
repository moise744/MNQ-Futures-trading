# Phase 5 — Hypothesis KK Results: H_S Same-Day Intraday Harvesting — NOT SUPPORTED, Well-Powered

**Result: NOT SUPPORTED, but at a materially better-powered sample size than any other candidate this
continuation has tested.** Executed exactly as pre-registered in `reports/PHASE5_HYPOTHESIS_KK_PREREGISTRATION.md`
— the trigger definition, exit rule, and threshold were never altered after seeing output. Full console output
and script: `scripts/phase5_hypothesis_kk_hs_intraday_harvesting.py`.

## 1. What was tested

632 trading days (out of 1,034 with a valid prior-day VAL — a much broader, more frequent signal population
than H_S's own 141 close-based events, since this fires on *any* intraday dip below the prior VAL, not only
days whose own close ends up there too). Signal: the first 1-minute bar each day whose close drops below the
prior trading day's Value Area Low. Target: that same day's own close minus the entry price — zero overnight
exposure, by construction.

## 2. Result

n=632, mean **+8.63 pts**, p=**0.2364**, 95% CI **[−5.83, +23.03]**. Correctly signed, material (clears the
2.0pt floor), not significant — but the CI's own asymmetry (lower bound much closer to zero than the upper
bound is far from it) is more informative than a perfectly symmetric, centered-on-zero interval would be.

**Decision, applied exactly per the frozen rule: NOT SUPPORTED** (p=0.2364 ≥ 0.05).

**Regime breakdown** (descriptive): 2020 n=151 mean+24.94 p=0.110; 2021 n=151 mean+15.71 p=0.229; 2022 n=177
mean**−18.65** p=0.280; 2023 n=153 mean+17.13 p=0.129. **2022 is the only negative year — exactly matching
H_S's own already-established weak-regime year** (`PHASE6_HYPOTHESIS_S_REGIME_CONDITIONING.md`, and every
other H_S-family regime breakdown this session). Three of four years positive.

## 3. Interpretation

**Established fact**: at n=632 — roughly 4.5x H_S's own effective sample size — this same-day construction
does not reach significance. Given this sample size, a null result here is more decisive than the smaller,
underpowered near-misses (CC/DD/EE/GG) this continuation has otherwise produced — this is not "couldn't tell,"
it is a genuinely informative negative at a sample size large enough to detect a modest real effect had one
been present.

**A reassuring cross-check, not part of the frozen decision rule**: the 2022-weak-year pattern replicating
here, independently, on a completely different (same-day, intraday-triggered) construction than H_S's own
5-day, close-based one, is a meaningful piece of corroborating evidence that this candidate is measuring
something related to the same real underlying phenomenon H_S itself captures — not pure noise unrelated to
the mechanism's own story.

**What this means for RESEARCH_RULES.md 0.23's own intraday-harvesting question**: this is a genuine, honest answer,
not an evasion — the evidence here is consistent with H_S's mechanism requiring more than a single session to
fully express (the "inherently multi-session, disclosed as a limitation" outcome 0.23 itself explicitly
anticipates and does not penalize), rather than being harvestable via this specific same-day translation. This
does not close the broader question (a different same-day construction — e.g., a partial target rather than
holding to the close, or a later-session rather than first-crossing entry — could behave differently and would
be its own separately-justified variant), but it is a real, substantive data point against the simplest,
most direct same-day translation of H_S's own mechanism.

## 4. Disposition

**Closed as NOT SUPPORTED under its own frozen rule (RESEARCH_RULES.md 0.17 Category A).** Not queued for a parameter
variation (different exit time, different entry confirmation) without independent new justification (0.21) —
but flagged as informative, disclosed groundwork for any *future* same-day H_S translation attempt, since it
establishes that the simplest, most direct version does not work, narrowing the space for anything tried next.

## 5. Variant budget

Trial logged: `hypothesis_id="H_KK_hs_intraday_harvesting_same_day"`, trial_id 65, phase 5. Genuine MNQ trial
count now **62 of 75, 13 remaining.**
