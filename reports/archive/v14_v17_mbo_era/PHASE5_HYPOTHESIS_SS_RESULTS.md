# Phase 5 — Hypothesis SS Results: Real (TIPS) Yield Changes vs. MNQ Forward Returns — NOT SUPPORTED (primary), notable 5-day secondary observation

**Result: NOT SUPPORTED** at the pre-registered primary (1-day) horizon. Executed exactly as pre-registered in
`reports/PHASE5_HYPOTHESIS_SS_PREREGISTRATION.md`. Script: `scripts/phase5_hypothesis_ss_real_yield.py`.

## 1. Result

| Horizon | n | r | p |
|---|---|---|---|
| **1d (primary)** | 958 | −0.0275 | 0.4392 |
| 5d (secondary) | 954 | −0.0731 | **0.0420** |
| 20d (secondary) | 939 | −0.0666 | 0.0824 |

**Decision, applied exactly per the frozen rule: NOT SUPPORTED** — the 1-day horizon, pre-specified as primary
precisely because the discount-rate mechanism was expected to act fast, shows no significant relationship
(p=0.44).

## 2. A notable pattern in the secondary horizons — handled carefully, not elevated on the same look

Contrary to this hypothesis's own stated expectation (a short, 1-day-dominant lag), the signal is actually
**stronger at 5 days** (r=−0.0731, p=0.042, correctly signed) than at 1 day, and still directionally present
though not quite significant at 20 days (p=0.082) — a "builds then fades" pattern across horizons, not a
monotonic decay the way this session's cross-asset lead-lag tests (MNQ or XAU/USD) typically show.

**This is explicitly not being reported as a validated finding on this same look**, for the same reason PP's own
unregistered Monday-effect observation wasn't: the pre-registered primary test failed on its own terms, and
promoting a secondary, non-gating horizon to "supported" after seeing the result would be exactly the post-hoc
reinterpretation RESEARCH_RULES.md 0.7/0.20 exist to prevent. Disclosed here as a Discovery-phase observation only.

## 3. Interpretation

**Established fact**: the discount-rate mechanism's own predicted short (1-day) horizon is not supported.
**Statistical evidence, stated honestly**: a nominally significant, correctly-signed relationship exists at 5
days in this sample, but it was not the pre-specified claim, and a single p=0.042 on a secondary horizon after
testing three horizons is exactly the kind of result that needs independent confirmation before being trusted —
this is a textbook case for RESEARCH_RULES.md 0.19/0.20's discipline, not an exception to it.

## 4. Disposition

**Hypothesis SS as pre-registered: closed, NOT SUPPORTED (RESEARCH_RULES.md 0.17 Category A).** A new candidate is
opened, not yet tested: "real-yield-change, 5-day horizon" specifically, to be tested fresh on the untouched
2024 validation block — see Hypothesis TT, following the same cherry-picking-avoidance precedent this session
already used for the Monday effect (PP→QQ) and MNQ's own Hypothesis T.

## 5. Variant budget

Trial logged: `hypothesis_id="H_SS_real_yield_vs_mnq"`, trial_id 73, phase 5. Genuine MNQ trial count now
**70 of 75, 5 remaining.**
