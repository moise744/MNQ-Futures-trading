# MNQ Phase 5 — Hypothesis CCCC: 1-Minute Volume-Confirmed Directional-Bar Momentum

**Status: pre-registered, frozen before any result is computed.**

## 1. Mechanism (RESEARCH_RULES.md 0.6), and why this is a genuinely new hypothesis

**The first use of MNQ's own real exchange volume in this session's small-stop/1-minute family.** Every prior
trial in this family (SSS, TTT, UUU's own order-flow excepted, VVV, WWW, XXX, YYY, ZZZ, AAAA, BBBB) is a
price-geometry or price-level construction; none has used the bar's own traded volume as a signal input.
Unlike XAU/USD's Dukascopy feed (0.3 — feed-specific, indicative, explicitly not consolidated market volume),
**MNQ's 1-minute volume is genuine, exchange-published CME volume** — a materially stronger evidentiary basis
for a volume-based claim than this project would ever assert for the XAU/USD track.

**This is also a genuinely different hypothesis from Hypothesis SSS** (range-expansion "thrust bar" momentum,
already NOT SUPPORTED, essentially exact-zero null) — SSS used the bar's own **range** relative to a trailing
average; this trial uses the bar's own **volume** relative to a trailing average, a different observable
entirely (a large-range bar can occur on thin volume, and a large-volume bar can occur within a small range —
these are not redundant measurements of the same underlying phenomenon). It is also distinct from the
already-closed Discovery-phase `VOLUME_SPIKE_IMPACT_PERSISTENCE_EVIDENCE_GATHERING.md` (tested a raw volume
spike alone, ≥5x trailing average, at 5/15/30/60-minute horizons, with no directional-bar requirement, no
entry/stop construction, and no dev/validation gating — a different, cruder construction, closed null at the
Discovery stage only).

**Named loser (0.6)**: participants trading against a directional 1-minute move that is accompanied by
unusually heavy volume — elevated volume on a directional bar is classic evidence of genuine, broad
participation (not a single thin print), consistent with informed or aggressively-building order flow that is
more likely to persist briefly than a similarly-directional move on ordinary or below-average volume. The
counterparty is whoever fades a heavy-volume directional bar assuming exhaustion, when the volume signature
instead indicates the opposite (participation, not climax).

**Staleness gate acknowledgment**: "volume confirms the move" is a well-known technical-analysis heuristic —
tested here with an appropriately low prior, but with a materially stronger data-quality basis than a purely
popularity-motivated claim, since MNQ's own volume is genuine consolidated exchange volume, not an indicative
proxy.

## 2. Data and construction, fixed in advance

- **Universe**: MNQ continuous front-month, RTH only (09:30–16:00 ET), 1-minute bars — matching this session's
  established small-stop/1-minute family convention.
- **Volume-confirmation measure**: causal 20-period (20-minute) trailing average volume, computed fresh each
  day (resets at session start, no cross-day carryover — matching this family's own established convention).
- **Signal**: a bar qualifies if its own volume is **≥1.5×** its own trailing 20-minute average volume AND the
  bar has a clear direction (`close != open`). This 1.5× multiplier is a standard, round, non-tuned convention
  (the same order of magnitude as, though deliberately smaller and less extreme than, the already-closed
  Discovery-phase volume-spike check's own 5× threshold — chosen here specifically to capture "confirming"
  volume rather than an extreme, rare spike, a genuinely different construction target, not a weaker retest of
  the same idea).
- **Direction**: CONTINUATION — long if the bar closed above its own open, short if it closed below (the
  "volume confirms the move" reading).
- **Entry**: at the OPEN of the bar immediately following the signal bar (avoiding same-bar lookahead) —
  matching this family's established convention.
- **Stop**: the signal bar's own OPPOSITE extreme (its low if long, its high if short) — small, natural,
  mechanism-derived, same convention as the rest of this family.
- **Exit**: whichever comes first — the stop is hit, or 10 minutes have elapsed since entry (same disclosed,
  non-tuned holding horizon used throughout this family).
- **Gap guard (reused verbatim from Hypothesis BBBB's own already-fixed construction)**: if the entry price is
  already past the nominal stop level at entry time (an adverse one-tick gap between the signal bar and the
  entry bar's own open), the signal is skipped rather than taken with a malformed stop — the same fix already
  applied and verified in BBBB.
- **Bet construction**: genuinely sequential (non-overlapping) from the start, same-day only.
- **Split**: dev block 2020-2023, validation block 2024. The 2025 one-shot holdout remains permanently spent
  (Monday-RTH) and is not touched here.

## 3. Decision rule

Binary signal (qualifies or not), no threshold to freeze (the 1.5× volume-confirmation multiplier is a
standard, round, non-tuned convention, fixed before any result is seen).

**Gate 1 (dev block)**: block-bootstrap mean of the qualifying (sequential) trade returns — must be POSITIVE
and p<0.05.

**Gate 2 (dev block)**: the same sequential mean, additionally required to clear this family's own **0.5-point**
materiality floor.

**Gate 3 (validation block, 2024)**: same construction, tested fresh on 2024 — mean must be POSITIVE and
p<0.05.

SUPPORTED only if all three gates pass.

## 4. Variant budget

MNQ trial, spending 1 of 10 remaining (under the newly-raised 115-trial ceiling). MNQ track: 105/115 before
this trial, 106/115 after.
