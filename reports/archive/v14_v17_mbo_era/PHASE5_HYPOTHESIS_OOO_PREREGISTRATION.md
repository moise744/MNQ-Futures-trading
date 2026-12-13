# MNQ Phase 5 — Hypothesis OOO: Weak Treasury Note Auction Demand (Low Bid-to-Cover) as a Discount-Rate-Channel Signal for MNQ

**Status: pre-registered, frozen before any result is computed.**

## 1. Mechanism (RESEARCH_RULES.md 0.6 — name the loser)

The US Treasury's own Fiscal Data API (`api.fiscaldata.treasury.gov`, a genuine primary government source, in
the spirit of RESEARCH_RULES.md 0.15's named primary-source list) publishes every Treasury Note auction's own
bid-to-cover ratio — the ratio of total bids received to the amount actually sold, a direct, real-time,
market-based measure of investor demand for that specific auction. A **weak** auction (low bid-to-cover
relative to recent history) means primary dealers and other bidders had to absorb more supply than the market
wanted to hold at prevailing rates — a genuine, real-time signal of reduced appetite for long-duration US
government debt, plausibly reflecting rising rate/inflation-risk concerns or reduced (including foreign)
demand. This connects to, but is methodologically distinct from, this project's own already-tested
"rates → MNQ discount-rate channel" family (FFF/GGG/HHH, all NOT SUPPORTED, 3/3 correctly-signed-but-
validation-short) — those tested *continuously observed yield levels/changes*; this tests a *discrete,
real-time auction demand event*, a genuinely different data type and timing structure (auction results are
public information the moment the auction closes, ~1:00-1:30pm ET, not a smoothly-evolving daily series).

**Named loser**: the same discount-rate-repricing-lag story as the FFF/GGG/HHH family — systematic strategies
and analysts slow to fully reprice long-duration growth-stock valuations for a same-day signal of deteriorating
demand for the long-duration debt that anchors their own discount rate.

**Staleness gate acknowledgment (RESEARCH_RULES.md 0.7)**: "weak Treasury auctions spook risk assets" is a moderately
well-known macro-trading narrative, frequently cited in financial media around notably weak 10-year auctions —
tested here with full rigor, not assumed.

**Explicitly disclosed**: this is conceptually the fourth trial in the broader rates/discount-rate-channel
family this session (after FFF/GGG/HHH, 3/3 NOT SUPPORTED) — if this also fails, that is a consistent,
poolable pattern across four distinct constructions of the same broad economic channel, not a wasted trial.

## 2. Data and construction, fixed in advance

- **Signal**: `bid_to_cover_ratio` from `api.fiscaldata.treasury.gov`'s `auctions_query` endpoint (freely
  accessible, no key required — confirmed working, `data/treasury_auctions/notes_raw.json`, a new permanent
  data asset for this project). **Combined 7-Year and 10-Year Note auctions** — the two longest-duration,
  most-watched, most mechanism-relevant maturities for a discount-rate/growth-stock story (a 2-Year auction's
  demand says little about long-duration discount rates). This is a disclosed compromise between mechanism
  specificity (10-Year alone would be the purest test) and statistical power (10-Year alone yields only ~24
  dev-block events, too thin for a properly powered gate, the same concern that already ruled out an
  index-reconstitution candidate earlier this session) — 7-Year and 10-Year together yield 72 dev-block events,
  adequately powered while both maturities plausibly share the same long-duration discount-rate mechanism.
- **No-lookahead construction**: auction results are public by early-to-mid afternoon ET on the auction date
  itself. Signal on auction day T predicts MNQ's return over the **next full trading day** (T+1 open to T+1
  close) — a full overnight buffer past the intraday auction result, eliminating any same-day lookahead
  ambiguity, matching this project's own established convention for daily macro-event signals (FOMC/CPI/NFP
  drift candidates).
- **Extreme-subset threshold**: bottom-quartile of `bid_to_cover_ratio` on the **dev block only** (2020-2023
  auctions), frozen before validation is touched.
- **Direction**: predicted NEGATIVE (weak demand → below-average next-day MNQ return).
- **Bet construction**: auctions occur at most a few times per month combined across both maturities — checked
  directly: no two qualifying (bottom-quartile) auction dates in the dev block are within 1 trading day of each
  other, so this candidate is naturally non-overlapping/sequential by construction, structurally immune to the
  pooled-vs-sequential P&L bug (verified, not assumed, per this session's own general lesson).
- **Split**: dev block 2020-2023, validation block 2024. **The 2025 one-shot holdout remains permanently
  spent** (Monday-RTH) and is not touched here.

## 3. Decision rule

**Gate 1 (dev block)**: block-bootstrap correlation(bid_to_cover_ratio, next-day MNQ return) on the qualifying
(bottom-quartile) subset — must be POSITIVE (lower bid-to-cover → lower return, i.e. a positive correlation
between the ratio level and the return within this low-ratio subset) and p<0.05.

**Gate 2 (dev block)**: mean edge on the same (sequential) qualifying trades (long/short per the predicted
NEGATIVE-demand-signal direction — short MNQ on weak-auction days), reported against the 2.0pt materiality
floor.

**Gate 3 (validation block, 2024)**: same construction (frozen threshold), tested fresh on 2024.

SUPPORTED only if all three gates pass.

## 4. Variant budget

MNQ trial, spending 1 of 4 remaining. MNQ track: 91/95 before this trial, 92/95 after.
