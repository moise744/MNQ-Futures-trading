# Phase 10 — Hypothesis S Edge Classification (RESEARCH_RULES.md §0.17)

**Formal classification, synthesizing findings already established — not a new test.**

- **A (no statistical edge)**: Cleared. H_S survives block-bootstrap significance (p=0.0044) and materiality
  (42x the 2.0-point floor) on its pre-registered decision rule (`PHASE5_HYPOTHESIS_S_RESULTS.md`).
- **B (small but statistically real edge)**: Cleared. The effect is not merely nominally significant — it is
  the highest project-wide deflated Sharpe (DSR=0.9042) this project has ever produced, and its point estimate
  reproduces closely (+84.37 vs +84.96 pts) across 28 independent CPCV combinatorial partitions
  (`PHASE10_HYPOTHESIS_S_CPCV.md`), evidence of a real, stable signal rather than a single-window artifact.
- **C (economically tradable edge — survives realistic transaction costs at 1 contract, independent of account
  size, per v16.0)**: Cleared. Even the HIGH round-trip cost convention ($4.00) consumes only 2.35% of the
  gross mean (`PHASE7_HYPOTHESIS_S_COST_VIABILITY.md`). **H_S is Category C.**
- **D (scalable edge)**: **Not cleared — untested, not merely unresolved.** Per RESEARCH_RULES.md §0.17's Capacity
  Validation Requirement, Category D requires separate evidence at any position size beyond the validated 1
  contract: execution quality, liquidity, slippage, fill quality, drawdown behavior, and market-impact effects,
  all reassessed at the larger size. This project's OHLCV-only data cannot supply that evidence
  (`PHASE8_HYPOTHESIS_S_OPERATIONAL_READINESS.md` §5) — this is a structural data limitation, not a negative
  finding about scalability. H_S's classification stops at C until genuinely new evidence (order-book data, a
  live/paper-traded track record at size) becomes available.

## Summary

**H_S is classified Category C: an economically tradable edge, independent of account size, not yet assessed
for scalability.** This is the correct, complete classification given everything tested — it does not require
or imply anything about capital requirements (a separate Stage 2/3 question, already addressed:
`PHASE8_HYPOTHESIS_S_STRATEGY_ENGINEERING.md`, `PHASE8_HYPOTHESIS_S_ATR_STOP_COMPARISON.md`).
