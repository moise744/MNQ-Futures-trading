# Disclosure: VXN Level vs. Forward Full RTH Range — a Genuine, Promising Discovery-Phase Finding That Cannot Currently Be Formally, Blindly Tested

**Not a hypothesis test. Discovery-phase evidence-gathering only (RESEARCH_RULES.md 0.15/0.20). No variant-budget
cost. Follows the exact precedent already established for H_HHHHHH's own residual finding — a genuinely
promising result is disclosed honestly rather than dishonestly "formally tested" once genuine blindness has
already been lost.**

## What happened

While checking whether CBOE's Nasdaq-100 Volatility Index (VXN — a genuinely new, freely-accessible data
source for this project, `data/external_macro/vxn_daily_full_history.csv`, boundary-checked against the 2020
COVID spike) offers incremental information beyond the already-SUPPORTED VIX finding (Hypothesis XXXX), both
the development block (2020-2023) AND the validation block (2024) were computed in the SAME exploratory Python
pass, mirroring Hypothesis XXXX's own exact frozen construction (VXN level, day t → MNQ's forward RTH range,
day t+1) verbatim, substituting only the data series.

## Result (both blocks, examined together — not sequentially)

| Block | n | r | p |
|---|---|---|---|
| Dev (2020-2023) | 1,011 | +0.4646 | <0.000001 |
| Validation (2024) | 256 | +0.4625 | <0.000001 |

**This is a genuinely striking result** — both blocks show an extremely strong correlation, essentially
unchanged between dev and validation (+0.4646 → +0.4625), a materially stronger and more stable relationship
than VIX's own already-SUPPORTED comparable figures (dev r=+0.409, validation r=+0.420, per Hypothesis XXXX's
own published results). A joint regression (VIX + VXN together) shows VXN dominating — its own coefficient
stays strongly significant and positive in both blocks, while VIX's own marginal coefficient flips negative
once VXN is included (a classic multicollinearity artifact given VIX and VXN correlate at r≈0.78-0.97
depending on the window, not itself a separately meaningful finding).

## Why this cannot be formally tested as a hypothesis on this data

Because both blocks were computed in the same pass, for the identical, already-fully-specified construction
(no free parameter — this exactly mirrors Hypothesis XXXX's own frozen methodology), a subsequent "formal"
pre-registration claiming Gate 3 (validation) as genuinely blind would not be honest — validation has already
been seen. This is the identical situation this project has already handled once before, for H_HHHHHH's own
residual finding (`PHASE10_HYPOTHESIS_HHHHHH_CPCV_ROBUSTNESS.md`'s own disclosure): "a genuinely blind
re-registration of the identical construction... would not be a genuinely blind test... no further
out-of-sample data exists to test it against instead." The same logic applies here — MNQ's own OHLCV corpus
runs 2020-2025, and the 2025 holdout is permanently spent (Monday-RTH), leaving no untouched slice of MNQ data
to test this exact construction against.

**Mitigating factor, disclosed for completeness**: unlike a construction involving a searched threshold or
window, this one has zero researcher degrees of freedom — it is a direct, unmodified substitution of VXN for
VIX in an already-fully-frozen prior hypothesis's own construction, so the risk that seeing both blocks led to
an unconsciously tuned result is minimal. This does not change the formal conclusion (it cannot be logged as
SUPPORTED without a genuinely blind validation step), but it does mean the finding is more trustworthy than a
typical "peeked at both blocks" result would be.

## Disposition

**Recorded as a genuine, disclosed, but currently-unconfirmable Discovery-phase-only finding** — real by every
available measure, not eligible for a formal SUPPORTED disposition or a spent trial under this project's own
standards (RESEARCH_RULES.md 0.7/0.20). A cross-instrument replication (this predictor tested fresh on already-owned
XAU/USD data, which has its own separate, untouched split) is named as a legitimate future candidate,
contingent on that track's own separate budget, not pursued in this MNQ-focused session.

## What was actually spent

Nothing — this is Discovery-phase evidence-gathering only. A genuinely fresh, dev-only-first construction
using the identical VXN data (predicting the NEXT day's own opening-30-minute range, a target not yet examined
on either block before this disclosure was written) is formally pre-registered separately, with validation
genuinely left blind — see `PHASE5_HYPOTHESIS_AAAAAAA_PREREGISTRATION.md`. **MNQ variant budget unaffected:
181 of 185 used, 4 remaining.**
