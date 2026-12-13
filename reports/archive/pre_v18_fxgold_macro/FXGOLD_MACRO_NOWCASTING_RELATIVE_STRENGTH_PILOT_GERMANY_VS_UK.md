# FX Macro Nowcasting Program — Third Relative-Strength Pilot: Germany vs. UK → EUR/GBP

**RESEARCH_RULES.md Part I. Discovery-phase exploratory screen — NOT a pre-registered hypothesis, NOT a formal test.**
Extends the relative-strength framing (`FXGOLD_MACRO_NOWCASTING_RELATIVE_STRENGTH_PILOT_GERMANY_VS_USA.md`,
`_JAPAN_VS_USA.md`) to a third pairing, chosen deliberately for a structural reason distinct from the prior
two: **EUR/GBP is a genuinely fresh instrument on this track, with zero prior variant-budget history** — unlike
EUR/USD (40/40 exhausted) and GBP/USD (40/40 exhausted), no `engine/fxgold_eurgbp_variant_budget.py` ledger
exists yet. Any eventual formal test on this pair would need a *new* budget allocation from the owner, a
cleaner ask than requesting authorization to raise an already-exhausted one.

## Infrastructure — EUR/GBP added to the Dukascopy downloader, verified

`EURGBP` was not previously registered in `xauusd-dukascopy-downloader/instruments.py` (only EURUSD, GBPUSD,
USDJPY, USDCAD existed). Added with `decimal_factor=100000` (standard 5-decimal-place FX cross, matching
EURUSD/GBPUSD/USDCAD's own convention — not a JPY-style 3-decimal pair) and the same
`minute_candles_start=2003-05-05` every other Dukascopy instrument shares. **Verified, not assumed**: ran a
real 4-day test download (2024-01-02 to 2024-01-05) — 5,760 candles, zero failures, zero OHLC-invariant
violations — then compiled and inspected actual prices (0.85991–0.86817), which land exactly in EUR/GBP's own
well-known real historical range for that window. **The full 2003–2026 history download was started this
session (in progress, background)** — both sides of this pair's own underlying data (Germany's ifo, the UK's
Revolut spending) are already fully characterized from Sessions 4 and 6.

## Mechanism, named loser (Part II §II.6)

If Germany's own business-climate trend outperforms the UK's own consumer-spending trend, EUR-denominated
assets should look relatively more attractive against GBP on a growth-differential basis — market participants
slow to reprice this relative shift are the structurally slow-to-adjust counterparty. Predicted sign:
**positive** (Germany's own trend outperforming the UK's own → EUR/GBP rises, since EUR/GBP is quoted
GBP-per-EUR).

## Construction, planned (not yet run — pending the full price-history download)

Identical methodology to the two prior pilots: Germany's own ifo vintage-matrix diagonal (point-in-time-
correct, Session 6), month-over-month change, lookahead-safe expanding-window z-scored. UK side: the Revolut
daily spending index (Session 4), aggregated to monthly (or kept at its own native weekly resampling,
consistent with the GBP/USD screen already run in Session 4's own addendum), equivalently z-scored. Publish-
date gating: whichever side publishes slower gates the joint signal — likely the Revolut series' own ~4-day
lag if aggregated weekly, or a monthly aggregation's own natural month-end-plus-lag date if aggregated monthly;
the exact choice affects sample size and will be decided when the script is written, not before.

## What this session establishes

The infrastructure is ready and verified; the actual screen has not yet been run, pending the full EUR/GBP
price history (in progress, background — the raw-download step alone took a comparable time to USD/CAD's own
in Session 2, which needed roughly 24 years of 1-minute data). No result to report yet.

## Addendum (same session) — the screen was run: genuinely underpowered at first, corrected, and null/mixed either way

The full EUR/GBP history compiled through 2020-2025 (2026 still downloading). `scripts/
eurgbp_germany_vs_uk_relative_strength_evidence_gathering.py` was run with the same 24-month burn-in used in
the two prior pilots — **and produced a dev block of only n=11 monthly observations**, since the UK-side
Revolut series only starts January 2020 (unlike CFNAI's 45+ years), consuming most of the available dev
window. **A design-level fix was applied before any result from that n=11 run was treated as informative**:
the minimum-history burn-in was reduced to 12 months, a disclosed correction to an evident sample-size problem
made before seeing whether it produced a better-looking number, not chosen after.

**Result, re-run with the corrected 12-month burn-in**: 59 total monthly observations (23 dev, 32 validation).

| Block | Horizon | r | Sign | p |
|---|---|---|---|---|
| Dev | 1d | +0.0311 | correct | 0.835 |
| Dev | 5d | +0.1583 | correct | 0.210 |
| Dev | 10d | +0.2895 | correct | 0.176 |
| Dev | 20d | +0.0228 | correct | 0.647 |
| Val | 1d | -0.0494 | wrong | 0.828 |
| Val | 5d | -0.0910 | wrong | 0.818 |
| Val | 10d | +0.1234 | correct | 0.410 |
| Val | 20d | +0.0179 | correct | 0.607 |

**Dev leans correctly signed on all four horizons but none clear significance; validation is mixed** (1d/5d
wrong-signed, 10d/20d correctly signed, none significant). **Does not replicate the Germany-vs-USA strength**,
joining the Japan-vs-USA pilot as a second non-replication — though this one carries its own disclosed caveat
too (a genuinely small sample, 23-32 observations vs. the other two pilots' own 84-156, an unavoidable
consequence of the UK-side data's own limited history).

## Honest synthesis across all three relative-strength pilots

**None of the three relative-strength pilots this program has now run has produced a result that survives
scrutiny.** Germany-vs-USA looked strongest exploratorily but failed its own formal Gate 1 test once properly
pre-registered (`FXGOLD_EURUSD_HYPOTHESIS_OO_RESULTS.md`, NOT SUPPORTED). Japan-vs-USA was mixed, with a real
data-quality caveat. Germany-vs-UK is mixed, with a real sample-size caveat. **This is itself a genuine,
disclosable finding** (RESEARCH_RULES.md Part I §8): the relative-strength framing, while conceptually well-motivated
and a genuine departure from every standalone test that preceded it, has not yet produced a single formally
surviving result across three independent attempts. This does not close the framing — each pilot carries its
own real, disclosed limitation (an unformalized 8-cell exploratory screen for the first, stale substitute data
for the second, a short history for the third) — but it argues for real caution before treating "relative
strength" as a proven, superior approach rather than an equally-untested-so-far one.

## Next steps

- **Not escalated, not re-run with a further construction change in this session** (Part II §15) — the one
  legitimate design fix (burn-in length) has been applied.
- No formal pre-registration is warranted here yet, given the genuinely weak, mixed exploratory shape.
- A cleaner test of this specific pairing would need either a longer-history UK-side series (the ONS's own
  other real-time indicators, e.g. footfall, may have different coverage) or simply more time for the Revolut
  series' own history to grow.
- This closes the current phase of the relative-strength thread — three pairings tested, one formally NOT
  SUPPORTED, two exploratory and non-replicating. The next genuinely new direction (a different horizon
  pre-registration, a different composite, or a different currency pairing entirely) should wait for a fresh,
  specific motivation, not a reflexive fourth pilot.
