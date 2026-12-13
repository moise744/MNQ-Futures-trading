# Phase 5 — Hypothesis H Results: Turn-of-the-Month Effect on MNQ

**Result: NEGATIVE. H_H is falsified as specified.** Executed exactly as pre-registered in
`reports/PHASE5_HYPOTHESIS_H_PREREGISTRATION.md` — no definition, threshold, or decision rule was changed
after seeing output. Full console output and script: `scripts/phase5_hypothesis_h_test.py`.

## 1. What was tested

47 of 47 candidate month boundaries (2020–2023) produced a usable turn-of-month signal — long, entered the
day before each month's last trading day, held through Ariel's (1987) documented 4-day window (last trading
day of month *M* through the third trading day of month *M+1*). Forward markouts at 1/4/6/10-day horizons,
tested against an unconditional baseline and the same mechanism-consistency check used for Hypothesis F.

## 2. Results

| Horizon | n | mean (pts) | 95% CI | p | Baseline (pts) | Excess |
|---|---|---|---|---|---|---|
| 1d | 47 | −7.85 | [−58.0, +52.3] | 0.829 | +5.78 | −13.62 |
| 4d (core) | 47 | +20.38 | [−57.9, +100.1] | 0.582 | +23.28 | **−2.90** |
| 6d | 47 | +56.67 | [−53.1, +166.5] | 0.313 | +34.84 | +21.83 |
| 10d | 47 | +52.53 | [−100.8, +189.1] | 0.524 | +57.30 | −4.77 |

**Horizon 4 (the core Ariel-window prediction) shows negative excess over baseline** (−2.90 points) and is
nowhere close to significant (p=0.582) — the decision rule's first condition fails outright, on both
direction and significance. For completeness, the mechanism-consistency check would also have failed
independently: horizon 6's excess (+21.83) exceeds horizon 4's by more than 2× and is itself above the
materiality floor, which would have disqualified support even had horizon 4 passed. Neither issue changes
the outcome — this is unambiguous falsification, not a close call.

## 3. Why it failed, and what this means

**Why**: no evidence that MNQ shows Ariel's documented turn-of-month pattern over 2020–2023, at least not in
the specific 4-day window and specification tested. The point estimate at horizon 4 (+20.38 points) is
actually positive in absolute terms — but so is the unconditional baseline over the same horizon (+23.28
points), and the turn-of-month arm does not exceed it. This is a case where naively reporting "the mean
markout was positive" without the baseline comparison would have been misleading — during a period with
substantial overall index drift (2020–2023 spans a strong recovery and rally), almost any 4-day holding
period looks positive on average; the question this test actually asks is whether turn-of-month days are
*better* than a typical 4-day period, and the answer here is no.

**Does this invalidate the mechanism?** The specific implication tested — a detectable, economically
material excess return concentrated in Ariel's original 4-day window, on 2020–2023 MNQ daily data — is not
supported. As stated in the pre-registration's own §0, this is a well-published, long-studied academic
finding; some literature has separately reported the effect weakening or becoming less reliable in more
recent decades and in different markets, which this null result is consistent with, not contradicting.

## 4. Disposition: closed

**H_H is closed** at this specification — not queued for a different window definition (e.g., Ariel's
alternate 5-day variant) or a different reference point after seeing results.

## 5. Running tally — eight hypotheses tested, eight falsified

A through H are now all tested and closed. Per RESEARCH_RULES.md §1, this remains legitimate, expected research
output at this stage, not evidence to change methodology or stop searching — though see `PHASE4_
PRIORITIZED_RESEARCH_QUESTIONS.md` for the standing, still-open question about whether this project's
sample sizes are adequate to detect a real but modest effect (`PHASE5_POWER_ANALYSIS.md`), which applies to
this small-sample (n=47) test as it did to F.

## 6. Variant budget

1 trial logged (`H_H_turn_of_month`, phase 5, "2020-2023 development block"). **Cumulative count: 10/45.**
