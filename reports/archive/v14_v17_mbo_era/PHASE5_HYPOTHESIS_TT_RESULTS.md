# Phase 5 — Hypothesis TT Results: Real Yield Change, 5-Day Horizon, 2024 Validation Block — NOT SUPPORTED, does not replicate

**Result: NOT SUPPORTED — and the sign flips.** Executed exactly as pre-registered in
`reports/PHASE5_HYPOTHESIS_TT_PREREGISTRATION.md`. Script: `scripts/phase5_hypothesis_tt_real_yield_5d_2024.py`.

## 1. Result

| | n | r | p |
|---|---|---|---|
| SS (2020–2023 dev, 5d secondary observation) | 954 | −0.0731 | 0.0420 |
| **TT (2024 validation, 5d, frozen test)** | 233 | **+0.0376** | **0.6624** |

**Decision, applied exactly per the frozen rule: NOT SUPPORTED.** Unlike this session's Monday-effect thread
(PP→QQ, which replicated directionally and grew in magnitude on the validation block), this candidate's sign
**flips entirely** on genuinely fresh data — the opposite outcome from a real, underpowered-on-one-sample effect.

## 2. Interpretation

**Established fact**: SS's own secondary 5-day observation (r=−0.0731, p=0.042 on the dev block) does not
replicate — the out-of-sample point estimate is not just smaller, it is oppositely signed. This is a clean,
decisive "does not hold up" result, consistent with this project's own long-standing pattern (documented at
length in the original Template A roster) that own-price-action/macro-literature-motivated daily correlational
candidates for MNQ tend not to survive out-of-sample testing, even when a specific sub-horizon looks promising in
development data. A useful, disciplined contrast with the Monday-effect thread: testing the honest secondary
observation properly is exactly how this kind of pattern gets separated from noise — sometimes it replicates
(Monday effect), sometimes it doesn't (this one), and the only way to know is to actually run the check rather
than either dismissing or trusting the in-sample number.

## 3. Disposition

**Closed as NOT SUPPORTED (RESEARCH_RULES.md 0.17 Category A).** Hypothesis SS's own primary claim (1-day, discount-rate
mechanism) and this secondary 5-day thread are both now closed. Not pursued further absent new evidence (0.21).

## 4. Variant budget

Trial logged: `hypothesis_id="H_TT_real_yield_5d_2024_validation"`, trial_id 74, phase 5. Genuine MNQ trial count
now **71 of 75, 4 remaining.**
