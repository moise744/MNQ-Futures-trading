# Phase 5 — Hypothesis U Results: Asian-Session-to-London-Session Reversion on MNQ — FALSIFIED

**Result: FALSIFIED — correctly signed, not significant.** Executed exactly as pre-registered in
`reports/PHASE5_HYPOTHESIS_U_PREREGISTRATION.md` — no definition, threshold, or decision rule was changed
after seeing output. Full console output and script: `scripts/phase5_hypothesis_u_asian_london_reversion.py`.
**This was the last trial in the declared 45-trial MNQ variant budget.**

## 1. What was tested

1,033 usable trading days (2020–2023 development block), each decomposed into an Asian-session return
(19:00 ET prior day → 03:00 ET) and the following London-session return (03:00 ET → 08:00 ET). Predicted a
negative correlation (a thin-liquidity Asian-session move partially reverting once deeper-liquidity London
trading resumes) — the same liquidity-vacuum mechanism already found genuinely real, though not cost-net
tradable, on XAU/USD (Hypothesis H2), tested here fresh on MNQ per RESEARCH_RULES.md 0.12's non-transfer principle.

## 2. Result

**Correlation: r = −0.0424, 95% CI = [−0.1153, +0.0331], p = 0.2788** (n = 1,033, well-powered). Correctly
signed (negative, as the mechanism predicts) but nowhere near the pre-registered α=0.05 significance bar —
the confidence interval comfortably spans zero.

**Decision, applied exactly per the frozen rule: FALSIFIED** (p=0.2788 ≥ 0.05).

## 3. Interpretation

The liquidity-vacuum-reversion mechanism that produced a genuine, replicated (if untradeable) result on
XAU/USD's OTC spot market does not replicate on MNQ's CME-listed futures market at this specific session-window
construction. This is informative, not merely a null to discard: it is a concrete instance of RESEARCH_RULES.md 0.12's
own stated principle in action — a mechanism validated on one instrument is, at most, a reasonable hypothesis
for a structurally different one, never inherited evidence — and the two markets' real structural differences
(XAU/USD OTC/quote-driven with no single exchange vs. MNQ's centralized, order-driven CME Globex book) offer a
plausible, though not separately tested, explanation: MNQ's Asian-session liquidity, while genuinely thinner
than its NY peak (§0 of the pre-registration, verified directly), may still be governed by a more centralized,
order-book-mediated price-discovery process than gold's fragmented OTC quote environment, potentially
dampening the specific "small numbers of participants push price around" dynamic the mechanism requires.

## 4. Disposition

**Closed as falsified (RESEARCH_RULES.md 0.17 Category A).** A different session-boundary definition, a
London→NY-session leg, or a magnitude-conditioned version (mirroring XAU/USD H14's large-move conditioning of
H2) would each be a new, separately-justified variant (0.19) — **not pursued here or in the immediate future**,
since this was deliberately the last trial in the declared MNQ budget.

## 5. Variant budget — MNQ budget now genuinely exhausted

Trial logged: `hypothesis_id="H_U_asian_london_session_reversion"`, raw trial_id 48, phase 5, fold "2020-2023
development block". Per `config/project_config.yaml`'s reconciled genuine-trial accounting: **45 of 45 declared
trials now used — 0 remaining.** Any further new MNQ Phase 5 hypothesis from this point forward requires the
owner's own explicit decision to raise the declared budget (RESEARCH_RULES.md 0.5/0.19) — it is not something to
propose or default into without that decision. Stage 2 execution-structure engineering on the already-validated
H_S (as already demonstrated this session with the stop-design and entry/exit-timing follow-ups, none of which
touched the budget) remains available as ongoing, budget-free work.
