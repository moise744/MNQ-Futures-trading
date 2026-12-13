# MNQ Phase 5 — Hypothesis DDDD: 1-Minute New-Extreme-on-Weak-Volume Reversal ("Failed Breakout" Divergence)

**Status: pre-registered, frozen before any result is computed.**

## 1. Mechanism (RESEARCH_RULES.md 0.6), and why this is a genuinely new, blind hypothesis

**This is deliberately NOT a sign-flip of Hypothesis VVV, YYY, or CCCC.** All three found decisive,
significant wrong-signed results this session (VVV: 3-bar streaks reverse, not continue; YYY: dominant-wick
bars continue, not reverse; CCCC: volume-confirmed directional bars reverse, not continue). Per RESEARCH_RULES.md 0.7,
none of those reversed findings may be directly repackaged as a new "supported" claim using the same
already-seen signal and sign. **This trial uses a genuinely different signal, motivated independently, and its
own result is not yet known.**

Where CCCC tested "high volume on a directional bar" (found to reverse, not continue), this trial tests the
structural opposite condition entirely: a bar that reaches a **new short-term price extreme** (a new 20-minute
high or low) **without** volume support — a classic, distinct technical-analysis concept ("bearish/bullish
divergence": price extends to a new extreme, but participation, measured by volume, does not confirm it). This
is not merely CCCC's own qualifying bars with the direction flipped — it selects an entirely different,
non-overlapping population of bars (a rolling-extreme condition combined with **below**-average volume, versus
CCCC's simple directional-bar-with-**above**-average-volume condition, no extreme requirement at all). It is
also distinct from WWW/XXX (a statistical Bollinger-band extension, not a rolling price extreme) and from YYY
(single-bar wick geometry, not a multi-bar rolling extreme).

**Named loser (0.6)**: participants chasing a breakout to a new short-term price extreme without checking
whether genuine, broad participation (elevated volume) actually supports the new level — a classic "weak hands"
breakout, more likely to fail and revert than one accompanied by confirming volume.

**Staleness gate acknowledgment**: volume/price divergence at a new extreme is a well-known technical concept —
tested here with an appropriately low prior, same posture as this family's other technical-analysis-adjacent
trials.

## 2. Data and construction, fixed in advance

- **Universe**: MNQ continuous front-month, RTH only (09:30–16:00 ET), 1-minute bars — matching this session's
  established small-stop/1-minute family convention.
- **Rolling extreme (causal, 20-minute window, matching this family's own standard window size)**: a bar
  qualifies as a **new high** if its own `high` is the highest high of the trailing 20 bars (inclusive of
  itself); a **new low** if its own `low` is the lowest low of the trailing 20 bars.
- **Volume-divergence condition (a standard, round, non-tuned threshold — deliberately the mirror-opposite
  convention of CCCC's own 1.5× "confirming" threshold, not chosen after seeing CCCC's result)**: the bar's own
  volume must be **≤0.8×** its own causal trailing 20-minute average volume — genuinely below-average,
  "unconfirmed" participation.
- **Signal**: a new-high bar with volume ≤0.8× its trailing average (weak-volume breakout up), OR a new-low bar
  with volume ≤0.8× its trailing average (weak-volume breakdown).
- **Direction**: FADE — short on a weak-volume new high, long on a weak-volume new low (the "failed breakout"
  reading).
- **Entry**: at the OPEN of the bar immediately following the signal bar (avoiding same-bar lookahead) —
  matching this family's established convention.
- **Stop**: the signal bar's own extreme just made (its high if short, its low if long) — the level whose
  failure to hold would invalidate the reversal thesis; small, natural, mechanism-derived, same convention as
  the rest of this family.
- **Exit**: whichever comes first — the stop is hit, or 10 minutes have elapsed since entry (same disclosed,
  non-tuned holding horizon used throughout this family).
- **Gap guard (reused verbatim from Hypothesis BBBB/CCCC's own already-fixed construction)**: skip any signal
  where the entry price is already past the nominal stop level at entry time.
- **Bet construction**: genuinely sequential (non-overlapping) from the start, same-day only.
- **Split**: dev block 2020-2023, validation block 2024. The 2025 one-shot holdout remains permanently spent
  (Monday-RTH) and is not touched here.

## 3. Decision rule

Binary signal (qualifies or not), no threshold to freeze (both the 20-minute extreme window and the 0.8×
volume threshold are standard, round, non-tuned conventions fixed before any result is seen).

**Gate 1 (dev block)**: block-bootstrap mean of the qualifying (sequential) trade returns — must be POSITIVE
and p<0.05.

**Gate 2 (dev block)**: the same sequential mean, additionally required to clear this family's own **0.5-point**
materiality floor.

**Gate 3 (validation block, 2024)**: same construction, tested fresh on 2024 — mean must be POSITIVE and
p<0.05.

SUPPORTED only if all three gates pass.

## 4. Variant budget

MNQ trial, spending 1 of 9 remaining. MNQ track: 106/115 before this trial, 107/115 after.
