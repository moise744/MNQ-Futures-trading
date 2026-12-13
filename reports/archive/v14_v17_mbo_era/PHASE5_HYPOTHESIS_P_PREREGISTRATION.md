# Phase 5 — Hypothesis P: Mechanism Development + Pre-Registration
## Pooled Scheduled-Macro-Announcement Drift on MNQ (FOMC + CPI + NFP)

**Status: mechanism developed and stated below; pre-registration fixed BEFORE any result is computed.**
Directly addresses Hypothesis F's own disclosed, pre-registered power limitation (`PHASE5_HYPOTHESIS_F_
PREREGISTRATION.md` §4: "only 31 events exist in the entire development block... this test will have
limited statistical power"), a real, credible candidate identified in `MNQ_EDGE_DISCOVERY_PHASE_SURVEY.md`
Category 6 and blocked for two full owner-directed sessions specifically on **data verification**, not
mechanism or power grounds — CPI and NFP release dates could not be independently verified through any tool
available in this environment (BLS.gov, FRED/ALFRED, and DOL.gov are all domain-blocked). **This blocker is
now resolved** (§0) via a verified third-party source, unblocking a candidate that has been sitting ready,
fully designed in principle, since 2026-08-04.

## 0. Data verification (done before any design work, per this project's own standing discipline)

**FOMC dates**: reused verbatim from Hypothesis F's own already-verified list (31 dates, 2020–2023, checked
directly against the Federal Reserve's own published calendars) — not re-derived, per RESEARCH_RULES.md §0.11's "do
not rebuild what already works."

**CPI and NFP dates**: extracted from the Kaggle "Economic Calendar US 2015–2024" dataset (investing.com-
sourced, `data/econ_calendar/Economic_calendar_US.csv`, downloaded 2026-08-06 via Kaggle's public,
unauthenticated dataset-download API — no login required for this public dataset), via
`scripts/build_econ_calendar_dataset.py`. **Verified against two independent, hand-checkable ground-truth
dates before being trusted**, per this project's "verify via boundary case" discipline:
1. CPI (YoY) for January 2023 data: file shows release date 2023-02-14 — matches BLS's own archived-press-
   release URL naming convention (`cpi_02142023.htm`, independently found via web search the same session)
   exactly, byte-for-byte on the date.
2. Nonfarm Payrolls for December 2023 data: file shows release date 2024-01-05, a **Friday** — consistent
   with NFP's standard "first Friday of the month" release convention.

**One genuine, disclosed data-quality gap**: the November 2022 CPI release is missing its "CPI (YoY)" row in
this source (though "CPI (MoM)," "Core CPI (MoM)," and "Core CPI (YoY)" are all present for that date) — an
isolated scraping gap in the third-party source, not a systematic problem. **Resolved by using CPI (MoM)
release dates as the operational CPI event-date definition throughout** (complete, 48/48 months in the
development block), not by estimating or recalling the missing YoY figure from memory. This affects only
which CPI *sub-metric's value* is available for context — the release **date** itself (which is all this
signal needs) is unaffected, since MoM and YoY are announced simultaneously in the same release.

**Event counts, 2020–2023 development block**: FOMC 31 (from Hypothesis F), CPI 48 (48/48 months), NFP 48
(48/48 months) = **127 raw event-days, 126 distinct** after removing exactly one coincidence (2020-06-10, a
CPI+FOMC same-day overlap) — roughly **4.1x Hypothesis F's own 31-event sample**, directly addressing its
disclosed power limitation.

## 1. Mechanism (RESEARCH_RULES.md §0.6 — name the loser)

**Generalizes Hypothesis F's own mechanism, per the specific academic finding that motivated this
candidate**: Savor & Wilson (2013, *Journal of Financial and Quantitative Analysis*, "How Much Do Investors
Care About Macroeconomic Risk? Evidence from Scheduled Economic Announcements") document that equity index
returns and Sharpe ratios are systematically elevated on days when *any* major scheduled macro announcement
occurs — not a Fed-specific phenomenon, but a general compensated-risk-bearing response to *any* known,
dated resolution of material economic uncertainty. **Named loser**: the same population as Hypothesis F —
risk-averse participants who systematically de-risk ahead of a scheduled uncertainty-resolution event,
forgoing the expected-return compensation collected by those willing to hold through it — now generalized
from FOMC-specific event risk to the full class of scheduled announcements Savor & Wilson's own evidence
covers (monetary policy, inflation, and employment data alike being the three most-watched, most
market-moving scheduled US releases).

**This is a new hypothesis, not a reopening of Hypothesis F**, per RESEARCH_RULES.md §0.22: F tested a narrower event
set (FOMC only) and remains closed at that specification; this test pools a *materially larger, differently
constructed* event set grounded in the same academic source's own broader claim, directly motivated by F's
own disclosed power limitation — exactly the "new external evidence removing a data blocker" reopening-style
justification named in §0.22, expressed here as a new, separately-registered hypothesis rather than a
retroactive edit to F.

**Staleness gate, restated from Hypothesis F and equally applicable here (§0.7)**: this is published, well-
known academic literature (2013), not an obscure idea — the elevated bar for trusting a positive result
applies with equal force here.

## 2. Signal definition (fixed, not tuned)

- **Data**: daily bars, front-month continuous, roll-adjusted, 2020–2023 development block only. Identical
  loading path to Hypothesis F.
- **Event set**: the union of FOMC (31), CPI (48), and NFP (48) dates, de-duplicated to 126 distinct
  event-days (§0). No event type is weighted differently from another — Savor & Wilson's own finding treats
  the announcement *class* uniformly, not FOMC as primary and CPI/NFP as secondary.
- **Signal**: LONG, entered at the close of the trading day immediately preceding each event date (T−1) —
  identical convention to Hypothesis F. One-directional by construction (the mechanism predicts elevated
  returns pre-announcement, not merely elevated volatility in either direction).
- **Horizons**: 1, 2, 3, 5 trading days forward from T−1's close — identical to Hypothesis F, for direct
  comparability. Horizon 1 is the core prediction; horizons 2/3/5 are the same mechanism-consistency check
  Hypothesis F used, not additional chances at significance.

## 3. Baseline this must beat

Unconditional mean forward return at each horizon across every day in the 2020–2023 window — identical
convention to every prior Phase 5 hypothesis, including F.

## 4. Significance testing

`block_bootstrap_mean`, block size = 2 trading days — **reused unchanged from Hypothesis F**, with the same
stated reasoning still applying: even pooled, FOMC/CPI/NFP events remain spaced closely enough together in
some months (e.g., CPI and NFP can fall within the same 1-2 week window) that a small block guards against
adjacent-event correlation without being an arbitrary new choice. Two-sided test, α = 0.05.

**Power note, stated in advance**: 126 events is a meaningfully larger sample than F's 31, but still smaller
than most Phase 5 hypotheses (159–3,625 signals) — this test is better-powered than F, not fully powered in
the sense of this project's larger intraday tests.

## 5. Decision rule, fixed in advance

**Identical structure to Hypothesis F**, for direct methodological comparability:

**H_P (pooled scheduled-announcement drift) is supported if:**
1. Horizon 1 is statistically significant (α=0.05), positive, and exceeds the baseline by the materiality
   floor below.
2. **Economic materiality**: excess over baseline at horizon 1 ≥ **2.0 MNQ points**.
3. **Mechanism-consistency check**: none of horizons 2/3/5's excess over baseline may "dwarf" horizon 1's —
   defined precisely as in Hypothesis F: a later horizon's excess exceeding horizon 1's excess by more than
   2× **and** itself being at least the materiality floor. If any later horizon dwarfs horizon 1 by this
   definition, H_P is not supported even if horizon 1 alone is nominally significant.

If not met, **H_P is falsified at this specification** — closed, not queued for a different event-set
composition, weighting, or window definition after seeing results.

## 6. Honest limitations, stated in advance

- **Event-type composition is not separately analyzed by the decision rule.** Whether any positive result is
  driven disproportionately by one event type (e.g., FOMC alone, replicating F) versus genuinely spread
  across all three is reported descriptively in the results (a natural, low-cost breakdown, not an additional
  decision-rule test or a new trial), but the pre-registered decision rule above is evaluated on the full
  pooled set only, exactly as designed.
- **This test does not, and cannot, use 2024 or 2025 data** — the source dataset's own coverage window
  (2015–2024) would technically permit a 2024 replication check with verified dates, but 2024 is this
  project's validation block and 2025 remains the untouched one-shot holdout; neither is used here.

## 7. Variant budget

1 trial. Logged via `engine.variant_budget.log_trial`, bringing the cumulative count to 38/45 once run.
