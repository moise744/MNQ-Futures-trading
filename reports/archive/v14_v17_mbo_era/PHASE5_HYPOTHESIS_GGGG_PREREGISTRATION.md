# MNQ Phase 5 — Hypothesis GGGG: Lunch-Hour (12:00–13:00 ET) Thrust-Bar Continuation

**Status: pre-registered, frozen before any result is computed.**

## 1. Mechanism (RESEARCH_RULES.md 0.6), and why this is a genuinely new hypothesis, not a reopening

**Reuses Hypothesis SSS's own signal construction exactly (1-minute volatility-expansion "thrust bar,"
NOT_SUPPORTED, an essentially exact-zero null across the full RTH session: r=+0.0001, p=0.9970, n=3,349) —
but restricts the qualifying window specifically to the lunch-hour session segment (12:00–13:00 ET).** This is
a legitimate new hypothesis variant under RESEARCH_RULES.md 0.19 (a session restriction is explicitly named as a new
variant, not a free re-interpretation), and is well-motivated independently of SSS's own null result, not
chosen to rescue it: SSS's own full-session test pooled thrust bars from the open (highest liquidity, most
routine range expansion), the lunch trough (thinnest liquidity), and the close (elevated liquidity again) all
together — an exact-zero pooled result is consistent with a real effect existing in one specific liquidity
regime being diluted by two others showing nothing, exactly the kind of regime-pooling artifact this project's
own CPCV/year-breakdown diagnostics (this session, for XXX/YYY/EEEE) have repeatedly shown can mask a real,
localized effect.

**Named loser (0.6)**: during MNQ's own lowest-liquidity intraday window (the US lunch hour, well-documented
across equity index futures generally), an unusually large 1-minute range expansion is a much rarer event than
during the open or close — precisely because most participants are inactive, a genuine range-expansion bar in
this window is more likely to reflect real, information-driven order flow (an actual news-driven or
large-participant move) rather than routine noise, and should be more likely to persist than an equivalent
thrust bar during a busy, noise-dominated period. This is the opposite framing from a busy-session thrust bar,
where routine noise is the more likely explanation for an equivalent range expansion.

**Staleness gate acknowledgment**: "thin lunch-hour liquidity behaves differently" is a well-known
practitioner concept — tested here with an appropriately low prior, and specifically as a session-conditioning
follow-up to SSS's own already-closed, unconditional null, not a fresh popularity-motivated claim.

## 2. Data and construction, fixed in advance

- **Universe**: MNQ continuous front-month, RTH only, restricted specifically to the **12:00–13:00 ET** window
  — matching this family's own conventions otherwise.
- **Signal (mirrors SSS's own actual two-stage construction precisely)**: causal 20-bar trailing average range;
  a candidate trade is built for every bar within the lunch-hour window with a valid trailing average and a
  non-zero direction (sequential exclusion applied across all such candidates, exactly as SSS's own script
  applies it across all full-session bars); the top-decile range-ratio threshold is then computed from the
  lunch-hour candidate pool itself and applied as a filter only at test time — the same two-stage
  build-then-filter structure SSS's own script uses, restricted here to the lunch-hour candidate population
  rather than the full session.
- **Direction (reused verbatim from SSS)**: CONTINUATION — the sign of the qualifying bar's own `close - open`.
- **Entry**: at the OPEN of the bar immediately following the signal bar — matching SSS's own convention.
- **Stop**: the signal bar's own opposite extreme — matching SSS's own convention.
- **Exit**: whichever comes first — the stop is hit, or 10 minutes have elapsed since entry (unchanged from
  SSS).
- **Gap guard (reused verbatim from Hypothesis BBBB/CCCC/DDDD/EEEE/FFFF's own already-fixed construction)**:
  skip any signal where the entry price is already past the nominal stop level at entry time.
- **Bet construction**: genuinely sequential (non-overlapping) from the start, same-day only.
- **Split**: dev block 2020-2023, validation block 2024. The 2025 one-shot holdout remains permanently spent
  (Monday-RTH) and is not touched here.

## 3. Decision rule

Binary signal (qualifies or not), no threshold to freeze (the top-decile range convention is reused verbatim
from SSS's own already-frozen specification).

**Gate 1 (dev block)**: block-bootstrap mean of the qualifying (sequential) trade returns — must be POSITIVE
and p<0.05.

**Gate 2 (dev block)**: the same sequential mean, additionally required to clear this family's own **0.5-point**
materiality floor.

**Gate 3 (validation block, 2024)**: same construction, tested fresh on 2024 — mean must be POSITIVE and
p<0.05.

SUPPORTED only if all three gates pass. **Expected sample size is much smaller than SSS's own full-session
n=3,349** — the lunch-hour window is a small fraction of the RTH session, and this is disclosed here as an
honest expectation, not treated as a problem to be worked around if the resulting sample is thin.

## 4. Variant budget

MNQ trial, spending 1 of 6 remaining. MNQ track: 109/115 before this trial, 110/115 after.
