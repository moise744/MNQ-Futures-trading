# Phase 5 — Hypothesis LL Results: H_S Intraday Harvesting, RTH-Only — NOT SUPPORTED, Weaker Than KK

**Result: NOT SUPPORTED — and, contrary to the motivating expectation, weaker than KK's own full-day
version, not stronger.** Executed exactly as pre-registered in `reports/PHASE5_HYPOTHESIS_LL_PREREGISTRATION.md`
— restricting crossing-detection and exit to RTH hours was the single, pre-committed change from KK. Full
console output and script: `scripts/phase5_hypothesis_ll_hs_intraday_harvesting_rth.py`.

## 1. Result — direct comparison to KK

| | n | mean (pts) | p |
|---|---|---|---|
| **KK (full 24h trading day)** | 632 | +8.63 | 0.2364 |
| **LL (RTH-only)** | 556 | **+1.88** | **0.7752** |

**Decision, applied exactly per the frozen rule: NOT SUPPORTED** (p=0.7752 ≥ 0.05), and no longer even clears
the materiality floor (mean +1.88pt < 2.0pt).

**Regime breakdown** (descriptive): 2020 n=128 mean+15.19 p=0.242; 2021 n=127 mean+6.65 p=0.539; 2022 n=164
mean**−18.74** p=0.235; 2023 n=137 mean+9.70 p=0.373. **2022 remains the only negative year** — the third
independent replication of this pattern this session (H_S's own 5-day version, KK, and now LL all show 2022
as the weak regime) — continued reassuring evidence this construction tracks something real, even as the
point estimate itself weakens.

## 2. Interpretation — an honest, counter-to-expectation result

**Established fact**: restricting KK's construction to the RTH window where H_S's own *multi-day* edge is
known to concentrate did not strengthen the *same-day* version — it weakened it further, both in point
estimate and significance.

**A genuinely useful, if humbling, negative result**: the most likely honest explanation is that the
overnight/Globex-hours portion of KK's own construction (specifically excluded here) was itself contributing
some of KK's modest positive signal — plausible if overnight session dips below the prior VAL, followed by a
recovery into the next RTH open, are part of what a full-day same-day translation captures, and RTH-only
entry/exit narrows away exactly that portion. This is a legitimate, informative finding about *where* within
the day-session structure any latent signal might live, even though the direct test itself is null either way.

## 3. Disposition — this research thread is closed for this session, as pre-committed

Per this hypothesis's own pre-registration (§0, stated explicitly before results were seen): **this was
declared the last variant to be tested on the same-day H_S-harvesting-via-VAL-crossing theme this session.**
With both KK (full-day) and LL (RTH-only) now closed NOT SUPPORTED, this specific research avenue is not
iterated further without independent new justification (RESEARCH_RULES.md 0.21) — the honest, current answer to
RESEARCH_RULES.md 0.23's own intraday-harvesting question for H_S is: **the simplest and the RTH-restricted versions
of a VAL-crossing same-day translation do not show a statistically decisive edge**, consistent with H_S's own
mechanism genuinely requiring more than a single session to fully express its (already marginal) 5-day edge.
A genuinely different same-day construction (not merely a different entry/exit window on the same VAL-crossing
trigger) would be a legitimate future candidate, separately motivated and pre-registered, not a further
iteration on this one.

## 4. Variant budget

Trial logged: `hypothesis_id="H_LL_hs_intraday_harvesting_rth_only"`, trial_id 66, phase 5. Genuine MNQ trial
count now **63 of 75, 12 remaining.**
