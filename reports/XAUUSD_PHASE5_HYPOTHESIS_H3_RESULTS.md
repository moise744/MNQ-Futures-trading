# XAU/USD Phase 5 — Hypothesis H3 Results: 12-Month Time-Series Momentum — FALSIFIED

**Track:** XAU/USD. **Phase:** 5. **Pre-registration:** `reports/XAUUSD_PHASE5_HYPOTHESIS_H3_PREREGISTRATION.md`, frozen before this test ran. **Decision rule:** applied exactly as pre-registered (RESEARCH_RULES.md 0.20).

## Result

**FALSIFIED.** Correlation between 12-month lookback return and next 1-month holding return, full development block (2003-05 → 2018-12, monthly cadence): **r = −0.0018**, 95% CI **[−0.1554, +0.1667]**, **p = 0.964** — essentially zero, not remotely significant. n=176 monthly observations (April 2004 through November 2018, after the 12-month lookback burn-in and 1-month lead-out).

## Interpretation

This is a genuinely notable null, worth stating plainly rather than glossed over: the literature's own **canonical** time-series momentum specification (Moskowitz-Ooi-Pedersen's headline 12-month/1-month convention, one of the most extensively cross-asset-replicated findings in empirical finance) shows **no detectable signal at all** on gold's own ~15-year monthly return sequence — not a marginal miss, a point estimate essentially indistinguishable from zero. This does not mean TSM is "debunked" in general (it is well-evidenced across many other assets and samples); it means **this specific mechanism, at this specific specification, does not replicate on XAU/USD's own data**, and per RESEARCH_RULES.md §1's non-transfer rule, that is the only claim being made — no inference is drawn about gold's behavior outside this exact test, and no inference is drawn about TSM's validity on any other instrument.

Also worth noting for calibration: unlike H2 (a folklore-adjacent-flavored session claim, appropriately viewed with staleness suspicion), H3 tested one of the *best*-evidenced mechanisms in the corpus of candidates so far — its failure to replicate is a real, informative negative result about gold specifically, not a confirmation that testing well-evidenced mechanisms is pointless. Two of this track's first three tests have now been null/sub-tradable (H1 falsified, H3 falsified) and one Category B (H2) — an entirely normal early ratio, consistent with the MNQ track's own long-run experience (54 of 56 candidates null there too).

## Disposition

**Closed as falsified (RESEARCH_RULES.md 0.17 Category A).** Per 0.22, reopening would require a materially different reason — a different lookback/holding specification is a new, separately-logged variant (0.19) with its own justification, not a free re-run of this result with different numbers until one works. No such variant is proposed here.

## Variant budget

Trial logged: `hypothesis_id="XAU_H3_12m1m_time_series_momentum"`, phase 5. **Cumulative XAU/USD trial count: 3 of 50 declared.**

## Next step

Per the Phase 4 queue, candidate #4 — **intraday mean-reversion after large directional moves** — is next.
