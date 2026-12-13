# MNQ Overnight Efficiency → Full-Day Continuation — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.200)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. MNQ-OHLC ledger unaffected (3/60 used).

## 1. Motivation

A genuinely distinct time-horizon test of overnight efficiency (Kaufman's Efficiency Ratio, first used in v22.187): does HIGH overnight efficiency predict the *full RTH session's* own net directional continuation (open-to-close), rather than merely the early-open reaction already tested in v22.187 (5/10/15-minute horizons, NULL for discrimination)? Not a rescue of v22.187's own closed result (Part I §12) — a materially different target horizon, independently motivated by the idea that genuine overnight conviction might take the whole session to express itself.

**Mechanism, named loser, both tested equally**: HIGH-EFFICIENCY/FULL-DAY-CONTINUATION vs. LOW-EFFICIENCY/NO-EDGE.

## 2. Construction

`scripts/mnq_gap_efficiency_fullday_continuation_evidence_gathering.py`. Reuses the identical overnight-gap and overnight-range/efficiency infrastructure from v22.187 verbatim; target = full RTH session return (close vs. open), signed onto the gap's own direction.

## 3. Result

| Block | Group | n | mean | p | Lean |
|---|---|---|---|---|---|
| Development | High efficiency | 258 | +0.001787 | **0.0000** | Full-day continuation (SIG) |
| Development | Low efficiency | 258 | +0.000315 | 0.653 | Full-day continuation (ns) |
| Validation | High efficiency | 258 | −0.000661 | 0.229 | Full-day reversal (ns) |
| Validation | Low efficiency | 258 | −0.000078 | 0.853 | Full-day reversal (ns) |

Development's high-efficiency group is decisively significant, matching the predicted direction. Validation fades and flips sign in both groups, though not significantly.

## 4. Classification

**MARGINAL.** A real, decisively significant development-block effect (p=0.0000) for the high-efficiency subgroup specifically — the low-efficiency group shows no comparable effect in development, a directionally sensible discrimination — but validation does not confirm and drifts toward the opposite sign. Consistent with this program's own recurring "real dev effect, fades/flips in validation" shape.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
