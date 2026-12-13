# Evaluation: Is Execution-Quality Research a Genuinely Justified New Edge-Discovery Direction?

**Requested by the owner**: evaluate, critically and without assuming an edge exists, whether "can MBO/
order-book information provide an execution advantage — identifying when, where, and how trades should be
executed more efficiently than a naive participant?" is a genuinely new, justified research question, distinct
from the direction-prediction research already closed. **Analysis only. No implementation, no infrastructure,
no generic ML/feature-mining proposal.**

## 1. Is this materially different from previous MBO research? Only in framing, not in what was actually tested.

The proposed question sounds distinct from "does X predict direction" — but this project's own MBO program
already tested the concrete, natural operationalizations of it, repeatedly, embedded inside specific
mechanism trials rather than labeled as a separate research category:

- **Idea #8** (queue-aware fill-quality): measured, unconditionally and corpus-wide, whether a *naive* passive
  fill is well- or poorly-selected. Finding: **consistently, corpus-wide adversely selected** — this is a
  direct measurement of naive execution quality, and it is bad.
- **Idea #10** (order-flow imbalance as fill-quality input): asked exactly the proposed question — *"can
  order-book information (OFI) identify when a passive fill will be well-selected?"* Finding: **the fill-rate
  half worked (OFI predicts whether you get filled), but the fill-quality half was null or wrong-signed (OFI
  does not predict whether the fill, once obtained, is favorable)**. This is the single most direct prior
  test of the *exact* question asked here, and it failed on the half that would actually matter for profit.
- **Idea #7's Step 8** and **idea #1-refined's Step 8 / this session's aggressive-entry re-test**: both asked
  "does a specific execution method (passive-restricted, then aggressive) improve realized outcomes for a
  known-real directional signal?" Both failed — one on fill-rate grounds, one on cost grounds even under the
  best execution assumption this project could construct.

**Conclusion on this point**: the *framing* is new (execution as the subject, not a side-constraint on a
directional bet), but the *empirical content* is not — this project has already run the closest available
versions of this exact question and has direct, already-collected evidence about the outcome (§2).

## 2. Do existing findings make this direction plausible, or is the opposite true?

**The opposite.** The premise in the prompt — "some signals failed because of execution rather than signal
absence" — is accurate for idea #7 (H7a) and idea #1-refined, and this session tested exactly that gap. But
that finding says something different from "order-book information can help execute better than naive": it
says a *specific, known directional signal* could not be captured at an acceptable cost by *either* execution
method tried (passive: non-fill/adverse-selection; aggressive: spread cost). It does not show that *order-book
conditioning improves execution quality in general* — idea #10 tested exactly that general claim and found it
false on the dimension that matters (quality, not rate). **The strongest, most direct evidence this project
has ever collected on the proposed research question is negative, not merely absent.**

## 3. Is this a mechanism-based question, or pattern-mining under a new name?

This is the decisive test, and it depends entirely on whether a genuinely new conditioning variable or
theoretical angle is proposed — one not already covered by OFI (idea #10) or queue-size/round-number
structure (idea #7). **As stated in the prompt, it is not yet one.** "Identify when, where, and how to
execute more efficiently" is a research *goal*, not a *mechanism* — RESEARCH_RULES.md §0.6 requires a stated economic
story and a named loser before any test, and none is offered here beyond what idea #8/#10 already used
(order-flow imbalance, displayed size). A fresh attempt that re-mines the same MBO feature space (queue
depth, OFI, trade-flow classification) for a *different* target variable (execution quality instead of
direction) without a new theoretical reason to expect a different result would be exactly the kind of
undirected exploration RESEARCH_RULES.md's own standard warns against — the same feature space, the same absence of
a new mechanism, just relabeled.

**What a genuine mechanism would need to state, and does not currently exist for this proposal**: who,
specifically, is a structurally worse executor than this project could become, and why would that persist?
The natural candidate — "naive retail participants who market-order in and out, paying the full spread every
time" — is a real population, but the question of whether *this project*, at 1-contract MNQ size, can
systematically identify better moments to trade against them requires evidence that such moments are
(a) detectable from order-book state and (b) large enough to matter net of costs. Idea #10 already tested the
most natural version of (a) and found it does not hold for fill *quality*.

## 4. Walking through each specific mechanism named in the request

| Mechanism | Tested? | Result |
|---|---|---|
| Avoiding adverse selection | Yes — idea #8 (baseline), idea #10 (OFI-conditioned) | Baseline is bad; the one tested conditioning variable does not fix it |
| Improving entry timing | Yes — idea #10 (fill-rate half), idea #7 (round-number restriction) | Fill-rate improves but quality doesn't (idea #10); round-number restriction makes the adverse-selection gap *worse*, not better (idea #7 Step 8) |
| Improving passive fill selection | Yes — idea #8, idea #10 | Same as above — the direct target of both trials |
| Improving exit timing | **Not explicitly isolated as its own question** | See §6 — the one genuine gap, but bounded in value (§5) and untestable in isolation without a host position to exit |
| Reducing spread/slippage costs | Structurally bounded, not really a discoverable "signal" | The cost is the bid-ask spread itself (≈1 tick most of the time, per Phase 2's own audit) — there is a hard ceiling on how much any timing skill can save per trade, independent of any new analysis |

## 5. The structural argument that matters most: execution quality is bounded by the spread, and has nothing to attach to

This is the point that resolves the evaluation more than any single prior result. **Execution-quality
improvement can only ever save, at most, the cost of unnecessarily crossing the spread** — at MNQ's typical
~1-tick (0.25pt, $0.50/contract) spread, the theoretical ceiling for "perfect" entry-and-exit timing skill is
roughly $0.50–$1.00 per contract, per trade. This project's own cost-viability findings (H16/Q28: real
signals fall short of even a $1.00 illustrative cost by $0.40–$1.20/contract on average; this session's
idea #1-refined correction: only 1 of 7 days clears even the cheapest full round-trip total) show the gaps
that need closing are **frequently larger than the entire theoretical ceiling of what execution-timing skill
could ever contribute.** More fundamentally: **execution-quality improvement is a multiplier applied to an
existing directional edge — it has no value in isolation, because there is nothing to execute.** This project
does not currently have a validated directional or statistical edge to attach an execution-quality layer to.
Researching how to execute better, before anything exists worth executing, is optimizing a coefficient on
zero.

## 6. The one genuine, narrow residual: pure exit-timing, isolated from any entry mechanism

For completeness, since the request specifically names it: a pure exit-timing question — *given a position of
any origin, does real-time order-book state identify a better moment to close it than an immediate or
fixed-horizon exit* — has not been isolated and tested independently of a specific entry mechanism in this
project's history (idea #1-refined's markout-by-horizon analysis is the closest, but it is entangled with
that mechanism's own entry signal, not a general exit-timing test).

- **Economic mechanism**: a resting or aggressive exit order's realized price depends on transient order-flow
  imbalance at the moment of execution; if imbalance is temporarily favorable (e.g., resting size on the
  exit side is thick, or aggressive flow is temporarily absent), an exit can be timed to reduce slippage
  relative to an uninformed, immediate exit.
- **Who loses, and why**: participants who exit on a fixed clock or a panic/urgency basis, without reference
  to real-time book state, systematically cross the spread at worse moments than necessary.
- **What would falsify it**: no measurable difference in realized exit price between order-book-conditioned
  exit timing and a naive immediate-exit baseline, across a pre-registered sample of exit events, net of the
  same realistic cost accounting this session applied to idea #1-refined.
- **Why prior research didn't already answer it**: because every MBO trial to date tested execution quality
  as part of a specific directional mechanism's *entry* side; none isolated exit timing as its own,
  mechanism-agnostic question.

**This is not recommended**, for the reason stated in §5: even a fully successful answer is bounded by the
spread (a fraction of $0.50–$1.00/contract) and has no strategy to attach to. It is named here only so it is
not silently omitted from an otherwise thorough review — not because it clears this project's own bar for
justified research effort.

## 7. Does the required data/validation framework already exist?

Yes, entirely — `engine/features/passive_fill.py`, `queue_promotion.py`, `markout.py`, `order_flow.py`,
`thin_book_impact.py`, plus the significance/purged-CV machinery, could support any of the above without new
infrastructure. **This is not a data or engineering gap.** The gap is that the direct empirical tests already
run on this question came back negative, and the remaining untested sliver (§6) is bounded to a value too
small to matter without a host strategy.

## 8. Conclusion

**Not justified as a new research direction.** Three independent reasons, not one: (1) the concrete
operationalizations of this exact question (idea #8, idea #10) have already been tested and returned a
negative result specifically on the *quality* dimension the proposal cares about; (2) no new mechanism is
offered beyond the conditioning variables already tried, so pursuing it further would be pattern-mining the
same feature space under an execution-research label, not a new hypothesis; (3) even a hypothetically
successful answer is structurally bounded by the bid-ask spread and has no validated directional edge to
enhance, making it a multiplier on zero rather than a standalone source of profit. The project should remain
in its closed state on this question. It would become justified only if: a genuinely new conditioning
mechanism (not OFI or queue-size) is proposed with its own stated economic story, **or** a validated
directional/statistical edge is found elsewhere that execution-quality work could then meaningfully enhance.
Neither currently exists.
