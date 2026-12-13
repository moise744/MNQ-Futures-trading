# MNQ Phase 5 — Hypothesis JJJ Results: SUPPORTED — Dollar Strength Effect Passes All Three Gates Cleanly

**Result: SUPPORTED under its own frozen decision rule.** A strengthening US dollar predicts a same-day
decline in MNQ (and vice versa) — correctly signed, statistically significant, and cost-clearing on both the
dev block AND the untouched 2024 validation block, with well-powered samples on both sides (n=995 dev, n=249
validation). Executed exactly as pre-registered in `reports/PHASE5_HYPOTHESIS_JJJ_PREREGISTRATION.md`.
Script: `scripts/phase5_hypothesis_jjj_dollar_index_mnq.py`. **This is the strongest, cleanest single MNQ
result produced during this entire hunting session.**

## 1. Result

| Block | n | r | p | Mean edge (pts) | Sharpe | vs. 2.0pt floor |
|---|---|---|---|---|---|---|
| Dev (2020-2023) | 995 | −0.2991 | 0.0000 | +46.00 | +0.2371 | Clears |
| **Validation (2024)** | **249** | **−0.1793** | **0.0060** | **+35.01** | **+0.1616** | **Clears** |

**Gate 1 (dev correlation, predicted negative): PASS. Gate 2 (dev cost floor): PASS. Gate 3 (validation
correlation, predicted negative): PASS.** Decision: **SUPPORTED**.

## 2. Why this is notably stronger evidence than the rates-channel family (FFF/GGG/HHH)

Unlike every trial in the just-closed rates-channel family (all correctly-signed and dev-significant, all
falling short on validation for various reasons), JJJ's validation-block result is **independently, cleanly
significant on its own terms** (p=0.0060), not a near-miss. The validation sample (n=249) is also
substantially larger than FFF's (n=52) or HHH's (n=14), and larger than GGG's (n=260) is comparable —
meaning this is not merely "passed because the test had less power to fail," the effect held up on a
reasonably well-powered independent sample.

## 3. Mechanism discussion

The stated mechanism (dollar strength pressures multinational tech earnings via currency translation and
export-competitiveness effects) is well-documented in equity-analyst commentary, not a novel claim — this
result is a rigorous confirmation of a plausible, previously-unformalized-for-MNQ narrative, not a discovery
of a previously-unknown relationship. The same general limitation already disclosed for the rates-channel
family and for XAU/USD's own H47 applies here too: **this is a same-day, contemporaneous pairing** — both the
dollar index and MNQ could be reacting to the same intraday macro catalyst (Fed commentary, growth data,
risk-on/risk-off shifts) rather than one causally anticipating the other. This does not invalidate the
result's statistical reality, but it is relevant to how confidently it should be treated as a genuinely
anticipatory, tradeable signal versus a coincident indicator of that day's macro tone.

## 4. Not yet declared Category C / fully validated — next steps

Per RESEARCH_RULES.md 0.5's own full-toolkit requirement, passing the three-gate decision rule is necessary but not
sufficient — DSR, CPCV, and PBO have not yet been run on this candidate. Given the strength of this result,
these are being run immediately as budget-free diagnostics (matching the precedent set for H_S, H43-H47, and
the FFF/GGG/HHH family) before any stronger claim is made.

## 5. Variant budget

MNQ trial, spending 1 of 9 remaining. **MNQ track: 87 of 95 used, 8 remaining.**

## 6. DSR check (mandatory) — FAILS, and surfaced a second MNQ benchmark bug

Running the mandatory DSR check on JJJ found the top-Sharpe trial in the whole MNQ ledger
(`H_BB_closing_vol_premium_0dte_growth`, Sharpe +2.4844) was logging a **volatility ratio**, not P&L — the
same category error already fixed once for 4 other trials, missed for this one. Corrected benchmark:
sr0=0.30713 (down from a once-corrected-but-still-contaminated 0.71379). **JJJ's own DSR against the fully
corrected benchmark: Sharpe=+0.16158, DSR=0.009070 — still a decisive fail**, unlike XAU/USD's H47 where an
analogous fix flipped the result. Full detail, and the project-wide "best trial" DSR correction this also
triggers (0.6975 → 0.621077, a different trial): `reports/MNQ_VARIANT_BUDGET_DSR_BENCHMARK_SECOND_
CORRECTION.md`.

**Honest disposition, restated**: JJJ passes its own frozen 3-gate decision rule (correlation + cost, on both
dev and validation blocks) — that result stands, unchanged. But per RESEARCH_RULES.md 0.5's full-toolkit requirement,
this is **not** Category C / fully validated — DSR is a decisive fail. This mirrors, not contradicts, the
"SUPPORTED under one rule ≠ fully validated" distinction already applied consistently throughout this session
(H47, FFF, GGG, HHH).
