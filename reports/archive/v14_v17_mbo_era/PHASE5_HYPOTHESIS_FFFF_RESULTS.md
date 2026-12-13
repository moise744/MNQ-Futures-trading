# MNQ Phase 5 — Hypothesis FFFF Results: NOT SUPPORTED — Weak, Wrong-Signed, But Not Significant

**Result: NOT SUPPORTED — the mean is negative (opposite of the predicted reversal direction) but not
statistically significant.** Executed exactly as pre-registered in
`reports/PHASE5_HYPOTHESIS_FFFF_PREREGISTRATION.md`. Script:
`scripts/phase5_hypothesis_ffff_opening_bar_reversal.py`.

## 1. Result

Dev block (2020-2023), one signal per trading day:

| Metric | Value |
|---|---|
| Qualifying trades | 998 (essentially one per trading day, as expected by construction) |
| Gate (mean, predicted POSITIVE) | **mean=−0.1275 pts, p=0.8240** |
| Stop-hit rate | 87.8% |
| Up-faded-short / down-faded-long split | 548 / 450 |

**Gate 1: FAILS** — wrong-signed but not remotely significant (p=0.824), a genuine null rather than a decisive
reversal. **Gate 2: FAILS**, far short of the 0.5pt materiality floor. Per the pre-registration, both dev gates
are required; the validation block was correctly not touched.

## 2. Interpretation

**A clean, uninformative null in either direction.** Unlike VVV/YYY/CCCC's own decisive, highly significant
wrong-signed findings, FFFF's own negative point estimate carries no statistical weight (p=0.824 is
indistinguishable from pure noise at this sample size). The RTH opening-bar's own directional move does not
appear to reliably predict either continuation or reversion over the following 10 minutes, at least via this
specific construction (fade, 10-minute hold, bar-derived stop). The 87.8% stop-hit rate is, as with several
other trials in this family, likely a significant contributor: the opening bar's own extreme is often a very
tight level relative to ordinary early-session volatility, so most faded trades are cut quickly regardless of
any underlying directional tendency.

**This is the first trial in the small-stop/1-minute family with a once-per-day cadence** (every prior trial
fired potentially many times per session) — a structurally different signal type, now closed with a clean
null, distinct from every other result in this family (real-but-marginal, decisively wrong-signed, or
correctly-signed-but-weak).

## 3. Disposition

Closed, NOT SUPPORTED. A clean null — not chased with a different hold time, stop construction, or entry timing
in the same trial.

## 4. Variant budget

MNQ trial, spending 1 of 7 remaining. **MNQ track: 109 of 115 used, 6 remaining.**
