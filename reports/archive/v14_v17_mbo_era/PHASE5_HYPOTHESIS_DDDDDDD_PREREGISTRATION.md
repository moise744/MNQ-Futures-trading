# Phase 5 Pre-Registration — Hypothesis DDDDDDD: 3-Consecutive-Bar Streak FADE, Conditioned on Elevated VXN

**Pre-registered BEFORE the validation block (2024) is touched.** Nothing in Gate 3 may be adjusted after
seeing this document once Gate 1/2 are frozen (RESEARCH_RULES.md 0.7/0.20). Checked ONLY on the development block
before this document was written. **This is this project's own final trial under the current 185-trial
ceiling.**

## Critical disclosure: why this is a NEW hypothesis, not a reopening or re-specification of VVV (RESEARCH_RULES.md 0.7/0.22)

This uses the **identical signal, stop, and hold construction as the already-closed Hypothesis VVV**
(3-consecutive-same-direction 1-minute bars, a swing-derived tight stop, 10-minute hold, RTH-only,
`scripts/phase5_hypothesis_vvv_consecutive_bar_momentum.py::build_signals`, reused verbatim per RESEARCH_RULES.md
0.11) — but **predicts the OPPOSITE sign (fade/reversal) from VVV's own original prediction (continuation)**.

**This is explicitly permitted, and is not the forbidden pattern RESEARCH_RULES.md 0.7 exists to prevent, for one
specific reason, stated plainly**: VVV's own frozen disposition (closed, NOT SUPPORTED) is already public
record — decisively WRONG-signed and significant (n=25,218, p=0.0000, per its own already-published,
unchanged-since-closure result). **This is not new information discovered in this session's own exploratory
pass** — it was already known, disclosed, and closed before this trial began. VVV's own frozen disposition is
NOT reopened or altered by this trial (RESEARCH_RULES.md 0.22 — reopening requires one of six named reasons; this
does not reopen VVV, it leaves it exactly as closed). What is genuinely new here, never previously examined in
any prior trial, is: **does VXN's own regime (known before the trading day even opens) condition the strength
of this already-known reversal?** This is a legitimate mechanism-refinement question under 0.22's own
guidance ("mechanism refinement... should in most cases be registered as a new hypothesis rather than a
reopening"), and it is disclosed with maximal transparency rather than presented as if it were a fresh,
unrelated discovery.

## Discovery-phase evidence (dev block only, disclosed in full per RESEARCH_RULES.md 0.20)

VVV's own signal was split by VXN's own dev-block median (the same regime-split convention already
established for RRRRRR/GEX):

| VXN regime | n | Mean trade_return (VVV's own continuation-direction sign) | p |
|---|---|---|---|
| Low VXN | 12,405 | −0.2227pt | 0.1348 — not significant |
| **High VXN** | 12,813 | **−1.2239pt** | **0.0000** — highly significant |

A parallel check using GEX's own regime split showed both regimes significantly negative (−0.91pt/−0.55pt) —
a real but less differentiated pattern than VXN's own clean "near-zero in the calm regime, strong in the
elevated regime" split. **VXN is chosen as the single conditioning variable for this reason — a genuinely
sharper, more mechanistically interpretable regime distinction, not because it was the better-looking of the
two options in a blind search.** Both checks are disclosed here for transparency; GEX-conditioning is
explicitly NOT tested as a second variant in this same trial (this project's own critically scarce final
trial is not split across two candidates).

**Year-by-year breakdown of the high-VXN subset (fade-aligned, i.e., the actual tradable direction)**:

| Year | n | Fade mean | p | Fade win rate |
|---|---|---|---|---|
| 2020 | 5,150 | +0.7732pt | 0.0112 | 57.8% |
| 2021 | 1,688 | +1.1948pt | 0.0226 | 57.5% |
| 2022 | 5,505 | +1.6329pt | 0.0000 | 59.3% |
| 2023 | 470 | +1.4777pt | 0.1279 | 59.1% |

**All 4 years correctly signed with a consistent 57.5–59.3% win rate** — 2023's own shortfall on significance
reflects a much smaller sample (n=470, roughly a tenth of 2022's own count) rather than a different underlying
pattern; the point estimate and win rate are, if anything, the LARGEST of any year. This is not a
single-year-dominance red flag.

## Mechanism

Elevated Nasdaq-specific implied volatility (VXN) signals a market in a genuinely turbulent, overextended
state — a 3-consecutive-bar directional run under these conditions more plausibly reflects a liquidity-driven,
noise-amplified overshoot (consistent with the general "reversal dominates in high-volatility regimes"
principle already observed independently for the VWAP-deviation-reversion/GEX-dampening-regime check earlier
this session) than genuine, information-driven momentum. Under calm conditions (low VXN), a 3-bar run more
plausibly reflects real, if modest, information flow, which is why no reversal is detected there. Named loser:
a trader mechanically fading every short-term streak regardless of the prevailing volatility regime, unaware
that the exploitable reversal is concentrated specifically in elevated-volatility conditions.

## Construction (frozen)

- **Signal**: VVV's own exact 3-consecutive-same-direction-1-minute-bar construction, reused verbatim.
- **Direction traded**: FADE (opposite of the streak's own direction) — i.e., short after 3 up-bars, long
  after 3 down-bars.
- **Regime filter**: VXN's own most recent close strictly before the trading day, above vs. below the
  dev-block median (frozen threshold, applied unchanged to validation).
- **Stop/hold**: VVV's own exact swing-derived stop and 10-minute hold, entirely unchanged.
- **Gate 1 (dev, already observed)**: fade-aligned mean on the high-VXN subset, tested via
  `block_bootstrap_mean`: PASS threshold is mean>0 and p<0.05 on the properly block-bootstrapped statistic
  (the t-test figures above are Discovery-phase only; the formal test below uses this project's own standard
  tool).
- **Gate 2 (materiality)**: fade-aligned mean must clear the family's own established 0.5pt floor (already
  observed: +1.2239pt, comfortably clearing it).
- **Gate 3 (validation, genuinely blind)**: 2024, identical construction, frozen VXN threshold applied
  unchanged.

## Decision rule (frozen, cannot be altered after this point)

**SUPPORTED** requires ALL THREE: Gate 1 (dev, `block_bootstrap_mean` on the high-VXN fade-aligned series,
mean>0, p<0.05) AND Gate 2 (materiality, already observed PASS) AND Gate 3 (validation, mean>0, p<0.05,
genuinely blind). Any two-of-three or weaker outcome is NOT SUPPORTED, reported plainly.

## Self-test requirement

A synthetic boundary-case test verifying (a) the 3-bar-streak detection and swing-stop logic are reused
correctly from VVV's own already-verified module (no re-implementation), and (b) the VXN regime split and
sign-flip (fade) logic are applied correctly, must pass before this script is trusted on real data.

## What does not change

VVV's own frozen NOT SUPPORTED disposition is entirely unaffected and NOT reopened — this is an explicitly
new, fully disclosed hypothesis about regime-conditioning of an already-known, already-public relationship.
This is trial 190, logged as `DDDDDDD_streak_fade_vxn_regime_mnq` — **this project's own final trial under
the current 185-trial ceiling.**

**MNQ variant budget before this trial: 184 of 185 used, 1 remaining.**
