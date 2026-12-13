# MNQ Research Freeze, 2026-08-29 — Owner-Directed: Ad-Hoc Directional Hunting Closed, 3 Trials Protected

**Status: owner-directed research-state freeze, not a new hypothesis, not a code change. Not logged against
the MNQ variant budget (172/175 used, 3 remaining — unaffected, and now explicitly protected).** This document
records the frozen state itself, answers the owner's own two forward-looking questions, and sets the explicit
bar any future MNQ directional candidate must clear before a trial is spent on it.

## 1. The frozen state, stated plainly

- **The magnitude/volatility-forecasting findings remain validated** — H_XXXX (VIX level), H_AAAAA (MNQ's own
  trailing RTH range), H_BBBBB (joint VIX+trailing-range), H_NNNNNN (overnight range), H_PPPPPP (overnight
  volume — "the most stable dev/validation pair this project has ever produced"), and H_OOOOOO (joint
  VIX+overnight-range, R²=0.35-0.36, robust in every one of 5 years independently) all stand exactly as
  closed. Nothing in this freeze reopens, weakens, or re-examines any of them.
- **The directional component remains unsolved.** Every attempt to supply direction — overnight-session
  direction, opening-range breakout, opening-range fade, a direction-agnostic OCO bracket (6+ variants,
  multiple R:R ratios, multiple volatility-conditioning cuts), the fade-mirror of that bracket, an overnight
  actual-high/low breakout, and (2026-08-29) the "rejection vs. acceptance around a level" family, which
  turned out to be 58-100% an overnight-gap artifact once corrected — has come back null, unstable, or
  (in the corrected case) not a genuine intraday phenomenon at all. This is an honest research finding, not a
  gap in effort: roughly a dozen genuinely distinct directional constructions have now been tried and closed.
- **The 3 remaining variant-budget trials are explicitly protected**, not merely "not yet spent." Per the
  owner's own instruction, they are not to be spent because they exist, or because a plausible-sounding idea
  appears — only because a candidate clears the bar in §4 below.
- **No further ad-hoc MNQ hypothesis generation** — no new price-geometry variant, no new macro-predictor
  correlation check, no new session/calendar cut — until a genuinely new, economically motivated idea meeting
  that bar is identified. This is a deliberate pause, not a stall: per RESEARCH_RULES.md 0.21, "repeated failure does
  not mathematically prove impossibility... a resource-allocation principle" — holding budget in reserve
  indefinitely, absent a well-motivated candidate, is itself the correct, disciplined choice, not a failure to
  make progress. The corrections and audits performed to reach this state (the JJJ/H47 pooled-P&L bug, the
  FFFFFF overnight-gap correction, and now the GGGGGG/HHHHHH/IIIIII correction) are themselves part of the
  research output — they make every surviving finding more trustworthy, exactly as the owner observed.

## 2. What can realistically be done with the magnitude edge, absent a directional signal

Stated honestly, without inventing a use case merely to have one:

**(a) It is a validated finding in its own right, independent of any trading application.** A real, robust,
cross-year, dual-source (options-market-implied via VIX, and MNQ's own overnight microstructure) predictive
relationship for MNQ's own forward intraday range is itself a legitimate piece of research — RESEARCH_RULES.md 0.17's
edge-classification scale explicitly separates "is this a real, validated statistical relationship" from "is
it economically tradable as constructed," and this family clears the former decisively. Nothing about the
inability to monetize it directly diminishes its validity as a finding.

**(b) Four independent attempts to use it as a risk-management overlay on an EXISTING directional strategy
have all failed to show a significant benefit** — sizing overlays on Monday-RTH and H_S (twice each, using
both the weaker single-VIX model and the stronger joint model), and binary trade-filters on both. This
specific translation path (use the magnitude forecast to size or filter an already-known-direction trade) is
now reasonably closed per RESEARCH_RULES.md 0.21 — not because the forecast is wrong, but because four properly-
executed, honestly-reported attempts found no statistically distinguishable improvement. Re-attempting a fifth
variant of "condition an existing strategy's position size on this forecast" would not be a new idea.

**(c) The forecast's own honest niche — genuinely useful, not yet actionable with data this project owns —
is a magnitude/volatility instrument, not a directional one.** A forecast of range without direction is
exactly the input a volatility-selling or volatility-buying strategy needs (a straddle, a strangle, a
variance swap — anything paid off by realized-vs-implied volatility, not by which way price moves). This
project has no MNQ options or MNQ-implied-volatility data, so this path is **not** available to test today —
it is named here explicitly as the single most natural, least speculative future use of this exact validated
finding, contingent on a real, separate, owner-authorized decision to acquire options-relevant data (not an
ad-hoc addition, a deliberate future direction).

**(d) A genuine, non-systematic, non-strategy use: session/risk-planning context.** Even without a formal
trading rule, knowing in advance that today is a "wide predicted range" or "narrow predicted range" day is
real, useful information for position sizing, stop-width calibration, or simply deciding whether conditions
suit whatever discretionary or systematic activity is already planned. This is explicitly outside the scope
of this framework's own systematic-strategy validation process (it is not itself a strategy, has no P&L of
its own, and requires no further research to use) — named for completeness, not proposed as a deliverable.

**Honest bottom line**: as things currently stand, the magnitude edge cannot be converted into an executable
MNQ strategy on its own, and every attempt to bolt it onto an existing directional strategy has failed. It
remains a real, validated, standalone forecasting result — not a dead end, but correctly understood as
research output rather than a tradable product until either a genuine directional signal is found (§3-4) or
a volatility-instrument path becomes available (a separate, future, data-acquisition decision).

## 3. Why the directional search is different from the magnitude search, and why it should not simply continue

The magnitude family succeeded because each new predictor (VIX, MNQ's own trailing range, overnight range,
overnight volume) was a genuinely different **information source** — an options market's own pricing, and
three distinct measurements of the instrument's own recent behavior — each independently, non-redundantly
correlated with the same target (forward RTH range), confirmed via joint-regression checks before being
trusted.

The directional search, by contrast, has been almost entirely **price-geometry variation on a single
information source** (MNQ's own 1-minute price/volume series) — bars, wicks, streaks, VWAP crossings, session
ranges, and now level touches, all applied to the same underlying tape. A dozen genuinely distinct
*constructions* have been tried on essentially one *kind* of information, and none has survived. This is a
meaningfully different situation from "we haven't looked hard enough" — it is closer to "this single
information source, mined this many distinct ways, does not appear to carry a robust, executable, gap-free
directional signal at these timescales." Continuing to vary the construction further, on the same information
source, is the specific activity RESEARCH_RULES.md 0.7/0.19/0.21 exist to prevent — and is exactly what the owner has
now explicitly asked to stop.

## 4. The bar a future directional candidate must clear before a trial is spent

Recorded here explicitly so a future session (or the owner) can judge a new idea against a concrete standard,
not a vague "does this sound promising":

1. **A genuinely different information source, not another price-geometry variant on the same 1-minute MNQ
   tape.** The magnitude family's own success pattern is the template: each predictor was measured from a
   *different* place (an options market, a different session, a different instrument-level aggregate). A
   directional candidate built purely from MNQ's own 1-minute OHLCV bars, in yet another shape, does not meet
   this bar on its own — the "well" here specifically (not the FRED/CFTC/macro-correlation well, already also
   extensively mined) is close to dry.
2. **A named, specific, verifiable structural mechanism — not a plausible-sounding price-action story.** Most
   of this session's failed directional candidates (streak reversal, VWAP-cross momentum, level-touch
   rejection) had a stated, reasonable-sounding named-loser story and still failed empirically. The bar going
   forward is higher: point to a real, checkable institutional flow, settlement mechanic, reporting/regulatory
   deadline, or similarly concrete structural fact — not merely "traders tend to do X at this price pattern."
3. **Free Discovery-phase evidence on the DEV block, checked for gap contamination BEFORE being proposed.**
   Any future candidate using a reference level or a specific-bar trigger must explicitly report, at the
   Discovery stage, what fraction of its own qualifying events occur on the day's first RTH bar (an overnight
   gap) — this project's own single largest correction this session came from a check that was simply never
   performed before. This is now a standing checklist item for any future level/touch-based MNQ hypothesis,
   parallel to the signal-density check already standing after the JJJ/H47 pooled-P&L correction.
4. **A genuinely fresh, walk-forward-blind test must actually be possible.** As demonstrated by this
   session's own HHHHHH residual (real, but discovered by looking at both blocks at once, and therefore
   unconfirmable — no untouched MNQ data remains beyond the already-spent 2025 holdout), a candidate is only
   worth a trial if a truly blind confirmation can still be run on it. A construction whose own discovery
   already required seeing the would-be validation data does not qualify, however good it looks.
5. **Must not be proposed merely because budget remains.** Per the owner's own explicit instruction and
   RESEARCH_RULES.md 0.21, an unspent trial is not itself a reason to spend one — a candidate is judged on its own
   merits against points 1-4, independent of how much budget happens to be available.

## 5. What does not change

No hypothesis is reopened. No prior disposition (H_CCCCCC, H_GGGGGG, H_HHHHHH, H_IIIIII, or any of the
magnitude-family findings) is altered by this freeze — it is a research-management decision, not a new
result. The MNQ variant budget remains 172 of 175 used, 3 remaining, held in explicit reserve. Every
validation standard (0.5, 0.6, 0.7, 0.8, 0.19, 0.20, 0.21, 0.22) is unaffected in substance.
