# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis GG Pre-Registration: CPI Release-Day Volatility Impact

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5, trial 37 of the declared 40 (administrative
correction: originally drafted as "trial 33," but the CPI-calendar extension needed to test it was blocked for
two full rounds — see `reports/FXGOLD_CPI_CALENDAR_EXTENSION_DATA_BLOCKER.md` — during which USD/JPY's own
ledger advanced to 36 trials on other hypotheses; the actual logged trial number is 37, auto-assigned by
`log_trial()` at execution time, not hand-picked — this correction is purely administrative and changes
nothing about the hypothesis, construction, or decision rule below, all of which remained frozen exactly as
originally drafted). **Status:** FROZEN before any result is seen (RESEARCH_RULES.md 0.20). A genuinely new
scheduled-event type for this track — CPI (a labor-market-adjacent but distinct inflation-data release),
mirroring Hypothesis I's own successful FOMC meeting-tier design and Hypothesis O's own NFP replication of it,
applied to a third, structurally different
event type.

## 1. Candidate and mechanism family — a genuinely new scheduled-event type, new infrastructure required

Hypothesis I (FOMC SEP-vs-intermeeting meetings) found this track's only other SUPPORTED result (alongside
AA), a magnitude/impact-comparison design testing whether a scheduled event's own reaction is systematically
LARGER than an ordinary day's, not which direction price moves. Hypothesis O replicated the identical design
on NFP release days and found a decisively uninformative null (dev p=0.6352). This hypothesis tests the same
design on **CPI release days** — the third distinct scheduled-macro-event type tested this way on this track,
after a central-bank-decision type (FOMC) and a labor-market type (NFP). CPI is a genuinely different kind of
release: a single, closely-watched inflation print with direct, immediate discount-rate-channel implications
(higher-than-expected CPI → hawkish Fed repricing → dollar strength, and vice versa) — a plausible reason its
own reaction magnitude could differ systematically from an ordinary day's, testable without any directional
claim.

**New infrastructure required and built this round**: `data/external_macro/cpi_release_dates.csv` previously
covered only 2020-2023 (an MNQ-track artifact, `scripts/download_cpi_calendar.py`). Extended via
`scripts/extend_cpi_calendar_2008_2024.py`, reusing the exact same already-verified method (BLS's own
per-release archive PDF at a predictable URL, probed across CPI's own typical release-day window,
RESEARCH_RULES.md 0.11) to cover 2008-01 through 2024-12 — this track's own standard dev+validation window. Verified
before running the full extraction: the archive URL pattern resolves cleanly (HTTP 200) for real historical
CPI release dates as far back as 2008, once the request includes the same Accept/Accept-Language headers
already used in the base script (an initial probe using only a User-Agent header spuriously 403'd, confirming
the WAF is header-sensitive, not date-range-limited — a genuine, disclosed finding about this specific data
source, not a data-availability blocker per 0.18).

**Named participant**: unchanged from this track's own rate-differential and FOMC/NFP-magnitude families —
rate-sensitive global capital repricing US Fed-policy expectations off a scheduled inflation print.

## 2. Construction — frozen, identical to Hypotheses I/O except the event-date source

For each CPI release date, the absolute log return from that day's open to the close 2 trading days later
(`|2-day price reaction|`), reused verbatim from Hypotheses I and O. Compared against the same statistic on
every ordinary (non-CPI) trading day in the same block.

**Statistical tool**: `block_bootstrap_difference` (`engine.features.significance`), identical to Hypotheses I
and O — a magnitude/impact-comparison test, not a directional correlation.

## 3. Sample period and split — the track's own standard three-way split

Development block: 2008-01-01 to 2021-12-31. Validation block: 2022-01-01 to 2024-12-31. Holdout: 2025-01-01
to present, reserved, untouched (also unreachable by the newly-extended CPI calendar, which stops at
2024-12 by design).

## 4. Statistical test and decision rule

Gate 1 (dev block): `block_bootstrap_difference` on (CPI-day, ordinary-day) `|2-day reaction|`, α=0.05,
predicted sign positive (CPI days show LARGER average reactions). Gate 2 (validation block): identical
construction, run and reported regardless of Gate 1's outcome for transparency, decisive only if Gate 1 first
passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level only (0.2) — a volatility-magnitude finding, not a directional
  trading signal.

## 5. Variant-budget logging

`hypothesis_id="FXGOLD_USDJPY_GG_cpi_volatility_impact"`, phase 5, trial 33 of the declared 40.

## 6. What this pre-registration explicitly does not claim

If supported, this says only that CPI release days carry systematically larger 2-day reactions than ordinary
days — it says nothing about direction, is not yet cost-net, not execution-tested, and rests on the newly-
extended CPI calendar's own coverage (disclosed count reported alongside the result). Raw edge only (0.2/0.20).
