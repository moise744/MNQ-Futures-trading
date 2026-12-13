# Phase 5 — Hypothesis CC: Mechanism Development + Pre-Registration
## Weekly Value Area Breakdown → Fast (Next-Trading-Day) Reversion — A Multi-Timeframe Extension of H_S

**Status: mechanism developed and stated below; pre-registration fixed BEFORE any result is computed.** First
new MNQ hypothesis under the v17.4-raised 75-trial budget, and the first hypothesis of this new "dynamic
timeframe / multi-timeframe" hunting mandate (RESEARCH_RULES.md v17.4, owner-directed).

## 0. Why this candidate, and why it is not a near-duplicate of anything already closed

`scripts/hypothesis_s_value_area_breakdown_5d.py` (H_S) found — and this session re-verified, marginally
(p=0.0560) — that a **daily** Value Area breakdown (close below the *prior trading day's* VAL) predicts a
5-trading-day reversion. This candidate asks a genuinely different, multi-timeframe question, per RESEARCH_RULES.md
0.16's explicitly permitted "higher-timeframe mechanism, lower-timeframe execution" research design: does the
*same underlying phenomenon* — an extreme price rejected by a stale, low-participation reference level —
also leave a footprint at a **coarser reference timeframe (weekly)** combined with a **faster reaction horizon
(next trading day, not five)?**

**Explicitly checked against the existing 55-candidate roster before proceeding** (not assumed novel):
- Hypothesis Y (`PHASE5_HYPOTHESIS_Y_RESULTS.md`) tested plain week-over-week **return autocorrelation**
  (Lehmann/Lo-MacKinlay reversal literature) — falsified, p=0.79. This candidate is a **different construction
  entirely**: it is Value-Area/auction-theory-based (an actual reference price level, not a return-sign
  comparison), the same family of mechanism H_S itself validated, not a re-test of return-reversal.
- The exhaustive HTF-regime-gates-LTF-execution grid (ADX/VIX/gap-magnitude × ORB/half-hour-momentum/
  VWAP-reversion, 8/9 combinations, all null) used ADX, VIX, and gap-magnitude as its higher-timeframe signal
  and ORB/momentum/VWAP-reversion as its lower-timeframe trigger. **This candidate uses neither** — its HTF
  signal is a weekly Value Area position (not previously used as an HTF gate), and its target is not an
  intraday-execution trigger at all in the primary test (see §2's explicit non-arbitrary horizon choice) but a
  direct extension test of whether H_S's own already-partly-validated mechanism resolves faster at a coarser
  reference scale — a structurally different question from "does regime X improve intraday breakout Y."
- POC-migration-family candidates (Template C) track day-to-day Point-of-Control movement, not a weekly
  Value-Area-breakdown-vs-prior-week trigger — a different signal construction.

## 1. Mechanism (RESEARCH_RULES.md §0.6 — name the loser)

A full trading week's Value Area (POC/VAH/VAL, computed identically to H_S's own daily construction —
`compute_value_area`, same bucket size and Value Area percentage, applied to the whole week's 1-minute
close/volume distribution) represents where genuine, full-week two-sided participation agreed on fair value.
If the **first trading day of a new week closes below the immediately prior week's VAL**, this is a more
stale, thinner reference than H_S's own daily version — the entire prior week's worth of price discovery is
being tested by (typically) Monday's comparatively thin, gap-prone reopening liquidity, before the new week's
genuine institutional participation has fully resumed. **Named loser**: participants extending Friday's
close-of-week momentum by selling/shorting into this stale weekly extreme on the new week's first session,
without genuine full-participation confirmation behind it — precisely H_S's own loser story, one timeframe up.
**Directional prediction, and why the horizon differs from H_S's own 5-day one, stated in advance**: because
the staleness here is a *weekly*, not daily, reference being tested by only one day of reduced liquidity, the
mechanism predicts this imbalance resolves **faster**, not slower, than H_S's own 5-trading-day daily-level
version, once the new week's normal (Tuesday-onward) participation actually arrives — the primary horizon is
therefore **1 trading day forward** (not 5), a directly stated, mechanism-derived choice, not an arbitrary or
post-hoc-optimized one.

## 2. Timeframe justification (RESEARCH_RULES.md 0.16 compatibility check)

- **Reference/signal timeframe: weekly.** A multi-day auction-theory mechanism (Value Area formation) is
  documented in this project's own prior work (H_S) to require several sessions' worth of two-sided
  participation to form a meaningful reference level; a full trading week is the natural coarser analog.
- **Execution/target timeframe: 1 trading day forward (next trading day's close).** Chosen specifically
  because the mechanism's own stated story (a *weekly* stale reference, tested by only one day of reduced
  liquidity) predicts fast resolution — explicitly **not** one of the illustrative unconventional intraday
  horizons (2m/7m/13m/22m/37m/47m/90m, etc.) named in RESEARCH_RULES.md 0.16, because this specific mechanism's own
  causal story does not point to a specific intraday clock-time — it points to "the next trading session,"
  which is the closest genuinely-motivated horizon to that story. If this primary test shows a real effect, a
  **secondary, Discovery-phase-only** follow-up (not pre-registered here, not budget-consuming, per 0.20) is
  planned to characterize *where within* that next trading day the reversion concentrates — mirroring the
  RTH-characterization approach already used successfully on H_S — before any further formal trial commits to
  a specific intraday execution rule. This sequencing (establish a real daily-resolution effect first, only
  then descend to intraday execution) directly follows the owner's own stated multi-timeframe research
  sequence (identify mechanism at its natural timeframe → establish HTF context → test LTF translation →
  verify the LTF form doesn't destroy the edge via noise/cost/overfitting).

## 3. Construction (frozen, identical spirit to H_S's own methodology)

- **Corpus**: MNQ 1-minute continuous front-month, 2020-2023 development block (same corpus, same block as
  every other MNQ hypothesis).
- **Trading-day construction**: reuses the now-canonical, bug-fixed `build_fully_corrected_profile`
  (Sunday-evening + 3 confirmed holiday-evening slivers merged forward; Good Friday and the two disclosed
  exceptions left alone) — deliberately avoiding reintroducing the same session-boundary bug class this
  session found and fixed in H_S's own original construction, by building on the already-corrected foundation
  rather than a fresh raw-UTC-date groupby.
- **Weekly aggregation**: each corrected trading day is assigned to an ISO calendar week (`isocalendar()`);
  weekly Value Area (POC/VAH/VAL) is computed from `compute_value_area` applied to the full week's underlying
  1-minute close/volume distribution (same `BUCKET_SIZE`/`VALUE_AREA_PCT` constants as H_S — no new parameter
  introduced).
- **Signal**: for each week `w` (after the first), let `first_day_close(w)` = the close of `w`'s first
  trading day (using the corrected daily close series). Signal fires if `first_day_close(w) < VAL(w-1)`
  (the immediately prior week's Value Area Low).
- **Target**: 1-trading-day-forward return from `first_day_close(w)` — i.e., the corrected daily close series'
  next trading day's close minus `first_day_close(w)`.
- **Bet independence**: signals can fire at most once per week by construction (tied to each week's first
  trading day); since the 1-day target horizon is far shorter than the ~5-trading-day gap between consecutive
  weeks' first days, no additional non-overlap filter is needed beyond this natural structure — verified
  directly in the implementation (no two selected bets' label windows overlap) before trusting the result,
  per RESEARCH_RULES.md 0.7.
- **Significance test**: `block_bootstrap_mean`, block_size=1, n_bootstrap=5000, seed=0 — identical tool and
  parameters used throughout this project's MNQ track.

## 4. Decision rule (frozen)

- **Materiality floor**: 2.0 MNQ points (H_S's own established convention, reused for consistency, not a
  fresh number).
- **Alpha**: 0.05.
- **Decision**: SUPPORTED if `p < 0.05` AND `point_estimate > 0` AND `point_estimate > 2.0`. Otherwise NOT
  SUPPORTED. No threshold, horizon, or construction choice will be altered after results are seen — a material
  change would return this to Discovery per RESEARCH_RULES.md 0.20, not a live edit to this pre-registration.

## 5. What would make this genuinely interesting vs. genuinely uninteresting

A **SUPPORTED** result would be a rare thing in this project's own history: a *second*, structurally
independent (different reference timeframe, different execution horizon, non-overlapping signal calendar from
H_S's own daily signals in most weeks) angle on the same underlying Value-Area-rejection mechanism — evidence
the mechanism is real at more than one timescale, not merely a single-timeframe artifact. A **NOT SUPPORTED**
result is still informative: it would suggest H_S's own effect (already marginal) does not generalize upward
in timeframe, i.e., is more likely daily-liquidity-cycle-specific than a scale-free auction-theory phenomenon.
Either outcome is reported honestly; this is a genuine test, not a foregone conclusion.

## 6. Variant budget

This is a new trial under the v17.4-raised 75-trial ceiling (52/55 used before the raise, now 52/75 — 23
remaining). Logged as `hypothesis_id="H_CC_weekly_value_area_breakdown_1d_reversion"`, phase 5.
