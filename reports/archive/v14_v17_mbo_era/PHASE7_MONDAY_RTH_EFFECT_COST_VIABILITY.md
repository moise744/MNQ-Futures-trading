# Phase 7 — Monday-RTH-Effect Transaction-Cost Viability

**Not a new hypothesis test.** Resolves the "no cost model has been applied" item flagged in
`reports/MONDAY_SESSION_EFFECT_CONSOLIDATED_STATUS.md` §3, for Hypothesis UU's RTH-component finding. Reuses
this project's own established LOW/MEDIUM/HIGH round-trip cost convention (0.5/1.0/2.0 MNQ points at
$2.00/point), first set in Phase 4's H16 cost-viability work and already applied to H_S in
`reports/PHASE7_HYPOTHESIS_S_COST_VIABILITY.md` — not a fresh number invented for this check. Script:
`scripts/phase7_monday_rth_effect_cost_viability.py`. Diagnostic, **not logged against the variant budget**,
same category as H_S's own Phase 7 check.

## Result

Reproduced UU's own gross RTH-component result exactly (n=205, mean=+25.8171pt, p=0.0072) before applying cost.

| Cost level | Net mean | p | Significant | Material | Cost as % of gross |
|---|---|---|---|---|---|
| Gross (no costs) | +25.8171 pts | 0.0072 | — | — | — |
| LOW (0.5pt RT) | +25.3171 pts | 0.0076 | Yes | Yes | 1.94% |
| MEDIUM (1.0pt RT) | +24.8171 pts | 0.0092 | Yes | Yes | 3.87% |
| HIGH (2.0pt RT) | +23.8171 pts | 0.0144 | Yes | Yes | 7.75% |

**Significance and materiality are unaffected at every cost level.** This is expected given the effect's own
scale (+25.82pt gross) relative to typical CME micro-futures commission-plus-fee structures at this project's
own established cost tiers — but it is now verified for this specific pattern, not assumed by analogy to H_S.

## What this does not resolve

Exactly the same scope limitation stated in H_S's own Phase 7 check: the fill assumption itself (entry/exit at
the classifying bar's own close/open) is an approximation inherent to 1-minute OHLCV data, not re-litigated
here. This check answers a narrower question — given that fill assumption, does the measured effect survive
realistic cost layered on top — and it does, at every tested tier. It does **not** address: slippage under
unusually thin liquidity specifically at the Monday RTH open (a plausible concern given this is exactly the kind
of session-open moment where liquidity can be thinner than mid-session); the Operational Deployment Readiness
dimensions RESEARCH_RULES.md 0.14 requires; PSR/DSR/CPCV (still not run, per the consolidated status doc's own §3);
signal/entry-layer design (0.2) — there is still no actual trading rule here, only a raw-edge cost check; or
independent out-of-sample confirmation (the pattern's own core evidentiary gap, unaffected by this check either
way).

## Disposition

Diagnostic only. Cost is not, and was never expected to be, the binding constraint on this pattern's own status
— its open question remains independent statistical confirmation, not economics. Updates
`reports/MONDAY_SESSION_EFFECT_CONSOLIDATED_STATUS.md` §3's open-items list (cost item now resolved; PSR/DSR/CPCV,
entry/exit design, and independent OOS confirmation remain open).
