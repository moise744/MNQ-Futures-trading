# Phase 4 — Project-Level Assessment v2: The Corpus-Extension Arc Is Complete

**Supersedes `reports/PHASE4_PROJECT_LEVEL_ASSESSMENT.md` for the overall cycle-level conclusion; that
document's mechanism-by-mechanism table and Option A/B/C framing remain valid as history and are updated,
not discarded, below.** Written after three sessions (25, 26, 27) executed the assessment's own Option B
recommendation and then a natural follow-on: a systematic corpus-extension pass, resolving every
"small-sample, could go either way" result this cycle had accumulated.

## 1. What happened since v1

v1 (session 24) recommended a narrow, targeted re-read of source material behind H1 (thin-book impact),
since it was the one hypothesis whose *predicted direction* was contradicted, not merely unconfirmed. That
re-read (session 24) found idea #1's own STRUCTURAL reasoning contained an untested second half
("inventory-driven cancellation thins it further") and led to a new, pre-registered test.

**What followed was not anticipated in v1**: re-inspecting the workspace for that test (session 25)
surfaced a fact the whole cycle had been sitting on without using — the owned corpus is the **full 2020
year (314 days)**, not the four days repeatedly reused since session 6. This reframed the entire remaining
question: several results carried explicit "small sample, more data would help" caveats in their own
write-ups. Three sessions then applied this fix systematically:

| Trial | Extension applied | Outcome |
|---|---|---|
| Trial 12 (post-touch replenishment, idea #1 refined) | 9 new days | **Upgraded** single-day-exploratory → cleanly REPLICATED (28/30 cells) → then **failed Phase 5 Step 8** (94%+ non-fill rate) |
| Idea #13 (reframed: λ as stress-intensity proxy) | 4 exogenously-dated circuit-breaker days | **VALIDATED** cleanly — first genuinely positive structural finding of the cycle |
| Idea #15 (net-drain) | Same 9 new days | **Weakened** — a comparably-powered day reversed sign significantly; remains NULL/INCONCLUSIVE |
| Idea #14/H22 (queue-promotion) | Same 9 new days | **Downgraded** — first-ever significant wrong-direction day; "never contradicted" claim no longer holds |

**This is a complete, evenhanded pass**: of the four extension attempts, one produced a genuine (if
untradeable) validated finding, one upgraded and then died at realizability, and two were weakened rather
than strengthened. The method was not applied selectively to chase positive results — idea #15 and #14/H22
were reported as honestly weakened as trial 12 and idea #13 were reported as strengthened. This is the
falsification-first discipline working as intended, not a search for confirmation.

## 2. Complete mechanism-by-mechanism status, updated

| # | Mechanism | Classification | What changed since v1 |
|---|---|---|---|
| 1 | Thin-book impact (static) | REJECTED | unchanged |
| 1-refined | Post-touch replenishment | REPLICATED but Step-8 NOT SUPPORTED | new this arc — real signal, unfillable |
| 3 | Sweep-depletion | REJECTED | unchanged |
| 4 | Iceberg absorption | UNTESTABLE | unchanged |
| 5/16 | Cascade/reflexive loop | REJECTED | unchanged |
| 6 | Stop-run positioning | NOT TESTED (adversarial) | unchanged |
| 7 | Round-number battleground | PARTIALLY VALIDATED; Step 8 NOT SUPPORTED | unchanged |
| 8 | Queue-aware fill-quality | INFRASTRUCTURE (adverse selection found) | unchanged |
| 10 | Imbalance fill-quality input | PARTIALLY CONFIRMED | unchanged |
| 11 | Verified-stickiness | REJECTED | unchanged |
| 12 | Overreaction-fade | BLOCKED | **see §4 below — a new, specific path now exists** |
| 13 | Regime master switch (λ, day-to-day) | NULL/INCONCLUSIVE | unchanged |
| 13-reframed | λ as stress-intensity proxy | **VALIDATED** (structural, single-episode) | **new this arc** |
| 14/H22 | Queue-promotion reversion | **DOWNGRADED** to mixed/contradicted | **changed this arc** (was "power-limited, consistent") |
| 15 | Best-level net order flow | NULL/INCONCLUSIVE, **weakened** | **changed this arc** |
| 18 | Signed-flow persistence | WEAK/MOSTLY REJECTED | unchanged |
| 19 | R(h) propagator | TOOLING ONLY | unchanged |
| — | Estimation lag (Q23/Q43) | ANSWERED, two-sided | unchanged |
| — | Cost viability (H16/Q28) | ANSWERED, negative | unchanged |

**Sixteen of sixteen originally-declared mechanisms now have a settled status** (14 with direct results, 1
tooling-only, 1 adversarial/deprioritized). Both foundational questions are closed. The corpus-extension
arc has now been applied to every candidate that carried an explicit "underpowered, not necessarily absent"
caveat in its own write-up. **There is no further "obviously worth more data" candidate left sitting
untested** — this is the material change from v1, which still had three such candidates open.

## 3. The one new, specific, well-motivated avenue this arc surfaced

Idea #12 (overreaction-fade in a transitory regime) has been BLOCKED since the estimation-lag work
(session 22) showed the fastest reliable regime estimator tested (a 100-trade rolling window) takes
15.6–278 seconds to produce a reading depending on the day — and even that was only shown to be *internally
consistent* across window sizes, never validated as *correct* against a ground truth.

**This session's stress-intensity validation (idea #13-reframed) is a different estimator (Kyle's λ,
500-trade window) shown to *retrospectively* separate stress from calm cleanly** — but explicitly flagged
in its own results report as untested for real-time lag, and "very plausibly slower still on quiet days"
than the already-measured 100-trade estimator. **The specific, not-yet-attempted next step this surfaces**:
measure λ's real-time estimation lag using the exact methodology already built for Q23/Q43, and if it
resolves fast enough on a meaningful fraction of days, idea #12 gains the one thing that has blocked it
since session 22 — a validated, real-time regime trigger. If it does not resolve fast enough, idea #12
stays blocked for the same reason as before, now with a second estimator's failure adding to the case
against pursuing it further.

**This is a real, specific, falsifiable next test — not a vague "more research needed."** It reuses two
pieces of already-built infrastructure (the Q23/Q43 estimation-lag harness; `KyleLambdaEstimator`) and
answers a question this cycle's own new finding (idea #13-reframed) directly raises but does not resolve.

## 4. Assessment against RESEARCH_RULES.md's own decision criteria (updated)

**0.8's decision rule** — pass probability and expected cost-to-funded — remains not reached, not failed:
no mechanism has survived cleanly enough to reach Phase 8, so there is still no strategy to run the
Evaluation Monte Carlo on. This is unchanged from v1.

**9.7, theory before statistics**: every test this arc, like every test before it, was pre-registered
before looking. The corpus-extension arc's two negative outcomes (idea #15, idea #14/H22) are exactly the
proof this discipline is not just decorative — a less careful process would have been tempted to call the
original small-sample results "confirmed" once more data merely failed to contradict them outright; instead
the pre-registered falsification triggers did their job and caught two results that did not hold up.

**9.11, falsification at the strategy level (spirit, no strategy exists yet)**: applies with even more force
now than in v1. Fourteen individual-mechanism-line results plus two foundational questions plus a full,
honest corpus-extension pass have now been completed. The single positive, well-supported finding to emerge
from all of it (idea #13-reframed) is explicitly a defensive/structural finding, not a directional entry —
and the one directional finding that did replicate cleanly (trial 12) died at the very next gate (passive
realizability).

## 5. Recommendation

**Two honest options remain, and this document does not pick one — it hands the decision forward with the
evidence organized:**

**Option 1 — Run the one remaining specific, well-motivated test** (§3: λ real-time estimation lag, as a
potential regime trigger for idea #12). This is a bounded, falsifiable, infrastructure-reusing test that
directly follows from this arc's own findings. If it resolves fast enough, idea #12 becomes testable for
the first time this cycle. If it does not, idea #12 is closed out for a second, independent reason, and at
that point **Option 2 becomes essentially unavoidable.**

**Option 2 — Write the formal Option C closing report now.** The case for this is now considerably stronger
than at v1: not only has no mechanism reached Phase 8, but the corpus-extension arc — the last remaining
avenue that could plausibly have turned a marginal result into a strong one — has been run to completion on
every eligible candidate, with a mixed-to-negative net outcome (2 of 4 weakened, 1 of 4 died at
realizability after strengthening, 1 of 4 validated but explicitly non-tradable). Per RESEARCH_RULES.md 0.10's own
converse framing, an honestly-established absence of a viable strategy, after this much rigor, is a
legitimate and useful research output.

**This document's own judgment, offered but not forced**: pursue Option 1 once, since it is cheap (reuses
existing tooling, one focused test) and specific (not open-ended re-exploration), and its answer changes
what Option C would need to say about idea #12 specifically. If it comes back negative — which, given the
100-trade estimator's own measured lag and the general pattern of this corpus's fast-moving microstructure,
is the more likely outcome — the very next action should be Option C, written plainly, citing this
document's full evidence trail.

## Variant-budget bookkeeping

This document is synthesis, not a trial — no slot consumed. **Cumulative trial count: 12 of 18.** If Option
1 (λ real-time lag) is pursued, it is a genuinely new question (not a replication of an existing trial) and
would consume **trial 13 of 18**.
