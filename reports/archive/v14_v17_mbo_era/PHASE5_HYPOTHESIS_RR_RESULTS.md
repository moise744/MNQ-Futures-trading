# Phase 5 — Hypothesis RR Results: Decomposing the Monday Effect — Session Component SUPPORTED (dev block), Gap Component Not Material

**Result: mixed, as the decomposition itself anticipated.** Executed exactly as pre-registered in
`reports/PHASE5_HYPOTHESIS_RR_PREREGISTRATION.md`. Full console output and script:
`scripts/phase5_hypothesis_rr_monday_decomposition.py`. Identity check passed exactly: 205/205 days'
`gap_component + session_component` reproduced PP's own total return bit-for-bit.

## 1. Result, 2020–2023 development block (primary, pre-registered test)

| Component | n | mean | p (one-sided, positive) | Decision (frozen rule) |
|---|---|---|---|---|
| Weekend gap (Fri close → Sun Globex reopen) | 205 | −4.08 pt | 0.0392 | NOT SUPPORTED (wrong sign — negative, not positive) |
| **Monday session (reopen → Monday close)** | 205 | **+33.44 pt** | **0.0084** | **SUPPORTED** |

The Monday effect is **not** a weekend-gap phenomenon — the gap component is small, negative on this sample, and
even its own nominal p-value is for the *negative* tail (evaluated against the pre-registered positive-direction
rule, it fails outright, both on sign and on materiality). The entire effect is concentrated in the **Monday
trading-session itself** — a materially stronger, cleaner result (p=0.0084) than PP's own aggregate test
(p=0.0264), because subtracting out the small negative-gap noise sharpens the signal.

## 2. 2024 validation block (descriptive consistency check — already-used data, not a fresh OOS test)

| Component | n | mean | p |
|---|---|---|---|
| Weekend gap (2024) | 52 | +8.25 pt | 0.0230 |
| Monday session (2024) | 52 | +28.45 pt | 0.1470 |

**Explicitly disclosed, per the pre-registration's own framing**: this is *not* a fresh independent confirmation
— the 2024 validation block was already used once by Hypothesis QQ's own formal test. This decomposition simply
re-slices the same already-examined data. Two things are worth stating honestly: (1) the gap component's sign
flips between samples (−4.08 dev vs +8.25 validation) — consistent with it being a small, unstable, largely
noise-driven quantity, reinforcing the dev-block conclusion that it carries no real effect. (2) The session
component remains large and directionally consistent (+28.45pt, similar magnitude to the dev block's +33.44pt),
but does **not** independently clear α=0.05 on this already-once-used sample (p=0.147) — the same underlying
softness QQ's own aggregate test already showed (p=0.077).

## 3. Interpretation

**Statistical evidence, stated with its actual status**: on the 2020–2023 development block, under this
hypothesis's own pre-registered, frozen decision rule, the Monday-session component is genuinely SUPPORTED —
p=0.0084 is a real, clean result, the single strongest p-value of any trial this entire continuation (CC–RR).
**But this is not independent evidence from PP/QQ** — it is the same 205 (dev) / 52 (validation) Monday days,
re-expressed. The honest overall picture, combining all three trials (PP, QQ, RR) on this same underlying
pattern: a real, dev-block-significant, mechanism-sharpened finding (isolating the RTH-session-scale portion
specifically) that has **not yet cleared this project's own α=0.05 bar on genuinely fresh, previously-unseen
data** — QQ's own formal out-of-sample test came closest (p=0.077) and RR's re-slicing of that same block softens
slightly further (p=0.147) rather than strengthening, which is itself informative: it argues the *decomposition*
insight (gap vs. session) is more robust than the *exact magnitude* of the OOS significance gain.

**Why this matters strategically, beyond the statistics**: this is also, for the first time in this
continuation, a positive signal that is inherently **session/RTH-scale by construction** — directly aligned with
RESEARCH_RULES.md 0.23's intraday-deployment requirement for the MNQ track's eventual final strategy, unlike a
weekend-gap-driven effect which would require holding through a thin, hard-to-execute Sunday-evening window.

## 4. Disposition

**Not elevated to a validated Category B/C edge.** This is disclosed as this continuation's single most
promising Discovery-phase finding — directly analogous in spirit to how H_S's own marginal, honestly-caveated
status is communicated (real, material, mechanism-plausible, not yet cleanly independently significant) — and
is explicitly flagged to the owner rather than either quietly dropped or quietly promoted. Per RESEARCH_RULES.md 0.19,
this is now three logged trials deep on the same underlying pattern (PP, QQ, RR) — further iteration on this
exact theme without new data or a genuinely different angle would itself start to raise the same
degree-of-freedom concerns this project's own discipline exists to catch, and is a natural point to seek
explicit direction before continuing.

## 5. Variant budget

Trial logged: `hypothesis_id="H_RR_monday_effect_decomposition"`, trial_id 72, phase 5 (primary logged return
series: Monday-session component, dev block). Genuine MNQ trial count now **69 of 75, 6 remaining.**
