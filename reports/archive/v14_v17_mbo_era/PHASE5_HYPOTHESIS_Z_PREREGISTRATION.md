# Phase 5 — Hypothesis Z: Mechanism Development + Pre-Registration
## Pre/Post-CPI Volatility Regime on MNQ

**Status: mechanism developed and stated below; pre-registration fixed BEFORE any result is computed.** Fifth
new MNQ Phase 5 hypothesis under the v17.3-raised 55-trial budget. A further generalization check on the
scheduled-information-arrival volatility-regime mechanism (Hypotheses V/FOMC and W/NFP, both SUPPORTED
decisively) — this time to the Consumer Price Index (CPI) release, a genuinely new scheduled-event type never
tested on **either** track (XAU/USD's own H12/H30 covered FOMC and NFP only). Requires new data acquisition
(a CPI release-date calendar), fully disclosed below.

## 0. Why this candidate, honestly

Hypotheses V and W established, decisively and independently, that MNQ's realized volatility compresses before
and expands after both a central-bank policy decision (FOMC) and a routine monthly employment release (NFP) —
the same pattern XAU/USD's own H12/H30 pair found on gold. CPI is arguably the single most closely-watched
scheduled US macro release for a rate-sensitive equity index in the current inflation-focused monetary-policy
environment, and testing it is not merely "a third confirmation of the same thing" — it is the first time this
mechanism is tested against a genuinely new event type on **any** track, extending the evidence base for
whether this is a general scheduled-information-arrival phenomenon (as the FOMC/NFP pattern, replicated
independently on two structurally different instruments, increasingly suggests) rather than assuming it without
checking a third, different event type.

**Data provenance, genuinely new this trial**: BLS's own historical Consumer Price Index release archive
(`bls.gov/news.release/archives/cpi_<MMDDYYYY>.pdf`), the same proven per-release-archive-probing method
already used for the NFP calendar (`scripts/download_nfp_calendar.py`), adapted for CPI's own release-date
pattern (no clean "first Friday"-style day-of-week rule — CPI is released on a weekday, typically the 10th
through 16th of the month; candidate dates probed across days 8–18, not anchored to a specific weekday) —
`scripts/download_cpi_calendar.py`, `data/external_macro/cpi_release_dates.csv`. **48 of 48 months found** for
the 2020–2023 sample period, a clean, fully successful acquisition with no disclosed data gaps.

## 1. Mechanism (RESEARCH_RULES.md §0.6 — name the loser)

Identical in kind to Hypotheses V and W: participants withdraw from active price discovery ahead of a known,
scheduled information event (the CPI release, 8:30 ET), compressing realized volatility, then rapidly
incorporate the new information once it resolves, expanding volatility. For MNQ specifically, CPI has a
particularly direct channel: inflation surprises move Fed rate-path expectations, which mechanically re-price
a growth/duration-heavy index (Nasdaq-100) more than most.

**Named loser**: participants who maintain active positions through the scheduled information-arrival window
at ordinary size, rather than reducing exposure beforehand.

## 2. Mechanism-timeframe compatibility check (RESEARCH_RULES.md §0.16)

Identical to Hypotheses V and W — hour-scale scheduled-event mechanism. Data: already-owned MNQ 1-minute
continuous front-month OHLCV + the newly-built CPI release-date calendar.

## 3. Signal definition — fixed before any result is computed, identical machinery to Hypotheses V/W

**Data**: `engine.corpus.load_continuous_front_month`, 2020-01-01 to 2023-12-31 (standard MNQ development
block). `America/New_York` timestamps.

`pre_vol[day]` = std of 1-minute log returns within **07:30–08:30 ET** (the hour immediately before the 8:30
ET CPI release).
`post_vol[day]` = std of 1-minute log returns within **08:30–09:30 ET** (the hour immediately after).
`diff[day] = post_vol[day] - pre_vol[day]`, computed for every weekday in the sample.
`is_cpi[day]` = whether `day` is in the CPI release calendar.

## 4. Statistical test and decision rule — identical to Hypotheses V/W

**Gate 1**: difference-in-differences — `block_bootstrap_difference(diff on CPI days, diff on non-CPI
weekdays, block_size_a=3, block_size_b=5, n_bootstrap=2000, seed=0)`. Requires **both** p<0.05 **and** a
positive point estimate.

**No Category B/C classification is possible** — identical reasoning to V/W and XAU/USD H12/H30: a
volatility-regime fact is not a directional trading edge without options data this project does not own for
MNQ. If Gate 1 passes, disposition is **"supported, descriptive only"** (RESEARCH_RULES.md 0.17).

## 5. Variant budget

1 trial. Logged via `engine.variant_budget.log_trial` as `H_Z_cpi_vol_regime`. Genuine count 50/55 once
logged, 5 remaining.

## 6. What would make this a new hypothesis rather than a variant (0.19)

A different pre/post window length, testing PPI or another scheduled release instead of CPI, or extending the
sample period would each be a new, separately-logged variant — not pursued here without a fresh, independent
justification. **This is explicitly noted as likely the last scheduled-macro-event vol-regime generalization
worth testing for now** — having established the pattern across FOMC, NFP (both tracks), and now CPI, a fourth
event type would need a specifically new reason beyond "one more confirmation."
