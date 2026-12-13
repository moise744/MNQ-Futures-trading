# Phase 5 — Hypothesis AA: Mechanism Development + Pre-Registration
## Post-NVIDIA-Earnings Volatility Regime on MNQ (Single-Constituent Concentration Risk)

**Status: mechanism developed and stated below; pre-registration fixed BEFORE any result is computed.** Sixth
new MNQ Phase 5 hypothesis under the v17.3-raised 55-trial budget — the last remaining candidate before this
project's own resource-allocation discipline (0.21) calls for treating the 5-slot MNQ budget as scarce.
**Genuinely MNQ-native, sourced from a fresh WebSearch discovery pass, not ported from the XAU/USD track**
(gold has no earnings-driven single-constituent concentration mechanism — this is structurally impossible to
have come from that track).

## 0. Why this candidate, honestly

A fresh discovery search on Nasdaq-100/MNQ-specific mechanisms (not general equity-index literature already
mined via the original 56-candidate MNQ catalog) surfaced a specifically-cited, repeatedly-observed practitioner
claim: NVIDIA's own earnings releases have become uniquely, disproportionately market-moving for the Nasdaq-100
given its outsized and growing index weight, with one source specifically quantifying "NQ daily ATR expands by
20-35% compared to non-earnings periods" during peak earnings weeks and citing NVIDIA's 2024 earnings reaction
by name. This is a genuinely different mechanism TYPE from every prior MNQ hypothesis in this session
(V/W/Z tested broad macro-scheduled events; this tests single-constituent concentration risk within a
market-cap-weighted index) — a mechanism that could only exist for an equity index, not for gold, satisfying
the owner's own explicit instruction this round to source mechanisms independently of the gold track.

**Data provenance, genuinely new this trial**: NVIDIA's own quarterly earnings-release dates, 2020–2023,
sourced directly from SEC EDGAR's own filing history (`scripts/build_nvda_earnings_calendar.py`,
`data/external_macro/nvda_earnings_dates.csv`) — ground truth (SEC 8-K Item 2.02, "Results of Operations and
Financial Condition"), not a third-party blog's list. 17 dates found (one extra vs. the usual 16 for 4
years×4 quarters: NVIDIA filed a preliminary Q2 FY23 results warning on 2022-08-08 ahead of full results on
2022-08-24, both genuine "results of operations" disclosures, both kept and disclosed).

## 1. Mechanism (RESEARCH_RULES.md §0.6 — name the loser)

The Nasdaq-100 is a market-cap-weighted index increasingly concentrated in a small number of mega-cap
constituents; NVIDIA in particular has grown into one of the index's largest weights and is repeatedly,
specifically cited as capable of moving the entire index on its own earnings news, given both its direct index
weight and its role as a bellwether for the broader AI/semiconductor narrative that other mega-cap constituents
are also priced against. Participants withdraw from active price discovery ahead of this specific,
after-hours-scheduled information event, compressing MNQ's realized volatility beforehand; once results are
released (~16:20–16:30 ET) and absorbed, volatility expands sharply as the index re-prices around the new
information — the same general scheduled-information-arrival mechanism already validated three times this
session (Hypotheses V/FOMC, W/NFP, Z/CPI), now tested against a single-company, after-hours-timed event
instead of a broad macro, intraday-timed one.

**Named loser**: participants who maintain active MNQ positions through NVIDIA's own known, scheduled earnings
release without accounting for its outsized, disproportionate index-level impact — the counterparty to those
who reduce exposure specifically around this one company's own information-arrival window.

## 2. Mechanism-timeframe compatibility check (RESEARCH_RULES.md §0.16)

Single-constituent concentration-risk mechanism, hour-scale by construction (the "institutional execution"
and "macroeconomic forces" rows of 0.16's table both partially apply — this sits between them: a
company-specific event with index-wide, macro-scale consequences). Data: already-owned MNQ 1-minute continuous
front-month OHLCV + the newly-built NVDA earnings calendar.

**A genuine construction difference from Hypotheses V/W/Z, disclosed upfront**: NVIDIA reports **after** the
regular cash session closes (publicly confirmed ~16:20–16:30 ET), not at a fixed intraday time like FOMC
(14:00 ET), NFP (8:30 ET), or CPI (8:30 ET). The pre/post windows below are chosen to bracket this
after-hours release, not copied unexamined from the earlier three hypotheses' own intraday-timed windows.

## 3. Signal definition — fixed before any result is computed

**Data**: `engine.corpus.load_continuous_front_month`, 2020-01-01 to 2023-12-31 (standard MNQ development
block). `America/New_York` timestamps.

`pre_vol[day]` = std of 1-minute log returns within **15:00–16:00 ET** (the last hour of the regular cash
session, immediately before the typical release window).
`post_vol[day]` = std of 1-minute log returns within **16:00–17:30 ET** (a 90-minute window bracketing the
~16:20–16:30 ET release and its immediate aftermath — wider than the 1-hour windows used for V/W/Z, because
the exact release minute varies release-to-release and this project only has the filing *date*, not a
verified exact minute, for each historical release).
`diff[day] = post_vol[day] - pre_vol[day]`, computed for every weekday in the sample.
`is_nvda[day]` = whether `day` is one of the 17 NVIDIA earnings-release dates.

## 4. Statistical test and decision rule

**Gate 1**: difference-in-differences — `block_bootstrap_difference(diff on NVDA-earnings days, diff on
non-NVDA-earnings weekdays, block_size_a=3, block_size_b=5, n_bootstrap=2000, seed=0)`. Requires **both**
p<0.05 **and** a positive point estimate.

**No Category B/C classification is possible** — identical reasoning to V/W/Z: a volatility-regime fact is not
a directional trading edge without options data this project does not own for MNQ. If Gate 1 passes,
disposition is **"supported, descriptive only"** (RESEARCH_RULES.md 0.17).

## 5. Variant budget

1 trial. Logged via `engine.variant_budget.log_trial` as `H_AA_nvda_earnings_vol_regime`. Genuine count 51/55
once logged, 4 remaining.

## 6. What would make this a new hypothesis rather than a variant (0.19)

A different pre/post window, testing a different mega-cap constituent (Apple, Microsoft, Amazon, Meta, Google,
Tesla) instead of or alongside NVIDIA, or a directional (not volatility-only) construction would each be a
new, separately-logged variant — not pursued here without a fresh, independent justification, and given the
now-scarce remaining MNQ budget (4 trials after this one), any such variant should be weighed carefully against
other candidates before being proposed.
