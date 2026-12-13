# MNQ Phase 5 — Hypothesis NNN: Google Trends "Stock Market Crash" Search Interest as a Contrarian Fear-Extreme Signal

**Status: pre-registered, frozen before any result is computed.**

## 1. Mechanism (RESEARCH_RULES.md 0.6 — name the loser)

Google Trends publishes weekly (for a multi-year window, confirmed empirically — see §5) relative search-volume
data for any query, free and unauthenticated via the `pytrends` client library — a genuinely new data source
and data *type* for this project (public search-attention data, distinct from survey data like AAII/COT or
price-derived data like VIX). Elevated search interest in "stock market crash" reflects a surge in public
fear/anxiety-driven attention — the attention-economics mechanism documented in the academic literature (Da,
Engelberg & Gao 2011, *Journal of Finance*, "In Search of Attention," is the canonical reference establishing
Google search volume as a genuine measurable proxy for investor attention with return-predictive content,
though that specific paper studies ticker-level search volume, not fear-specific queries — cited here as
establishing search volume's general credibility as an attention proxy, not as direct evidence for this
specific query's own predictive direction). **Predicted direction, contrarian**: an extreme spike in fear-
search volume marks a sentiment/capitulation extreme — the same "extreme distress predicts a bounce" logic
already tested this project via VIX spikes (III, NOT SUPPORTED), the HYG/IEF credit-stress proxy (evidence-
gathering, weak/artifact), and AAII's own bearish extreme (MMM, NOT SUPPORTED, this session). **Explicitly
disclosed rather than hidden**: this is the fourth test of essentially this same "fear-extreme mean-reversion"
mechanism *category* on MNQ, now with a genuinely novel data source (search attention, not survey or options/
vol-derived) — if this also fails, that is itself an informative, poolable pattern across four independent
measurements of "market fear," not a wasted trial.

**Named loser**: retail searchers reacting to already-underway stress with a lag (searching *after* a decline
has started, capitulating near the local bottom) — the same behavioral population implicated in AAII's own
extreme-bearish-reading loser story.

**Staleness gate acknowledgment (RESEARCH_RULES.md 0.7)**: "Google Trends spikes in fear-related searches mark market
bottoms" is a moderately well-known retail/media narrative (frequently cited in financial press around major
selloffs) — tested here with full rigor, elevated suspicion given the staleness gate and this project's own
3-for-3 prior failure record on adjacent fear-extreme constructions.

## 2. Data and construction, fixed in advance

- **Signal**: Google Trends US weekly search interest for the query `"stock market crash"`, fetched via
  `pytrends` for the exact dev-block date range (2020-01-01 to 2023-12-31) as a single, un-chunked request —
  confirmed empirically to return native weekly resolution (210 rows, 7-day spacing) for this exact window
  length, avoiding the well-known Google Trends chunking/rescaling pitfall entirely (a request spanning ~9
  months to ~5 years returns weekly data natively in one call; only longer or shorter spans require
  chunking/stitching, which this design deliberately avoids by fetching the dev and validation blocks as two
  separate native single-request calls, never stitched together).
- **No-lookahead construction**: Google Trends dates its own weekly buckets by the bucket's own start (a
  Sunday, per the library's own convention, confirmed by inspection). Same conservative buffer as MMM: the
  signal from the week starting Sunday date T is used to predict MNQ's return over the **following** full
  trading week (entry Monday-of-week-T+1 open, exit that week's Friday close) — never the contemporaneous week
  the search-interest reading itself covers.
- **Extreme-subset threshold**: top-quartile of the search-interest level on the **dev block only**
  (2020-2023), frozen before validation is touched — matching this project's established convention.
- **Direction**: `-sign(search_interest − dev-block median)` on qualifying (extreme) weeks — i.e., only
  elevated-fear weeks are traded (long, contrarian), matching the stated mechanism; low-search weeks are not a
  signal (fear absence is not itself hypothesized to predict anything) — an asymmetric one-sided extreme-subset
  design deliberately, since the mechanism's own stated story (capitulation) only implies a signal at the high
  end.
- **Bet construction**: naturally sequential and non-overlapping by construction — identical weekly
  entry/exit structure to MMM, structurally immune to the pooled-vs-sequential P&L bug by design.
- **Split**: dev block 2020-2023, validation block 2024, identical convention. **The 2025 one-shot holdout
  remains permanently spent** (on Monday-RTH) and is not touched here.

## 3. Decision rule

**Gate 1 (dev block)**: block-bootstrap correlation(search_interest, forward 1-week MNQ return) on the
qualifying (top-quartile) subset — must be POSITIVE (higher fear-search → the *contrarian trade return*, i.e.
long MNQ, should correlate positively with search level in the sense that higher fear predicts a stronger long
outcome; operationally, tested as the correlation between search level and the signed trade return, predicted
positive) and p<0.05.

**Gate 2 (dev block)**: mean edge on the same (naturally sequential) qualifying trades, reported against the
2.0pt materiality floor.

**Gate 3 (validation block, 2024)**: same construction (frozen threshold), tested fresh on 2024 — must clear
the same bar.

SUPPORTED only if all three gates pass.

## 4. Variant budget

MNQ trial, spending 1 of 5 remaining. MNQ track: 90/95 before this trial, 91/95 after.

## 5. Data-access note

`pytrends`, the standard unauthenticated Google Trends client library, was installed and verified working this
session (a raw, session-less HTTP request to Google's own Trends API endpoint returned HTTP 429 — Google
requires the library's own session/token handshake, not a hard block, and is used here rather than worked
around with raw requests). NAAIM's own historical Exposure Index was checked immediately before this candidate
and found to have no accessible bulk-download endpoint (chart-widget-only, no discoverable API); not pursued
further per RESEARCH_RULES.md 0.18, disclosed rather than silently dropped.
