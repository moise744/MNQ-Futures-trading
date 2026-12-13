# XAU/USD Phase 5 — Hypothesis H20 Results: Intraday USD/JPY → Gold Lead-Lag — CATEGORY B (trivially small effect size)

**Track:** XAU/USD. **Phase:** 5. **Pre-registration:** `reports/XAUUSD_PHASE5_HYPOTHESIS_H20_PREREGISTRATION.md`, frozen before this test ran. This time the H19-derived lagged-construction requirement was satisfied by design, not checked after the fact.

## Result

**Gate 1 PASSES. Gate 2 FAILS decisively — the effect size is trivially small relative to cost, despite overwhelming statistical significance.**

| Horizon | n | r | p |
|---|---|---|---|
| 1min | 4,908,958 | −0.01332 | 0.0000 |
| **5min (primary)** | **4,908,954** | **−0.01071** | **0.0000** |
| 15min | 4,908,944 | −0.00720 | 0.0000 |

Gate 2 (implied 5-minute trading rule): mean = **+0.0035 points**, p=0.0000, against a mean worst-case round-trip cost of **1.8773 points** — the cost is roughly **536× larger** than the mean return. **Final classification: Category B.**

## Why "p=0.0000 across the board" is not itself informative here, and must be read alongside effect size

At n≈4.9 million observations, essentially *any* non-zero correlation clears p<0.05 — this is a textbook illustration of why statistical significance and economic/practical significance are different questions, especially relevant at this track's largest-ever sample size. The correlation is genuinely non-zero and correctly signed at every tested horizon (1, 5, and 15 minutes), so there likely *is* a small, real, structural lead-lag relationship between USD/JPY and gold at the minute scale — but it explains a vanishingly small fraction of gold's minute-to-minute variance (r²≈0.0001 at the primary horizon) and produces an average edge roughly 500× too small to matter next to a single round-trip spread cost. This is the correct, disciplined resolution of H19's own open question: **the real relationship exists at minute-to-minute resolution, but it is real in the statistical sense only — not remotely close to economically exploitable, even at this track's most generous sample size.**

## Interpretation, relative to H19

H19 (daily lag) found a clean, uninformative null (r=−0.006, p=0.713, n=3,408). H20 (minute lead-lag) finds a genuine, if minuscule, structural relationship (r≈−0.01, p≈0, n≈4.9M) that H19's daily granularity was simply too coarse to detect at all — not because it wasn't there, but because a relationship this small only becomes statistically visible with a much larger, finer-grained sample. Both are honest, correct findings about *different* questions (does yesterday's FX move predict today's gold return — no; does this-minute's FX move predict the next-5-minutes' gold return — yes, but negligibly) — neither should be read as contradicting the other.

## Disposition

**Closed at Category B (RESEARCH_RULES.md 0.17) — statistically real, not remotely close to cost-net tradable.** Unlike H2 (roughly 7× short of cost) or H14's large-move-conditioned subset (roughly 3.5× short), this effect is roughly 500× short — no plausible regime-conditioning or position-sizing adjustment would close that gap. Not pursued further; no reasonable variant of this specific relationship is expected to become tradable.

## Variant budget

Trial logged: `hypothesis_id="XAU_H20_usdjpy_gold_intraday_leadlag"`, trial_id 20, phase 5. **Cumulative XAU/USD trial count: 20 of 50 declared.**

## Track status

Twenty hypotheses tested. Two Category B findings (H2, H20). One supported-descriptive-only (H12). One confirmatory-but-untradable regime study (H14). One same-day-co-movement artifact, corrected (H19). Fifteen clean falsifications. Zero Category C.
