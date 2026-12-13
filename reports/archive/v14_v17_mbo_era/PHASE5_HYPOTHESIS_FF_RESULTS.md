# Phase 5 — Hypothesis FF Results: Quarterly Roll-Pressure Reversal — FALSIFIED (plus a contained infrastructure finding)

**Result: NOT SUPPORTED.** Executed as pre-registered in `reports/PHASE5_HYPOTHESIS_FF_PREREGISTRATION.md` —
the hypothesis's own definition, window, and decision rule were never altered. **One implementation bug was
found and fixed mid-run, before trusting the result** (§1 below), consistent with this project's established
practice of fixing a caught construction bug before, not after, reporting a number. Full console output and
script: `scripts/phase5_hypothesis_ff_roll_reversal.py`.

## 1. A contained infrastructure finding: the front-month schedule inherits H_S's own bug class, but narrowly

While matching roll dates to this project's own daily trading-day series, 5 of the 16 detected roll events
came back with **no match** — silently dropped, reducing the effective sample from an expected ~14-16 down to
11 before this was caught. Investigating why: `engine/instruments.py`'s front-month schedule construction
(`resolve_front_month_schedule_ohlcv` / `compute_daily_outright_volume_ohlcv`) groups 1-minute bars by **raw
UTC calendar date** — the same construction pattern already found and fixed in H_S's own signal construction
this session (`PHASE8_HYPOTHESIS_S_SUNDAY_CONTAMINATION_CRITICAL_FINDING.md`). Sunday's thin Globex-reopen
sliver gets its own schedule dictionary key; since the schedule resolves each date from the *prior* dated
entry's volume (correctly non-lookahead), and Saturday has no entries at all, a roll whose real volume-
crossover reflects Friday's full-day data can end up **labeled** under the following Sunday's date rather than
Monday's.

**Checked directly, not assumed, whether this corrupts the roll adjustment itself (it does not)**: inspected
all 16 roll events' own computed gap values (`compute_roll_gaps`) — each is a single, clean, reasonable-
magnitude value (range −14pt to +216pt across the 16 quarterly rolls), no duplication, no corruption. The
issue is narrowly a **date-label** problem, not a value problem: `apply_backward_adjustment`'s own masking
threshold falls inside the genuinely-empty Friday-close-to-Sunday-evening gap regardless of whether the label
reads "Sunday" or "Monday," so the project-wide `roll_adjust=True` backward-adjustment used throughout this
project's other MNQ hypotheses is **not** believed to be affected by this — this is specifically a problem for
code (like this script's own first pass) that tries to look up a schedule-derived roll date directly in a
trading-day-indexed series, where "Sunday" is not a valid key.

**Fix applied**: any Sunday-labeled roll date is remapped forward to the following Monday before the lookup —
the same Sunday-merge convention already validated for H_S this session. Recovers the full 16-event sample.
**Not escalated to a full project-wide re-audit** (unlike the H_S finding, which directly corrupted signal
values and warranted one) — this is disclosed here as a real, contained finding for the record, with a
recommendation that any *future* code consuming `engine/instruments.py`'s schedule keys directly as trading-day
labels apply the same remapping, rather than assuming every key is a valid trading day.

## 2. What was tested (corrected, n=16)

Sign of MNQ's own realized return on its quarterly roll date (raw, non-back-adjusted series) as a predictor of
a reversing 5-trading-day-forward return.

## 3. Result

**Not significant, and — unlike this continuation's three prior results (CC, DD, EE) — not even clearly
directionally suggestive.** n=16, mean **+27.34 pts**, p=**0.8592**, 95% CI **[−176.22, +262.16]** — an
extremely wide interval, essentially uninformative, centered close to zero rather than skewed toward the
predicted direction.

**Decision, applied exactly per the frozen rule: NOT SUPPORTED** (p=0.8592 ≥ 0.05).

## 4. Interpretation

**Established fact**: at n=16 (the largest sample this quarterly-frequency mechanism can ever provide from a
4-year corpus), no relationship between the roll day's own return and the following week's is detectable —
the CI is wide enough to be consistent with almost any true effect size, including zero. This is the honestly
disclosed power limitation stated in the pre-registration's own §3, now realized in practice.

**What this does and does not mean**: this does not rule out a genuine roll-pressure mechanism existing —
CME index futures are extremely liquid with dedicated market-making, and efficient roll-arbitrage (the same
force that produced the null calendar-spread-level result, `CALENDAR_SPREAD_EVIDENCE_GATHERING.md`) is a
plausible, honest explanation for why concentrated roll flow may not create a detectable, exploitable temporary
distortion in this specific instrument — unlike some commodity futures markets where roll effects are better
documented, MNQ's own microstructure (per this project's own prior MBO-era research) is speed-dominated and
highly arbitraged. Reported as a genuine negative result, not a power failure to be quietly excused.

## 5. Disposition

**Closed as falsified (RESEARCH_RULES.md 0.17 Category A).** Not queued for a different window or horizon without
independent new justification (0.21) — the CI here is wide enough that no small tweak would plausibly resolve
it; a materially different construction (e.g., testing at higher-liquidity, higher-frequency futures markets
where this project has no data) would be the only way to meaningfully re-investigate this mechanism, not
currently planned.

## 6. Variant budget

**Two trials logged for this hypothesis, both disclosed**: trial 59 (the initial, bugged n=11 pass — 5 valid
roll events silently dropped by the schedule-label lookup issue described in §1, superseded, not the
authoritative result) and trial 60 (`hypothesis_id="H_FF_quarterly_roll_pressure_reversal"`, the corrected
n=16 pass, authoritative). Both consumed genuine trials under this project's own append-only,
never-edited variant-budget log (the same honest-logging discipline already applied to every other caught
implementation bug this project has recorded) — genuine MNQ trial count now **57 of 75, 18 remaining**.
Trial 59 should be excluded from any future aggregate DSR analysis via the same `KNOWN_MISMEASURED_TRIAL_IDS`
mechanism already used for trial 43, not yet applied there (a maintenance item, not urgent, flagged for the
next time `scripts/phase5_aggregate_dsr_analysis.py` is run).
