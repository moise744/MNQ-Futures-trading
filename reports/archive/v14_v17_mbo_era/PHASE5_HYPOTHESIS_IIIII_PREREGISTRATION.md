# Phase 5 — Hypothesis IIIII Pre-Registration: MNQ FOMC Meeting-Tier Volatility Impact (SEP vs. Intermeeting)

**Status: pre-registered, NOT YET TESTED. Written and frozen before any result is computed.** Per RESEARCH_RULES.md
0.7/0.20, nothing below may be changed after seeing output.

---

## 1. Mechanism and motivation

This project's own FX & XAU/USD track found and repeatedly replicated a genuine, real mechanism: quarterly
Summary-of-Economic-Projections (SEP) FOMC meetings — which add a fresh dot-plot and Chair press conference on
top of the ordinary policy decision — carry systematically more market-moving information than intermeeting
decisions. USD/JPY-I (SUPPORTED, both gates), EUR/USD-E (dev-block significant, p=0.0272, essentially
identical effect size to USD/JPY-I's own), and GBP/USD-E (dev-block significant, p=0.0116, the strongest of
the three) all independently confirmed a tightly-clustered 37–43bp development-block effect
(`FXGOLD_EDGE_HUNTING_SESSION_CONSOLIDATED_SYNTHESIS.md`) — this project's own single most cross-instrument-
consistent finding across the entire FX & XAU/USD track. Even XAU/USD-H49 (gold, a structurally different
OTC/quote-driven instrument) found a genuine near-miss for this identical construction (p=0.0904).

**This has never been tested on MNQ.** MNQ (Micro E-mini Nasdaq-100 futures) is a US equity-index instrument —
if anything, plausibly MORE sensitive to Fed policy-path guidance than a currency pair, given equity valuations
are directly discount-rate-sensitive. **This is a legitimate cross-instrument replication of an
already-repeatedly-validated mechanism, not a re-litigation of any already-closed MNQ hypothesis** — no prior
MNQ hypothesis has tested FOMC meeting *tier* (SEP vs. intermeeting); explicitly checked via a full log search,
confirmed no match.

## 2. Construction — reusing the already-validated design exactly, adapted only for MNQ's own data availability

Reuses `scripts/phase5_hypothesis_fxgold_usdjpy_i_fomc_meeting_tier.py`'s own exact construction (RESEARCH_RULES.md
0.11 — no new methodology invented): a **magnitude/impact comparison**, not a directional test. For every FOMC
meeting date, the reaction is `|log(close_after) - log(close_before)|` — the last MNQ daily close strictly
before the meeting date, and the first MNQ daily close strictly after it. Meetings are classified `is_sep` if
the meeting's own calendar month is in {March, June, September, December} (the quarterly SEP cycle,
`data/external_macro/fomc_meeting_dates.csv`, already owned, no new data needed). Test:
`block_bootstrap_difference` on `|reaction|` (SEP group vs. intermeeting group).

**Disclosed departure from the FX-track's own split, required by MNQ's own actual data availability**: the
FX-track used dev=2008-2016/validation=2017-2020 (data MNQ simply does not have — MNQ's owned corpus starts
2020-01). This trial uses MNQ's own already-established split instead: **dev = 2020-01-01 to 2023-12-31,
validation = 2024-01-01 to 2024-12-31**. The 2025 one-shot holdout remains untouched (already permanently
spent on Monday-RTH, RESEARCH_RULES.md 0.8) — this trial never reaches or requires it. **Disclosed, honest power
limitation**: only 4 dev-block years (~32 meetings, ~8 SEP-tier) versus the FX-track's own 9-year, 72-meeting
development block — a meaningfully smaller sample, stated in advance, not discovered after seeing a
disappointing result.

## 3. Gates and decision rule

- **Gate 1 (dev, 2020-2023)**: `block_bootstrap_difference` p<0.05 AND correctly signed (SEP mean|reaction| >
  intermeeting mean|reaction|).
- **Gate 2 (validation, 2024)**: same two conditions, tested only if Gate 1 passes.
- **Decision**: SUPPORTED only if both gates pass.
- **Explicitly disclosed in advance**: this is a magnitude-only claim, exactly like the FX-track's own
  original — it says nothing about which DIRECTION MNQ moves on a SEP-tier meeting, only that it moves
  further. It licenses further signal/entry and execution-layer research (RESEARCH_RULES.md 0.2) if SUPPORTED, not a
  standalone directional trading signal on its own.

## 4. Verification plan before trusting any real-data result

Synthetic boundary-case tests before running on real data: (a) `is_sep` correctly classifies a March/June/
September/December meeting as SEP and any other month as intermeeting; (b) the before/after close lookup
correctly finds the nearest available trading day on each side of a meeting date, handling a weekend/holiday
gap adjacent to the meeting date without error; (c) the reaction magnitude is computed correctly on a known
synthetic price sequence.
