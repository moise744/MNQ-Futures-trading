# Phase 4 — Mid-Cycle Stock-Take #2 (11 of 18 Trials Spent)

Per session 21's own recommendation, written after idea #7 — the strongest surviving finding this cycle —
was fully closed out end-to-end (structural, directional, and now execution-realizability testing) with a
discouraging Step 8 result (`reports/PHASE5_H7_STEP8_PASSIVE_REALIZABILITY_RESULTS.md`). This stock-take
asks the question RESEARCH_RULES.md's own methodology requires at this point: **has the hypothesis register been
exhausted without producing a viable strategy candidate, and if so, what does the framework say to do
next?**

## 1. Full 11-trial status review

| Trial | Idea(s) | Classification |
|---|---|---|
| 1 | #18 (signed-flow persistence) | WEAK / MOSTLY REJECTED |
| 2 | #14/H22 (queue-promotion reversion) | CONDITIONALLY SUPPORTED (sharpened by #3 to single-tick-specific) |
| 3 | #7 (round-number battleground) | PARTIALLY VALIDATED structurally (H7a); Step 8 realizability NOT SUPPORTED |
| 4 | #11 (verified-stickiness) | REJECTED |
| 5 | #4 (iceberg absorption) | UNTESTABLE / SEVERELY UNDERPOWERED |
| 6 | #13 (regime master switch, out-of-sample λ) | NULL / INCONCLUSIVE |
| 7 | #3 (sweep-depletion) | REJECTED |
| 8 | #15 (net drain, leading indicator) | NULL / INCONCLUSIVE (one strong day) |
| 9 | #1 (thin-book impact) | REJECTED |
| 10 | #5/#16 (cascade acceleration) | REJECTED |
| 11 | #10 (imbalance as fill-quality input) | PARTIALLY CONFIRMED (fill-rate half only) |
| — | #8 (fill-quality infrastructure) | INFRASTRUCTURE — delivered the cycle's headline adverse-selection finding |

**Not one of the 11 scored trials has produced a clean, unqualified VALIDATED classification.** 4 rejected
outright, 1 untestable, 2 null/inconclusive, 1 weak/mostly rejected, 1 partially confirmed, and the two
partial successes (#7, #14/H22) both carry a real, load-bearing caveat: #7's only realizable-fill test
came back negative this session; #14/H22's own Step 8 test has not yet been run (only its natural
real-time-trigger analog, idea #11, which failed).

## 2. Checking the source document's own priorities — a significant gap

The hypothesis register's own closing section (`.../MNQ-MES_Microstructure_Testing_Framework_TWO-BOOK_
FINAL.md`, §10, "One-line summary") is explicit: **"The two largest question marks are whether the edge
clears costs and whether the regime can be measured fast enough to act on. Test those two first;
everything else is downstream."** Checking both against 11 trials of actual work:

- **Cost viability (H16, Q28 — "does the fade family clear costs on MNQ/MES?")**: **not directly tested.**
  Every trial this cycle has been a signal-level diagnostic (event-study or fill-simulation markouts) with
  **no commission, exchange fee, or bid-ask spread cost applied anywhere.** Session 20's idea #8 result
  (large, consistent adverse selection in passive fills) is *adjacent* to this question but is not itself a
  cost-viability test — it says nothing about whether even the *favorable* half of the outcome distribution
  would survive real transaction costs.
- **Estimation lag / signature-plot floor (Q23/Q43 — "can the regime be measured with enough lead time to
  trade it?")**: **not directly tested.** Session 15 tested whether four regime estimators *agree* with
  each other (Q42, they mostly don't) and whether Kyle's λ magnitude predicts *which mechanism wins a given
  day* (an out-of-sample test that came back null). **Neither of those is the same question as "how much
  data, and how much wall-clock time, does an estimator need before its reading is trustworthy, and is that
  duration shorter than a typical regime episode."** This is flagged in the source document as *"possibly
  decisive"* (§7) and is the explicit, stated reason idea #12 has been blocked all cycle ("its own
  operationalization gates on... regime estimators flip to fade," which requires exactly this kind of
  lead-time guarantee to be meaningful).

**11 trials have gone into "everything else" — individual mechanism tests — while the two questions the
source material itself says to test *first* have not been directly addressed.** This is worth stating
plainly rather than continuing to spend the remaining budget the same way.

## 3. The other unaddressed item: Section 4's contradiction #1

`.../TWO-BOOK_FINAL.md` §4 lists contradictions requiring head-to-head testing. Contradiction #1 — *"#3-
continuation vs. #3-absorption (same sweep, opposite result). The discriminator is the regime meta-layer
(#13/#19) + replenishment character (#14) + F vs. μ (#15). Test: does conditioning on these split the
outcome cleanly? If not, the whole fade/follow architecture is weaker than claimed"* — asks for a **joint**
conditioning test (three signals combined), not the three separate, individual tests this cycle actually
ran (#13 alone, #14 alone as H22, #15 alone). This has also not been done. It is a natural, larger
follow-up to the estimation-lag question below (a joint conditioning rule is only useful if its components
can each be measured with adequate lead time), so it is deferred until after Q23/Q43 is answered, not
picked up in place of it.

## 4. Is the framework exhausted? A qualified yes, with a clear next step

Per `books/`'s inventory, only two books are present (Harris's *Trading and Exchanges*, already
synthesized into `MES-MNQ_Microstructure_Idea_Log_and_Testing_Framework.md`; Lehalle & Laruelle's *Market
Microstructure in Practice*, synthesized into the currently-authoritative `TWO-BOOK_FINAL.md`) — **there is
no unread source material to return to.** Of the 16 originally-declared surviving base mechanisms, only #6
(ADVERSARIAL, deliberately deprioritized per RESEARCH_RULES.md 0.11) and #12 (BLOCKED, precisely on the
estimation-lag question) remain untested as fresh, standalone mechanisms. **In that narrow sense, the
individual-mechanism hypothesis register is exhausted** — not because every idea was disproven, but
because every readily-testable idea has now been tried at least once, several with real caveats still open.

**This does not mean the project has nothing left to test.** RESEARCH_RULES.md's own instruction for this
situation is to "transition to the next framework-defined stage" — and the framework's own document
already names that stage: **the two foundational questions (cost viability, estimation lag) that were
supposed to be tested *before* any of the 11 individual-mechanism trials, per the source material's
explicit priority order.** This is not "new hypothesis generation" in the sense of reading new books; it is
correcting a sequencing gap this cycle created by moving directly to individual mechanism testing.

## 5. Decision

**This session addresses the estimation-lag question (Q23/Q43)** — chosen over cost-viability for this
specific session because it is more tractable as a single, self-contained measurement (an estimator-
stability study, no need to first decide which mechanism's economics to cost, and it directly explains why
idea #12 has sat blocked all cycle) and because a negative result would have immediate, framework-wide
consequences (it would mean the entire fade/follow conditional architecture — which idea #13, idea #12, and
by extension every regime-conditioned reading of #14/H22 depends on — cannot be operated as designed,
regardless of how any individual mechanism resolves).

**Cost viability (H16/Q28) is flagged as the next, necessarily separate session's required first step** —
it needs its own dedicated treatment (a real commission/fee schedule, spread-crossing cost, and slippage
model applied against this cycle's actual findings) rather than being folded in here as an afterthought.

This is genuinely foundational, framework-required work, not a fresh mechanism trial — it does not consume
a variant-budget slot (matching how idea #8's infrastructure work was bookkept). Cumulative trial count
remains 11 of 18 after this session.
