# Final Evaluation: Is MBO-Native ML Option A Justified, Given Everything Learned This Session?

**Requested by the owner**: judge Option A (joint/multivariate ML over MBO's existing hand-crafted features)
solely on accumulated evidence, not optimism or novelty about the project's intraday objective. This document
answers all four required questions in order and gives a single recommendation. **Analysis only — nothing
executed.**

## 1. Conclusion, stated first

**Not justified.** The evidence gathered in this exact session — not general skepticism, but two specific,
freshly-completed MBO-native results — actively undercuts Option A's premise rather than merely failing to
support it. §2–4 explain why; §5 states precisely what would change this conclusion.

## 2. Is this materially different from the work already completed?

**No, not in the dimension that matters.** Option A's methodology — fit a Random Forest jointly across
several hand-crafted features, on the premise that a joint model may recover an interaction effect invisible
to feature-by-feature testing — is not a new idea in this project. It is **the exact methodology ML1 and ML2
already executed, twice, on a different dataset (OHLCV)**, and both times the joint model's own diagnostics
(MDA, SFI) showed no feature — individually or, given DSR's failure, jointly — carrying real information
beyond noise. Applying the identical technique to a different *dataset* is materially different only if there
is a specific reason to expect the technique's known failure mode not to recur on that dataset. No such
reason has been established (see §4). Swapping the input feature set while keeping the technique, the
premise, and the absence of a stated interaction mechanism identical is not a new research question — it is
the same question, asked a third time, hoping the answer changes because the inputs did. This is precisely
the pattern `PHASE5_ML2_AGGREGATION_EVALUATION_AND_PROPOSAL.md` itself named and deliberately avoided when it
chose Tier 1 over Tier 2, and the pattern `PHASE5_ML3_INTRADAY_NATIVE_EVALUATION.md` explicitly declined to
repeat for Tier 2 for the same reason.

## 3. Is there a plausible mechanism that has not yet been tested?

**No stated one exists, and this is a disqualifying gap on its own, independent of any other consideration.**
RESEARCH_RULES.md §0.6 requires every candidate rule or feature to trace to a stated mechanism and a named
counterparty structurally likely to lose — and §0.5 warns explicitly that "undirected feature mining across
arbitrary indicator libraries is exactly the failure mode" this project's source corpus warns against most
forcefully. As scoped in `reports/MBO_NATIVE_ML_EVALUATION.md` §4, Option A has no such statement: it
proposes feeding `flow_persistence`, `iceberg_absorption`, `net_drain`, `order_flow`, `passive_fill`,
`queue_promotion`, and `thin_book_impact` jointly into a model "to see" whether an interaction exists — not a
falsifiable claim about *which* interaction, *why* it would exist economically, or *who* would structurally
be on the losing side of it. ML1 at least had a named hypothesis (regime-conditioning: volatility/trend/
liquidity/calendar state jointly shifts which mechanism dominates). Option A, as it currently stands, has no
equivalent. Without one, this is feature mining with an ML label, not a hypothesis test — and would need to
clear this bar before a pre-registration could honestly be written, let alone before data is touched.

## 4. Does the expected value justify the engineering and validation effort? This session's own new evidence answers this directly, not abstractly.

This is the most important section, because the answer does not rest on general skepticism about ML — it
rests on two specific, freshly-obtained results from this exact session that speak directly to what Option A
would actually be testing.

**What idea #7 and idea #1-refined's re-examination this session actually established**: per
`PHASE4_5_CYCLE_CLOSING_REPORT.md` §3's own bottom line (re-confirmed, not merely repeated, by this session's
work), the mechanisms in this cycle that showed genuine directional signal were killed by **execution realism
and cost, not by an inability to detect signal**. This session added two concrete, freshly-computed
data points to that same pattern:

- **Idea #7's H7c** *was* a directional-signal question, tested with more data specifically to see whether a
  larger sample would reveal what a smaller one could not — and the answer was that the suggestive signal
  **did not hold up** (majority-negative days fell from 75% to 46%). This is evidence that univariate
  signal-detection on this feature, given more data, does not reveal something a joint model would
  plausibly rescue — the signal itself was not robust to scale, which a joint model does not fix.
- **Idea #1-refined's** directional signal, by contrast, **was** real and replicated — precisely the situation
  where "maybe a different technique unlocks this" would be most plausible. But its failure was **entirely at
  the cost/execution stage**, not the signal-detection stage: once spread-crossing cost was correctly
  accounted for, it failed decisively (1 of 7 days clearing even the cheapest total). **A joint ML model does
  nothing to address this.** Whatever combination of features a Random Forest might identify as jointly
  predictive, the resulting signal would still need to be captured through some real execution mechanism, and
  would still face the same adverse-selection and spread-crossing economics that just killed this mechanism's
  hand-identified version. ML changes how a pattern is *found*; it does not change what it costs to *act on*
  it.

**This means Option A's expected value must be discounted twice, not once**: (a) by ML1/ML2's own precedent,
the prior probability that a joint model finds real, DSR-clearing structure beyond noise in a hand-crafted
feature set is already established as low in this project's own hands; and (b) even in the favorable
scenario where it did find something, that something would still need to clear the exact execution/cost gate
that has now killed every MBO mechanism with real signal that this project has tested, including the two
tested this session specifically to check whether the open execution-method regime would change the outcome.
Spending the estimated variant-budget and engineering cost (comparable to ML1+ML2's combined 16 trials, per
`reports/MBO_NATIVE_ML_EVALUATION.md` §5) on a direction facing both discounts, with no stated interaction
mechanism to begin with, does not clear this project's own selectivity standard (RESEARCH_RULES.md §0.7: "a small
account has no speed or capital edge; its only lever is trading fewer, better-selected setups" — a discipline
that applies to research-effort selection as much as to trade selection).

## 5. What would make this justified — stated precisely, not as a formality

Not "more optimism" or "the objective is intraday, so try it anyway" — specific, falsifiable evidence:

1. **A named, falsifiable interaction mechanism**, stated before any pre-registration, with an economic story
   for why two or more of the existing MBO features would jointly carry information neither carries alone,
   and who is structurally on the losing side of it — the same bar ML1 cleared and Option A currently does
   not.
2. **An independently resolved execution method for at least one MBO mechanism with real signal**, established
   *before* any new signal-detection effort — since execution/cost realism, not signal detection, is this
   dataset's now twice-confirmed actual bottleneck. Absent this, a new "signal" found by any technique faces
   the identical, already-demonstrated wall.
3. **A concrete plan for the 2020-discovery-only / five-month-2026-calibration-only split** that doesn't
   require hyperparameter tuning on the thin slice — e.g., a design where 2020 generates the interaction
   hypothesis under strict discovery-only discipline and 2026 tests it purely out-of-sample, never used for
   selection.
4. **New evidence that this project's own ML1/ML2 finding (joint modeling adds no detectable value over
   univariate testing, on this project's own feature-engineering standard) does not generalize to MBO's
   feature space** — e.g., a specific reason grounded in this project's own source-hierarchy (RESEARCH_RULES.md
   §0.12) to expect order-book/queue features to interact in ways daily OHLCV features do not, not an
   assumption.

Absent these, Option A remains an unjustified repetition of an already-twice-negative methodology, applied to
a dataset whose demonstrated bottleneck it cannot address.

## 6. Disposition

**Recommend declining Option A.** `reports/MBO_NATIVE_ML_EVALUATION.md`'s evaluation is now fully closed:
idea #7 (closed, does not replicate), idea #1-refined (closed, cost-viability decisively fails), and Option A
(closed, not justified by evidence). Option B was already closed at the original evaluation (no corpus
grounding). **The full MBO-native ML research direction, in every form considered, does not clear this
project's own evidentiary bar as of this session.** This is a genuine, informative, multi-threaded negative
result — three independent lines of inquiry converging on the same underlying finding (execution/cost
realism, not signal absence, is what actually blocks this dataset) — not an unresolved question left open for
lack of effort.

Returning to the standing Post-Closure Evaluation state: no Phase 5 reopening condition is currently
satisfied by anything examined this session.
