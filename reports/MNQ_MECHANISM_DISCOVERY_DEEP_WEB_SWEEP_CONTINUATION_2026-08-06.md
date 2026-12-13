# Deep Mechanism-Discovery Web Sweep — Continuation (2026-08-06, same day)

**Continuation of `MNQ_MECHANISM_DISCOVERY_DEEP_WEB_SWEEP_2026-08-06.md`**, whose one surviving candidate
(retail/non-reportable contrarian futures flow) was subsequently taken through evidence-gathering and
disconfirmed (`COT_CONTRARIAN_FLOW_EVIDENCE_GATHERING.md`). Owner directed continued iterative searching.
Four additional leads were checked this round, all rejected with stated reasons. **No new candidate found
this round.** Same screening standard as the original sweep: novelty vs. the closed-hypothesis log, stated
mechanism, named loser, persistence argument, testability, and rejection of pure TA/anecdote.

## 1. Rejected: 0DTE (zero-days-to-expiration) options dealer-gamma effects

Real, current, rigorous academic literature exists: Dim, Eraker & Vilkov ("0DTEs: Trading, Gamma Risk and
Volatility Propagation," SSRN) find market makers' net gamma inventory is negatively related to future
intraday volatility, with positive/negative dealer gamma strengthening reversal/momentum respectively;
Cboe's own research center and multiple 2025-2026 papers (Božović, SSRN) confirm 0DTE options (now ~59% of
SPX options volume) materially shape intraday index dynamics. **This is a real, well-evidenced, actively
researched mechanism** — but it requires knowing market makers' net gamma positioning, which requires options
open-interest data this project does not own. This is the same already-disclosed, data-blocked category
(options-dealer gamma/pinning) carried on this project's books since the original mechanism-landscape sweeps
— a more specific, more current instantiation of an already-blocked candidate, not an independently testable
new one. Noted for the existing blocked-candidate record, not registered as new.

## 2. Rejected: corporate buyback blackout periods

Checked specifically because it is a real, named, scheduled corporate-flow mechanism (companies cannot
repurchase shares in the weeks before earnings) with an intuitive "removed price support" story. **Rejected
because the best available institutional research already finds no effect**: State Street/SSGA's own
published research (Bartolini & Kaplanian, cited via Alpha Architect) tested this directly across 136 months
using the S&P 500 Buyback Index and found "no strong linkage between buybacks and any performance
degradation during blackout periods" — a near-even split of positive/negative excess-return months, with
*more* positive months immediately before earnings than the blackout theory would predict. Per RESEARCH_RULES.md
§0.7's staleness gate, pursuing an idea that a well-resourced institutional research team has already tested
and found null, without new evidence or a materially different specification, is not a justified use of this
project's own limited variant budget — this project's own smaller MNQ-only test is very unlikely to find
something SSGA's broader, longer-sample study missed.

## 3. Rejected: mega-cap earnings concentration → index-level spillover

Genuinely real and well-documented: the Nasdaq-100's top 7 holdings are roughly 50% of the index, and a
single mega-cap constituent's earnings surprise can move the whole index disproportionately (confirmed via
multiple 2025-2026 sources, including a direct citation that a 3-5% mega-cap earnings move has "nearly double"
the NQ impact of an equivalent ES move). **Rejected for three compounding reasons, not one**: (a) the
elevated-volatility-around-known-dates observation is close to definitional/mechanical given the index's own
publicly-known weighting scheme, not a subtle informational edge; (b) any *directional* claim built on it
would need its own new data-acquisition step (a verified earnings-date calendar for ~10-15 constituents
across 2020-2025 — not blocked, but not yet done, and a real prerequisite before any testing); (c) the
underlying mechanism (uncertainty resolution / risk premium around a scheduled information event) is the same
broad family already tested as Hypothesis F (pre-FOMC drift, falsified, underpowered) and the already-
considered-and-deprioritized single-stock PEAD sweep — a genuinely different trigger (single-company earnings
vs. macro data) but the same weak-loser profile Hypothesis F itself already disclosed (a risk-compensation
story, not a crisp adverse-selection story). Combined with the new-data prerequisite, this does not clear the
bar for a dedicated new investigation right now.

## 4. Rejected (with the most care): Nasdaq-100's duration/interest-rate sensitivity

The most academically rigorous lead of this continuation round. Gormsen & Lazarus, "Equity Duration and
Interest Rates" (presented at an ECB monetary-policy conference, also an NBER-adjacent working paper by
related authors on duration-based stock valuation) rigorously establishes that growth stocks are
high-*duration* assets — their value depends disproportionately on distant future cash flows, making them
mechanically more sensitive to changes in long-term discount rates than value stocks. Nasdaq OMX's own index
research documentation states the Nasdaq-100 specifically has an interest-rate sensitivity of "2.0," the
highest among major US equity indexes. This is a textbook discounted-cash-flow mechanism, not technical
analysis, and it is specific to Nasdaq-100/MNQ rather than a generic claim.

**Rejected on reflection, for reasons worth stating explicitly rather than only citing testability**:

- **This is a priced risk factor, not an adverse-selection edge.** Duration sensitivity is a well-understood,
  decades-old, *compensated* risk exposure (structurally analogous to bond duration risk) — its persistence
  argument is exactly the reason it should *not* be expected to produce a free-money trading edge: if it
  were mispriced rather than correctly priced risk, it would already have been arbitraged by the same
  fixed-income and multi-asset professionals who price duration risk in bond markets every day, a
  vastly larger and more efficient market than MNQ. This is a materially different epistemic category from
  every other candidate this project has tested, and the honest conclusion is that this project should not
  expect to find a genuine edge in something that is, by its own academic grounding, a correctly-priced risk
  characteristic rather than a mispricing.
- **The only clean way to trade this requires solving a harder problem than the one being tested.** The
  "clean" version of this idea (predict Nasdaq-100 returns from anticipated rate changes) actually requires
  predicting interest-rate changes themselves — a professionally dominated forecasting problem at least as
  hard as anything this project has attempted, and if solved, better expressed directly in the bond futures
  market than as a noisy, indirect MNQ proxy (the same "why use this proxy rather than the direct instrument"
  concern already raised and used to reject candidates in `ACCESSIBLE_TRADING_EDGE_RESEARCH_MAP.md`).
- **The only remaining testable version overlaps an already-falsified mechanism family.** A more modest,
  lagged version (does yesterday's Treasury yield move predict today's MNQ return, testing under-reaction
  rather than requiring rate prediction) is honestly just another instance of the "slow information diffusion
  / under-reaction" mechanism family already tested and falsified for MNQ's own price history (Hypothesis N)
  — here applied cross-asset instead of to MNQ's own past returns, but resting on the same underlying claim
  about market participants' reaction speed that N's own falsification already speaks to, without a
  sufficiently different story to independently justify a fresh trial per RESEARCH_RULES.md §0.22.

**Named loser assessment, stated honestly**: weak, for the same reason Hypothesis F's own mechanism was
flagged as weaker on this dimension — this is a risk-compensation story, not a crisp forced-seller/
adverse-selection story, and that weakness is not incidental here; it follows directly from duration risk
being a genuine, correctly-priced risk factor rather than a behavioral or structural mispricing.

## 5. Disposition of this continuation round

No new candidate clears this task's own six-criterion bar. This round differs qualitatively from the
original sweep's rejections: three of four leads (0DTE, buyback blackout, mega-cap earnings) fail on
concrete, specific grounds (data-blocked; already refuted by rigorous external research; weak loser plus a
new-data prerequisite), and the fourth (duration sensitivity) is the first candidate in this project's full
mechanism-discovery history to be rejected specifically *because* it is well-evidenced as a correctly-priced
risk factor rather than a mispricing — a distinct, worth-naming rejection category alongside "no mechanism,"
"no named loser," "data-blocked," and "already tested."

## 6. Cumulative disposition across both sweep sessions today

Fifteen candidates now checked and rejected across the original sweep and this continuation (VPIN, Fed
reverse-repo, market-maker inventory/dealer-gamma, CME matching-engine latency, the Mesfin falsification
study and its unverifiable positive controls, 0DTE dealer-gamma, buyback blackouts, mega-cap earnings
concentration, duration/rate sensitivity — plus the exchange-documentation pass's four items from earlier
the same day). One candidate (retail/non-reportable contrarian flow) cleared Discovery and was taken all the
way through genuine data acquisition and evidence-gathering before being honestly disconfirmed. This is, by a
meaningful margin, the most extensive single-day mechanism-discovery effort in this project's history, and it
converges on the same standing conclusion reached by every prior independent discovery pass: **interesting
mechanisms exist; very few clear this project's own combined bar of novelty, mechanism clarity, a real named
loser, genuine (not merely academic) exploitability, and testability with data this project can actually
obtain.**

Per RESEARCH_RULES.md §0.21, this is now a substantial, cumulative, resource-allocation signal — not a claim that
mechanism discovery is permanently exhausted (§0.7's "rejected individually, not by category" is unchanged
and no category is declared closed), but honest grounds to deprioritize further *unprompted* searching along
already-covered source types absent a specific new trigger: newly-published research, a resolved data
blocker (options data, or the still-blocked CPI/NFP calendar), or explicit owner direction to continue.
