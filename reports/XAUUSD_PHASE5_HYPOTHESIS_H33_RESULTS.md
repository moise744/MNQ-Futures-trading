# XAU/USD Phase 5 — Hypothesis H33 Results: Weekly Return Short-Term Reversal — FALSIFIED

**Track:** XAU/USD. **Phase:** 5. **Pre-registration:** `reports/XAUUSD_PHASE5_HYPOTHESIS_H33_PREREGISTRATION.md`,
frozen before this test ran — this track's first test at the weekly-resampled timeframe (every prior
own-price-action hypothesis was intraday/session-level or daily), sourced from the classic academic
short-horizon-reversal literature (Lehmann 1990, Lo & MacKinlay 1990).

## Result

**Gate 1: not significant, and nominally wrong-signed.** Correlation between last week's return and the
current week's return: **r = +0.0364**, 95% CI **[−0.0497, +0.1192]**, **p = 0.4104** (n = 816 weekly
observations, full 2003–2018 development block). The point estimate is positive (nominal weak continuation,
not the predicted reversal), though the confidence interval comfortably spans zero, so this is not a
wrong-signed *significant* result (which would trigger extra scrutiny per the H4 lesson) — simply a clean,
unremarkable null.

**Decision, applied exactly per the frozen rule: FALSIFIED** (p=0.4104 ≥ 0.05).

## DSR check

H33 Sharpe = −0.0409 (negative, consistent with the nominal wrong-signed point estimate under the reversal
construction — a fade-the-prior-week rule would have lost money on average, though not significantly).
Naive PSR ≈ 0.0000. Expected max Sharpe under null (N=33) = +0.8372. DSR ≈ 0.0000.

## Interpretation

The classic short-term reversal effect, extensively documented in the academic literature for equities and
some other asset classes at short (weekly-to-monthly) horizons, does not appear in XAU/USD's own weekly return
series over this project's ~15.5-year development block. This joins several other well-cited, external
literature-motivated hypotheses in this track (H3's 12-month momentum, H6's real-yield sensitivity, H13's
seasonal demand, H24/H25's oil-gold relationship) that did not replicate on gold's own data despite strong
general-literature support — a now-recurring pattern worth naming explicitly: **XAU/USD's own price-action and
macro-relationship behavior has repeatedly diverged from well-established equity/broad-market literature**,
more often than it has confirmed it (the clear exceptions being the benchmark/fixing effects, H27/H28, and the
scheduled-event volatility-regime pattern, H12/H30 — both benchmark/event-structure phenomena, not general
return-behavior regularities like this one).

## Disposition

**Closed as falsified (RESEARCH_RULES.md 0.17 Category A).** A different resampling anchor, block size, or a
monthly/2-week horizon instead of weekly would each be a new, separately-logged variant (0.19) — not pursued
here without a fresh, independent justification.

## Variant budget

Trial logged: `hypothesis_id="XAU_H33_weekly_short_term_reversal"`, trial_id 33, phase 5. **Cumulative XAU/USD
trial count: 33 of 50 declared — 17 remaining.**

## Track status

Thirty-three hypotheses tested. Seven Category B findings (H2, H20, H22, H23, H27, H28, H32 — none surviving
DSR). Two supported-descriptive-only volatility-regime findings (H12, H30). One confirmatory-but-untradable
regime study (H14). One corrected near-miss (H19). Twenty-four clean falsifications.
