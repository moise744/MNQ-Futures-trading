# Phase 7 — Hypothesis S Transaction-Cost Viability

**⚠ SUPERSEDED BY THE CORRECTED CONSTRUCTION, found stale 2026-08-14.** This report's own figures below
(gross +84.96pt, p=0.0044, n≈171) predate the Sunday/holiday session-boundary bug fix
(`PHASE8_HYPOTHESIS_S_SUNDAY_CONTAMINATION_CRITICAL_FINDING.md`) and are **not current** — the corrected
re-run (`scripts/phase7_hypothesis_s_cost_viability_corrected.py`, which existed and ran cleanly but whose
output had never been propagated into any document until this audit) gives: gross +65.81pt (p=0.0560, n=141)
→ HIGH-cost net +63.81pt (p=0.0644), cost = **3.04%** of gross at the HIGH tier (was 2.35%, below). The
qualitative conclusion (costs are immaterial to the decision) is unchanged; the specific cited numbers below
are historical record only — see `strategies/H_S_value_area_breakdown_reversion/STRATEGY_DETAILS.md` §7 for
the current, correct figures.

**Not a new hypothesis test.** Resolves the one outstanding item flagged as "likely immaterial... but
unverified" in `PHASE5_HYPOTHESIS_S_RESULTS.md` §4. Reuses this project's own established LOW/MEDIUM/HIGH
round-trip cost convention ($1.00/$2.00/$4.00, i.e. 0.5/1.0/2.0 MNQ points at $2.00/point), first set in Phase
4's H16 cost-viability work, not a fresh number invented for this check.

## Result

| Cost level | Net mean | p | Significant | Material | Cost as % of gross |
|---|---|---|---|---|---|
| Gross (no costs) | +84.96 pts | 0.0044 | — | — | — |
| LOW ($1.00 RT) | +84.46 pts | 0.0044 | Yes | Yes | 0.59% |
| MEDIUM ($2.00 RT) | +83.96 pts | 0.0044 | Yes | Yes | 1.18% |
| HIGH ($4.00 RT) | +82.96 pts | 0.0044 | Yes | Yes | 2.35% |

In dollar terms: gross mean ≈ $169.92/contract; even the HIGH-level round-trip cost ($4.00) is 2.35% of that.
**Significance and materiality are unaffected at every cost level.** This is expected given the trade's own
scale (5-day holds, ~85-point average moves) relative to typical CME micro-futures commission-plus-fee
structures (this project's own broker research found $0.25-$0.42/side across AMP, Optimus, and a third-party
Ironbeam estimate — all comfortably inside even the LOW convention) — but it is now verified, not asserted.

## What this does not resolve

Per RESEARCH_RULES.md §0.4's honesty requirement: the entry/exit fill assumption itself (fill at the classifying bar's
own close) remains an approximation inherent to 1-minute OHLCV data, not re-litigated here. This check answers
a narrower question — given that fill assumption, does the measured effect survive realistic cost layered on
top — and it does. It does not address slippage under unusually thin liquidity, nor does it substitute for the
Operational Deployment Readiness dimensions RESEARCH_RULES.md §0.14 requires before any deployment decision (execution
consistency, realistic reaction-time requirements, etc.) — none of that is in scope for a Phase 7 cost check.

## Disposition

Diagnostic, not logged against the variant budget. Combined with Phase 6's regime-conditioning check, H_S now
has two of its outstanding limitations addressed (cost, and one candidate explanation for 2022 ruled out) and
two still open: the untouched 2024/2025 holdout, and the staleness concern.
