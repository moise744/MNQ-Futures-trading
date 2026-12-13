# XAU/USD Phase 5 — Hypothesis H30 Results: Pre/Post-NFP Volatility Regime — SUPPORTED, DESCRIPTIVE ONLY

**Track:** XAU/USD. **Phase:** 5. **Pre-registration:** `reports/XAUUSD_PHASE5_HYPOTHESIS_H30_PREREGISTRATION.md`,
frozen before this test ran — a generalization check on H12's own construction (same statistical machinery,
shifted clock windows), testing a genuinely new scheduled-macro-data event (NFP) using freshly, fully-verified
acquired data (`data/external_macro/nfp_release_dates.csv`, 180 months, 2004–2018, built via
`scripts/download_nfp_calendar.py`).

## Result

**Gate 1: decisively passes, correctly signed.** Difference-in-differences (post-minus-pre-window realized
volatility, NFP days vs. non-NFP weekdays) = **+0.000344**, 95% CI **[+0.000300, +0.000393]**, **p = 0.0000**
(132 of 132 NFP release dates in the 2008–2018 sample had valid pre/post windows — perfect data coverage,
confirming the calendar-acquisition effort was accurate). **This decisively replicates H12's own
compression-then-expansion pattern around a completely different scheduled-event type** (a routine monthly
macro-data release, not a central-bank policy decision), on independently-built event-date ground truth.

**Disposition: SUPPORTED, DESCRIPTIVE ONLY** — identical framing to H12. A volatility-regime fact is not itself
a directional trading edge; this project owns no options data to monetize a volatility-only view, so no
Category A/B/C classification applies (RESEARCH_RULES.md 0.17), exactly as stated upfront in the pre-registration.

## DSR check — a critical caveat, not a second "passing" edge

H30 Sharpe = **+1.7501**. Naive PSR ≈ 1.0000. Expected max Sharpe under null (N=30) = +0.8581. **DSR = 1.0000.**

**This DSR value must not be read as "H30 survives multiple-testing correction as a validated edge."** The
same caveat already flagged for H12 in the 2026-08-10 DSR analysis (`XAUUSD_PHASE5_DSR_MULTIPLE_TESTING_ANALYSIS.md`)
applies here, more strongly: the logged series is a **volatility-difference statistic** (post-window vol minus
pre-window vol, per NFP day), not a price return series — computing a Sharpe ratio on it measures something
different in kind from every other trial's actual (or would-be) strategy return. H12's own volatility-statistic
Sharpe (+1.549) was already flagged as an outlier that disproportionately widened the DSR benchmark itself; H30
now adds a *second*, even larger (+1.750) volatility-statistic Sharpe to the same 30-trial population. Two
consequences, both disclosed rather than left implicit:

1. **H30's own "DSR=1.0000" is not evidence of a tradeable, validated edge** — there is no edge here to trade in
   the first place (Section above), so the DSR computation is being applied outside the domain it was built
   for. It is reported per the standing mandatory-DSR-check requirement, not because it changes this
   hypothesis's own descriptive-only disposition.
2. **The DSR benchmark computed for every *other* trial in this track is now contaminated by two
   volatility-statistic Sharpes (H12, H30) rather than one**, both non-comparable to genuine strategy-return
   Sharpes and both unusually large in magnitude. A sensitivity re-run of the DSR analysis excluding both H12
   and H30 from the trial population (not performed here — this results report is not the place to redo that
   batch analysis) would be a reasonable, low-cost methodology follow-up, flagged here for whenever the next
   periodic DSR review happens.

## Interpretation

This is a clean, informative generalization result: **H12's compression-then-expansion mechanism is not
specific to FOMC policy decisions** — it replicates, with a comparable or larger effect, around a structurally
different scheduled-event type (a routine monthly data release with no discretionary policy content).
This strengthens confidence that the underlying story (participants reduce activity ahead of a known
information-arrival instant, then rapidly reprice once it resolves) is a general feature of how this market
handles anticipated information events, not an FOMC-specific artifact — informative for how any *future*
scheduled-event hypothesis in this track should be framed (as an instance of a general phenomenon, not a novel
one each time), even though, like H12, it remains non-actionable without options data.

## Disposition

**Closed as supported, descriptive only (RESEARCH_RULES.md 0.17, not classified A/B/C)** — same category as H12. Not
eligible for deployment. A future options-data acquisition (per RESEARCH_RULES.md 0.18's stop-and-report protocol,
already invoked earlier this session for the blocked dealer-inventory leads) would be required before either
H12 or H30 could be re-evaluated as a genuine tradeable volatility edge.

## Variant budget

Trial logged: `hypothesis_id="XAU_H30_nfp_vol_regime"`, trial_id 30, phase 5. **Cumulative XAU/USD trial count:
30 of 50 declared.**

## Track status

Thirty hypotheses tested. Six Category B findings (H2, H20, H22, H23, H27, H28 — none surviving DSR properly
interpreted). Two supported-descriptive-only volatility-regime findings (H12, H30 — both decisive, both
non-tradable without options data, both with a DSR-benchmark contamination caveat now on record). One
confirmatory-but-untradable regime study (H14). One corrected near-miss (H19). Twenty-one clean falsifications.
