# Phase 1, Step 0.2 — Re-scoping Addendum for RESEARCH_RULES.md v14.0

**Status:** live addendum, first written 2026-07-29 (session restart after the v13->v14 architecture
pivot and the deletion of the prior engine/reports/tests — see project memory `project_phase2_status.md`
for that history). Applies to the two existing Phase 1 documents:

- `books/first-hypothesis-book/MES-MNQ_Microstructure_Idea_Log_and_Testing_Framework.md` (Harris only, superseded-but-retained for H5-H7/H9-H10/H13-H14 detail)
- `books/market microstructure in practice second edition/MNQ-MES_Microstructure_Testing_Framework_TWO-BOOK_FINAL.md` (Harris + Lehalle & Laruelle, **currently authoritative**)

Per RESEARCH_RULES.md Step 0.2, re-scoping runs **in both directions**. This addendum does not rewrite the
hypothesis register; it is a v14.0-specific overlay read alongside it. Nothing below is an empirical
finding — it is a scoping exercise. Everything flagged "must measure" is genuinely unmeasured, because
no engine, adapter, or book builder exists yet this session (see Phase 2 status).

---

## A. Permissive re-scoping — the $199/month hurdle is gone (RESEARCH_RULES.md 0.8, 0.20)

The TWO-BOOK_FINAL document predates the Earn2Trade/prop-firm decision entirely (it targets a generic
"is this idea profitable net of cost" question, H16/Q28) and was never written against a fixed
$199/month Databento-live subscription. So there is **no idea in the register that was explicitly
rejected because of that fixed cost** — there is nothing to un-reject on that specific ground.

What *does* change under v14.0 is the shape of the cost hurdle itself, and that changes which ideas are
worth the calibration effort:

- **Before (v13, implicit in the old cost framing):** a strategy needed to clear ~4.7 index points/day
  net just to pay for data, which structurally penalized **low-frequency, thin-edge, high-selectivity**
  mechanisms — exactly the kind Idea #7 (round-number battleground), #12 (overreaction-fade), #11
  (verified-stickiness, which by design fires rarely because it requires a high bar of confirmation),
  and #4 (iceberg absorption, also rare) all are. A mechanism firing twice a week with a clean edge could
  lose to one firing fifty times a day with a smaller edge, purely because of the fixed-cost race, not
  because of the underlying edge quality.
- **Now:** data is free during the evaluation (0.8) and the binding constraint is the **consistency rule**
  (0.1) plus the **drawdown budget** (0.2), which actively *reward* a small number of clean, well-selected
  trades over high-frequency grinding. This is a structural tailwind for exactly the ideas that would have
  been quietly deprioritized before: **#7, #11, #4, #12, and #9's non-excluded quiet-market analogue**
  should all be re-weighted upward in the Phase 4/5 prioritization relative to where a cost-constrained v13
  reading would have put them. High-frequency ideas (#15 best-level net flow, #18 signed-flow persistence)
  don't lose value, but they no longer have an automatic priority advantage from cost alone.
- **Action:** when Phase 4/5 prioritizes which ideas to test first, selectivity-favoring ideas should not
  be deprioritized on an assumption of "too rare to matter economically." That assumption no longer holds
  under v14.0's cost structure. This is a scoping correction, not a promise these ideas will validate.

No other permissive re-scoping applies — there is no other v13-era rejection in either book document to
revisit.

---

## B. Restrictive re-scoping — every surviving idea against the v14.0 constraint set

Columns: **Rithmic live-observability (0.22)**, **passive-fill / queue realism (0.7)**, **drawdown budget
& governor (0.2/0.3)**, **consistency rule (0.1)**, **window (0.6)**, **single-slot (0.16)**, **latency
(0.14)**, **corpus limits (0.20)**. "Must measure" means theory cannot resolve it — it requires the
adapter + engine +, in the Rithmic column's case, the dev kit (V1-V3). Excluded ideas (#2, #5's
structural-limit sub-component, #9, #16's structural-limit sub-component, #17) are omitted — already
correctly excluded in the source document per §0.12 and not reconsidered here.

### GROUP A — Regime detection (#13, #19, #15)

- **Rithmic live-observability:** #15 (best-level net flow = inserts - cancels - executions) needs
  order-by-order granularity. This is **gated entirely on V1** (does R\|Protocol expose Depth-by-Order?).
  If V1 resolves "no," #15 becomes research-only and cannot be a strategy rule (only #13/#19's coarser
  trade-sign-based estimators would remain live-observable). #13/#19/Kyle's λ/η/variance-ratio are all
  computable from trades + top-of-book, which both vendors supply — low risk on live-observability.
- **Passive fills:** N/A directly (these are regime *filters*, not entry signals) but the regime label
  feeds every entry decision downstream, so its live latency (how stale is the regime label when a
  passive order would actually queue) must be measured, not assumed equal to its backtest latency.
- **Drawdown/governor:** none directly — structural.
- **Consistency/window/single-slot:** N/A directly.
- **Latency:** #15 is explicitly flagged in the source doc as possibly "gone before a non-colocated
  trader can act" — this is now a literal, measurable gate (0.14's edge-decay curve) rather than a
  rhetorical caveat. **Must measure** once latency budget exists.
- **Corpus limits:** regime-estimator *existence and disagreement patterns* can be explored on 2020
  (discovery); the specific thresholds that call a regime "fade" vs "follow" for trading must be
  calibrated only on the 2026 development months, never fit on 2020.

### GROUP B — Fade family (#3-reversion, #14, #11, #7, #12)

- **Rithmic live-observability:** all four are message-level (order add/cancel/modify + executed vs.
  displayed size). This is the group most exposed to **V1** — if Depth-by-Order is unavailable on
  R\|Protocol, this entire family (the project's largest, best-developed cluster) becomes largely
  research-only. This is the single most consequential open question in the whole re-scoping pass and
  is flagged again below in the priority list.
- **Passive fills:** these ideas are *already* queue-native by construction (#11 is literally a queue-
  stickiness filter; #14 is a replenishment-character read) — good structural alignment with 0.7. But the
  *entry* implied by "fade toward a verified-sticky wall" is a passive limit resting near that wall, and
  its fill probability is exactly the case 0.7.1 warns about: the fill you want (price never quite reaches
  you, wall holds, no fill, no loss) and the fill you get (wall breaks, you get filled right as it breaks)
  are anti-correlated with profitability. **Must measure** post-fill markouts specifically for this family
  before believing any backtest that assumes market-order fills at the sweep price.
- **Drawdown/governor:** this is the "short-gamma" family (0.11's fat-left-tail note, H17) — the exact
  profile the real-time equity governor (0.3) is built to catch: high win rate, small wins, and a
  "right-but-early" loss that can be large and fast. Every fade entry's stop must be checked against
  `P_gov` at entry time (0.3) — a valid-looking fade setup whose invalidation point sits beyond the
  governor-implied price must be skipped, not sized down and taken anyway.
- **Consistency rule:** favorable fit — many small wins across many days is exactly what raises the
  effective day-count needed to satisfy the 30% cap (0.1's point 1). This family should be weighted
  toward *early* in the profit-accumulation plan.
- **Window:** fade setups (#7, #11, #12) are typically short-hold, so 15:00 CT truncation risk is
  probably low, but **must measure** the actual holding-time distribution once trades can be simulated —
  no claim is being made here beyond "the mechanism doesn't obviously predict long holds."
- **Single-slot:** the "sweep then refill vs. no refill" contradiction (#3-absorption vs #3-continuation)
  cannot literally be tested both ways on the same real episode in live single-slot trading — only ever
  one arbitration path is realized. The event-study version (test both outcomes across many *different*
  episodes) remains valid as a mechanism diagnostic; a single-episode "what if we'd gone the other way"
  comparison is not a live-realizable statistic and must be labeled as such per 0.16.
- **Latency:** #11's verification ("absorbed >= threshold volume without net cancellation over a window")
  has a built-in confirmation lag, which is friendlier to realistic latency than #15's near-instantaneous
  signal — lower priority for the edge-decay-curve gate, but not exempt from it.
- **Corpus limits:** 2020's crash/circuit-breaker regime is a reasonable place to *discover* whether
  "verified stickiness" behaves differently in stress (it plausibly fails exactly when needed most,
  per 0.11's right-but-early gate) but any specific stickiness threshold used for 2026 trading must be
  calibrated on the 2026 development months only.

### GROUP C — Follow family (#18, #3-continuation, #5-generalized, #16-generalized, #6)

- **Rithmic live-observability:** #18 (signed participation rate + autocorrelation) is trade-sign-based
  and should be live-observable on both vendors at low risk. #3-continuation and the order-flow-cessation
  read of #5/#16 (used to identify cascade/loop exhaustion since the CME-limit-proximity sub-components
  are excluded per §0.12) need the same message-level granularity as Group B and share its V1 exposure.
  #6 (positioning ahead of a natural stop-run) is proxy-based on price levels, not order-level data, so
  it is comparatively low-risk on live-observability but is already tagged ADVERSARIAL and held to a
  higher bar (0.11's strategic-boundary gate) regardless.
- **Passive fills:** the source document's own execution doctrine for this family ("precommitted ->
  place limits aggressively close to the trigger") is now **directly superseded** by RESEARCH_RULES.md's 0.7.3
  entry/exit asymmetry: entries are passive-preferred project-wide; only *exits* (all risk exits) are
  mandated aggressive. A follow-family entry that only works if placed aggressively at the trigger is a
  legitimate research finding but needs an explicit repricing-cost and chase-cost accounting (0.7.2)
  before it can be treated as viable — "aggressive close to the trigger" is not a free assumption anymore.
- **Drawdown/governor:** long-gamma profile (fat right tail, low win rate, H17) — the risk here is a
  **run of small losses**, not one catastrophic one; this is exactly 0.2's consecutive-loss budget
  concern (`k` losses at the 95th-percentile streak length against the daily limit). Must be measured
  once a mechanism-specific loss-streak distribution exists.
- **Consistency rule:** this is the family RESEARCH_RULES.md 0.1 point 2 is explicitly worried about — "let
  winners run" on a real trend-following mechanism can produce one outsized day that then *blocks*
  completion under the 30% cap. The day-level stop (stop opening new positions once the day's realized
  profit approaches the ceiling) applies most concretely to this family and must be built into Phase 6/8
  for any follow-family mechanism that survives testing, not treated as a generic footnote.
- **Window:** genuine risk here that the source document doesn't address at all — a real trend/cascade
  (#5/#16) could still be running into the 15:00 CT hard flat. **Must measure** the holding-time
  distribution and the truncation cost specifically for this family (0.6's required window outputs) before
  any claim that it's tradable inside the window.
- **Single-slot:** #16's "enter with the loop, exit before/at exhaustion" is a single continuous position,
  which fits single-slot cleanly (no pyramiding needed) — good structural alignment.
- **Latency:** these are directionally the "faster, more contested" ideas (co-located HFT already trade
  this book, per the ADVERSARIAL tag on #6 and the strategic-boundary gate generally) — highest priority
  for the edge-decay-curve gate once latency is measurable, and the framework's own instruction ("if its
  signature decays inside the realistic end-to-end latency, reject before any statistics," 0.11) applies
  with real force here.
- **Corpus limits:** 2020 contains the framework's best cascade/thin-book stress events (circuit-breaker
  period) and is the right place to *discover* whether #5/#16's forced-flow signature is real — explicitly
  discovery-only, per 0.20, not to be used to estimate 2026 expectancy.

### GROUP E — Structural (#1, #4-structural) and Group F (downgraded: #10, #8)

- No new live-observability risk beyond what's already noted for #4/#8/#11 above (message-level,
  V1-gated). #10 is already correctly downgraded to a passive/fill-quality input (0.7) rather than a
  standalone directional signal — this is now *more* clearly correct under v14.0, since 0.7 formally
  requires exactly this kind of queue/fill-probability input and #10's sub-tick finding is a clean fit
  for it, not a demotion.

---

## C. The #5/#16 price-limit open item — raised once, per RESEARCH_RULES.md 0.12

RESEARCH_RULES.md 0.12 notes that Databento's statistics schema now carries price limits, which removes the
original external-data rationale for excluding the structural-limit-interaction sub-components of Ideas
#5 and #16, and says the AI may raise this once, with evidence, then must respect the exclusion either
way. Raising it now: the exclusion appears to have been written when price limits were only obtainable
from an external, out-of-scope source; if they are now natively present in the Databento MBO/statistics
data already in `data/mbo`, the *sole* stated reason for excluding that specific sub-component (not the
cascade/loop mechanism itself, which is already in scope and unaffected) may no longer apply. This is
noted for the owner's decision and the exclusion remains in force unless and until changed — no further
research time is being spent on it this session.

---

## D. What is now explicitly deferred to "must measure" (cannot be resolved by re-reading)

This re-scoping pass is a paper exercise; it cannot resolve anything that requires actual data processing
or the Rithmic dev kit. The concrete, high-priority unknowns it surfaces, in the order Phase 4 already
ranks them:

1. **V1 (Rithmic Depth-by-Order over R\|Protocol)** is now visibly load-bearing for more of the hypothesis
   register than a first reading suggests — essentially all of Group B and half of Group C depend on
   message-level order data surviving the live vendor. This raises V1's priority from "blocks
   architecture" (0.21) to "blocks whether most of Phase 1's work is tradable at all." No action possible
   without the dev kit; recorded here so Phase 4/11 sequencing reflects the real stakes.
2. Holding-time distributions for the follow family, against the 15:00 CT hard flat — unmeasured, needs
   the book builder + a first-pass event definition, not just re-reading.
3. Post-fill markouts for the fade family's passive entries — unmeasured, needs the queue tracker.
4. Everything else marked "must measure" above.

None of these block starting Phase 2's foundational engine work (adapters, book builder, queue tracker),
since that work is a prerequisite for measuring any of them. They do block Phase 5 hypothesis testing
proper.
