# Synthesis: Cross-Asset / Implied-Signal Forward-Predictability — A Structural Null Pattern Across 9 Independently-Tested Candidates

**PARTIAL SNAPSHOT, SUPERSEDED (flagged 2026-08-10):** written mid-session, when this template had 9
candidates. It grew to **18** by the end of the same session. For the complete, current, authoritative
Template A roster, see `EDGE_HUNTING_SESSION_CONSOLIDATED_SYNTHESIS_2026-08-07.md`'s own Template A table —
not this document. The pattern-level observation below (contemporaneous relationships replicate,
forward-predictive versions don't) remains accurate as far as it goes, just incomplete.

**Not a new hypothesis test.** This is RESEARCH_RULES.md 0.21 in practice: after nine independent Discovery-stage
candidates sharing the same broad template ("does an external signal predict MNQ's forward return") all landed
on the same disposition, that consistency is itself information — worth stating plainly rather than treated as
nine unrelated coin flips, so the next candidate search can be redirected rather than repeat the template a
tenth time.

## 1. The candidates, and the one shared shape of result

| # | Candidate | Premise / contemporaneous relationship | Forward-predictive claim | Why it failed |
|---|---|---|---|---|
| 1 | VIX level (Giot 2005) | High VIX associated with elevated forward vol | Falsified | Wrong sign vs. the cited paper, internally inconsistent across horizons/years |
| 2 | CBOE SKEW | Tail-hedging demand, distinct channel from VIX level | Falsified | Same wrong-signed/unstable disposition as VIX |
| 3 | VRP (daily RV construction) | Implied − realized variance gap | Falsified | Naive stats inflated by overlap; corrected result null/unstable across years |
| 4 | VRP (high-freq RV, primary paper's own methodology) | Same, rebuilt per Bollerslev/Tauchen/Zhou's own stated-essential construction | Falsified | Null even at the paper's own strongest-reported (quarterly) horizon; year sign flip |
| 5 | BTC→MNQ lead-lag | Same-day co-movement, r=+0.42, p<0.0001 | Falsified | Marginal (p=0.038), wrong-signed, weakens on the largest-move subset, 2020-only artifact |
| 6 | Treasury auction settlement spillover | Funding-pressure hypothesis | Falsified | Clean null at 1d/5d, no year significant |
| 7 | DXY (US Dollar Index) | Same-day co-movement, r=−0.137, p=0.0004, correct sign | Falsified | Sig. at 1d/60d but null at 5d/20d (non-monotonic); extreme-subset check fails to strengthen; year sign flip |
| 8 | COT Leveraged Funds positioning | Funds trade with price, r=+0.36 | Falsified | Forward claim flat null (r=−0.014, p=0.82); high-conviction weeks worse than a coin flip |
| 9 | COT Dealer positioning | Dealers trade against price, r=−0.190, p=0.0018 (options-hedging consistent) | Falsified | Forward claim null (r=+0.083, p=0.18) |

(COT Retail/Non-Reportable, Asset Manager, and the concentration/level joint-regression thread are close
cousins of the same template and share the pattern — concentration in particular produced a real, statistically
robust *joint* effect, R²=0.138, but backwards from the crowding-fragility theory, not a tradeable forward
signal.)

## 2. The pattern, stated precisely

**Every single candidate's *contemporaneous* or *premise* relationship — the well-documented, literature-backed
relationship between the external signal and MNQ/equities generally — replicated cleanly in this project's own
data, every time, usually at high significance.** VIX-vol, SKEW-tails, BTC-Nasdaq co-movement, DXY-risk-assets,
Dealer-hedging-against-price: all real, all confirmed independently in MNQ's own 2020-2023 window.

**Not one candidate's *forward-predictive* version survived scrutiny.** And the failures share a small, repeated
set of signatures, not one story each:

- **Horizon non-monotonicity**: significance appearing at isolated horizons with nulls in between (DXY: sig
  1d/60d, null 5d/20d; VRP: nothing stable across 5d/20d/60d/63d).
- **Sign instability across years**: a relationship significant in one direction one year and the opposite
  direction the next (DXY 2020 vs. 2021; VRP's year-by-year flip; BTC's 2020-only significance).
- **Extreme-subset checks failing to strengthen**: when a mechanism's own story implies the effect should be
  *clearest* in the most extreme observations (largest BTC moves, sharpest DXY spikes, most extreme VRP
  deciles), the effect instead weakens or vanishes — the opposite of what a real, informative signal should do.
- **Wrong sign relative to the cited literature** (VIX, SKEW, BTC lead-lag).

No single candidate was "almost there." Each failed independently, on its own data, checked with the same
block-bootstrap discipline throughout — this is not one flawed method producing nine similar-looking failures,
it is nine different constructions converging on the same qualitative outcome.

## 3. Interpretation — what this is, and is not, evidence of

**This is not proof that no external-signal forward relationship exists on MNQ.** Nine candidates is not
exhaustive, and RESEARCH_RULES.md 0.7's "hypotheses rejected individually, not by category" discipline still applies —
no single one of these closes off the whole class permanently.

**What it is**: a consistent, repeated empirical pattern specifically about the *contemporaneous-vs-forward*
gap for external cross-asset/macro signals against MNQ at daily-to-quarterly horizons. A plausible, honest
explanation, stated as a reasonable hypothesis (category 4, not established fact, per RESEARCH_RULES.md §6): these
signals are priced in efficiently and *concurrently* — the market absorbs VIX moves, dollar moves, BTC moves,
and COT-revealed positioning into price about as fast as they happen, leaving a real contemporaneous footprint
but no exploitable forward residual at the frequencies tested. This is consistent with, though not proof of,
ordinary market efficiency at these signal types and horizons.

**Practical consequence for where to look next (0.21 resource-allocation principle, not a category ban)**:
continuing to generate additional single-ticker or single-indicator variants of "external signal → forward
MNQ return at daily/weekly resolution" has a demonstrated, repeated low hit rate across nine independent tries.
Two more productive directions, consistent with RESEARCH_RULES.md 0.16's mechanism-timeframe principle:

1. **Mechanism classes not yet touched by this template at all** — intraday microstructure/liquidity effects
   distinct from the ICT concepts already tested (which were price-pattern-based, not volume-distribution-based);
   session-to-session behavioral mechanisms; or genuinely different data types (order-flow-adjacent proxies
   buildable from OHLCV, e.g. volume-at-price distributions) rather than another daily external time series.
2. **Explicitly different horizons** — everything in this table is daily-to-quarterly. Sub-daily/intraday
   external-signal tests (e.g., does an *intraday* DXY or BTC move predict the *same day's* remaining MNQ
   session) have not been tried and are a genuinely different test, not a relabeled version of the above.

## 4. Disposition

**No candidate is reopened by this synthesis; no category is declared closed.** This is a documentation/
methodology consolidation (RESEARCH_RULES.md §5's Post-Closure Evaluation Rule, category 4/5) that makes the next
candidate search sharper rather than a tenth blind repeat of the same template. Reusable data assets from this
run remain available for any future, independently-motivated candidate: `data/vix/`, `data/dxy/`,
`data/btc_daily_2020_2023.csv`, plus the COT and Treasury-auction pipelines already built.
