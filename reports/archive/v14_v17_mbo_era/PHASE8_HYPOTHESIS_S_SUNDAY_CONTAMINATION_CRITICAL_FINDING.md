# CRITICAL METHODOLOGY FINDING — H_S's Own Signal Construction Contains a Real Data Bug, and the Fully-Verified Corrected Result Falls Just Short of H_S's Own Significance Bar

**Status: found unplanned, 2026-08-12, while building an intraday (RTH) characterization diagnostic at the
owner's own request to study H_S's mechanism before adding a lower-timeframe execution layer. Fully re-verified
2026-08-12/13 per the owner's own explicit instruction — "revalidate first, check very and very well" — which
led directly to catching a SECOND, self-introduced error during the correction process itself (see §4b).** This
is not a new hypothesis, not a Phase 5 trial, and not a parameter search — it is a data-construction bug found
in H_S's own already-published, already-validated code, investigated and disclosed in full with the same rigor
this project applied to its own past major catches (the MNQ OpEx-day-of-week confound; H_R's bet-independence
flaw; H10's timezone bug), regardless of how uncomfortable the result is.

## 1. The bug, precisely

Every H_S script (`scripts/hypothesis_s_value_area_breakdown_5d.py`, `scripts/phase8_hypothesis_s_*.py`, and
every other H_S-derived script this session, including the ones I wrote today before catching this) builds its
daily "trading day" sequence with:

```python
minute["date_only"] = minute.index.date   # raw UTC calendar date, NO timezone conversion
for day, g in minute.groupby("date_only"):
    if len(g) < 30: continue
    ...
```

MNQ's own 1-minute corpus is continuous, and the weekly Globex reopen begins **23:00 UTC on Sunday**
(confirmed directly from the data's own first timestamps and cross-checked against the Phase 2 corpus audit's
own documented weekly-gap finding). Grouping by **raw UTC calendar date** means that first ~60–120 minutes of
Sunday-evening trading (23:00 UTC Sunday through UTC midnight) gets bucketed under **Sunday's own UTC date** —
a thin, low-liquidity sliver, separate from Monday's own (much larger) UTC-date bucket, which begins at UTC
midnight and contains the rest of that same trading session.

**Verified directly, not assumed**: every single one of the 205 Sunday-UTC-dates in the 2020–2023 sample has
between 60 and 120 one-minute bars — comfortably above H_S's own `len(g) < 30` filter — so **all 205 Sundays
are silently treated as their own independent "trading day,"** each with its own computed Value Area (POC,
VAH, VAL) and closing price, inserted into the sequential day-index between Friday and Monday. This has two
concrete consequences for H_S's own construction:

1. **The forward "5 trading days" hold period is not always 5 real trading days** — a hold spanning a weekend
   effectively includes one spurious near-empty Sunday "day" in its 5-day count.
2. **`prior_val` (the actual breakout threshold the signal is defined against) is sometimes computed from
   Sunday's own thin, low-liquidity session instead of the real prior trading day's (Friday's) session** —
   directly contradicting the mechanism's own stated story ("closing below the *prior* session's Value Area
   Low," `HYPOTHESIS_S_CONSOLIDATED_STATUS.md` §"The mechanism, in one paragraph").

## 2. How large is this, measured directly

`scripts/phase8_hypothesis_s_sunday_contamination_check.py`:

- **27 of H_S's 172 original signal events (≈16%) fall on a Monday** — for these, `prior_val` was computed
  from the spurious Sunday session, not Friday's real one.
- For these 27 events, the spurious "Sunday VAL" used originally differs from the real prior trading day's VAL
  (computed under a corrected construction) by a **mean of +117.41 points, std 96.72, range [−20.00, +385.00]**
  — a large, economically meaningful distortion relative to H_S's own 2.0-point materiality floor.
- Under a **corrected** construction (Sunday's brief evening bars merged into the *following* Monday's own
  trading-day group — the minimal, precise fix: Monday-Friday's own UTC-date boundaries are already reasonable
  approximations of a real session, per the reasoning in §3 below; only the Friday→Sunday→Monday boundary is
  actually broken), the total daily-profile row count drops from 1,243 to 1,038 — **exactly** 1,243 − 205 = 1,038,
  confirming the fix mechanically does only what it's supposed to (remove the 205 spurious Sunday rows, nothing
  else).

## 3. Why merging Sunday into Monday, specifically, is the correct minimal fix

MNQ's Globex reopen (~23:00 UTC / 18:00–19:00 ET) occurs at essentially the same UTC-clock time every trading
day, not just Sundays — meaning each weekday's own UTC-calendar-date bucket already captures *most* of one
real session (roughly 19:00 ET the evening before through ~19:00 ET that day), just offset by a few hours from
a pure NY-midnight boundary. This offset is consistent and self-cancelling for Tuesday–Friday (each captures
one real session, just shifted). **Sunday is the one specific case where this breaks**: the reopen sliver
(23:00 UTC Sunday to UTC midnight) is only 60–120 minutes — too short to be "most of a session" the way every
other weekday's UTC-bucket is — and Monday's own UTC-bucket (beginning at UTC midnight) is *missing* that
sliver, since it belongs, in every practical sense, to the session that continues into and through Monday's
own regular trading hours. Merging it forward into Monday is the direct, minimal correction — not a redesign
of the whole day-boundary convention, which is otherwise reasonable.

## 4. The corrected re-test — H_S's own frozen decision rule applied to the corrected construction

`scripts/phase8_hypothesis_s_sunday_corrected_retest.py` re-applies H_S's own **already-frozen, unchanged**
decision rule (materiality floor 2.0pt, α=0.05, min bet gap 5, identical block-bootstrap significance test) to
the corrected trading-day sequence. Nothing about H_S's own decision criteria was touched — only the
underlying day-construction bug was fixed.

| | n | mean (pts) | p | Decision under H_S's own frozen rule |
|---|---|---|---|---|
| **ORIGINAL (published, `PHASE5_HYPOTHESIS_S_RESULTS.md`)** | 171 | +84.96 | 0.0044 | SUPPORTED |
| **Sunday-only correction (intermediate step)** | 141 | +66.16 | 0.0540 | NOT SUPPORTED |

**The corrected p-value (0.0540) falls just outside H_S's own pre-registered α=0.05 significance bar.** The
point estimate remains directionally positive and above the materiality floor (+66.16pt > 2.0pt) — this is not
a clean reversal to a null result — but under H_S's own frozen decision rule, exactly as it was applied to
produce the original "SUPPORTED" verdict, the corrected construction would have produced **NOT SUPPORTED**.
(This Sunday-only figure was the state of the investigation when it was first disclosed to the owner; §4a/§4b
below describe the deeper verification that followed and produced the final, fully-checked number.)

## 4a. A second, distinct instance of the same underlying pattern — three holiday evenings

Per the owner's explicit "check very and very well" instruction, the Sunday-only fix was not simply trusted —
a follow-up, data-driven search (`scripts/phase8_hypothesis_s_full_correction_retest.py`, querying every
corrected trading-date with under 700 one-minute bars, roughly half a normal day, rather than guessing dates in
advance) turned up 7 low-bar-count candidates beyond the already-fixed Sundays. Each was inspected individually
by its own exact bar structure (first/last timestamp, NY-local), not assumed to be the same bug:

- **2022-12-26, 2023-01-02, 2023-12-25** — exactly 360 bars, **18:00–23:59 ET only**, zero day-session bars.
  These are Christmas-observed, New Year's-observed, and Christmas Day respectively — the exchange was fully
  closed all day, and this is a **pure evening-Globex-reopen sliver**, structurally identical to Sunday's bug:
  it is genuinely the *start* of the next trading day's session, stranded under the holiday's own calendar
  date. Confirmed genuine instances of the same bug, merged forward using identical logic to the Sunday fix.
- **2020-01-01** — the corpus's own first calendar day. No prior day exists to have "orphaned" bars from; an
  unavoidable edge, not a bug. Left alone, disclosed.
- **2020-02-28** — bars run 00:00–10:58 ET then stop entirely, during the initial COVID-crash week
  (2020-02-24 to 02-28). A genuine **data gap**, not a session-boundary duplication — merging it anywhere would
  fabricate an association the data does not support. Left alone, disclosed as a known data-completeness
  limitation.

## 4b. A self-caught error in the fix itself — Good Friday is the opposite pattern, not the same one

The remaining two candidates, **2021-04-02 and 2023-04-07 (both Good Friday)**, were initially treated as the
same bug and merged forward — but re-running the corrected construction after that merge revealed two *new*
low-bar-count rows appearing one day later (2021-04-03, 2023-04-08), which should not exist. Inspecting the
exact bar structure around Good Friday 2021 before trusting either version:

| Date | NY weekday | n bars | First | Last |
|---|---|---|---|---|
| 2021-04-01 (Thu) | Thu | 1365 | 00:00 | 23:59 |
| 2021-04-02 (Good Friday) | Fri | 555 | 00:00 | 09:14 |
| 2021-04-03 | Sat | 0 | — | — |
| 2021-04-04 | Sun | 360 | 18:00 | 23:59 |
| 2021-04-05 (Mon) | Mon | 1365 | 00:00 | 23:59 |

Good Friday's 555 bars run **00:00–09:14 ET only** — a day-session **tail** with zero evening-reopen bars
(the exchange closes early for the holiday and does not reopen until Monday evening) — the **opposite** shape
from Sunday's pure evening-sliver bug. Critically, this is structurally identical to a perfectly ordinary,
*non-holiday* Friday: e.g. 2022-12-23 and 2022-12-30 (unremarkable Fridays) both show 1020 bars, 00:00–16:59 ET
only — the same "continuation of the prior night's session into Friday's own day session, no Friday-evening
reopen before the weekend" pattern, just not truncated early. An ordinary Friday is already, correctly, treated
as its own independent trading day, never merged into Thursday. Good Friday is the same *kind* of session —
genuinely thinner because the holiday closure cuts it short at 09:14 instead of 16:59 — not a spurious orphaned
fragment. **Merging it into Thursday would itself have been the bug**: it would conflate two distinct trading
days' own closes and Value Areas into one row, and (mechanically) it also failed outright, since "+1 calendar
day" forwarding from a Friday lands on Saturday, a day MNQ never trades — which is exactly why the two new
low-bar rows appeared one day later instead of the problem actually being fixed.

**Correction applied**: 2021-04-02 and 2023-04-07 were removed from the merge set and left as their own
genuinely thin, but legitimate, trading days — disclosed alongside the other two known exceptions
(2020-01-01, 2020-02-28), not patched. Re-running the full-correction script after this fix confirms it is
clean: the remaining low-bar-count rows are *exactly* the four expected/disclosed exceptions, nothing else —
the same clean-mechanical-confirmation standard used for the original Sunday fix (§2).

## 5. Final, fully-verified corrected re-test

| | n | mean (pts) | p | Decision under H_S's own frozen rule |
|---|---|---|---|---|
| **ORIGINAL (published, `PHASE5_HYPOTHESIS_S_RESULTS.md`)** | 171 | +84.96 | 0.0044 | SUPPORTED |
| **Sunday-only correction (intermediate)** | 141 | +66.16 | 0.0540 | NOT SUPPORTED |
| **FULLY corrected, verified (Sunday + 3 genuine holiday slivers; Good Friday correctly left unmerged)** | 141 | **+65.81** | **0.0560** | **NOT SUPPORTED** |

The three-holiday-merge correction moves the result only marginally beyond the Sunday-only fix (+65.81 vs
+66.16, p=0.0560 vs 0.0540) — consistent with affecting only 3 additional trading-day boundaries out of 1,035,
versus Sunday's 205. **This is now the definitive, fully-checked result**, not merely the first version that
happened to be disclosed.

**Regime breakdown, fully corrected construction** (same convention as the original report):

| Year | n | mean (pts) | p |
|---|---|---|---|
| 2020 | 32 | +150.94 | 0.077 |
| 2021 | 35 | +107.06 | 0.058 |
| 2022 | 39 | −105.59 | 0.122 |
| 2023 | 35 | +137.73 | **0.030** |

Every year except 2022 (already independently known to be H_S's weak year, per the original Phase 6 regime
work — `PHASE6_HYPOTHESIS_S_REGIME_CONDITIONING.md`) still shows a positive point estimate, and 2023
individually remains significant. No single year's removal or correction manufactures the effect out of thin
air — the underlying pattern is still visibly present, just no longer clearing the pooled significance bar at
the originally reported margin.

## 6. What this does and does not mean — stated at the confidence level RESEARCH_RULES.md §6 requires

**Established fact**: H_S's own original scripts contain a real, verified data-construction bug (Sunday, plus
three holiday evenings, each treated as a spurious independent trading day). This is not in question — it is
directly, mechanically demonstrated above, and the fix itself was independently re-verified (§4b caught and
corrected an overcorrection before trusting the result).

**Established fact**: applying H_S's own unchanged, frozen decision rule to the fully corrected construction
produces p=0.0560, technically NOT SUPPORTED, versus the original's p=0.0044, SUPPORTED.

**What is NOT established, and should not be overclaimed in either direction**:
- This does **not** prove H_S is "fake" or that no real effect exists — a corrected point estimate of +65.81pt,
  still well above the materiality floor, with 3 of 4 years still directionally positive and one individually
  still significant, is not the signature of a pure artifact evaporating under scrutiny (contrast with, e.g.,
  the MNQ OpEx catch, where the corrected effect vanished into an exact, generic day-of-week pattern — that is
  not what is happening here).
- This does **not** mean the original +84.96pt/p=0.0044 result should be treated as still fully valid either —
  it was computed on a construction now known to contain a real bug, and should not be cited without this
  caveat going forward.
- **The honest, precise characterization**: H_S sits, after this correction, in the same kind of position as
  Hypothesis F or the 2024 out-of-sample check — a real, plausible, directionally-consistent but no-longer-
  cleanly-significant result, right at the edge of this project's own evidentiary bar, not a confirmed edge and
  not a confirmed null.

## 6a. Downstream re-checks under the corrected construction

Completed after the core re-validation, per the owner's "yes, continue" — Phase 7 (cost), the 2024
out-of-sample check, and Phase 10 (CPCV) were all re-run under the identical fully corrected construction and
n=141 signal-event list. DSR (a project-wide, multi-trial recalculation via ONC clustering, not a single-trial
statistic) was not re-run — out of scope for a same-session re-check, noted as still open.

**Cost-viability** (`scripts/phase7_hypothesis_s_cost_viability_corrected.py`): costs remain immaterial to the
decision. Gross p=0.0560 creeps only to p=0.0644 at the HIGH ($4.00 round-trip) tier — a 3.04%-of-gross cost —
never flipping the (already marginal) decision in either direction. Same qualitative conclusion as the original
check, just measured against a marginal rather than clearly-significant baseline.

**2024 out-of-sample replication** (`scripts/hypothesis_s_2024_validation_replication_corrected.py`) — the
single most consequential downstream update: the original (buggy) check found this block **inconclusive**
(n=41, mean +42.63pt, p=0.45). Under the corrected construction: **n=35, mean +131.77pt, p=0.0492 — REPLICATES**
(significant and material under H_S's own frozen rule, CI=[+0.16,+259.37] — positive but wide, not touching
zero only barely). This is a genuine, meaningful improvement in the out-of-sample picture, not merely a
byproduct of the same construction fix already reported — the 2024 block's own signal events changed materially
once Sunday/holiday contamination was removed from that year's own Value Area sequence.

**CPCV** (`scripts/phase10_hypothesis_s_cpcv_corrected.py`), 28 combinatorial 2-of-8-group test paths: mean of
path means +68.95pt (vs. the corrected pooled +65.81pt — consistent, not a single-window artifact), 75.0% of
paths positive (down from the original construction's 89.3%), 25.0% individually clearing both significance and
materiality. Every single negative-mean path includes the same one chronological group — consistent with, and
sharpening no further than, the already-established 2022 H1 weak-period finding from the original Phase 6/10
work; no new source of instability was introduced by the correction.

**Net effect of the full downstream re-check**: the picture is more mixed than either "confirmed" or
"refuted" — cost and CPCV both show the same qualitative stability the original checks found (just against a
now-marginal rather than clearly-significant baseline), while the 2024 out-of-sample result meaningfully
improved and now itself replicates. Taken together, this is consistent with the core finding's own
characterization (§6): a real, right-at-the-boundary effect, not a vanished artifact.

## 7. What this changes procedurally, per RESEARCH_RULES.md's own discipline

This is a genuine implementation-error finding under RESEARCH_RULES.md 0.22's reopening policy — one of the six named,
legitimate reopening reasons. **H_S is not being "reopened" as a new hypothesis search** — this is the
mandatory next step RESEARCH_RULES.md 0.7's own "purge/embargo actually applied — verified by inspection, not assumed"
and "verify via boundary case" disciplines require once a construction bug is found in an existing result. The
core significance re-test (§5) and the downstream re-checks (§6a — cost, 2024 OOS, CPCV) are now all complete
and fully verified under the identical corrected construction. Only DSR (a project-wide, multi-trial
recalculation, not a single-trial statistic) remains un-recomputed, noted as open rather than silently skipped.

## 8. Disposition

**Not closed — H_S's status changes from "validated, strongest result in project history" to "real, plausible,
right at the evidentiary boundary": the pooled significance test itself is marginal (p=0.0560, technically NOT
SUPPORTED), but every downstream check that could have revealed the effect to be an artifact instead confirmed
it is not one** — costs remain immaterial, CPCV shows a stable estimate with the same already-known 2022 weak
period as its only source of instability, and the 2024 out-of-sample block, previously inconclusive, now
independently replicates (p=0.0492). This is a materially fuller, more complete picture than existed when this
finding was first disclosed, stated explicitly and without softening, per this project's own communication
standards (§6). Remaining open: project-wide DSR recomputation, Phase 9 strategy assembly (still deliberately
not done, per H_S's own standing status — the ATR/naive stop choice remains a live toggle), and the intraday
execution-layer investigation (`PHASE8_HYPOTHESIS_S_INTRADAY_EXECUTION_LAYER_INVESTIGATION.md`), which found
directionally consistent but not-yet-statistically-decisive results on top of this corrected construction.
`HYPOTHESIS_S_CONSOLIDATED_STATUS.md` is updated accordingly in the same session this was found, per RESEARCH_RULES.md
0.11.
