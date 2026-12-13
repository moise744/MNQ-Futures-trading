# MNQ Phase 7 — Hypothesis JJJ Intraday-Harvesting Investigation: SETTLED NEGATIVE — the Effect Does Not Translate to RTH-Only Execution

**Answer: no, JJJ's dollar-strength effect cannot be captured entirely during the MNQ trading day.** Once the
signal is properly lagged (using only information genuinely known before the session opens, removing the
overnight-carry ambiguity) and the response restricted to RTH-only (09:30–16:00 ET, zero overnight exposure),
the relationship essentially disappears on both the dev and validation blocks. Diagnostic, not logged against
the variant budget. Script: `scripts/phase7_hypothesis_jjj_intraday_translation.py`.

## 1. Construction

JJJ's original signal used TODAY's own dollar_change (only fully known at today's own close) to predict
TODAY's full-day MNQ return (prior close → today's close) — an inherently overnight-exposed construction, and
one with its own same-day timing ambiguity (similar to the caveat already disclosed for XAU/USD's H47). This
investigation tests a genuinely different, intraday-only translation: does **yesterday's already-fully-known**
dollar_change (available with certainty before today's session even opens) predict **today's RTH-only**
return (RTH open → RTH close)? This construction would require zero overnight exposure if it worked — enter
at RTH open, exit at RTH close, same day, resolving both the deployment-eligibility gap and the timing
ambiguity at once.

## 2. Result

| Block | n | r | p | Mean edge (pts) | vs. floor |
|---|---|---|---|---|---|
| Dev (2020-2023) | 994 | +0.0372 | 0.2350 | −5.79 | Short, wrong-signed |
| Validation (2024) | 250 | +0.0106 | 0.8500 | +7.63 | Clears, but not significant |

| | Original JJJ (full-day, overnight-exposed) | Intraday translation (RTH-only, lagged) |
|---|---|---|
| Dev correlation | r=−0.2991, p=0.0000 | r=+0.0372, p=0.2350 |
| Validation correlation | r=−0.1793, p=0.0060 | r=+0.0106, p=0.8500 |

**The effect collapses almost entirely** — from a strong, highly significant, consistently-signed relationship
to noise-level, wrong-signed-on-the-larger-sample correlations with no statistical support on either block.

## 3. Interpretation

This is a clean, decisive negative result, not an ambiguous one. It strongly suggests JJJ's edge is
concentrated in the **overnight** session (the period this test explicitly excludes — from today's RTH close
through tomorrow's RTH open) rather than genuinely expressing itself during RTH hours. This is mechanistically
plausible: currency markets trade continuously (including through the US overnight/Asian/European sessions),
so a same-day dollar move that becomes fully known only at the US close would have its fullest effect on
futures pricing overnight and into the next session's open — largely already reflected in price by the time
RTH trading begins, leaving little for an RTH-only execution to capture. This mirrors, for a different reason,
the same fundamental conclusion already reached for H_S: an edge whose own mechanism is not RTH-native cannot
simply be translated into an RTH-only execution by shifting the entry/exit times.

## 4. Disposition

**Settled negative, per this project's own standing discipline against manufacturing a same-day close that
destroys the thesis (RESEARCH_RULES.md 0.23).** JJJ's raw, overnight-exposed Stage 1 finding remains fully valid and
preserved — this result does not touch its own statistical standing (correlation, CPCV, cost-clearance all
unaffected). It does, however, close the specific question of whether JJJ can become the MNQ track's *final
deployed* strategy as currently understood: **it cannot, under 0.23's hard intraday-only requirement,
absent a different translation not yet identified.** This is an honest, disclosed limitation, not a discard —
JJJ remains this session's best-evidenced MNQ candidate, now with a clearly understood boundary on what it can
and cannot become.

## 5. Variant budget

Not logged against the variant budget — Phase 7 execution-layer diagnostic on an already-tested candidate,
matching the H_S precedent for its own analogous intraday-harvesting investigation.
