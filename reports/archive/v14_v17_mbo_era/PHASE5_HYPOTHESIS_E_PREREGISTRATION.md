# Phase 5 — Hypothesis E: Mechanism Development + Pre-Registration
## Reversed Momentum-Confirmation ("Overextension Fade") on MNQ

**Status: mechanism developed and stated below; pre-registration fixed BEFORE any result is computed.**
Candidate #138 (`PHASE1_ENTRYEXIT_NOTES.md` Entry #37, "New High With Consecutive Highs") was the single
most source-specific, targeted hint in the entire Phase 1 catalog: the author states "I have used it in
currencies and metals. The reverse might work really well in stocks and stock indices" — but gives **no
mechanism at all**, only personal trading experience. This document develops one independently for MNQ,
addressing specifically *why* the reversed version might work for stock indices and not the original's
markets, since a mechanism that doesn't explain the author's own instrument-class distinction isn't really
engaging with the hint that was given.

## 0. Honest recalibration before proceeding

The underlying idea — fade an "overbought"/overextended move after several consecutive same-direction closes
and a new high/low — is a common retail technical-trading concept (RSI-overbought-style fades, "3 up days in
a row" setups are widely published). This is **not** an obscure or uncrowded idea in the broader sense,
consistent with the recalibration already applied to Hypothesis D. What makes this candidate still worth
testing on its own terms is the *specific, checkable claim* the source made — that this fades better in
stock indices specifically, not commodities/currencies generally — which the mechanism below tries to
address directly, rather than just restating "fade extremes."

## 1. Mechanism (RESEARCH_RULES.md §0.6 — name the loser, addressing the source's own instrument-class claim)

Equity indices — MNQ/Nasdaq-100 in particular — are unusually heavily targeted by systematic trend-following
strategies (CTAs and retail systems alike commonly use momentum-confirmation signals structurally identical
to "new N-bar high plus consecutive same-direction closes" as their own entry trigger). **Named loser**: this
specific cohort of systematic trend-followers. When an extension event occurs (a new N-bar high with several
consecutive up-closes), a large, correlated, and mechanically similar population of systematic strategies is
likely to be entering or adding to long positions *at that same moment*, because they are watching for
approximately the same signal. This produces a temporarily crowded, one-sided positioning extreme
specifically *because* many participants react to the same confirmation pattern — not a generic "the market
went up a lot" story. Once the marginal buyer implied by this signal is exhausted, the position is fragile:
these systematic strategies typically carry comparatively tight, correlated risk controls, so a modest
reversal can trigger a cascade of stop-outs that accelerates the very reversal being tested. This mechanism
is specific to instruments with a large systematic/CTA following (equity indices being a canonical example),
distinguishing it from a generic "everything overbought fades" claim and directly engaging the source's own
stated instrument-class distinction.

## 2. Signal definition (fixed, not tuned)

- **Data**: daily bars, front-month continuous, roll-adjusted, 2020–2023 development block only — same
  pipeline as prior hypotheses.
- **Lookback N=10 trading days** (not preserved in this project's own Phase 1 extraction notes for the
  source's original value, so chosen independently rather than guessed at: shorter than Hypothesis A's
  N=20, deliberately, since this signal is paired with a short (3-day) consecutive-close condition and a
  correspondingly shorter high/low lookback is the more internally consistent choice — not fitted to any
  result).
- **Extension condition**: close(*t*) is a new 10-day high AND close(*t*) > close(*t-1*) > close(*t-2*)
  (three consecutive up-closes) → **fade signal: SHORT**. Symmetric: close(*t*) is a new 10-day low AND
  close(*t*) < close(*t-1*) < close(*t-2*) → **fade signal: LONG**.
- **Horizons**: 1, 5, 10, 20 trading days — identical to Hypothesis A, for comparability.

## 3. Baseline this must beat

Same-style unconditional baseline as Hypothesis B: mean forward *h*-day return across every day in the
2020–2023 window (constant long exposure, representing generic drift). The fade arm's signed markout must
exceed this, not merely be positive in isolation. **Note on design**: the fade arm and the (untested)
original momentum-following arm are exact mirror images by construction (flipping the fade signal's side
reproduces the momentum arm exactly) — testing both separately would be redundant, since one is fully
determined by the other. Only the fade arm is tested; if it is significantly positive, that is simultaneously
evidence against both "no effect" and "momentum continuation," so nothing is lost by testing one direction.

## 4. Significance testing

`block_bootstrap_mean`, block size = 10 trading days (same convention as Hypotheses A/B/D). Two-sided test,
α = 0.05.

## 5. Decision rule, fixed in advance

**H_E (overextension fade) is supported if:**
1. Statistically significant (α=0.05) at **2 or more of the 4** horizons, in the fade direction.
2. Exceeds the unconditional baseline drift at those horizons.
3. **Economic materiality**: excess over baseline ≥ **2.0 MNQ points** — the same floor used throughout
   this project's Phase 5 hypotheses.

If not met, **H_E is falsified at this specification** — closed, not queued for a different N, a different
consecutive-close count, or a different horizon set after seeing results.

## 6. Variant budget

1 trial. Logged via `engine.variant_budget.log_trial`, bringing the cumulative count to 7/45 once run.
