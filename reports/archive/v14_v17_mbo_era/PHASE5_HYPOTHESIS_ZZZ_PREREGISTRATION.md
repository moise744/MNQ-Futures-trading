# MNQ Phase 5 — Hypothesis ZZZ: 1-Minute Strong-Body ("Marubozu-Style") Bar Continuation

**Status: pre-registered, frozen before any result is computed.**

## 1. Mechanism (RESEARCH_RULES.md 0.6), and why this is a genuinely new, blind hypothesis

**This is deliberately NOT a sign-flip of Hypothesis VVV or Hypothesis YYY.** Both of those trials found
decisive, statistically significant wrong-signed results this session (VVV: 3-consecutive-bar streaks predict
reversion, not the predicted continuation; YYY: dominant-wick "rejection" bars predict continuation, not the
predicted reversal). Per RESEARCH_RULES.md 0.7's explicit discipline, neither of those reversed findings may be
directly acted on or re-packaged as a new "supported" claim using the same already-seen signal and sign. **This
trial instead uses a genuinely different signal, selecting a structurally different, complementary subset of
bars, motivated independently and pre-registered blind — its own result is not yet known.**

Where YYY selected bars with a **dominant wick** (a large, rejected excursion beyond the bar's own body — most
of the bar's range is wick, not body), this trial selects the structural opposite: bars with a **dominant body**
and minimal wick on either side (a "strong directional" or "marubozu-style" bar — price moved decisively in one
direction essentially uncontested for the full minute, with no meaningful pushback before the close). These are
disjoint bar populations by construction (a bar cannot simultaneously have both a dominant wick and a dominant
body), so this is not a re-test of YYY's own signal under a different name.

**Named loser (0.6)**: participants on the opposite side of a bar that closes with almost no opposing wick —
i.e., a full minute during which the losing side was unable to generate enough counter-pressure to move price
back before the bar closed — are under-informed or too slow to react within that window. The absence of any
meaningful rejection (unlike YYY's own bars) is read as evidence of one-sided, still-unfolding order flow likely
to persist briefly into the following minutes before slower participants catch up and begin providing genuine
two-sided resistance.

**Staleness gate acknowledgment**: "marubozu" / strong-body candles are, like hammers and shooting stars, a
well-known retail candlestick category — tested here with an appropriately low prior, same posture as YYY's own
acknowledgment.

## 2. Data and construction, fixed in advance

- **Universe**: MNQ continuous front-month, RTH only (09:30–16:00 ET), 1-minute bars — matching this session's
  established small-stop/1-minute family convention.
- **Per-bar geometry**: `range = high - low`, `body = |close - open|`.
- **Signal**: a bar qualifies as a **strong-directional bar** if `body >= 0.8 * range` AND `range > 0` — a
  round, standard "marubozu-style" convention (combined wicks no more than 20% of the bar's own range), not
  selected by testing alternative thresholds.
- **Direction**: CONTINUATION — long if the bar closed above its own open (`close > open`), short if it closed
  below (`close < open`).
- **Entry**: at the OPEN of the bar immediately following the signal bar (avoiding same-bar lookahead) —
  matching this family's established convention.
- **Stop**: the signal bar's own OPPOSITE extreme (its low if long, its high if short) — a small, natural,
  mechanism-derived stop, same convention as SSS/WWW/XXX/YYY.
- **Exit**: whichever comes first — the stop is hit, or 10 minutes have elapsed since entry (same disclosed,
  non-tuned holding horizon used throughout this family).
- **Bet construction**: genuinely sequential (non-overlapping) from the start, same-day only.
- **Split**: dev block 2020-2023, validation block 2024. The 2025 one-shot holdout remains permanently spent
  (Monday-RTH) and is not touched here.

## 3. Decision rule

Binary signal (qualifies or not), no threshold to freeze (the 0.8×range convention is a standard, round
choice, fixed before any result is seen).

**Gate 1 (dev block)**: block-bootstrap mean of the qualifying (sequential) trade returns — must be POSITIVE
and p<0.05.

**Gate 2 (dev block)**: the same sequential mean, additionally required to clear this family's own **0.5-point**
materiality floor.

**Gate 3 (validation block, 2024)**: same construction, tested fresh on 2024 — mean must be POSITIVE and
p<0.05.

SUPPORTED only if all three gates pass.

## 4. Variant budget

MNQ trial, spending 1 of 3 remaining. MNQ track: 102/105 before this trial, 103/105 after.
