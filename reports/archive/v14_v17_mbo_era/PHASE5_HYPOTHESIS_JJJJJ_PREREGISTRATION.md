# Phase 5 — Hypothesis JJJJJ Pre-Registration: Friday RTH Effect on MNQ

**Status: pre-registered, NOT YET TESTED. Written and frozen before any result is computed.** Per RESEARCH_RULES.md
0.7/0.20, nothing below may be changed after seeing output.

---

## 1. Mechanism and motivation

This project's own single validated intraday finding, Monday-RTH, was discovered by decomposing a broader
day-of-week pattern into pre-market vs. RTH components, isolated specifically to Monday
(`MONDAY_SESSION_EFFECT_CONSOLIDATED_STATUS.md`'s own PP→QQ→RR→UU discovery chain). Wednesday's own analogous
RTH effect was tested and found NOT SUPPORTED (Hypothesis XX). **Thursday and Friday RTH effects have never
been tested on MNQ** — confirmed via a full log search (no hypothesis title or description matches either
day specifically; only a Monday→Tuesday follow-through, DDD, exists for Tuesday, a materially different
construction — a lagged cross-day relationship, not a same-day RTH-session effect).

**Why Friday specifically, chosen over Thursday**: Friday has its own well-documented distinct character in
equity markets — pre-weekend position-squaring, reduced Friday-afternoon institutional participation, and
the natural "bookend" complement to Monday (start of week) and Wednesday (midweek, already tested) — completing
a natural early/mid/late-week comparison. This is a direct structural analogy to the already-validated
Monday-RTH construction, applied to a different, previously-untested day, not a re-litigation of anything
already closed.

## 2. Construction

**Identical to the already-validated Monday-RTH design** (`strategies/monday_rth_effect_mnq/STRATEGY_DETAILS.md`
§2), applied to Friday instead of Monday: for every Friday (New York calendar day) with a valid RTH session,
compute the RTH-session-only return: `rth_close - rth_open` (the RTH open at 09:30 ET, the RTH close at the
last bar before 16:00 ET). No stop, no entry filter — a raw, unconditional descriptive test of the RTH
component itself, matching this project's own established raw-edge-first sequencing (RESEARCH_RULES.md 0.2).

**Deliberate methodological improvement over Hypothesis XX's own precedent, disclosed explicitly**: XX tested
Wednesday on a single COMBINED 2020-2024 sample, with no separate dev/validation gates. This trial instead
uses this project's own standard, more rigorous two-gate dev(2020-2023)/validation(2024) split, matching the
convention used throughout the rest of this session — a genuine improvement in rigor, not a departure that
weakens it.

## 3. Gates and decision rule

- **Materiality floor**: 2.0pt (matching XX's/UU's own established convention for this specific RTH-component
  construction).
- **Gate 1 (dev, 2020-2023)**: mean RTH-component return > 2.0pt AND `block_bootstrap_mean` p<0.05.
- **Gate 2 (validation, 2024)**: same two conditions, tested only if Gate 1 passes.
- **Decision**: SUPPORTED only if both gates pass.

## 4. Verification plan before trusting any real-data result

Reuses the already-verified `build_corrected_trading_date` and RTH-decomposition logic directly from
Hypothesis XX's own script (RESEARCH_RULES.md 0.11, no new construction to independently verify) — the only change is
the `weekday` parameter (4 = Friday, not 2 = Wednesday) and the addition of a genuine dev/validation split. A
synthetic boundary-case test confirms the dev/validation split correctly partitions events by date.
