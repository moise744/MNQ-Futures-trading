# MNQ Intraday-Only + Consistent-Monthly-Income Tradability Assessment — 2026-08-13

**Purpose**: owner-requested consolidated review of everything found so far on the MNQ track, assessed
specifically against the two standing requirements for the track's *final deployed* strategy (RESEARCH_RULES.md §1/0.23):
**(a) intraday-only** (enter, manage, exit the same day, flat before cutoff, no overnight exposure) and
**(b) a credible probability of consistent monthly profitability**. No new hypothesis trial was run to produce
this document — it is a synthesis of already-completed work, per the owner's own explicit instruction.

## 1. Bottom line, stated plainly

**As of tonight, MNQ has zero candidates that cleanly satisfy both requirements.** There are exactly two
candidates worth discussing at all — H_S and the Monday-RTH effect — and each fails a different part of the
bar, for different reasons. This is an honest, disclosed null on the specific question "is anything ready to
deploy," not a claim that the research program has failed (RESEARCH_RULES.md §1: truth over success).

## 2. Candidate 1 — H_S (Value Area breakdown reversion)

**Statistical status**: marginal. Corrected construction (bug fix, 2026-08-12/13): n=141, mean +65.81pt,
**p=0.0560** — technically NOT SUPPORTED under its own frozen α=0.05 rule, though not a clean null (3/4 years
positive, 2023 alone significant, 2024 OOS independently replicates at p=0.0492). Kept as research of record per
the owner's own explicit "we already have an edge that has survived our process, don't throw it away" directive
(RESEARCH_RULES.md v17.4 revision-log entry) — not silently promoted to "validated."

**Intraday-only compliance: FAILS, and this is more settled than it might appear.** Two separate pieces of work
bear on this, and they point the same direction:

- **The direct test already ran, and failed.** Hypotheses KK/LL (this session) tested exactly the question
  "does a same-day entry (cross below prior VAL) reverse before that same day's own close, with zero overnight
  exposure?" — the true same-day translation of H_S's own thesis. Result: NOT SUPPORTED, both for the full
  24-hour version (n=632, p=0.2364) and the RTH-only version (n=556, p=0.7752, *weaker* than the full-day
  version). This is a well-powered, decisive result — H_S's reversion does not reliably complete within the
  same day it starts.
- **The existing "intraday execution layer" work does not actually solve this**, and should not be read as if it
  does. That work (`PHASE8_HYPOTHESIS_S_INTRADAY_EXECUTION_LAYER_INVESTIGATION.md`) tested a **day-5-only**
  midday-exit overlay on top of the still-intact days-1–4 hold — a tactical refinement of the *exit*, not an
  intraday translation of the *whole trade*. Its own numbers: baseline (day-5 close) p=0.0560 → overlay (day-5
  12:00 ET exit) p=0.0208, exit+re-entry p=0.0284 — both cross significance on their own, **but the paired
  difference test against baseline is NOT significant** (p=0.2612) — meaning the improvement itself isn't
  statistically distinguishable from noise, and even a successful version of this overlay still requires holding
  overnight through days 1–4. It does not make H_S intraday-only in any sense.

**Net**: H_S has no currently-validated path to intraday-only compliance. The direct test failed; the adjacent
work that looked promising doesn't address the actual requirement.

**Monthly consistency — UPDATED, regenerated on the corrected (n=141) construction** (was stale at the time this
assessment was first written; now fixed, `scripts/hs_regenerate_monthly_performance.py`,
`strategies/H_S_value_area_breakdown_reversion/monthly_performance.csv` rewritten in place). **This is a
materially worse picture than the stale figures suggested — a genuinely new finding, not just a data-hygiene
fix**:

| | Stale (n=171, pre-fix) | Corrected (n=141) |
|---|---|---|
| Naive-stop profitable months | 52.1% (25/48) | **27.1% (13/48)** — mean now **negative** (−9.79pt/month) |
| ATR-stop profitable months | 68.8% (33/48) | **60.4% (29/48)** |
| ATR-stop worst month | −1,029pt | **−1,371pt** |
| ATR-stop monthly std dev | (not computed) | **774.76pt** (≈4× the +182.75pt mean) |

The naive-stop version's monthly consistency effectively collapses under the correction (52%→27%, mean flips
negative). The ATR-stop version remains majority-positive but is now known to be both less consistent (68.8%→
60.4%) and far more volatile month-to-month (std ≈4× the mean) than previously reported — and, notably, **less
monthly-consistent than the Monday-RTH candidate's own 68.3%** (§3), a genuine comparative finding this
assessment did not have available when first written.

**Escalation, same pass**: the naive-stop version's own **whole-sample aggregate P&L** (not just its monthly
distribution) was also recomputed and is **net negative overall** — total −$939.50 across the full 2020–2023
window (was +$8,008.50), win rate 15.6% (was 20.1%), longest losing streak 22 consecutive trades. This is not a
weaker version of H_S — it is a strategy that loses money in aggregate, and it has been removed as a candidate
design in `strategies/H_S_value_area_breakdown_reversion/STRATEGY_DETAILS.md` (§3a/§5, updated in place). The
ATR-stop version remains the only viable design and remains net positive, but at reduced figures (total
+$17,544.13, was +$26,663.06) and a materially wider stop (531.36pt median, was 450.81pt) that raises H_S's own
capital requirement to ≈$60K (was ≈$50K) and makes it even less prop-firm-compatible than previously stated
(worst trade now 171% of a typical $1,100 daily loss limit, was already over 100%, now further over).

## 3. Candidate 2 — the Monday-RTH effect (PP→QQ→RR→UU)

**Statistical status**: real, replicates directionally on genuinely fresh 2024 data with *growing* magnitude
(dev +29.37pt → 2024 +36.70pt at the total-Monday level), decomposed down to a clean, well-understood mechanism
(RTH-session-specific, +25.82pt, p=0.0072 on dev data) that survives realistic transaction costs at every tested
tier (cost never exceeds 7.75% of gross). **But no individual step is independently significant at α=0.05 on
data not already touched by an earlier step in the same discovery chain** — this remains the pattern's core,
unresolved gap. Full detail: `MONDAY_SESSION_EFFECT_CONSOLIDATED_STATUS.md`.

**Intraday-only compliance: structurally YES, in principle.** This is the one genuinely encouraging fact here —
UU decisively showed the entire effect lives inside 09:30–16:00 ET, with the pre-market/overnight portion
contributing essentially nothing (−1.72pt, p=0.83). Unlike H_S, there is no structural overnight-hold problem to
solve.

**Monthly consistency: cannot be assessed yet, and it would be dishonest to estimate one.** This is not a
strategy — it is a raw statistical average over one event type (Monday RTH sessions). No entry rule, exit rule,
stop, or position-sizing has ever been specified for it. A rough arithmetic projection (~4.3 Mondays/month ×
~+24pt net-of-cost mean) is exactly the kind of "optimistic multiplication" that should not be presented as a
finding — real per-event dispersion is large (the dev-block 95% CI on the pooled RTH component spans roughly
[+7, +45]pt, and individual-event variance is far wider than the mean), and without an actual assembled rule
there is no way to know what a real month would have looked like, including how often the RTH read is even
followed correctly by a mechanical entry.

## 3a. Monday-RTH candidate — verified for the same class of hidden issue found in H_S (2026-08-13)

Prompted by the H_S naive-stop discovery, checked whether an equivalent problem (an aggregate figure that looks
fine pooled but is actually net-negative in some sub-period or driven by a data/construction issue) is hiding in
the Monday-RTH strategy's own numbers. It is not:

- **No sub-period is net negative.** Every calendar year 2020–2024 sums positive: 2020 +1,830.50pt, 2021
  +181.29pt, 2022 +388.25pt, 2023 +2,391.00pt, 2024 +1,002.75pt. Unlike H_S's naive stop (whole-sample total flip
  from positive to negative), there is no equivalent flip here at any granularity checked.
- **Worst single trade**: −511.50pt (−$1,023.00), 2022-03-07 — smaller in magnitude than H_S's own ATR-stop worst
  trade (−940.75pt/−$1,881.50), consistent with a single-session hold having less room for an extreme adverse
  move than a 5-day hold.
- **Longest winning streak: 17 trades** (vs. the already-reported longest losing streak of 7) — a favorable
  asymmetry not previously reported, checked for symmetry with the losing-streak figure.
- **Construction itself is not stale**: unlike H_S's original monthly_performance.csv (generated before this
  session's own Sunday/holiday bug fix), the Monday-RTH strategy was built from scratch this session directly on
  top of the already-corrected trading-date construction (`build_corrected_trading_date`, the same one UU/RR
  verified via identity checks) — there is no pre-correction version of this candidate's numbers to be stale
  relative to.

## 4. Direct comparison — final, both candidates fully vetted at trade level (updated 2026-08-13)

| | H_S (ATR stop — the only viable design) | Monday-RTH effect |
|---|---|---|
| Statistical status | Marginal (p=0.0560), kept by owner's own directive | Real, replicates directionally with growing magnitude on 2024 OOS, but not independently confirmed at α=0.05 |
| Intraday-only? | **No** — direct test (KK/LL) failed; day-5 overlay doesn't solve the overnight problem | **Yes, structurally and by design** — effect is entirely RTH-contained (UU), strategy enters/exits same session |
| Cost-viable? | Yes | Yes |
| Strategy design settled? | Yes (naive stop rejected outright, ATR stop is the sole candidate) | Yes — V1–V3 tested head-to-head; settled on unconditional RTH-open entry, **no price stop**, RTH-close exit |
| Sample size | n=141 (2020–2023) | n=254 (2020–2024) |
| Win rate | 58.9% | 60.2% |
| Total P&L (period) | +$17,544.13 | +$5,793.79 (points ×$2; different period length, not directly $-comparable) |
| Worst single trade | −$1,881.50 | **−$1,023.00** (smaller — single-session hold has less room to run against the position) |
| Longest losing streak | 8 trades | 7 trades |
| Longest winning streak | (not computed) | 17 trades |
| Monthly consistency | 60.4% profitable months, mean +$365.50, std $1,549.52 (774.76pt) | **68.3% profitable months**, mean +$193.12 (96.56pt), std $572.36 (286.18pt) — **more consistent AND less volatile** |
| Max monthly drawdown | −$12,606.03 | −$2,135.91 to −$2,358.89 depending on version (**~5–6× smaller**) |
| Capital required (1 contract, 2% risk) | ≈$60,000 | Not yet computed — no price stop means position sizing needs a different framework (§ "what's next" below) |
| Prop-firm daily-loss-limit compatible? | No (worst trade = 171% of a typical $1,100 limit) | Not yet checked against a specific limit, but worst trade (−$1,023) is smaller in absolute terms |

**On every dimension checked so far except raw sample size and total-dollar magnitude, the unvalidated
Monday-RTH candidate now looks better-behaved than the validated-but-marginal H_S** — smaller worst trade,
shorter losing streaks, more consistent and less volatile months, dramatically smaller drawdown. This should be
read carefully, not triumphantly: H_S has been through far more scrutiny (CPCV, DSR, cost checks, two rounds of
correction) and still stands, however marginally; Monday-RTH has not yet been independently confirmed at all.
"Looks better in a first descriptive pass" and "is actually the stronger candidate" are not the same claim, and
this document does not conflate them.

## 5. Recommended highest-value next action — unchanged in substance, restated given the fuller picture

**Not another confirmatory hypothesis trial** for either candidate. For Monday-RTH: every remaining slice of the
2020–2023/2024 sample has already been examined once-to-three-times by the discovery-and-design chain; a further
re-slice would not be independent evidence, and the only genuinely untouched MNQ data left is the 2025 one-shot
holdout, which RESEARCH_RULES.md 0.8 correctly reserves for an *actual validated* candidate — neither candidate currently
meets that bar. For H_S: its own correction work this session is complete for now; no further re-testing is
warranted without new evidence.

**Update, same day**: item 1 below is now DONE — see `MONDAY_SESSION_EFFECT_CONSOLIDATED_STATUS.md` §6.
Position sizing for Monday-RTH (worst-historical-trade convention, −$1,023 reference) requires ≈$52,500–$60,000
at 2% risk — in the same broad range as H_S's own ≈$60,000 requirement despite the structurally different risk
model (time-based exit vs. price stop). Item 2 remains the sole open item for either candidate:

1. ~~Position sizing / capital requirement for Monday-RTH~~ **DONE**.
2. **Independent statistical confirmation of Monday-RTH**, whenever the reserved trial, a future budget
   authorization, or new data makes that possible — the actual bottleneck for either candidate reaching Stage 3.

**Recommended action: Stage-2, budget-neutral strategy-assembly work on the Monday-RTH effect specifically** —
defining a concrete, minimal entry/exit/stop rule (e.g. "enter at RTH open, exit at RTH close, fixed-point stop
sized from the pattern's own dispersion") and running it descriptively against the already-examined dev/2024
data. This is explicitly **not** a new hypothesis test in the pre-registration sense (RESEARCH_RULES.md 0.20's own
Discovery-phase framing covers this — no profitability claim is made, no frozen decision rule is being
evaluated) — it does not need to touch the reserved trial or any new budget, and it is the necessary precondition
for the monthly-consistency question the owner is actually asking about, which cannot be answered at all without
a real rule to compute P&L from. This also directly sets up whatever the *next* formal confirmatory trial should
be, so that if/when the reserved trial (or a future budget raise) is spent, it tests an actual candidate strategy
rather than re-confirming the same raw correlation a fourth time.

**Secondary, lower-priority item**: regenerate H_S's own `monthly_performance.csv` on the corrected (n=141)
construction — cheap, mechanical, and needed before that file can be cited for anything going forward. Given
H_S's own intraday-only status is now settled negative, this is useful for keeping the record accurate but does
not change the track's own current "nothing is ready to deploy" bottom line.

**Explicitly not recommended right now**: touching the 2025 holdout, raising the MNQ variant budget, spending
the reserved trial, or resuming XAU/USD work — none of these change the fact that the actual blocker is *strategy
assembly*, not more statistical testing or more budget.
