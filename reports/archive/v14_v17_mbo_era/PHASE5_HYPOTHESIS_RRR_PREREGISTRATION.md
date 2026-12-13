# MNQ Phase 5 — Hypothesis RRR: Combined Rates-Channel Composite (Breakeven + Real Yield, Continuous, Not Binary) — Final Trial This Cycle

**Status: pre-registered, frozen before any result is computed. This spends the MNQ track's last remaining
variant-budget trial (1 of 1) — deliberately, not reflexively, per the owner's own explicit continuation
instruction weighed against this project's own discipline against manufacturing a trial merely to keep moving.**

## 1. Why this specific final trial (RESEARCH_RULES.md 0.6/0.7/0.19 — this is a new hypothesis, not a reopening)

This session's rates/discount-rate-channel family now has five members (FFF, GGG, HHH, OOO, PPP) — every one
correctly-signed-or-economically-plausible on its own terms, none independently significant. **HHH already
tested combining two of these signals** (breakeven agreement + real-yield agreement, a binary AND filter) and
found the *combination itself* was NOT SUPPORTED — but for a specific, diagnosed reason: the strongest
dev-block result of the whole family (Sharpe +0.2717) came at the cost of starving the validation sample to
n=14 (`PHASE6_HYPOTHESIS_HHH_RESULTS.md`), an uninformative test, not a genuine falsification of "does
combining these signals help." **This trial tests a genuinely different combination method**, specifically
designed to solve that diagnosed power problem: a **continuous, z-scored composite** (average of the two
signals' own standardized values) rather than a binary agreement filter — every day gets a combined score, no
day is dropped for "disagreement," preserving the full sample the way HHH's AND filter did not. This is not a
reopening of HHH (RESEARCH_RULES.md 0.22) — it is a new hypothesis using a different, disclosed statistical method to
test the same underlying mechanism family, exactly the kind of "genuinely new angle, not a re-slice" this
project's own discipline requires before spending a scarce final trial on an already-explored theme.

## 2. Mechanism (RESEARCH_RULES.md 0.6 — name the loser)

Both component signals share the same underlying discount-rate mechanism (systematic strategies and analysts
slow to fully reprice long-duration growth-stock valuations for a same-day shift in the rates backdrop) but
capture genuinely different information: **FFF's breakeven change** (DGS10 − DFII10, nominal minus real yield)
captures shifting inflation expectations; **GGG's real-yield change** (DFII10 alone) captures the discount rate
directly, independent of inflation expectations. A composite that captures "the rates backdrop turned
supportive/unsupportive on multiple dimensions at once" is a distinct, falsifiable claim from either component
alone — supported only if the *combination* adds genuine information beyond what either signal showed
individually (both already NOT SUPPORTED on their own).

## 3. Data and construction, fixed in advance

- **Component signals**: `breakeven_change` = (DGS10 − DFII10).diff() [same as FFF]; `real_yield_bullish` =
  −(DFII10.diff()) [FFF's own GGG component, sign-flipped so that, like breakeven_change, a MORE POSITIVE value
  is bullish for MNQ, matching each component's own already-established individual direction: FFF found
  breakeven_change UP → MNQ UP (r=+0.20 dev); GGG found dfii10_change UP → MNQ DOWN (r=−0.17 dev), i.e.
  −dfii10_change UP → MNQ UP — both components are sign-aligned to "higher = more bullish" before combining].
- **Composite**: on the dev block, z-score each component (mean/std computed on the dev block only, frozen),
  then `composite = zscore(breakeven_change) + zscore(real_yield_bullish)`. This is computed **fresh** on the
  full (not magnitude-thresholded) daily series — every trading day gets a composite score.
- **Extreme-subset threshold**: top-quartile of the composite score on the **dev block only**, frozen before
  validation is touched.
- **Direction**: long MNQ (unconditional) on qualifying (top-quartile composite) days — predicted POSITIVE
  correlation between the composite score and next-day MNQ return.
- **No-lookahead / timing**: identical 1-day-forward convention already used throughout this session's daily
  macro-signal family (signal known by end of day T, predicts day T+1's return) — both DGS10 and DFII10 are
  end-of-day published series, consistent with FFF/GGG's own already-used convention.
- **Bet construction**: Gate 2 computed on a genuinely SEQUENTIAL (non-overlapping) trade sample from the
  start, matching this session's own established best practice (JJJ/H47 correction lesson).
- **Split**: dev block 2020-2023 (z-score parameters AND the extreme threshold both frozen here), validation
  block 2024 (z-scored using the frozen dev-block mean/std, not re-fit). **The 2025 one-shot holdout remains
  permanently spent** (Monday-RTH) and is not touched here.

## 4. Decision rule

**Gate 1 (dev block)**: block-bootstrap correlation(composite, next-day MNQ return) on the qualifying subset —
must be POSITIVE and p<0.05.

**Gate 2 (dev block)**: sequential mean edge on the same qualifying trades, against the 2.0pt materiality
floor.

**Gate 3 (validation block, 2024)**: same frozen z-score parameters and threshold, tested fresh on 2024.

SUPPORTED only if all three gates pass.

## 5. Variant budget

MNQ trial, spending the last 1 of 1 remaining. MNQ track: 94/95 before this trial, **95/95 after — the
declared budget is now fully exhausted.** Per RESEARCH_RULES.md's own standing discipline, any further new MNQ Phase 5
hypothesis after this one requires the owner's own explicit decision to raise the ceiling again, exactly as
happened four times already this cycle (v17.3/17.4/17.6/17.7).
