# Phase 5 — Hypothesis C Results: MNQ Opening-Range Breakout (US Cash-Equity Open)

**Result: NEGATIVE. H_C is falsified as specified.** Executed exactly as pre-registered in
`reports/PHASE5_HYPOTHESIS_C_PREREGISTRATION.md` — no definition, threshold, or decision rule was changed
after seeing output. Full console output and script: `scripts/phase5_hypothesis_c_test.py`.

## 1. What was tested

1,008 opening-range-breakout signals (30-minute range, 09:30–10:00 America/New_York; signal window
10:00–14:00 ET; one signal per day, whichever direction breaks first) on MNQ's continuous front-month
1-minute series, 2020–2023 development block only, out of 1,032 days with a usable opening range (97.7% of
candidate days produced a signal — the opening range is breached in one direction or the other on almost
every trading day, as expected for a 30-minute range against a full session). Forward markouts at 15/30/60/
120-minute horizons, tested against a same-window (10:00 ET reference) baseline.

## 2. Results

| Horizon | n | ORB mean (pts) | 95% CI | p | Baseline (pts) | Excess vs. baseline |
|---|---|---|---|---|---|---|
| 15m | 1008 | +0.86 | [−1.05, +2.79] | 0.373 | −0.72 | +1.58 |
| 30m | 1008 | −1.32 | [−4.06, +1.14] | 0.292 | +0.10 | −1.42 |
| 60m | 1008 | −0.72 | [−4.86, +2.93] | 0.685 | −2.27 | +1.55 |
| 120m | 1008 | +0.08 | [−6.30, +5.89] | 0.990 | +0.49 | −0.41 |

**No horizon is close to significant** (lowest p=0.292), and the excess over baseline has no consistent
direction — it alternates sign across the four horizons (+1.58, −1.42, +1.55, −0.41), which is exactly the
signature of noise fluctuating around zero, not a real, decaying, or building effect. This is a clean null,
not a near-miss, and not a case requiring the kind of careful multiple-testing caution Hypothesis B's
borderline result needed (no p-value here is anywhere near 0.05).

## 3. Why it failed, and what this means for the mechanism

**Why**: no evidence that a confirmed break of MNQ's first-30-minutes opening range is followed by
directional continuation over the next 15–120 minutes, beyond ordinary same-window drift, on the 2020–2023
development block.

**Does this invalidate the mechanism?** The specific implication tested — continuation following a 30-minute
opening-range break, evaluated 10:00–14:00 ET — is falsified on this data. The broader mechanistic claim
(information genuinely concentrates at the cash open, and some participants are slow to react to it) isn't
disproven in the abstract, but this project has now tested its most standard, textbook operationalization
and found nothing. Combined with the staleness-gate expectation stated in advance (§2 of the
pre-registration: this is one of the most well-known, heavily-traded intraday techniques that exists), a
clean null here is the expected outcome if the effect has already been arbitraged away at the level tested —
consistent with, not contradicting, the staleness-gate reasoning stated *before* this result was seen.

## 4. Disposition: closed

**H_C (opening-range breakout continuation) is closed** at this specification. Per the same discipline
applied to Hypotheses A and B: this clean, unambiguous null is not grounds to try a different range length,
a different signal window, or a different cutoff time — any such variation is a new, independently
motivated, separately pre-registered trial, not a response to this result.

**Tier 2's other item (Entry #37's reversed-momentum hint, candidate #138) and the new candidate #147
(short-horizon reversal, surfaced during Hypothesis B) both remain open and untouched by this result** —
neither has a sufficiently developed mechanism yet for pre-registration.

## 5. Variant budget

1 trial logged (`H_C_opening_range_breakout`, phase 5, "2020-2023 development block"). **Cumulative count:
5/45.**
