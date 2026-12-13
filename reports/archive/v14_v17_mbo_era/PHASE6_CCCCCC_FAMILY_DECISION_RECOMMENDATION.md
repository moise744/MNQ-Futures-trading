**⚠ SUPERSEDED, 2026-08-27, and again 2026-08-29**: this document's own recommendation of H_FFFFFF as the
single best candidate did not account for the overnight-gap execution-realism issue found afterward — see
`reports/PHASE10_FFFFFF_REPLAY_VALIDATION_AND_OVERNIGHT_GAP_CORRECTION.md`. 96.7% of FFFFFF's own reported
edge (and, by shared signal construction, DDDDDD's and EEEEEE's) comes from overnight gaps the deployed script
cannot realistically trade; the executable population shows no significant edge. **The same issue was later
found to affect GGGGGG (59-61% gap-driven, null once corrected) and IIIIII (96-98% gap-driven, effectively a
gap-detection filter, not a magnitude filter) — see `reports/PHASE10_GGGGGG_FAMILY_OVERNIGHT_GAP_
CORRECTION.md`. HHHHHH alone retains a small, genuine, gap-corrected residual (see that same correction §2),
which — not any candidate discussed below — is now this family's own single most credible remaining lead.**
Read both corrections before trusting any recommendation below.

# Phase 6 — H_CCCCCC-Family Candidate Decision: Practical Experience, Scorecard, and Recommendation (Sections 19-22)

**Status:** Budget-free (RESEARCH_RULES.md 0.14/0.20). NOT a new hypothesis test. NOT logged against the MNQ variant
budget (164/175 used, unaffected). This is the primary, decision-facing document — read this first; full
supporting tables for every claim below live in the companion document
`PHASE6_CCCCCC_FAMILY_CHARACTERIZATION_FULL_EVIDENCE.md` (Sections 1-18). No frozen hypothesis is modified,
re-tested, or reopened here.

---

## Section 19 — Practical Trading Experience (plain English)

**H_FFFFFF** (the candidate this document recommends — see Section 22):

- **How often would I trade?** About once every trading day on average (0.928 trades/day), but 14.8% of days
  give no signal at all, and on 7.6% of days you get a second, independent signal. Over a typical month you'd
  expect roughly **20 trades**. The longest realistic dry spell observed in 5 years was **21 trading days**
  (about a calendar month) with no signal at all.
- **How often would I lose?** 28.9% of days lose money; 56.2% of days make money; the remaining 14.9% are
  simply no-trade days. At the individual-trade level, 64.0% of trades win. The longest run of consecutive
  losing days observed was 5 days.
- **How bad does a losing streak feel?** The worst historical drawdown was 391.50 points ($783/contract),
  reached over the period around April-May 2022, and it took up to 38 calendar days to recover to a new
  equity high. That is real, and it happened — but it is roughly half the drawdown of the otherwise-identical
  30-minute-hold version of this same signal (DDDDDD/EEEEEE, both around 715pt/$1,430).
- **Does it behave like a scalp?** Yes — every trade resolves within a hard 10-minute window, no discretion
  once triggered. One caveat, disclosed honestly: the ATR-based stop essentially never actually triggers (0.2%
  of dev-block trades, 0.5% of validation-block trades) — in practice this is closer to a fixed-duration timed
  exit than a classic "cut losses fast" scalp. The stop remains a real, worthwhile safety net against a tail
  event that simply has not occurred in this 5-year sample, not a decoration to remove.
- **Is it psychologically demanding?** No forced trades — it only fires on an actual level touch. No active
  per-second monitoring is required beyond entry and a fixed 10-minute clock. The biggest psychological
  challenge is the no-trade days (roughly 1 in 7) and accepting that a small number of trades will lose more
  than $150-250/contract on rare occasions (p95/p99 losses run to roughly −$250 to −$350/contract), which the
  strategy's own edge comfortably absorbs over any multi-week window.

## Section 20 — Final Scorecard

**No arbitrary composite weighting is used** — RESEARCH_RULES.md does not define a numeric weighting formula for this
kind of comparison, and inventing one now would itself be exactly the kind of after-the-fact parameter choice
the owner's own rule 21 prohibits. Instead, each dimension is reported plainly and the winner named on its own
terms.

| Dimension | Winner | Why |
|---|---|---|
| Highest per-trade edge (theoretical) | IIIIII (+88.22pt) | But see execution-realism note below — not realistically achievable as specified |
| Highest per-trade edge (realistic) | DDDDDD/EEEEEE/FFFFFF (all ~+30-31pt) | The only three whose theoretical entry price is actually obtainable |
| Most trading opportunities | DDDDDD/EEEEEE/FFFFFF (tied, ~20/month) | Share the identical, most-inclusive touch population |
| Lowest realistic drawdown | **FFFFFF (391.5pt / $783)** | Less than 55% of DDDDDD/EEEEEE's own ~715pt/$1,430 |
| Monthly consistency (% profitable months) | FFFFFF/HHHHHH/IIIIII (tied, 98.3%) | vs. DDDDDD/EEEEEE at 96.7% |
| Genuine scalping character (fast resolution, front-loaded) | HHHHHH/IIIIII (theoretical only) / **FFFFFF (realistic)** | HHHHHH/IIIIII's own front-loading is itself the execution-realism artifact; FFFFFF is the fastest-resolving candidate that is actually realistic |
| Execution realism | **DDDDDD/EEEEEE/FFFFFF** | HHHHHH/IIIIII fail this decisively (Section 9) |
| Cost sensitivity (lowest % of edge consumed by realistic costs) | IIIIII (theoretical, moot) / **FFFFFF among realistic candidates (~3.3% at MEDIUM tier)** | All five are cost-robust; among realistic candidates FFFFFF and DDDDDD/EEEEEE are essentially tied |
| Simplicity | **DDDDDD/EEEEEE/FFFFFF** | No extra confirmation/overshoot calculation required, and (per Section 9) that extra calculation doesn't even survive realistic execution for HHHHHH/IIIIII |
| Long/short balance | All five (tied) | Every candidate profitable on both sides, no side is a drag |
| Year/month stability | All five (tied) | Zero losing years and at most 1 losing month at a time, for every candidate |
| Risk-adjusted performance (profit factor, realistic candidates only) | **FFFFFF (PF 4.26)** | Nearly 50% higher than DDDDDD/EEEEEE's ~2.9-2.95 |
| Independence from other candidates | DDDDDD/EEEEEE **or** FFFFFF/HHHHHH/IIIIII, not both | These are two signal families, not five (Section 18) — picking one from each would not add real diversification within this family |

**Best for highest per-trade edge (realistic)**: DDDDDD, EEEEEE, or FFFFFF — statistically indistinguishable
from each other on this dimension (~+30-31pt/trade).
**Best for most opportunities**: DDDDDD, EEEEEE, or FFFFFF (tied, ~20 trades/month).
**Best for consistency**: FFFFFF, HHHHHH, or IIIIII (tied, 98.3% profitable months) — but only FFFFFF is
realistically executable.
**Best for lowest drawdown (realistic)**: FFFFFF, by a wide margin.
**Best for genuine scalping (realistic)**: FFFFFF.
**Best overall**: **H_FFFFFF.**

## Section 21 — Adherence to the Owner's Own Research Rules (explicit statement)

- **No frozen hypothesis was changed.** Every stop multiple, hold length, and signal definition reused in this
  pass is byte-for-byte identical to H_DDDDDD/H_EEEEEE/H_FFFFFF/H_HHHHHH/H_IIIIII's own already-closed
  pre-registrations — verified directly against each hypothesis's own already-published trade counts before
  any characterization number was trusted (see the Full Evidence document's own methodology note).
- **No parameter was tuned and no threshold was chosen to maximize P&L.** Every number in this pass is a
  direct descriptive statistic of an already-fixed construction — nothing was searched or adjusted.
- **No formal hypothesis trial was spent.** This entire pass, including the two new small pieces of
  infrastructure it required (the enriched trade-reconstruction module and the realistic-entry variant), is
  Stage 2 characterization work under RESEARCH_RULES.md 0.14/0.20 — the MNQ variant budget remains at 164/175 used, 11
  remaining, untouched.
- **Validation data was not converted into optimization.** The dev/validation windows were reconstructed
  exactly as each hypothesis's own frozen split already used them (pooled only for descriptive reporting, per
  the owner's own request to see full-sample behavior) — no new split boundary, filter, or decision rule was
  derived from this data.
- **No candidate is called "confirmed" beyond the project's own existing formal gates.** H_HHHHHH's and
  H_IIIIII's own frozen SUPPORTED disposition (on their own touch-price-entry construction) stands unchanged;
  this document's own finding that their *realistic* execution is not viable is disclosed as a separate,
  new, Stage-2 characterization result, not a re-adjudication of the original hypothesis test.
- **Raw-edge and executed-strategy results are kept separate throughout** (Sections 1-8 and 10 always label
  which is which; H_CCCCCC/H_GGGGGG are never presented as tradeable strategies in their own right).
- **Gross and net results are kept separate** — Section 2's P&L distributions are explicitly gross; Section 8
  is the only section reporting net, at every named cost tier.
- **Historical sample means are never presented as a guarantee of future returns** — every figure above is
  described as what happened in the 2020-2024 sample, not as an expectation for what will happen going
  forward.

## Section 22 — The Final Question, Answered Directly With the Actual Data

**Recommendation: study H_FFFFFF for deployment.**

**Why, specifically, not the more eye-catching HHHHHH or IIIIII**: those two candidates' headline numbers
(+47.43pt and +88.22pt per trade, 73-87% win rates, drawdowns as low as $172-582/contract) are the most
attractive on paper anywhere in this entire characterization — but Section 9 found, directly and decisively,
that **essentially their entire apparent edge is an artifact of assuming a fill price that the very definition
of their own signal makes unobtainable in real time.** Once entry is modeled at the earliest price a real
trader could actually act on, both candidates' edge collapses to roughly breakeven-to-slightly-negative
(−$1.12/contract and −$3.94/contract per trade respectively) and their win rates fall to a coin-flip 52-53%.
This is exactly the risk the owner's own research-rules specification named in advance ("especially important
for GGGGGG/HHHHHH/IIIIII") — and it turned out to be the decisive finding of this entire pass.

**Why FFFFFF over DDDDDD/EEEEEE, which share an identical, fully realistic signal**: all three have
essentially the same per-trade edge (+30.5 to +31.0pt) and the same trading frequency (~0.92-0.93 trades/day,
~20/month) — they are the same underlying opportunity. But FFFFFF's 10-minute hold, instead of 30 minutes,
cuts the maximum historical drawdown from ~715pt ($1,430/contract) to 391.5pt ($783/contract) — a reduction of
more than half — while giving up essentially none of the average per-trade edge, and it does so with a
materially better profit factor (4.26 vs. ~2.9-2.95) and lower return volatility (std dev 72.2 vs. 84.6-84.8
points). Section 18's correlation and overlap analysis confirms this is not two different opportunities —
DDDDDD, EEEEEE, and FFFFFF share the identical touch population; FFFFFF is simply the better-engineered
execution of the same edge.

**Concretely, using the actual data**: H_FFFFFF gives roughly **1 trade per trading day on average** (0.928/day,
median exactly 1, with no signal on about 1 day in 7), **~4.6 trades/week**, and **~20 trades/month**. It has
historically made an average of **+28.32 points/day** (~$57/contract gross, ~$59/contract net at this
project's own MEDIUM cost tier), **+139.57 points/week** (~$279/contract), and **+609.44 points/month**
(~$1,219/contract) — with a median month somewhat lower, at ~$1,090/contract, since the distribution has a
mild right skew from occasional very strong months (best: +1,588.75pt in March 2020). Its **worst historical
drawdown was 391.50 points ($783/contract)**, occurring in the trade sequence around April-May 2022, taking up
to 38 calendar days to fully recover. It **loses money on 28.9% of trading days** (56.2% win, 14.9% flat/no
trade) and **wins 64.0% of individual trades**, with a profit factor of 4.26 — meaning its cumulative wins are
more than four times its cumulative losses across the full 2020-2024 sample. **It is better than DDDDDD and
EEEEEE because it achieves the same average edge with roughly half the drawdown and a materially higher
profit factor, and it is better than HHHHHH and IIIIII because those two candidates' entire apparent
advantage evaporates once execution is modeled realistically — H_FFFFFF is the only candidate in this family
that is simultaneously strong, consistent, and actually tradable as specified.**

**What this recommendation is not**: it is not a claim that H_FFFFFF is "confirmed" beyond its own already-
completed formal validation (dev+validation gates passed, CPCV 100%/100% robust per
`reports/PHASE10_HYPOTHESIS_FFFFFF_CPCV_ROBUSTNESS.md`), and it is not a position-sizing recommendation — no
specific contract count or account size is proposed anywhere in this pass, per the owner's own explicit
instruction. Capital sizing remains a separate, later Stage 2/3 decision (RESEARCH_RULES.md 0.14).

**Per the owner's own explicit sequencing instruction, Pine Script implementation does not begin from this
document alone.** This is the evidence; the next step is the owner's own review and agreement on H_FFFFFF (or
a different candidate, or a modified design) as the final frozen target before any Pine Script is written.
