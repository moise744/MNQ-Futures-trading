# MNQ — Phase 5 — Hypothesis OOOO Results

**Date:** 2026-08-23
**Status:** CLOSED — NOT SUPPORTED, wrong-signed, not significant.

---

## 1. Construction (unchanged from pre-registration)

Efficiency-ratio (Kaufman-style, net displacement / sum of absolute bar-to-bar differences, 20-bar rolling
window) extension reversion — a genuinely fresh entry signal, not a refinement of the Bollinger-touch
construction. Signal = first crossing above the dev-frozen 90th-percentile threshold; predicted reversion
against the run's own net-displacement direction; bar-based stop (signal bar's own opposite extreme); 10-
minute hold. Full frozen pre-registration: `reports/PHASE5_HYPOTHESIS_OOOO_PREREGISTRATION.md`, unmodified.

## 2. Result

- **Frozen threshold**: 90th-percentile efficiency ratio = 0.4611 (dev block).
- **n = 6,508 qualifying sequential trades** — a smaller sample than the Bollinger-touch family's own ~14,149
  (a rarer signal, as expected for a 90th-percentile multi-bar-path condition vs. a simple band touch).
- **Gate 1 (dev, statistical)**: mean = **−0.1563** points, **p = 0.1940** — **wrong-signed** (predicted
  positive/reversion; found a negative, i.e. continuation-leaning, lean) and not significant. **FAIL.**
- **Gate 2 (dev, materiality)**: not reached in any meaningful sense given Gate 1's own wrong sign. **FAIL.**
- **Stop-hit rate: 88.2%** — far higher than the Bollinger-touch family's own ~41.6% stop-hit rate, indicating
  the bar-based (non-ATR) stop used here is very frequently and quickly triggered — the reversion thesis, to
  the extent it exists at all for this signal, is rarely given room to play out before the tight bar-extreme
  stop is hit.
- **Gate 3 (validation)**: not reached — Gate 1 failed, so per the frozen pre-registration the 2024 validation
  block was correctly never touched.

## 3. Decision

**NOT SUPPORTED.** Wrong-signed and not significant — a clean, decisive result, not a near-miss. Efficiency-
ratio extremes at this construction do not predict reversion on MNQ's 1-minute data; if anything, the point
estimate leans (weakly, not significantly) toward continuation.

**Interpretation, not chased further this round (RESEARCH_RULES.md 0.7)**: two honest, undecided explanations are
available, neither tested here. First, the very high stop-hit rate (88.2%) suggests the bar-based stop used
in this hypothesis may simply be too tight for this specific signal's own natural volatility at the moment of
triggering — a wider, ATR-scaled stop is a legitimate, structurally distinct follow-up (mirroring this
project's own established WWW→XXX precedent), not tested in this same trial. Second, and more fundamentally,
the efficiency-ratio measure may simply not identify a genuinely different or more informative "extension"
population than the Bollinger-band construction already does — the two measures, while conceptually distinct,
could still be correlated enough in practice that this result is broadly consistent with, rather than
independent new evidence against, the general reversion theme (the Bollinger-touch signal's own real, if
narrow, edge does not automatically transfer to every alternative extension measure).

**MNQ variant budget: 118 of 135 used, 17 remaining.**
