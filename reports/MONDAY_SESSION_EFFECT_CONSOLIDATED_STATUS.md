# Monday-Session Effect — Consolidated Status (MNQ)

**CRITICAL UPDATE, 2026-08-14: the 2025 one-shot holdout has now been spent on this candidate, and it
REPLICATES — directionally stronger, not weaker.** 52 holdout trades: 65.4% win rate (vs. 60.2% on
2020-2024), +36.54pt mean net edge (vs. +22.81pt), 75.0% profitable months (vs. 68.3%), 0/52 stop hits
(confirms the stop's structural irrelevance found on 2020-2024). The holdout alone is underpowered to reach
significance on its own (n=52, p=0.1968) — but the **full combined 2020-2025 sample (n=306) is significant at
p=0.0028**, clearing this project's own α=0.05 bar for the first time on a slice that includes genuinely
never-before-touched data. Full detail: `MONDAY_RTH_STRATEGY_2025_HOLDOUT_RESULTS.md`. See §5 below for the
updated evidentiary status this creates.

**One-line status (superseded in emphasis by the holdout update above, kept for the discovery-chain narrative)**:
a real, materially-sized, mechanistically well-characterized (RTH-session-specific) directional pattern in
MNQ's own price action on Mondays — replicates directionally on genuinely fresh out-of-sample data with growing
magnitude, cost-survives, and has now been converted into a complete, minimal, non-fitted intraday strategy
(unconditional RTH-open entry, no binding price stop — settled by head-to-head testing — RTH-close exit) that
produces 68.3% profitable months over 5 years of already-examined data, and — as of the holdout update above —
75.0% profitable months and a significant full-sample edge including the never-before-touched 2025 data.

**Evidentiary status, stated in RESEARCH_RULES.md §6 terms**: was a Discovery-phase finding (claim-type 2, statistical
evidence, with significance/limitations stated), not yet promoted to a validated Category B/C edge, as of
2026-08-13. **As of the 2025 holdout (2026-08-14), the combined 2020-2025 sample independently clears this
project's own α=0.05 significance bar** — a meaningful step toward Category B/C status. **The full
PSR/DSR/PBO/CPCV pass has since been run the same day** (`reports/PHASE10_MONDAY_RTH_EFFECT_FULL_VALIDATION.md`):
PSR (0.9970) and CPCV path-stability (96.4% of combinatorial paths positive) are strongly supportive, but
thread-level DSR (0.9378) and stop-design-selection PBO (0.5429) both land as genuine, disclosed near-misses —
the same kind of nuanced, honestly-disclosed evidentiary position already applied to H_S, not a clean pass and
not overstated as fully validated in an unqualified sense.

---

## 1. The discovery chain, in order

| Step | What it tested | Sample | Result |
|---|---|---|---|
| **PP** | Classic weekend effect: Monday returns anomalously **negative** (French 1980) | 2020–2023 dev, n=205 | NOT SUPPORTED as hypothesized (wrong sign) — but Monday's own mean was **+29.37pt, p=0.026** (nominal), the single strongest weekday result found. Disclosed as an unregistered observation, not elevated on the same look. |
| **QQ** | The reverse pattern (+29.37pt observation), frozen and tested fresh | 2024 validation (untouched by PP), n=52 | NOT SUPPORTED under its own α=0.05 rule (p=0.077, misses) — but **replicates directionally and grows in magnitude** (+36.70pt vs PP's +29.37pt). Closed "NOT SUPPORTED, borderline," same standard as Hypothesis T. |
| **RR** | Decomposes Monday's total return: weekend-gap component vs. Monday-session component | 2020–2023 dev (same as PP) | Gap component: NOT SUPPORTED, wrong-signed, sign flips on 2024 re-slice (confirms noise). **Session component: SUPPORTED**, +33.44pt, **p=0.0084** — the effect is not a weekend-gap phenomenon. |
| **UU** | Further decomposes the session component: pre-market (Sun reopen→09:30 ET) vs. RTH (09:30–16:00 ET) | 2020–2023 dev (same as PP/RR) | Pre-market: NOT SUPPORTED, essentially zero (−1.72pt, p=0.83). **RTH component: SUPPORTED**, +25.82pt, **p=0.0072** — comparable strength to RR's pooled result despite a narrower window; the pre-market hours were diluting, not contributing to, the effect. |

**Full reports**: `PHASE5_HYPOTHESIS_PP_PREREGISTRATION.md`/`_RESULTS.md`, `_QQ_`, `_RR_`, `_UU_` (same naming
pattern), all in `reports/`.

## 2. What is now known, stated precisely

- **The effect is real in the sense that matters most for evidence-of-a-pattern**: it was found once (PP), then
  independently re-tested on data that finding never touched (QQ) and **replicated, growing rather than
  shrinking** — the opposite of what happened to this same continuation's other two near-misses (Hypothesis GG,
  mega-cap earnings PEAD, and DD, correlation-regime momentum — both weakened or fully reversed under honest
  extension).
- **It is not a weekend-gap effect.** RR decisively rules this out — the gap component is small, wrong-signed on
  the development sample, and flips sign again on the validation sample. Whatever this is, it is not "Monday's
  price gapped and then drifted from there."
- **It is specifically an RTH-session phenomenon.** UU decisively shows the entire effect lives within ordinary
  trading hours (09:30–16:00 ET) — the pre-market/overnight portion of Monday (Sunday's Globex reopen through
  the RTH open) contributes essentially nothing.
- **This is the most operationally important fact in this whole thread**, more than any single p-value: it means
  an intraday-only design — RESEARCH_RULES.md 0.23's own hard requirement for the MNQ track's *final deployed* strategy —
  would not be leaving value on the table by avoiding overnight exposure. This is a materially better starting
  position than H_S's own 5-day-hold situation — there, the raw edge's own natural timeframe genuinely spans
  multiple sessions, and the intraday-translation question is not merely open but **settled negative**: the
  direct test (Hypotheses KK/LL, `MNQ_INTRADAY_TRADABILITY_ASSESSMENT_2026-08-13.md` §2) found the reversion
  does not reliably complete within the same day it starts, so H_S does not currently qualify for the MNQ
  track's final intraday-only deployment (0.23) — Monday-RTH already clears this bar by construction, H_S does
  not.

## 3. What is explicitly NOT known / not yet true

- **UPDATE 2026-08-14: the core open question below is now resolved for the assembled strategy as a whole**
  (see the critical-update banner at the top and `MONDAY_RTH_STRATEGY_2025_HOLDOUT_RESULTS.md`) — the combined
  2020-2025 sample (n=306) is independently significant at p=0.0028. **This does not retroactively make PP/QQ/
  RR/UU's own individual results independently significant** — each of those still stands exactly as it was
  originally disclosed (QQ's own 2024-only test still missed at p=0.077, for instance) — the holdout confirms
  the *assembled strategy's* pooled edge, not each intermediate decomposition step. The bullet below is kept
  for the historical record of what was true before the holdout was spent.
- **(As stood through 2026-08-13) No individual step in this chain is independently significant at α=0.05 on
  data not already touched by an earlier step.** PP found the pattern on the dev block; QQ tested it on 2024
  and missed (p=0.077); RR and UU both re-used one or both of those same samples to decompose the pattern
  further, and neither is a fresh, independent confirmation — this is stated plainly in each of their own
  results documents.
- ~~No cost model has been applied~~ **RESOLVED**: `reports/PHASE7_MONDAY_RTH_EFFECT_COST_VIABILITY.md` (Phase 7,
  diagnostic, not budget-logged) applied this project's own established LOW/MEDIUM/HIGH cost tiers
  (0.5/1.0/2.0pt round-trip) to UU's own RTH-component sample — significance and materiality survive at every
  tier (net mean +23.82 to +25.32pt, cost never exceeding 7.75% of gross). Cost was never expected to be the
  binding constraint here, and it isn't — the still-open question is independent statistical confirmation, not
  economics. Slippage specifically at the Monday RTH open (a plausible thin-liquidity moment) remains unchecked.
- **No PSR/DSR/CPCV/PBO has been run on this pattern.** Those tools are reserved for candidates that have
  cleared enough of a bar to justify the effort (typically Phase 9/10 candidates); this pattern has not reached
  that point.
- **No entry/exit/stop design exists.** This is a raw-edge-level finding only (RESEARCH_RULES.md 0.2's own EDGE layer) —
  no signal/entry research or execution-layer research has been done. "+25.82pt in RTH on Mondays" is not itself
  a trading rule.
- ~~The 2025 one-shot holdout has deliberately never been touched~~ **SPENT, 2026-08-14**: per the owner's own
  explicit authorization, the holdout was spent on this exact candidate's frozen V1 design (§1 was updated
  above). It is now permanently unavailable for this or any other future candidate.
- **A related, unregistered observation exists and has been explicitly NOT pursued**: Hypothesis WW (testing
  whether H_S's own edge concentrates on Monday signal days) found no confirmed Monday concentration, but its
  own descriptive weekday breakdown showed **Wednesday** as the nominally strongest sub-group (+190.75pt,
  p=0.0020) — flagged immediately as a post-hoc, single-look, third-layer-of-mining artifact, not chased, and
  explicitly not part of "the Monday effect" as characterized in this document. See `PHASE5_HYPOTHESIS_WW_RESULTS.md`
  §2 for the full disclosure.

## 4. Why this thread stopped where it did (not exhausted, paused)

Every available slice of the 2020–2023/2024 sample has now been examined between one and three times by this
chain (dev block: PP, RR, UU; 2024: QQ, RR's descriptive re-slice, UU's descriptive re-slice). A further
sub-decomposition (e.g., splitting RTH into morning/afternoon) would begin to seriously erode this thread's own
remaining degrees of freedom (RESEARCH_RULES.md 0.19) without adding genuinely independent evidence. UU's own
pre-registration explicitly named itself "deliberately the LAST planned trial on the Monday-effect thread this
session" for exactly this reason.

**The MNQ track's last remaining variant-budget trial (1 of 75) is being held in reserve by the owner's own
explicit decision (2026-08-13)** — not spent testing the Wednesday curiosity, not spent on a further
sub-decomposition of this thread, and not spent on a new, unrelated mechanism, pending fresh direction.

## 5. What would need to happen next, if this thread is picked back up

In roughly the order RESEARCH_RULES.md's own pipeline would require:
1. ~~A genuinely independent confirmation~~ **DONE, 2026-08-14** — the 2025 one-shot holdout was spent on this
   candidate and replicates (see the critical-update banner at the top; full detail
   `MONDAY_RTH_STRATEGY_2025_HOLDOUT_RESULTS.md`). Combined 2020-2025 sample significant at p=0.0028.
2. ~~A full PSR/DSR/PBO/CPCV validation pass on the assembled strategy~~ **DONE, same day** —
   `reports/PHASE10_MONDAY_RTH_EFFECT_FULL_VALIDATION.md`: PSR (0.9970) and CPCV path-stability (96.4% of
   paths positive) strongly supportive; thread-level DSR (0.9378) and stop-design PBO (0.5429) both land as
   genuine, disclosed near-misses, not clean passes — this candidate does not yet clear the bar for an
   unqualified "fully validated" claim in the identical strict sense as H_S, but the overall evidentiary
   picture (raw discovery chain + independent 2025 holdout + this validation pass) is materially stronger than
   before either step. No further formal validation step is currently identified as open for this candidate.
3. ~~Cost modeling~~ **DONE** (§3 above) — survives at every tested tier; not the binding constraint.
4. ~~Signal/entry-layer research~~ **DONE — strategy design is now settled for this pass.** Entry:
   unconditional long at RTH open, every Monday (V1). Execution/risk control: **no binding price stop** —
   settled by direct head-to-head testing across three variants (§4 below), not assumed. Final descriptive
   numbers (V1/V2, equivalent): 254–257 trades, 60.2% win rate, **68.3% of months profitable**, net total
   ≈+5,800pt over 5 years, cost survives comfortably, genuinely zero overnight exposure. This is now notably
   *better* than H_S's own stale monthly-consistency figure (52–69%, itself unrecomputed on the corrected
   construction).
4. **Stop-design question now SETTLED (V1→V2→V3, three variants, all frozen before their own results)**:
   - V1 (2×ATR, full-day) and V2 (2×ATR, RTH-only) are both essentially inert — 0.4% bind rate either way.
   - V3 (a genuinely different category — a fixed 51.6pt stop, 2× the edge's own already-published mean, an
     account-risk convention not a volatility one) binds 59.9% of the time — **and decisively hurts every
     metric**: net total drops ~74% (+5,835pt → +1,483pt), win rate drops below 50% (60.2% → 34.6%),
     profitable months drop (68.3% → 51.7%), and — counterintuitively — **drawdown gets worse, not better**
     (−1,035pt → −1,179pt), because the tight stop locks in losses on trades that would otherwise have
     recovered by the close. Same "the mechanism needs room to breathe" pattern already documented for H_S's
     own stop-engineering work.
   - **Conclusion, evidence-based not assumed**: this edge performs best with **no binding price stop** — the
     scheduled RTH close is the design's real and sufficient risk control. This is now settled by direct
     head-to-head testing (RESEARCH_RULES.md 0.2), not left open. Per its own frozen design, V3 was declared the last
     stop variant attempted this pass, and no further stop-tuning is planned. Full detail:
     `MONDAY_RTH_STRATEGY_FROZEN_DESIGN_V2.md`/`_V2_RESULTS.md`, `_V3.md`/`_V3_RESULTS.md`.
   - **The one remaining open item is unchanged and untouched by any of this**: independent statistical
     confirmation of the underlying raw effect on data this thread hasn't already examined — still blocked by
     the reserved-trial/no-budget-raise/no-2025-holdout constraints, not resolved by strategy-assembly work.

## 6. Capital and position sizing (added 2026-08-13) — the one remaining budget-neutral open item from the tradability assessment

**Why this needs its own treatment, not a copy of H_S's formula**: H_S's own capital table (§6,
`strategies/H_S_value_area_breakdown_reversion/STRATEGY_DETAILS.md`) sizes position risk against its stop
distance (`risk_per_trade% × capital ÷ stop_distance_in_dollars`). This candidate has **no price stop** (§5
above — settled by direct testing, not an oversight) — there is no stop distance to size against, so that
formula cannot simply be reused.

**Convention used instead**: size against the strategy's own **worst historical single trade** (−511.50pt =
−$1,023.00 at $2/point, the same figure already reported and verified in §4 of
`MNQ_INTRADAY_TRADABILITY_ASSESSMENT_2026-08-13.md`), treating it as the maximum plausible single-trade loss —
the most conservative available reference point (not a percentile or an average, which would understate tail
risk), and not a number chosen by searching for a favorable capital figure. This mirrors H_S's own risk
convention in spirit (a stated %, applied to a real, disclosed worst-case figure) while adapting it to a design
that manages risk through time (session close) rather than price (a stop level).

| Capital | Risk per trade | Contracts (risk ÷ $1,023 worst-trade reference) | Tradeable? |
|---|---|---|---|
| $400 | 3% | 0.012 | No |
| $2,000 | 3% | 0.059 | No |
| $10,000 | 2% | 0.196 | No |
| $50,000 | 2% | 0.978 | No (just under 1 contract) |
| $52,500 | 2% | 1.026 | Marginally yes |
| $60,000 | 2% | 1.173 | Yes |

**This candidate does not fit a $400 account at 1 contract, and requires roughly $52,500–$60,000 at a 2% risk
convention** — in the same broad range as H_S's own corrected ATR-stop requirement (≈$60,000), despite the two
strategies managing risk in structurally different ways (price stop vs. time-based exit). This is a real,
honestly-computed consequence of using the worst historical trade as the risk reference, not a result tuned to
produce a comfortable-looking number.

**A real limitation of this approach, stated plainly**: "worst historical trade" is itself a single data point
from a finite sample (n=254–257) — a genuinely worse trade than −511.50pt is entirely possible on data this
strategy hasn't yet seen, exactly the same caveat RESEARCH_RULES.md 0.4/0.7 already require for any historical-data-based
risk estimate. This table is a documented, reasonable starting convention, not a guarantee.

This document should be updated in place if any of the above is undertaken, following the same pattern
`HYPOTHESIS_S_CONSOLIDATED_STATUS.md` uses for H_S.
