# Phase 5 — Idea #7 (Round-Number Battleground) Test Results

**Update:** the forward-price-response test flagged below as "deliberately NOT tested" has since been run,
pre-registered separately per this document's own discipline — see
`reports/PHASE5_H7C_ROUND_NUMBER_FORWARD_RESPONSE_PREREGISTRATION.md` and
`reports/PHASE5_H7C_ROUND_NUMBER_FORWARD_RESPONSE_RESULTS.md` (H7c: directionally suggestive on 3 of 4
days, does not meet its own pre-registered significance bar — inconclusive, not validated). Idea #7's
overall classification (PARTIALLY VALIDATED) is unchanged by that result; read both documents together.

Pre-registration: `reports/PHASE5_H7_ROUND_NUMBER_PREREGISTRATION.md` (written and committed before any
of the numbers below were seen). Tooling: `engine/features/queue_promotion.py::QueuePromotionClassifier`
(unchanged parameters from idea #14/H22: 2s classification window, sticky_ratio=1.0), extended with a
`.classified` retention list and `is_round_number()` (multiple of 10.0 index points). Run via
`scripts/test_h7_round_numbers.py`. **2020 data only** (discovery/falsification, RESEARCH_RULES.md 0.20), all
four days used elsewhere this cycle, first 300,000 events of each.

## Results

| Day | n round / non-round | H7a: init. size diff (round-nonround) | H7a p | H7b: sticky-rate diff | H7b p |
|---|---|---|---|---|---|
| 2020-01-02 | 422 / 25,526 | +3.110 [+1.158, +5.611] | 0.0000 **SIG** | -0.0041 [-0.0073, +0.0015] | 0.160 ns |
| 2020-03-13 | 1,463 / 61,581 | +0.188 [+0.048, +0.355] | 0.0070 **SIG** | -0.0027 [-0.0056, +0.0009] | 0.126 ns |
| 2020-06-15 | 747 / 32,430 | +0.326 [+0.102, +0.546] | 0.0010 **SIG** | +0.0028 [-0.0013, +0.0080] | 0.210 ns |
| 2020-03-20 | 1,424 / 57,324 | +0.249 [+0.099, +0.420] | 0.0000 **SIG** | +0.0028 [-0.0018, +0.0091] | 0.318 ns |

## H7a (queue formation): confirmed, cleanly, on all four days

**Round-number levels show a larger resting queue at the instant of promotion than non-round levels, on
every single day tested, all four statistically significant (p<=0.007).** This is the cleanest,
most consistently replicating result of anything tested this cycle -- compare with idea #18 (1 of 4 days
significant in the predicted direction, 2 significant against it) and idea #14/H22 (2 of 4 days
significant, direction-consistent but not uniformly significant). Round numbers really do attract larger
displayed size before anything else about them is asked, exactly as idea #7's "long FIFO queue forms"
premise states, and this holds across a calm day, the crash day, and two replication days spanning a
5-month range.

Note the effect size is much larger in absolute terms on 2020-01-02 (+3.11 contracts) than the other
three days (+0.19 to +0.33) -- 2020-01-02 also has by far the fewest total promotions of the four days
(matching `reports/PHASE5_REPLICATION_RESULTS.md`'s observation that promotion *rate* varies roughly
2.5x across these days), so this is reported as a real cross-day difference in magnitude, not
normalized away, without a confident explanation for why offered here.

## H7b (verified defense): not established

**No day shows a significant sticky-rate difference between round and non-round levels, and the
direction is inconsistent** (negative on 2020-01-02/2020-03-13, positive on 2020-06-15/2020-03-20).
Two things are true at once and neither should be dropped in favor of the other:

1. This does not confirm the "verified defense" half of idea #7 -- a bigger queue at a round number is
   not shown here to be more likely to be genuinely defended (sticky) than a bigger queue anywhere else.
2. **The sticky classification itself is a rare event on every day** (base rates 0.12%-0.68% across both
   groups, matching `reports/PHASE5_H22_QUEUE_PROMOTION_RESULTS.md`'s finding that "sticky" is a small
   minority classification generally) -- with so few sticky observations in either group, especially the
   much smaller round-number group (422-1,463 promotions total, of which under 1% are sticky), this test
   has limited power to detect a real effect even if one exists. **Absence of significance here is not
   strong evidence of absence**, and is reported as such rather than as a clean rejection.

## Interpretation

**Idea #7 is a genuine, mechanism-real, but partial finding: round numbers attract bigger displayed
queues (confirmed, strongly and consistently); they do not thereby become more likely to be genuinely
defended (not established, likely underpowered rather than false).** This is closer to idea #10's
already-downgraded finding (order-book imbalance is real but the naive trading implication doesn't
follow) than to a clean validation -- a bigger queue at a round number may be more about clustering /
HFT quote-posting behavior at psychologically salient levels (consistent with #10's "crowded,
spoof-contaminated baseline" framing) than about genuine informed defense. **The mechanism a strategy
would actually need -- round number implies more likely to hold, not just more likely to look big --
is not yet supported by this test.**

## What this does NOT establish

- 2020-only (RESEARCH_RULES.md 0.20); nothing here may calibrate a 2026 threshold.
- **Forward price response (does a round-number promotion actually show more reversion) was
  deliberately NOT tested here** -- only pre-registered H7a/H7b were run. Testing forward response now,
  having seen H7a/H7b, would need its own fresh pre-registration to avoid exactly the kind of
  after-the-fact test-shopping this project's discipline exists to prevent. Flagged as the natural next
  test, not run yet.
- The 10.0-point round-number definition is one pre-registered convention; other increments (25, 50, 100)
  are untested and would each be a separately logged trial, not assumed to behave the same way.
- H7b's non-significance is likely underpowered (rare-event base rates), not a confirmed null -- stated
  explicitly rather than treated as equivalent evidence to H7a's clean significance.
- Signal-level diagnostic only, not a single-slot simulation (RESEARCH_RULES.md 0.16) -- no fill probability,
  queue position, cost, or window constraint applied.

## Classification

**Idea #7: PARTIALLY VALIDATED.** H7a (queue formation at round numbers) is VALIDATED -- strong,
consistent, replicated significance across all four days tested, the cleanest result this cycle. H7b
(verified defense at round numbers) is INCONCLUSIVE, not REJECTED -- underpowered given how rare the
sticky classification is, not cleanly falsified. **The mechanism as a tradeable edge (round numbers
resist because they're defended) remains unconfirmed** until a properly-powered test of H7b, or a
different, more direct test of forward price response, is run.

## Multiple-comparisons / variant-budget note

**Cumulative trial count: 3 of 18** (idea #18 = trial 1, idea #14/H22 = trial 2, idea #7 = trial 3).
