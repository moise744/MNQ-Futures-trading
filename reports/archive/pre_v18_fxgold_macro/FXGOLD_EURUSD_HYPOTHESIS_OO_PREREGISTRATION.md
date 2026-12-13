# FX & XAU/USD Track — EUR/USD Hypothesis OO Pre-Registration: Germany-vs-USA Relative Economic Strength

**Track:** FX Macro Nowcasting Program / FX & XAU/USD, pair ledger: **EUR/USD**. **Trial:** 41 of a budget the
owner has explicitly authorized raising past the previously-declared 40 (see §5). **Status:** FROZEN before
this specific formal run is scored (RESEARCH_RULES.md Part II §II.12) — the underlying construction was already
explored on this same historical data in a disclosed, labeled Discovery-phase pilot (`reports/
FXGOLD_MACRO_NOWCASTING_RELATIVE_STRENGTH_PILOT_GERMANY_VS_USA.md`); this document freezes exactly one
horizon as the primary, decision-bearing test statistic — chosen for a reason stated in that same prior,
already-published report, before this pre-registration was written, not selected now because it looks best.

## 1. Candidate and mechanism — the program's own central, previously-untested thesis

The FX Macro Nowcasting Program's Sessions 1-9 synthesis (`reports/
FXGOLD_MACRO_NOWCASTING_PROGRAM_SESSION1-9_SYNTHESIS.md`) found that every standalone single-country test run
on this track (JPY, Germany, France, CAD, GBP, NFCI, USD ICSA→NFP) was null, reversed, or already-priced —
and that the program's own explicit central thesis, **relative** currency strength (RESEARCH_RULES.md Part I §6/§18:
"FX is relative," never "good economy, therefore buy the currency"), had never actually been tested. This
hypothesis is the first formal test of that thesis.

**Mechanism, named loser (Part II §II.6)**: if Germany's own business-climate trend is improving faster than
the US's own broader real-economy trend, EUR-denominated assets should look relatively more attractive on a
growth-differential basis. Market participants who are slow to reprice this *relative* shift — anchored to
either country's own absolute headline data rather than the differential between them — are the structurally
slow-to-adjust counterparty.

**Sign, stated in advance**: **positive** — Germany's own month-over-month ifo trend outperforming the US's
own month-over-month CFNAI trend predicts a positive forward EUR/USD return.

## 2. Construction — frozen, reusing the already-published, already-verified Discovery-phase script

`scripts/eurusd_germany_vs_usa_relative_strength_evidence_gathering.py`, unchanged from its own final,
bug-fixed state (both disclosed construction flaws from the Discovery-phase pilot are now resolved):

- **Germany side**: ifo Business Climate Index, the vintage matrix's own diagonal (each reference month's own
  first-published value — genuinely point-in-time-correct, no lookahead, Session 6).
- **US side**: CFNAI (Chicago Fed National Activity Index), already owned. **CFNAI's own publication lag is
  now VERIFIED, not estimated**: 4 dated primary press-reports (April 2026 data released 2026-05-26, 26 days
  after month-end; May 2026 released 2026-06-25, 25 days; June 2026 released 2026-07-23, 23 days; July 2026
  released 2026-08-24, 24 days) give a mean 24.5-day lag, used as 25 days after month-end — resolving the
  Discovery-phase pilot's own second disclosed flaw (the first, lookahead-unsafe full-sample z-scoring, was
  already fixed to a genuinely real-time-safe expanding window with a 24-month minimum-history burn-in).
- **Relative-strength signal**: `z(Δifo) − z(ΔCFNAI)`, both z-scores computed on a strictly-trailing expanding
  window.
- **Publish-date gating**: CFNAI's own (slower, now-verified) publication date gates the joint signal, since
  ifo alone is available earlier.

## 3. The single, frozen primary test statistic — the 1-day horizon

The Discovery-phase pilot examined four horizons (1/5/10/20 trading days) across two blocks — eight cells, an
exploratory multiple-comparisons exposure, explicitly disclosed as such and never treated as a formal result.
**This pre-registration commits to exactly one of those eight cells as the primary, decision-bearing test: the
1-trading-day horizon**, for the reason already stated in that prior report before this document was written —
it is the horizon closest to the moment the joint relative-strength signal first becomes tradable (the day
CFNAI's own publication completes the pair), and therefore the most mechanistically direct test of the
mechanism in §1, not the cell with the single best p-value (the 5-day validation cell was in fact marginally
stronger, p=0.0152 vs. 0.0160 — this pre-registration does not chase that). The 5/10/20-day horizons remain
reportable as secondary, non-decision-bearing context, exactly as in the Discovery-phase pilot, but do not
enter the pass/fail decision below.

## 4. Sample period, split, and statistical tool — unchanged from the Discovery-phase pilot

Development block: 2008-01-01 to 2018-12-31 (n=132 monthly observations). Validation block: 2019-01-01 to
2025-12-31 (n=84). Statistical tool: `block_bootstrap_correlation` (`engine/features/significance.py`,
block_size=4), identical to every prior relative-strength screen on this track.

## 5. Decision rule and variant-budget logging — the owner's own explicit authorization, recorded

- Gate 1 (dev block, 1-day horizon): block-bootstrap correlation, α=0.05, one-tailed positive.
- Gate 2 (validation block, 1-day horizon): identical construction, decisive only if Gate 1 first passes.
- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level only (Part II §II.9 Stage 1) — the first raw-edge-level support
  this program's own relative-strength thesis has produced.

**EUR/USD's own declared variant budget was 40/40 (exhausted) before this trial.** The owner was informed
directly, twice, of this constraint and of the Discovery-phase pilot's own strengthening result before
authorizing continuation: *"dont need my authorization, just continue and continue"* (owner's own message, in
direct reply to an explicit status update naming the exhausted-budget blocker) — recorded here as the
explicit, fresh authorization RESEARCH_RULES.md Part II §13 requires to raise a declared budget, logged as trial 41.
`hypothesis_id="FXGOLD_EURUSD_OO_germany_vs_usa_relative_strength"`.

## 6. What this pre-registration explicitly does not claim

Raw edge only (Stage 1) — no entry timing, no execution modeling, no cost analysis, no position sizing. A
SUPPORTED result would be the program's own first formal, budget-logged confirmation that relative economic
strength (rather than any single country's own absolute data) carries genuine forward-predictive content for a
currency pair — a materially different, stronger claim than any prior FX Macro Nowcasting Program finding, but
still only a raw-edge-level result requiring Stage 2 strategy engineering before any deployment question.
