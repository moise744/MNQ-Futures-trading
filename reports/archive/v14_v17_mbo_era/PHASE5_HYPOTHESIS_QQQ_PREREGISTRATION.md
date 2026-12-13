# MNQ Phase 5 — Hypothesis QQQ: Yen Carry-Trade Unwind (Sharp JPY Strengthening) as a Contagion Signal for MNQ

**Status: pre-registered, frozen before any result is computed.**

## 1. Mechanism (RESEARCH_RULES.md 0.6 — name the loser)

FRED's `DEXJPUS` series (Japanese Yen to US Dollar exchange rate, daily, freely accessible, a Federal Reserve
primary source per RESEARCH_RULES.md 0.15) enables a genuinely new mechanism class for this session: the yen carry
trade. Leveraged participants borrow in low-yield JPY to fund higher-yield asset purchases globally, including
US equities. A **sudden, sharp appreciation of the yen** (DEXJPUS falls sharply — fewer yen needed per dollar)
forces carry-trade deleveraging — margin calls and stop-losses that can cascade into forced selling of the
funded risk assets. This is a real, historically-documented mechanism (most visibly the August 2024
yen-carry-unwind episode, which caused a sharp global equity selloff including Nasdaq) — checked via grep and
confirmed genuinely untested on the MNQ track (a related mechanism was tested on the XAU/USD track,
H19/H20/H24/H32/H40; per RESEARCH_RULES.md 0.12 a mechanism validated or falsified on one track is never assumed to
transfer, and none of those XAU/USD trials' own conclusions are relied upon here — this is re-derived and
tested fresh from MNQ's own data).

**Genuinely different in kind from this session's other five macro candidates**: FFF/GGG/HHH/OOO/PPP all tested
a *reversion*-style or *contemporaneous-channel* framing (does a rates/labor signal correlate with returns via
a discount-rate channel). This tests a *contagion/continuation* framing instead — does forced deleveraging on
day T continue to pressure MNQ on day T+1, as unwinding often takes more than one session to fully play out.

**Named loser**: leveraged carry-trade participants (macro hedge funds, systematic FX-funded strategies) forced
to deleverage risk-asset positions when a sudden JPY appreciation triggers margin calls or stop-losses on the
FX funding leg — a forced-seller population, not an efficient-market participant.

**Staleness gate acknowledgment (RESEARCH_RULES.md 0.7)**: "yen carry unwinds spook global risk assets" became a very
widely-discussed narrative after August 2024 specifically — tested here with full rigor on the *dev block
alone* (2020-2023, entirely predating that famous episode, avoiding any risk of the dev-block threshold itself
being contaminated by hindsight from the one event that made this narrative famous) and then independently on
2024 (which does include the August event, a genuine test of whether the mechanism generalizes beyond that one
famous case, not merely re-detecting it).

## 2. Data and construction, fixed in advance

- **Signal**: `DEXJPUS` daily change (`data/external_macro/fred_dexjpus.csv`, freely fetched fresh this
  session). Extreme subset: bottom quartile (most negative — sharpest yen strengthening) of the dev-block
  distribution, frozen before validation is touched.
- **Direction**: predicted NEGATIVE next-trading-day MNQ return (short MNQ following an extreme yen-
  strengthening day) — a continuation/contagion prediction, not same-day (avoiding tautological contemporaneous
  correlation), matching this project's own standing convention for daily macro-event signals.
- **Bet construction**: Gate 2 computed on a genuinely SEQUENTIAL (non-overlapping) trade sample from the
  start, matching this session's own established best practice since the JJJ/H47 pooled-P&L correction (a new
  trade is only added if it starts at least 1 trading day after the previous selected trade's own exit).
- **Split**: dev block 2020-2023, validation block 2024 (includes the August 2024 episode — a genuine
  out-of-sample test of the mechanism's generality, not merely a re-detection of the one event that made it
  famous). **The 2025 one-shot holdout remains permanently spent** (Monday-RTH) and is not touched here.

## 3. Decision rule

**Gate 1 (dev block)**: block-bootstrap correlation(DEXJPUS_change, next-day MNQ return) on the qualifying
(extreme) subset — must be POSITIVE (sharper yen strengthening, i.e. more negative DEXJPUS_change, paired with
a more negative MNQ return — a positive correlation between the two signed changes) and p<0.05.

**Gate 2 (dev block)**: sequential mean edge (short MNQ on qualifying days) against the 2.0pt materiality floor.

**Gate 3 (validation block, 2024)**: same construction (frozen threshold), tested fresh on 2024.

SUPPORTED only if all three gates pass.

## 4. Variant budget

MNQ trial, spending 1 of 2 remaining. MNQ track: 93/95 before this trial, 94/95 after.
