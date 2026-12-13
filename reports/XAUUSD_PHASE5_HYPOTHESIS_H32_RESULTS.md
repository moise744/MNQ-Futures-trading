# XAU/USD Phase 5 — Hypothesis H32 Results: Intraday Silver-to-Gold Lead-Lag — CATEGORY B (DSR-failed)

**Track:** XAU/USD. **Phase:** 5. **Pre-registration:** `reports/XAUUSD_PHASE5_HYPOTHESIS_H32_PREREGISTRATION.md`,
frozen before this test ran — reuses H20's proven cross-market intraday lead-lag construction, applied to
silver leading gold within the precious-metals complex, predicting co-movement continuation (opposite sign
convention from H20's own risk-off reversal mechanism).

**Note on execution**: this trial's own script initially ran far slower than any other trial in this track
(30+ minutes, a real, disclosed performance characteristic of the shared `block_bootstrap_correlation` module
at this trial's ~4.95M-row scale combined with a small block_size — see `config/project_config.yaml`'s
`performance_characteristic_disclosed` note) and was relaunched as a proper background job with its original,
frozen parameters unchanged. No statistical result was observed before the relaunch, so this is a pure
infrastructure/execution note, not a methodology adjustment.

## Result

**Gate 1: decisively passes, correctly signed, at every horizon tested.** Primary (k=5min): **r = +0.01905**,
95% CI **[+0.01730, +0.02100]**, **p = 0.0000** (n = 4,950,714 paired 1-minute observations — one of the
largest, most well-powered samples in this track). Secondary horizons also positive and decisive: k=1min
r=+0.02892 (p=0.0000), k=15min r=+0.01019 (p=0.0000) — the effect is strongest at the shortest horizon and
decays as the horizon lengthens, consistent with a genuine short-lived information-transmission signal rather
than a spurious artifact.

**Gate 2: fails, decisively.** Mean signed edge return (go with silver's own just-realized 1-minute direction,
measure gold's 5-minute-forward return) = **+0.0076 points** — against a mean worst-case round-trip cost of
**1.8807 points**, roughly **247× too small** to be tradable. **Decision: CATEGORY B.**

## DSR check

H32 Sharpe = +0.00061 (an extremely small per-period Sharpe, consistent with the tiny economic edge size
despite the decisive statistical significance). Naive PSR ≈ 0.0000. Expected max Sharpe under null (N=32) =
+0.8430. **DSR ≈ 0.0000** — fails, consistent with every other Category B finding in this track (H2, H20, H22,
H23, H27, H28).

## Interpretation

This closely mirrors H20's own result in shape: a genuine, highly statistically significant, correctly-signed
cross-market intraday information-transmission effect, decisively real given the enormous sample size this
track's minute-level data affords, but economically negligible — silver's own 1-minute move carries real,
measurable information about gold's next few minutes, and the market appears to incorporate it almost
completely within the same minute (the effect nearly triples in magnitude at k=1min vs. k=15min, exactly the
decay pattern expected of fast, efficient information transmission between two closely related, heavily-traded
instruments). This is now the **second** intraday cross-market lead-lag pair tested on this track (after
USDJPY→gold, H20) to show this identical pattern: real, decisive, and roughly two orders of magnitude short of
clearing realistic transaction costs — a genuinely informative convergence, not a coincidence specific to one
currency pair.

## Disposition

**Closed as Category B (DSR-failed) — RESEARCH_RULES.md 0.17 Category B, not eligible for deployment.** Testing the
reverse direction (gold leading silver) or extending to a third precious metal would each be a new,
separately-justified variant (0.19) — given this is now the second lead-lag pair to show the identical
"real-but-~250x-too-small" pattern, per RESEARCH_RULES.md 0.21 this specific template (raw intraday cross-market
lead-lag, untransformed) is a reasonable candidate for deprioritization absent a genuinely new angle (e.g. a
transformation that might concentrate the signal into fewer, larger moves rather than diluting it across every
minute — not proposed or tested here).

## Variant budget

Trial logged: `hypothesis_id="XAU_H32_silver_gold_intraday_leadlag"`, trial_id 32, phase 5. **Cumulative XAU/USD
trial count: 32 of 50 declared — 18 remaining.**

## Track status

Thirty-two hypotheses tested. Seven Category B findings (H2, H20, H22, H23, H27, H28, H32 — none surviving
DSR). Two supported-descriptive-only volatility-regime findings (H12, H30). One confirmatory-but-untradable
regime study (H14). One corrected near-miss (H19). Twenty-three clean falsifications.
