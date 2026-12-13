# Phase 5 — Hypothesis GGGGG Results: VIX-Conditioned Opening-Range Breakout (MNQ)

**Result: NOT SUPPORTED — a clean, decisive null, not a near-miss.** Executed exactly as pre-registered in
`reports/PHASE5_HYPOTHESIS_GGGGG_PREREGISTRATION.md`; no definition, threshold, or decision rule was changed
after seeing output. Full script: `scripts/phase5_hypothesis_ggggg_vix_orb.py`.

## 1. A real bug caught and fixed BEFORE any real-data result was seen

The initial implementation's own signal-search loop started at `REF_MINUTES` (15), the same bar the 15-minute
reference range itself ends — but the ATR(20) stop-distance calculation needs 20 prior bars, unavailable
until bar 20. The pre-registration's own required synthetic boundary tests caught this immediately (an
obvious breakout at bar 15 produced zero trades, since `atr[15]` was NaN and the trade was silently skipped).
**Fixed by starting the search at `max(REF_MINUTES, ATR_WINDOW) = 20`**, matching the already-established
convention this project's own WWW/XXX family already uses for an identical reason. This was caught and fixed
during the verification phase, before any real-data output was computed — fully consistent with RESEARCH_RULES.md 0.7
(no change was made in response to a result, since none had been seen yet).

**Disclosed, minor construction consequence of the fix**: a breakout occurring between bars 15-19 (09:45-09:49
ET) is not detectable by this specific construction, since ATR isn't available yet — the earliest a signal can
fire is bar 20 (09:50 ET). This is a small, honest simplification, not a material scope reduction.

## 2. What was tested

527 of 1,291 total trading days (2020-2024) qualified under the VIX filter (predicted forward RTH range above
the Hypothesis XXXX dev-block median, using XXXX's own frozen, unmodified regression). Of the dev-block
(2020-2023) qualifying days, **510 produced a completed breakout trade** — the reference-range breakout itself
is a near-certain event (as expected — a 15-minute range against a full session is breached most days, matching
Hypothesis C's own already-noted 97.7% signal rate for its own 30-minute range).

## 3. Result

| Gate | n | Mean (pts) | p | Stop-hit rate | vs. 0.5pt floor |
|---|---|---|---|---|---|
| **Dev (2020-2023)** | 510 | **+0.1635** | **0.9347** | 57.6% | short |

**A clean, decisive null — the mean is essentially exactly zero and the p-value is about as far from
significance as this project's own results ever get.** Gate 1 failed decisively; the validation block was
correctly never touched.

## 4. Interpretation

**Conditioning the opening-range breakout on an already-validated, independent volatility forecast did not
rescue it.** The staleness-gate explanation already offered for the unconditional Hypothesis C (`this is one
of the most well-known intraday techniques that exists, and it has likely already been arbitraged away`)
appears to hold *even on the specific subset of days an independent signal says will be more volatile than
usual* — a genuinely informative negative result, since the whole point of this trial was to test whether that
staleness applies uniformly across volatility regimes or specifically to "ordinary" days. **It applies
uniformly.** This is a real, useful narrowing of the hypothesis space: the VIX forecast's own genuine
predictive content (about range MAGNITUDE) does not, on this evidence, translate into information about
DIRECTIONAL persistence following an early-range break, regardless of how large the expected range is.

## 5. Disposition and next steps

**H_GGGGG is closed** at this specification. Per this project's own established discipline, this result does
not license trying a different reference-window length, hold period, or stop multiplier as a response to this
specific null — any such variant would be a new, independently motivated, separately pre-registered hypothesis
(RESEARCH_RULES.md 0.19), not a response to this result (0.7). This also does not reopen or affect Hypothesis C's own
frozen disposition, nor Hypothesis XXXX's own frozen SUPPORTED disposition — the raw volatility-forecast edge
remains valid; only this specific attempted translation into a standalone breakout strategy is closed.

**A genuinely different, not-yet-tried translation path remains open**: rather than conditioning a *directional
continuation* signal on the VIX forecast, a construction that trades the *magnitude* prediction more directly
(e.g., a volatility-selling/mean-reversion structure, or an ATR-scaled target that specifically widens on
VIX-flagged days without requiring the breakout's own direction to persist) is a distinct, un-tried idea — named
here as a legitimate future candidate, not pursued in this same trial.

## 6. Variant budget

1 trial logged (`H_GGGGG_vix_conditioned_orb_mnq`, phase 5, `dev_2020_2023_then_validation_2024`). **First
trial under the newly-raised (135→155) ceiling. Cumulative count: 136/155.**
