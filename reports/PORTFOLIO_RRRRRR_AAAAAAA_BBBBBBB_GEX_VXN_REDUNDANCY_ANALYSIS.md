# Portfolio/Redundancy Analysis: Does GEX (Hypothesis RRRRRR) Carry Genuinely Independent Information from VXN (Hypotheses AAAAAAA/BBBBBBB)?

**RESEARCH_RULES.md 0.14 portfolio-characterization work — not a new hypothesis test, not logged against the variant budget.** Directly analogous to the already-established `PORTFOLIO_H_S_MONDAY_RTH_CORRELATION_ANALYSIS.md`, applied here for the first time to this project's own SUPPORTED magnitude-forecasting family: Hypothesis RRRRRR (dealer GEX predicts forward RTH range) and Hypotheses AAAAAAA/BBBBBBB (VXN, the Nasdaq-100-specific implied-volatility index, predicts forward opening/closing 30-minute range). Motivated by a real, honest question this project's own §1 mission ("discover as many genuinely independent edges as the evidence supports, not as many strategies as possible") requires answering before treating three separately-validated findings as three genuinely independent pieces of evidence.

## Method

`scripts/gex_vxn_correlation_and_joint_model_evidence_gathering.py`. Dev block (2020-2023), n=1,032 paired days — each MNQ trading day matched to GEX's own most recent published reading and VXN's own most recent close, both strictly prior to that trading day (matching RRRRRR's own already-verified lookup convention exactly).

## Result

**1. Raw predictor correlation**: GEX and VXN are moderately, not extremely, correlated with each other — r=−0.4208, p<0.0001. Not trivially redundant, but not fully independent either — a real, disclosed intermediate case, not a clean "yes" or "no."

**2. Joint OLS model** (GEX_z + VXN_z → forward RTH range, dev block): **both terms remain highly significant net of each other** (GEX_z coef=−25.41, p<0.0001; VXN_z coef=+44.55, p<0.0001). The joint R²=0.2539 is meaningfully higher than either predictor alone (GEX alone R²=0.1382; VXN alone R²=0.2163) — a genuine, substantial incremental improvement from combining them, not the redundancy that would leave the joint R² close to VXN's own already-larger standalone value.

## Interpretation

**GEX and VXN carry genuinely complementary, not redundant, information for forecasting MNQ's own forward range.** The moderate negative correlation between the two raw predictors is intuitive and mechanism-consistent (dealers plausibly grow more negative-gamma as implied volatility rises, since hedging becomes more reflexive in that regime) rather than evidence the two are measuring the same underlying thing. This meaningfully strengthens confidence that RRRRRR and AAAAAAA/BBBBBBB represent genuinely independent, complementary edges within this project's own magnitude-forecasting family — not one signal counted three times under different names.

**Not escalated to a new formal hypothesis**: this diagnostic characterizes the relationship between two already-independently-validated predictors (RRRRRR, AAAAAAA/BBBBBBB) — it does not itself propose a new predictive claim beyond what those already-closed hypotheses established, so a fresh dev/validation-gated trial is not the appropriate next step here (this is Stage 2 portfolio characterization, RESEARCH_RULES.md 0.14, not Stage 1 discovery). A genuinely fresh joint GEX+VXN model targeting AAAAAAA's or BBBBBBB's own specific opening/closing-window targets (rather than RRRRRR's own full-RTH-range target used here) is named as a legitimate, distinct future candidate if a formal trial is ever warranted — not pursued in this same pass.

## Disposition

Closed. Documentation/characterization only. **MNQ variant budget unaffected: 192 of 205 used, 13 remaining.**
