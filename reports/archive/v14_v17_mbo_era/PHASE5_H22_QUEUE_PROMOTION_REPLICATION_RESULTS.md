# Phase 5 — Replication of Idea #14/H22 (Queue-Promotion Reversion) — Results

Pre-registration: `reports/PHASE5_H22_QUEUE_PROMOTION_REPLICATION_PREREGISTRATION.md` (day selection reused
verbatim from `reports/PHASE5_H1_POST_TOUCH_REPLICATION_PREREGISTRATION.md`, fixed before this
pre-registration existed). Tooling unchanged (`engine/features/queue_promotion.py::
QueuePromotionClassifier`, `block_bootstrap_difference`), run via
`scripts/test_h22_queue_promotion_replication.py`, which calls the exact same `run()` function as the
original trial. **2020 data only** (discovery/falsification, RESEARCH_RULES.md 0.20).

## Headline finding, stated plainly

**This replication does not confirm the "real, directionally consistent, never significantly contradicted"
reading — the pre-registered falsification trigger fires.** For the first time in this entire line of
inquiry (original 2 days + first replication's 2 days + these 9), **a day produces a statistically
significant result in the *wrong* direction at a short-to-medium horizon**: 2020-08-03 shows sticky
reading *positive* (continuation-like, +0.185 at 5s) while pulled reads *negative* (reversion-like, −0.022),
the exact opposite of H22's prediction, significant at both 5s (p=0.024) and 30s (p=0.004). Sign consistency
at short horizons (100ms–5s) is also weak: **only 17 of 36 day-horizon cells (47%) show the predicted
direction — close to a coin flip**, markedly weaker than trial 12's 93% or even idea #15's 78%.

## Per-day counts and short-horizon reading

| Day | sticky / pulled / ambiguous | 100ms–1s | 5s | 30s |
|---|---|---|---|---|
| 2020-02-03 | 44 / 26,545 / 1,041 | holds, ns | fails, ns | fails, **SIG wrong** |
| 2020-04-01 | 484 / 64,821 / 23,274 | fails, ns | fails, ns | holds, ns |
| 2020-05-01 | 474 / 45,173 / 11,006 | holds, ns | holds, ns | holds, **SIG right** |
| 2020-07-01 | 85 / 25,200 / 1,865 | fails, ns | holds, ns | holds, ns |
| 2020-08-03 | 133 / 33,787 / 2,611 | fails, ns | **fails, SIG wrong** | **fails, SIG wrong** |
| 2020-09-01 | 77 / 22,447 / 1,513 | holds, ns | fails, ns | holds, ns |
| 2020-10-01 | 179 / 40,891 / 5,632 | fails, ns | holds, ns | fails, ns |
| 2020-11-02 | 155 / 43,704 / 5,596 | **holds, SIG right** | holds, ns | holds, ns |
| 2020-12-01 | 156 / 34,162 / 4,763 | fails, ns | holds, ns | fails, ns |

**Sticky-cohort sizes now range 44–484** (versus the original set's 165–424) — comparable overall power to
before, not a power upgrade in either direction; this replication tests generalization, not a bigger sample
of the same days.

## Reading against the pre-registered criteria

**Confirming condition — "large majority hold + more days reaching significance in the predicted
direction" — not met.** Only 47% of short-horizon cells hold the predicted direction (not a "large
majority"), and while one new day (2020-11-02) does add significance in the predicted direction at
100ms–1s (a single underlying observation, since these three horizons resolve identically here — the same
already-documented `MarkoutTracker` mechanism-level artifact noted in the original H22 report), this is
offset by a genuinely new phenomenon.

**Falsifying condition — "a new day reaches significance in the wrong direction" — met.** 2020-08-03 is a
clean, two-horizon (5s and 30s), non-marginal (p=0.024 and p=0.004) contradiction: sticky (absorbed)
promotions on this day showed *more* continuation, not more reversion, than pulled (reset) promotions —
the complete opposite of H22's mechanism. This is not a borderline or ambiguous result; it is exactly the
shape of evidence the pre-registration named in advance as sufficient to downgrade the "never significantly
contradicted" reading.

## Combined picture across all thirteen 2020 days now tested for H22

| Outcome (any horizon) | Count |
|---|---|
| Days with ≥1 horizon significant, predicted direction | 2 (2020-03-13 original; 2020-11-02 new) |
| Days with ≥1 horizon significant, wrong direction | 1 (2020-08-03 new) |
| Days with no significant result either way | 10 |

**This is now structurally similar to idea #18's fate after its own replication** — a mechanism that looked
clean and uncontradicted on a small sample picks up a genuine, well-powered contradiction once tested more
broadly, and the honest reading must reflect that rather than average it away.

## Interpretation

**The "real, directionally consistent" framing from `reports/PHASE5_REPLICATION_RESULTS.md` does not survive
this replication and must be downgraded — the third time this session's arc has applied the corpus-extension
method, and the second time (after idea #15) it has produced a weakening rather than a strengthening.**
Combined with idea #15's own downgrade this session, a clearer overall pattern is emerging across this
cycle's corpus-extension work: **only trial 12 (post-touch replenishment) and the reframed idea #13
(stress-intensity) have actually strengthened under more data; both idea #15 and now idea #14/H22 have
weakened.** This is itself informative — it suggests this cycle's earlier four-day sample was not
systematically biased toward false positives across the board, but it also was not a reliable basis for
confidence in every result that looked clean on it. Sample size alone does not predict which direction a
result will move; each mechanism had to be checked individually, exactly as RESEARCH_RULES.md's falsification-first
discipline requires.

**Mechanism notes reused from the original report remain valid**: the overwhelming majority of promotions
are still classified "pulled" (72–95% across the new days, similar to the original 62–79%), consistent with
heavy quote-maintenance activity dominating the touch. This structural observation is unaffected by the
directional finding's downgrade.

## What this does NOT establish

- 2020-only (RESEARCH_RULES.md 0.20); nothing here may calibrate a 2026 threshold.
- Does not mean the mechanism is *never* real — 2020-03-13 and 2020-11-02 both show genuine, significant,
  predicted-direction effects, and the underlying "does absorption differ from resetting in its forward
  consequences" question remains a live one; what is no longer supportable is the specific claim that this
  cycle's tests have never significantly contradicted it.
- Does not change idea #18's own classification (already corrected in `reports/PHASE5_REPLICATION_RESULTS.md`).
- Signal-level diagnostic only (RESEARCH_RULES.md 0.16) — no fill probability, queue position, cost, or window
  constraint applied at any point in this line of inquiry.

## Classification

**Idea #14/H22: DOWNGRADED from "real, directionally consistent, power-limited" to "mixed — real on some
days, significantly contradicted on at least one, net directional lean weak (47% short-horizon sign
consistency)."** This is not a full rejection (unlike idea #11's clean, symmetric falsification) — genuine,
significant, predicted-direction results still exist on 2 of 13 days — but the specific claim that made
this mechanism stand out from the rest of this cycle's null/rejected results (its apparent immunity to
contradiction) no longer holds.

## Multiple-comparisons / variant-budget bookkeeping

Replication of an existing trial (2), not a new hypothesis, per the pre-registration. **Cumulative trial
count remains 12 of 18.**
