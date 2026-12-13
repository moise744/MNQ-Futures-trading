# OHLC-Based Technical Edge Discovery Program — MNQ Phase A, Third Screen: Rejection ("Pin Bar") Candle Structure

**RESEARCH_RULES.md v19.2, Part I §25 Phase A (candle structure, generalized rather than named-pattern-library, per
Part I §3). Discovery-phase screen — NOT a pre-registered hypothesis, no variant budget consumed.** Genuinely
distinct construction from both prior screens: a single bar's own intrabar geometry (wick/body proportions of
its own range), not a rolling statistic over several bars.

## Mechanism, named loser (Part II §II.6)

A rejection candle — a long wick with a small body — is a plausible signature of a failed aggressive push:
price moved sharply in one direction intrabar, then was pushed back before the close. Traders who entered in
the wick's own direction (chasing the intrabar extreme) are underwater and a structurally forced/slow
counterparty once the bar closes against them. Tests whether the market genuinely continues in the rejection's
own implied direction (their being wrong keeps being exploited) — does not assume it; a genuine null (the wick
was noise, not information) is an equally valid outcome, per Part I §11.

## Construction

`scripts/mnq_phaseA_rejection_candle_evidence_gathering.py`. RTH-only, pure OHLC. A bar qualifies as a
"bullish rejection" when its lower-wick proportion of total range ≥0.6 and its body proportion ≤0.3 (mirror
image for "bearish rejection," long upper wick). Forward 5/10/15-minute return signed onto the rejection's own
implied direction (positive = the market moved the way the wick implied). Dev 2020-2022, validation 2023-2025
— same split used throughout Phase A so far. 49,584 bullish and 45,071 bearish rejection bars identified
across the full 2020-2025 window (roughly 8% of all RTH bars each).

## Result — a genuinely clean null, both blocks

| Block | Horizon | n | mean signed ret | Lean | p |
|---|---|---|---|---|---|
| Dev (2020-2022) | 5m | 47,776 | +0.000001 | confirms | 0.9147 |
| Dev (2020-2022) | 10m | 47,776 | -0.000015 | contradicts | 0.1227 |
| Dev (2020-2022) | 15m | 47,776 | -0.000008 | contradicts | 0.5300 |
| Val (2023-2025) | 5m | 46,879 | +0.000003 | confirms | 0.6753 |
| Val (2023-2025) | 10m | 46,879 | -0.000005 | contradicts | 0.5640 |
| Val (2023-2025) | 15m | 46,879 | +0.000001 | confirms | 0.9273 |

**Unlike either of the first two Phase A screens, this candidate shows no significant result in the
development block at any horizon** — the closest is 10m (p=0.12), and even that does not carry through to
validation, where the sign flips back to "confirms." Every cell in both blocks is well short of significance,
and the point estimates themselves are near zero and inconsistently signed across horizons within each block.

## Classification (Part I §23)

**NULL.** This is a materially cleaner, more decisive negative result than either prior screen — there is no
development-block signal to even be skeptical about; the candidate simply shows no detectable relationship at
this specific threshold definition (0.6 wick / 0.3 body) across three forward horizons, on a large sample
(~48,000 rejection bars per block). Not escalated, not re-tested with a different wick/body threshold in this
same session (Part II §II.7/§15's anti-data-mining discipline) — a threshold-sensitivity retest, if pursued,
would need to be pre-specified as its own genuinely new candidate, not a rescue attempt.

## What this adds to the emerging picture

Three genuinely distinct Phase A constructions now tested. The first two (extreme-move z-score, streak-length
persistence) each showed real development-block reversal significance that did not survive validation. This
third (rejection-candle geometry) shows no development-block signal at all — a different failure shape again,
and a useful contrast: it demonstrates the split-sample discipline is not manufacturing nulls out of every
candidate reflexively — when a genuine dev-block effect exists (screens 1 and 2), it is detected and reported;
when one does not (screen 3), that shows up too, as a clean null rather than a marginal one.

## Next steps

- This specific threshold definition (0.6/0.3) is closed for now.
- Continue Phase A with a genuinely distinct remaining candidate: range compression/expansion (e.g., a
  narrow-range bar or sequence followed by a directional break), or move to market structure (Phase B) if
  Phase A's own remaining candidate list is judged sufficiently sampled after this round.
