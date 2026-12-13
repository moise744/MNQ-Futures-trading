# Review: Should the $400/3%-Equity Affordability Constraint Remain the Research-Acceptance Gate?

**STATUS UPDATE (2026-08-03): §4's dual-disclosure recommendation was ADOPTED by the owner and implemented
as RESEARCH_RULES.md v15.6.** The $400/3%/6pt gate remains the sole Stage 1/2 accept/reject screen, unchanged;
Phase 4/5 must now additionally report each candidate's dollar risk at 1 contract as a plain percentage of
Earn2Trade GAU50's $1,100 daily loss limit and $2,000 trailing drawdown, disclosure only, no fixed
pass/fail threshold. Applied retroactively to `PHASE5_HYPOTHESIS_ML1_RESULTS.md` §9 and `_ML2_RESULTS.md`
§9. **Correction to §3 below**: running the actual calculation (rather than the illustrative arithmetic used
when this review was first written) shows ML1/ML2's mechanism is materially less GAU50-affordable than §3's
55–140-point illustrative range suggested — mean 64.5% / median 59.9% of the daily limit consumed at just 1
contract, with 9.4% of days exceeding the entire daily limit outright. §3 is left unedited below as the
original reasoning trail; the corrected figures are the ones now in force.

**Requested by the owner**: the intended business model may be funded-account/prop trading rather than
starting with small personal capital — evaluate whether RESEARCH_RULES.md §0.1's $400/3%-equity affordability
constraint should remain part of the research-acceptance criteria, or whether the framework should adapt for
a prop-account deployment model. Explicitly instructed: do not remove the constraint automatically; assess
what other constraints would replace it. **This document is analysis and a recommendation, not an executed
change.** Any actual edit to RESEARCH_RULES.md §0.1/§0.14 is a major architectural change per §5.7 and requires
explicit owner confirmation before implementation.

## 1. This question is not new to the framework — it has already been asked and answered three times

RESEARCH_RULES.md §0.14 (added v15.1, sharpened v15.4) exists specifically to separate "what capital vehicle will
eventually be used" from "what governs Stage 1 research." Its answer, restated with increasing explicitness
across three revisions:

- **v15.1**: prop firm (Earn2Trade) reinstated as a *named Stage 3 candidate*, but "Stage 1 (research/
  validation) and Stage 2 (execution validation) remain governed entirely by v15.0's existing $400/3%-of-
  equity personal-capital framework... no prop-firm rule, drawdown budget, or consistency requirement applies
  to, or may influence, research or validation."
- **v15.2**: reaffirmed unchanged when eleven other refinements were adopted — this specific boundary was not
  touched.
- **v15.4**: sharpened further — "the validated strategy's own characteristics... determine whether personal
  capital... or a Stage 3 vehicle... is appropriate, decided only after Stage 1 validation, never before...
  **Do not tighten stops, alter execution rules, or modify risk parameters solely to make a small account or
  a specific capital vehicle work, in either direction.**"

That last clause is directly on point: it already anticipates and forecloses *both* directions of exactly
this move — not just "don't shrink the research envelope to fit $400," but also "don't expand it to fit a
prop account" — for the same underlying reason each time: **capital-vehicle selection must never precede or
shape strategy discovery**, because doing so was a structural cause of the v14.0 cycle's own difficulties
(committing to an execution/data approach — MBO, passive-limit-only — before evidence justified it, which
took sixteen mechanism trials to unwind). This principle should not be casually revisited; it is one of the
framework's most repeatedly-reaffirmed pieces of identity across v15.0–v15.5.

**This review does not recommend touching that principle.** What follows is a narrower, genuinely open
question the principle above does not itself settle.

## 2. The narrower question this review actually addresses

§0.14's principle governs *when* capital-vehicle choice may influence research (never, before validation).
It does not by itself specify *which number* Stage 1's affordability screen should currently use as its
default assumption, when there is real uncertainty about which capital structure the research is ultimately
aimed at supporting. RESEARCH_RULES.md §0.1 currently hard-codes that number to $400 — the capital that is actually,
currently owned — which is a defensible default, but not the only defensible one, and the document's own
phrasing ("at the account size the research is calibrating for") leaves this narrower question open rather
than closed.

**If the owner's intended near-term deployment plan is genuinely prop-account-first** — not merely "prop
remains an available Stage 3 option" but "the actual plan does not start from $400 personal capital at
all" — then continuing to hard-gate Stage 1 acceptance on a $400/6-point ceiling risks a real, demonstrated
cost: **rejecting or deprioritizing mechanisms that would be fully viable under the capital structure
actually intended for deployment**, purely because they don't fit an account size that was never going to be
the live vehicle in the first place.

**This is not hypothetical — it just happened.** ML1/ML2's mechanism (§4 of
`reports/PHASE5_ML3_INTRADAY_NATIVE_EVALUATION.md`) had a median mechanism-implied stop of 329.7 points —
0.0% of days affordable at $400/6pts. That trial was independently falsified on DSR grounds regardless, so
nothing about its own conclusion changes here — but it is a concrete illustration of the general risk: a
statistically-validated daily-bar mechanism with a stop in that range would have been **auto-rejected by the
affordability screen** at $400, while — per §3 below — comfortably affordable under a prop account's actual
risk budget. If prop is genuinely the intended path, the $400 screen is not a neutral, conservative default;
it is actively mis-calibrated to the real question.

## 3. What would replace it — and why it is not a simple number swap

The retail 3%-of-equity-per-trade rule and a prop firm's rule set are not the same *kind* of constraint —
substituting a bigger dollar figure into the same formula (e.g., "3% of $50,000 instead of $400") would
misrepresent how prop accounts actually fail. Compiled from `reports/archive/
RULES_v14_MBO_PROPFIRM_FRAMEWORK_ARCHIVE.md` §14 (Earn2Trade Gauntlet Mini 50K, the framework's own named
Stage 3 candidate, compiled 2026-07-28 — **rules change; this needs fresh verification before being
operationalized, exactly as RESEARCH_RULES.md §0.14's `fresh_review_required_at_stage3` already flags**, not treated
as settled fact here):

| Constraint | GAU50 value | Structural difference from §0.1's model |
|---|---|---|
| Starting/nominal capital | $50,000 | Fixed, not the trader's own money |
| Daily loss limit | **$1,100** | From session-opening balance, **including unrealized P&L**, evaluated in real time — not a per-trade budget, a per-*day* ceiling across however many trades occur |
| EOD trailing drawdown | **$2,000** | Floor trails up on end-of-day closing balance, breached in real time on open positions — a cumulative, path-dependent constraint across the whole evaluation, not a per-trade or per-day reset |
| Consistency rule | No single day ≥30% of total P&L | Constrains *pacing* of profit accumulation, not stop distance — no analogue in §0.1 at all |
| Max contracts (ladder) | 6 (standard-equivalent; micros count 10-to-1, so roughly ~60 MNQ contracts) | A hard position-count ceiling unrelated to equity percentage |
| Trading window | 17:00→17:00 CT, flat by 15:50 CT, no overnight | A time-based constraint with no analogue in §0.1 |
| Execution/data | Rithmic feed required | An operational requirement, not a risk parameter, but load-bearing for research-live parity (RESEARCH_RULES.md §0.10) if this path is taken |

**The binding risk constraint for a prop account is not "3% of current equity per trade" — it is "don't
breach the daily loss limit or the trailing drawdown floor, evaluated continuously including on unrealized
P&L, across a whole sequence of trades."** A single-trade risk budget can only be *derived* from these by
assumption (e.g., "size each trade so N consecutive losses wouldn't breach the daily limit"), not read off
directly the way $400 × 3% can. Illustratively, reserving room for ~4–10 consecutive losing trades before
hitting the $1,100 daily limit implies a per-trade risk budget of roughly $110–$275 — at MNQ's $2/point,
that's **roughly 55–140 points of affordable stop distance**, an order of magnitude more room than $400's 6
points, but still a real, bounded ceiling, not "anything goes." (This range is illustrative math to show
the qualitative shape of the answer, not a proposed RESEARCH_RULES.md constant — the actual per-trade fraction is a
risk-management design choice for whoever writes the Stage-3-calibrated version of §0.1's workflow, not
something this review should fix unilaterally.)

**What carries over unchanged, regardless of which capital structure governs**: the market/mechanism
determines the stop, never the reverse; position size (not stop distance) is the lever used to fit a budget;
"no exception, no override" on the affordability check itself; every candidate's stop distance must be
explicitly reported against whichever ceiling governs. §0.1's *discipline* is capital-structure-agnostic —
only its specific numbers are personal-capital-specific.

## 4. Recommendation: do not replace the gate — add a second, disclosed (non-gating) check

Given (a) §0.14's principle that capital-vehicle selection must never precede validation, in either
direction, and (b) genuine, owner-stated uncertainty ("may be" prop-first, not a confirmed decision), the
lowest-risk, most defensible action **is not to switch the primary gate**, but to close the actual
information gap §2 identified:

**Keep $400/3%/6pt as the Stage 1/2 default research-acceptance screen**, unchanged — it remains the capital
that is actually, currently owned, and abandoning it as the anchor risks the mirror-image mistake (validating
mechanisms deployable only on capital that may never materialize). **Add a required supplementary
disclosure**: for every candidate mechanism reaching Phase 4/5, report its stop distance against *both* the
$400 personal-capital ceiling *and* the named Stage 3 candidate's actual risk parameters (currently GAU50 —
pending its own fresh verification per RESEARCH_RULES.md §0.14), the way §5 does for the Post-Closure Evaluation's
retroactive addenda. **This is not a second gate** — a candidate that fails the $400 screen is still
correctly deprioritized at Stage 1 by default — but it means a mechanism that fails *only* the $400 screen
while clearing a prop-account-scale budget is no longer silently discarded without a record, giving whoever
makes the eventual Stage 3 decision the information needed, without letting that decision reach backward into
discovery.

**If the owner confirms the intended path is firmly prop-first** — not "available," but the actual plan —
that is a distinct, larger decision: making GAU50-style parameters the *primary* Stage 1 gate, replacing
$400/3%/6pt outright. That would be a genuine major architectural change (RESEARCH_RULES.md §5.7) requiring its own
full 4-part justification (what evidence motivates it, why the current approach is insufficient, why the
proposed approach improves success probability, what risks it introduces) and explicit sign-off before any
RESEARCH_RULES.md edit — not something this review should decide or implement on the owner's behalf.

## 5. What this does and does not imply

**Does not** reopen or contradict the v15.0 pivot's actual finding — that finding was about data granularity
and execution method (MBO-only, passive-limit-only), not about which capital vehicle's risk rules govern
research. Reusing GAU50's risk-management structure is a separable question from reusing v14.0's execution
doctrine; nothing here proposes returning to MBO data or passive-limit-only execution.

**Does not** retroactively change ML1/ML2's own disposition — both remain falsified on DSR grounds
independent of affordability, and the affordability finding in `PHASE5_ML3_INTRADAY_NATIVE_EVALUATION.md`
stands as reported.

**Does** mean the affordability addenda already added to `PHASE5_HYPOTHESIS_ML1_RESULTS.md` and
`PHASE5_HYPOTHESIS_ML2_RESULTS.md` are, with hindsight, incomplete under this review's recommendation — they
report only the $400 figure. If the owner adopts §4's dual-disclosure recommendation, those addenda should be
extended with the GAU50-relative figure too (a small, mechanical follow-up, not re-opening either finding).

## 6. Decision point for the owner

- **(a) Adopt §4's dual-disclosure recommendation** (Recommended): $400/3%/6pt remains the Stage 1/2 gate;
  add GAU50-relative reporting as required supplementary disclosure, not a second gate. Requires: a scoped
  RESEARCH_RULES.md §0.1 addition (not a rewrite) plus extending the two existing ML1/ML2 addenda.
  **ADOPTED 2026-08-03 — implemented as RESEARCH_RULES.md v15.6. See status update at the top of this document.**
- **(b) Confirm the deployment path is firmly prop-first** and direct that GAU50 (pending fresh verification)
  replace $400/3%/6pt as the primary Stage 1/2 gate — a major architectural change requiring its own full
  4-part justification before implementation, not decided here. **Not selected.**
- **(c) Decline both** and leave §0.1 exactly as it stands, treating this review as informational only.
  **Not selected.**
