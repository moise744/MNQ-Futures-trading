# MNQ Systematic Research Framework — Master Spec

**Version:** 14.0
**Status:** Living document — the standing instruction set for any AI (coding assistant, chat, or otherwise) executing this project.
**Owner:** Moise
**Companion file:** `SESSION_PROMPT.md` — the standing session prompt, pasted at the start of every session.

---

## REVISION LOG

| Version | Change |
|---|---|
| 1.0–7.0 | Original mechanism-first pipeline; 3% risk rule; mechanism-based trailing exits; deep book-study protocol; López de Prado backtesting rigor; "name the loser" edge philosophy; research-discipline gates; two-stage deployment |
| 8.0 | Removed all prop-firm logic; reframed as personal capital through IBKR |
| 9.0 | Workspace discovery simplified; mechanism-first stop / position-size-second; excluded hypotheses #2, #5, #9, #16, #17 |
| 10.0 | MBO became the data spine for research *and* live. TradingView/Pine Script removed. Causal streaming features; live-parity replay validation; two-tier cost model; latency realism; book-reconstruction integrity |
| 11.0 | Single-position discipline as a research subject; sequential single-slot simulation; trading window and mandatory flat; OHLCV removed entirely; Schema Dependency Record |
| 12.0 | Historical corpus treated as fixed and non-renewable; normalization adapter layer; live feed session contract |
| 13.0 | Execution moved to a prop firm (Earn2Trade Gauntlet Mini 50K). 3% rule replaced by a drawdown-budget model with a real-time equity governor. Passive execution doctrine (limit orders, queue position, adverse selection). Corpus reality and variant budget. Implementation language decided by measurement |
| **14.0** | **Data and execution architecture unified on Rithmic; Databento becomes historical-only.** Five structural consequences. **(a) The $199/month Databento live subscription is removed entirely.** Earn2Trade already provides Rithmic credentials, and Rithmic supplies **both live market data and order routing** through one connection via **R\|Protocol API** (WebSockets + Protocol Buffers, language-agnostic). This eliminates the largest fixed cost in the project and dissolves the split-feed reconciliation problem of v13 §0.9. **(b) A new and more serious fidelity problem replaces it (new §0.22).** Research now runs on Databento-normalized historical MBO while live runs on Rithmic-normalized MBO — two different vendors' renderings of the same CME feed. This is a *cross-vendor* parity problem, structurally harder than v12's single-vendor normalization change, and it is closed by a mandatory **overlap-window fixture**: capture one live Rithmic session, purchase the identical window from Databento historical, and prove the adapters produce identical canonical events. **(c) Stage 0 is restructured into three gates (0a/0b/0c)** around a finding the original plan did not account for: **Rithmic requires formal conformance certification before any application may connect to a production system or FCM ID.** The free sandbox is excellent for protocol integration but sits *before* that gate, and its market data may not be real. **(d) Corpus expanded** to full-year 2020 plus **five full months of 2026**, roughly 105 regime-current trading days — enough to support a genuine three-way split and a modestly larger variant budget. **(e) Vendor references rewritten:** Databento's 2026-08-08 normalization cutover is largely de-scoped (no live dependency) but becomes **time-critical for one specific purchase**; and the live-feed session contract is rewritten around Rithmic's failure modes, including server-side auto-liquidation, which can change position state without the engine acting |

> **Naming note.** The methodology referenced throughout is that of **Marcos López de Prado**. It remains central to Phases 5 and 9.

---

## ROOT PROJECT WORKSPACE

The entire project lives inside a single root folder. At the start of every session the AI navigates the root folder and all subfolders, discovers everything that exists — data, books, research notes, hypotheses, validation results, backtests, adapters, engine code, and this document — reads it, understands the current state, and continues from where work last left off. Nothing is handed over manually.

Pre-populated inputs, read but never modified:

- A **books** folder containing all source theory material (Harris, Lehalle & Laruelle, López de Prado, and others).
- An **MBO data** folder containing historical MNQ Market-By-Order data from Databento: **full-year 2020, plus five full months of 2026**. This is the entire research evidence base. **Databento is now a historical-only vendor** — there is no live Databento subscription and none will be purchased (0.8). The single narrow exception is the overlap-window fixture required by 0.22.

**OHLCV data is not part of this project.** No OHLCV inputs, features, or fallback paths. Any time-bucketed quantity is computed from the MBO stream by the engine's own shared code.

Output — research notes, hypotheses, validation results, backtests, engine code — is organized however best serves the research. Existing output is read fully and built upon, never restarted.

---

## 0. NON-NEGOTIABLE CONSTRAINTS

If a phase's output would violate one of these, the phase is not done.

### 0.1 The Evaluation Constraint Set — Earn2Trade Gauntlet Mini 50K

**The project's purpose is to pass, and then trade under, the Earn2Trade Gauntlet Mini 50K evaluation.** These rules are not a wrapper around the strategy — they define the objective function. A strategy with a real edge that breaches the daily loss limit once has failed completely; a strategy with a smaller edge that never breaches has succeeded. **Research is conducted inside these constraints from Phase 1 onward, never retrofitted.**

#### GAU50 parameters

| Rule | Value | Character |
|---|---|---|
| Virtual starting capital | **$50,000** | Not the risk capital — see 0.2 |
| Profit goal | **$3,000** | 6% of nominal |
| EOD drawdown (trailing) | **$2,000** | Floor trails up on **end-of-day closing balance**; stops trailing once it reaches $50,000 (balance $52,000). **Breach evaluated in real time** — dipping below intraday, even on an open position, fails |
| Daily loss limit | **$1,100** | From session-opening balance, **including unrealized P&L and commissions**. Reaching it at any moment fails |
| Progression ladder | **Up to 6 standard contracts**, unlocking as balance grows | **Micros count 10-to-1** — 10 MNQ = 1 standard, so 60 MNQ at ceiling. Exceeding locks the account for the day but does not fail |
| Trading day | **17:00 → 17:00 CT** | Defines the daily-loss reset |
| Approved times / flat rule | **All positions *and working orders* closed by 15:50 CT** | No overnight. **Working orders count** — a resting limit order left open is a violation (0.6, 0.7) |
| Consistency | **No single day ≥30% of total P&L**, evaluation only | A strategy constraint, not paperwork |
| Minimum trading days | **Removed** for evaluations purchased on or after **2026-07-06** | Verify at checkout |
| Copy trading | Prohibited | |
| Instruments | CME group futures only | MNQ qualifies |
| Reset | Must be **purchased** on Gauntlet Mini | A quantifiable cost of failure (0.8) |

#### Funded stage

80/20 split to the trader. **LiveSim** (EOD drawdown, still simulated; withdrawals capped at $4,000; transitions to Live at $5,000 profit) or **Live** (continuous trailing drawdown on open equity; irreversible once chosen). Daily loss limit and approved times persist; the consistency rule does not. **The account is terminated if not traded at least once every five consecutive trading days.**

#### Three consequences that must shape the research

**1. The consistency rule imposes an effective minimum number of profitable days even though the 10-day minimum was removed.** If no day may be ≥30% of total P&L, reaching $3,000 requires the best day to be under roughly $900, which arithmetically needs **at least four contributing profitable days**, and realistically more once losses interleave. **Removing the minimum does not enable a two-day pass.** Any plan built on hitting the target fast is invalid. The target must accumulate across many modest days — which aligns with the selectivity gate in 0.11 and against sizing up.

**2. The consistency rule collides with mechanism-based trailing exits (0.4).** "Let winners run while the thesis holds" can produce a single outsized day that blocks completion. **Resolve it at the day level, never the trade level:** once the day's realized profit approaches the consistency ceiling, stop opening new positions. The trade in progress is still managed by its invalidation function. Simulate this explicitly in Phase 9.

**3. The progression ladder is effectively non-binding, and that is a trap.** Because micros count 10-to-1 the ceiling is 60 MNQ — far beyond anything the drawdown budget could justify. **The ladder will never bind; the drawdown budget always will (0.2).** Do not read the generous ceiling as permission.

### 0.2 Risk and Position Sizing Under a Drawdown Budget

**The $50,000 is nominal. The real risk capital is the distance to the drawdown floor.**

```
FLOOR(t)    = current EOD trailing drawdown floor
DTF(t)      = current account equity − FLOOR(t)                    # the true risk capital
DLL_REM(t)  = 1100 − (session-start balance − current equity)      # remaining daily allowance
RISK_CAP(t) = min( DTF(t) × k_dd , DLL_REM(t) × k_day )
contracts   = floor( RISK_CAP(t) / (stop_distance_points × 2.00) ) # MNQ = $2.00/point
```

`k_dd` and `k_day` are research-determined by simulating the evaluation and selecting values that **maximise pass probability, not expectancy** (0.8, Phase 9). The mechanism still determines where the stop goes — that principle is unchanged — but permitted risk is `RISK_CAP(t)`, never a percentage of nominal balance. If `contracts < 1`, **the trade is skipped**; the strategy is never altered to fit the constraint.

**The consecutive-loss budget.** A single trade's risk is not the binding number; a streak is. Measure each mechanism's maximum consecutive-loss run and size so that a run of *k* losses (95th-percentile streak) stays within a defined fraction of the **daily** limit, and a run of *m* losses across days stays within a defined fraction of the **total** drawdown budget. Both fractions are reported per mechanism, never assumed.

**The floor asymmetry.** The floor trails **up** on closing balance and never down, so a profitable day permanently reduces future room to lose. Early gains tighten the constraint — counter-intuitive, and modelled day by day against the floor that actually existed. Once balance reaches $52,000 the floor locks at $50,000 and stops trailing, a materially safer regime; **reaching $52,000 is a meaningful intermediate objective**, and whether strategy behaviour should differ before and after that point is a research question.

### 0.3 The Real-Time Equity Governor

The firm evaluates the daily loss limit and the drawdown floor **continuously, on unrealized P&L**. A position moving against you can breach either *before* the mechanism stop is reached.

```
P_dll   = price at which unrealized loss reaches the daily loss limit
P_floor = price at which equity touches the EOD drawdown floor
P_gov   = nearer of the two, moved closer by a safety buffer
```

- **`P_gov` is a hard, unconditional exit**, overriding the thesis exactly as the hard flat does.
- The buffer must absorb latency, slippage, and the platform's **bid/ask-based** equity valuation — a momentary spread widening moves unrealized P&L with no trade occurring. Size for that.
- **Sizing must guarantee the structural stop is nearer than `P_gov`**, so the mechanism stop fires first and the governor is never touched in normal operation. **If a valid setup's stop sits beyond `P_gov` even at one contract, the trade is skipped.** This is where most evaluation failures actually originate.
- Simulated in every backtest against the floor and daily-limit state that actually existed at that moment.
- **A self-imposed daily stop stricter than the firm's** is a research question, not an assumption. On a trailing-floor account, surviving many days beats maximising any one day.

### 0.4 Trade Management — Mechanism-Based Trailing, Not Fixed R:R

- Never exit because price touched a resistance zone, round number, or fixed R:R multiple.
- Stay in while the mechanism that triggered entry is structurally intact. When the *mechanism* invalidates, exit or tighten.
- Stop tightens as the thesis strengthens; widens only if the original thesis explicitly predicted a wider give-back, pre-specified at entry, and never beyond `P_gov`.
- **No fixed take-profit target.**
- Every hypothesis defines a **thesis-invalidation function** — a small, testable, causally-streaming-computable condition set answering "is the reason I entered still true right now?" — evaluated on **complete canonical events** (0.18) at a cadence justified from the mechanism's own timescale.

**Five things, and only five, can close a position:** the invalidation function · the equity governor · the hard flat time · a kill switch · the consistency-rule day-stop. **A new trading signal is not among them** unless research explicitly validates an arbitration policy that puts it there (0.16).

### 0.5 Entries Are Hypothesis-Derived, Not Indicator-Derived

- Entries are the **order-flow-observable fingerprint** of a mechanism validated under 0.10 / Phase 5 — never a conventional indicator threshold.
- Understanding the mechanism tells us the earliest confirmable point, not the latest and most obvious.
- **Custom quantitative measures are allowed; indicator-first reasoning is not.** A feature built to detect a validated mechanism's footprint is legitimate because it was *derived from* the mechanism. A formula assumed and then tested for profitability is not.
- **Feature-space explosion is the central MBO risk.** Every feature is registered in a feature log with its originating mechanism and chapter reference **before** evaluation against returns. Unregistered features are inadmissible.

### 0.6 Trading Window and Mandatory Flat

All times **exchange time (America/Chicago, CT)**. MNQ trades Sunday 17:00 to Friday 16:00 CT with a daily halt 16:00–17:00; the cash session is 08:30–15:00.

| Gate | Value | Basis |
|---|---|---|
| Session Open Buffer (SOB) | 08:30 + *b* | *b* research-determined; the open is a distinct regime |
| Last Entry Time (LET) | HFT − *T* | *T* ≥ 90th percentile of measured holding time |
| **Hard Flat Time (HFT)** | **15:00 CT** | Owner decision — a deliberate 50-minute margin inside the firm's deadline |
| **Firm deadline** | **15:50 CT** | Earn2Trade requirement. Positions **and all working orders**. Never the target |

- **At HFT everything closes by market order and every resting limit order is cancelled.** A constraint, not a trading decision.
- **Working-order cancellation is first-class.** Under the passive doctrine the engine routinely holds unfilled orders; a forgotten working order at 15:50 is a violation even with no position.
- Liquidation begins at HFT − buffer. A failure to flatten is a top-severity incident: retry, escalate, then rely on the resting protective order.
- **`HFT(day) = session_close(day) − 60 min`**, so holiday early closes move it automatically with LET following.
- **Time-zone discipline:** operator in Kigali (UTC+2, no DST), exchange observes DST. UTC storage; `America/Chicago` tz database for all session logic, never a fixed offset; alerts show both zones; scheduled test at each DST transition.
- **Research uses the full 24-hour session; trading is day-window only.** Every rule tagged as *context input* or *tradable signal*, gated in code.

**Required window research outputs:** truncation cost at HFT; holding-time distribution; expectancy by entry-time bucket; and the share of historical occurrences falling outside SOB–LET. **If a mechanism's edge depends on holding past 15:00 CT, it is not tradable here — say so plainly.**

### 0.7 Passive Execution Doctrine — Limit Orders, Modelled Honestly

**All research assumes realistic limit-order execution.** Market-order backtests on MBO flatter themselves: they assume the touch was available at decision time, at displayed size, with no queue, no latency, no adverse selection.

But the substitution is not free:

> **A resting limit order is a free option written to the market.** It fills preferentially when someone informed wants the other side — fills cluster in exactly the cases where the subsequent move goes against you, while the cases you wanted most never fill. Passive execution converts *slippage risk* into *adverse-selection risk plus non-fill risk*. **Both must be measured. A passive strategy whose measured post-fill markouts are negative has no edge, however good the signal looked.**

#### 0.7.1 What must be modelled

Queue position — **MBO is the only data that makes this observable**, and Rithmic's Depth-by-Order reports queue position directly for CME instruments (0.22), so research and live share the concept rather than merely approximating it · queue evolution, with **both optimistic and pessimistic cancel-provenance bounds reported on every fill-dependent result**, because reporting one bound is a choice presented as a fact · fill probability conditional on queue position, depth, trade intensity, and book state · partial fills and their management · **missed fills**, recorded with what would have happened, producing a missed-opportunity distribution — a strategy whose non-fills are systematically the profitable cases is negatively selected and must be rejected · **repricing cost**, since modifying price forfeits queue priority and increasing size typically does too, making chasing the main hidden cost of passive execution · cancellation, including the latency between deciding and being acknowledged, during which a fill can still occur · latency applied separately to placement, modification, and cancellation · **adverse selection measured as post-fill markouts** at multiple horizons — the single most diagnostic number for any passive strategy · and honest fees: CME futures pay no meaningful passive rebate, so the benefit of resting is the spread, not a rebate.

#### 0.7.2 The order-lifecycle decision engine

On every complete canonical event, for every working order and candidate opportunity, the engine chooses among:

**place · hold · reprice · reduce · cancel · skip · accept-the-miss**

Each is a researched decision. **Place** requires the signal *and* a favourable queue prospect — placing at the back of a 400-lot queue is a different trade from placing at the front, and research must treat them as different. **Hold** is the default; its cost is the option written. **Reprice** must clear a bar: expected gain from the better price must exceed lost queue priority plus the extra adverse selection of chasing. **Cancel** requires a defined trigger — typically the thesis weakening before any fill, the passive analogue of the invalidation function. **Accept-the-miss** is a first-class outcome, not a failure: **a framework that treats every miss as something to fix by chasing will systematically convert good signals into bad fills.**

#### 0.7.3 The recommended asymmetry

**Enter passively; exit aggressively.** On entry, non-fill is cheap — the opportunity is skipped, and under 0.16 we were taking only one trade anyway. On exit, non-fill is catastrophic — the moment the thesis invalidates is precisely when the market is moving away, and a resting exit order is last in line. Waiting passively to exit is how a small loss becomes a governor breach. **All risk exits — invalidation, governor, hard flat, kill switch — are aggressive orders**, with the cost of that aggression measured and reported. Whether *profit-taking* exits can be passive is a separate research question.

#### 0.7.4 The simulator-mismatch problem

**The evaluation account is simulated.** Its fills come from the platform's matching simulator, not the exchange, and simulators typically fill resting orders when the market trades at or through the price, often without modelling queue position at all — **usually more generous than reality**.

**A passive strategy can therefore pass the evaluation on optimistic simulated fills and then underperform on a funded Live account with real fills.** The response:

1. **Characterise the simulator empirically in Stage 0c** by comparing actual fills against what the queue model predicted for the same moments. Quantify the gap.
2. **Report every result under both fill models** — the realistic queue model and the observed simulator model. The evaluation must be passable under the *realistic* model.
3. **Treat a strategy that passes only under simulator fills as failed**, and say so, rather than banking a pass that will not survive funding.

### 0.8 Costs, and the Economics of Getting Funded

#### What changed in v14.0, and why it matters

**The $199/month Databento live subscription is removed.** Earn2Trade supplies Rithmic credentials covering both market data and order routing, and **data fees are covered during the evaluation for non-professional traders**. The dominant fixed cost of the previous design is gone.

Concretely: v13.0 required roughly **99.5 net index points per month** — about 4.7 points every trading day on a single contract — purely to pay for data before any profit. **That hurdle no longer exists during the evaluation.** This is the single largest improvement to project viability in the framework's history, and it should change which mechanisms are worth pursuing: thin-edge, low-frequency mechanisms that were previously non-viable purely on cost grounds must be **re-examined under 0.20's re-scoping rule**, not left rejected.

#### Tier 1 — Variable costs, per trade

Commission and exchange/regulatory fees per the firm's schedule; spread cost modelled against the reconstructed book at decision time; slippage by walking the book at the latency-adjusted moment; and **queue-position-dependent fill outcomes rather than assumed fills** (0.7). Gross and net always side by side.

#### Tier 2 — Fixed costs, by stage

| Stage | Cost |
|---|---|
| **Research (now)** | **Zero.** Corpus already owned; no subscriptions |
| **Stage 0a — sandbox** | **Zero.** Rithmic free trial / test environment |
| **Stage 0b — conformance** | Rithmic conformance review. Confirm whether any fee applies |
| **Stage 0c / Stage 1 — evaluation** | **Earn2Trade GAU50 monthly subscription** (promotional 50% off first 180 days under code FLEX50 for purchases through 2026-08-02; record the actual checkout price) · **VPS** · contingency. **CME data fees covered by Earn2Trade during evaluation** |
| **Resets** | Not monthly, but the direct cost of failure. GAU50 reset **$75** under the same promotion. Every simulated evaluation failure in Phase 9 carries this cost |
| **Funded stage** | **This is where data costs return.** Reported figures: **~$140/month per exchange** for CME data on Rithmic Live accounts, and a **one-time $139 activation fee** on LiveSim accounts with non-professional CME status, deducted from the first withdrawal. Verify both directly before choosing LiveSim versus Live |
| **One-off** | The **overlap-window fixture** purchase required by 0.22 — a single short window of Databento historical MBO, on the order of a few dollars, and the cheapest insurance in the project |

#### The viability question

> **What is the expected total cost to reach a funded account, and what is the probability of getting there at all?**

Phase 9 must produce an **Evaluation Monte Carlo**:

1. Simulate the strategy repeatedly through the full GAU50 rule set — trailing floor, daily limit, governor, consistency rule, ladder, approved times — on bootstrapped or block-resampled trade sequences.
2. Report **pass probability**, **expected days to pass**, **failure-mode breakdown** (drawdown breach vs. daily-limit breach vs. never reaching target), and the **distribution of resets required**.
3. Compute **Expected Cost-to-Funded** = (expected months × subscription) + (expected resets × reset price) + infrastructure over that period.
4. Project funded-stage monthly income at the 80% split against ongoing fixed costs **including the funded-stage data fees above**, and report an Infrastructure Coverage Ratio on that basis.

**Decision rule:** proceed only if pass probability is meaningfully high under the *realistic* fill model (0.7.4) **and** expected cost-to-funded is affordable. A high-expectancy strategy with a 20% pass probability is a bad prop strategy, and the framework must be willing to say so.

#### Activation gating

No subscription starts before it is needed. Research runs entirely on the owned corpus. **Earn2Trade is purchased only after Phase 10 passes, the Rithmic conformance gate is cleared (0.22), and the sandbox integration is proven.** Confirm in writing beforehand: expected cost-to-funded, resources available, and how many resets can be absorbed.

### 0.9 Instrument, Data Architecture, and Decision Frequency

- **Instrument:** MNQ (Micro E-mini Nasdaq-100), CME Globex. Point value **$2.00**; tick 0.25 points = **$0.50**.
- **Decision frequency: event-driven, never bar-driven.** There is no timeframe in this system. The engine maintains a continuously reconstructed order book and evaluates on **complete canonical events** (0.18). Any aggregation interval inside a feature is a research-justified modelling choice, never a charting default.

#### The two-vendor architecture

| Role | Vendor | Interface | Notes |
|---|---|---|---|
| **Historical research** | Databento | Local DBN files | 2020 + five 2026 months. Frozen, non-renewable (0.20) |
| **Live market data** | Rithmic | R\|Protocol API | WebSockets + Protocol Buffers, language-agnostic. Supplied via Earn2Trade credentials |
| **Order routing** | Rithmic | Same connection | Same session as market data |

**What this buys:** one connection instead of two; no split-feed reconciliation (the v13 §0.9 problem is dissolved); no monthly data cost during evaluation; and — significantly for 0.7 — **Rithmic's Depth-by-Order reports queue position directly** rather than requiring it to be inferred.

**What it costs:** research and live now run on **two different vendors' normalizations of the same CME feed**. That is a harder parity problem than v12 faced, and it is the subject of **0.22**, which is mandatory reading before any engine work begins.

- **No OHLCV. No TradingView. No Pine Script.**

### 0.10 Edge Philosophy — Why Only Confirmed Mechanisms Are Trusted

- Price moves because someone crosses the spread and consumes liquidity, not because of resting orders sitting passively. Structural fact, not statistical pattern.
- **Aggressive flow has many causes and no single one is "the" mechanism** — informed trading, forced liquidation, a participation algo feeding its own impact, a stop cascade, dealer hedging, herding, a worked metaorder, panic, absorption/exhaustion. Different signatures, durations, and losers.
- **The test is not "was this aggressive order flow" — it is "can I name who is on the other side, why they are trading price-insensitively, and does that story show up as a distinguishable MBO signature."**
- MBO is the only data granular enough to observe aggressive-versus-passive flow, absorption, liquidity response, order lifetimes, cancellation behaviour, and queue dynamics — **and the only data that makes our own queue position knowable**.
- **The burden of proof on fragile, fast, thin-edge mechanisms remains high** — they must survive costs, latency (0.14), the window (0.6), single-slot (0.16), realistic passive fills (0.7), cross-vendor fidelity (0.22), and the evaluation rule set (0.1). **But note the change in 0.8:** mechanisms previously rejected on *fixed-cost* grounds alone must now be re-examined, because that hurdle has largely disappeared.
- A backtest-profitable pattern with no named mechanism is **not** an edge, whatever its numbers.

### 0.11 Research-Discipline Gates

- **Name the loser.** No identifiable counterparty trading price-insensitively → no edge.
- **Selectivity is the only real comparative advantage.** **Under a trailing-floor evaluation this is not preference — survival across many days beats maximising any one day**, and the consistency rule actively penalises concentration.
- **We are the noise.** Adverse selection against retail-scale participants is structural. The defence is abstention in high-information regimes. **Under 0.7 this is a measured number (post-fill markout), not a philosophy.**
- **Staleness gate.** Easily-interpreted public information is priced before we can act.
- **Right-but-early risk.** **On a $2,000 drawdown budget, being right but early is indistinguishable from being wrong.**
- **Strategic-boundary gate.** Mechanisms relying on positioning ahead of institutional flow are adversarial; flag them, hold them to a higher bar, and count honestly the times the anticipated flow never arrives.
- **Speed-class honesty gate.** State each mechanism's speed class and who else competes there. If its signature decays inside the realistic end-to-end latency (0.14), reject on that basis alone, before any statistics.

### 0.12 Excluded Hypotheses

Permanently excluded — each requires cross-product data, external feeds, or exchange-level structural-limit monitoring outside a single-instrument framework:

**#2** cross-product lead-lag · **#17** cross-product desynchronization · **#9** fade the stale reactor (external economic calendar) · **#5** stop-cascade structural-limit interaction · **#16** participation-algo reflexive loop (structural-limit variant)

Mark as excluded on encounter and skip entirely.

> **Open item, flagged not decided.** Price limits now arrive inside Databento's statistics schema, removing the original external-data rationale for #5 and #16. **They remain excluded until the owner decides otherwise.** The AI may raise it once, with evidence, then respect the exclusion.

### 0.13 Research–Live Parity — One Implementation, Never Two

- **One canonical event model, one book builder, one queue tracker, one feature library, one decision function** — the same code, imported by both research and production. Not a port. Not a reimplementation.
- **Under v14.0 this rule now spans two vendors.** Parity is achieved *at the canonical layer*: Databento files and the Rithmic live stream both pass through adapters into identical canonical events (0.18, 0.22). **Everything above the adapter is vendor-blind by construction.**
- **This rule decides the implementation language (0.21).** Any proposal putting research in one language and live execution in another is rejected on this ground alone.
- **Forward-only discipline.** The research harness feeds events in strict time order, exposing nothing live would not have. Full-file operations inside feature computation are leakage bugs.
- **Order-state parity.** The simulator carries the same working-order state machine as the live engine, so a research fill and a live fill arise from the same logic.
- **The parity test is permanent.** Replay a fixed historical day through the live engine and assert it matches the research backtest. Any change to adapters, features, book building, order logic, or decision logic re-runs it before acceptance.

### 0.14 Latency Realism

- **The operator is in Kigali; the exchange, Rithmic, and Earn2Trade are in the United States.** Round-trip latency from East Africa is hundreds of milliseconds and variable. **The engine must not run in Kigali** — it runs on a US-hosted VPS near Rithmic's gateway. Kigali is the supervision point, not the decision point.
- **The unified architecture improves the latency picture.** One connection carries both data and orders; Rithmic reports typical R\|Protocol latency **under 1 millisecond**, on par with its compiled API, and offers colocation adjacent to its exchange-facing gateways. **Measure it rather than trusting the figure**, and note it is the vendor's platform latency, not end-to-end from our engine.
- **Measured end-to-end budget is a required artifact**, decomposed: exchange timestamp → Rithmic receipt → network to engine → book update → feature computation → decision → order transmission → Rithmic → exchange → acknowledgement → fill. Each leg measured; reported as a distribution (median, p95, p99).
- **Every backtest applies latency as an offset** drawn from the measured distribution **including its tail** — spikes correlate with volatility, which is when signals fire. Under 0.7, applied separately to placement, modification, and cancellation.
- **Latency sensitivity sweep is mandatory**: median, p95, 2× p95.
- **Edge-decay curve** per mechanism, expectancy versus execution delay from 0 ms to several seconds. It determines reachability and whether manual execution is coherent.

### 0.15 Book Reconstruction Integrity

- The book builder consumes **canonical events only** (0.18), never raw vendor records from either vendor.
- Handles and is tested against: adds, modifies, cancels, trades, fills, **clear/reset records**, order priority and queue position, **implied orders and implied-matching status**, session resets, snapshot sequences, sequence gaps, duplicates, out-of-order records.
- **Clear records reset book state unconditionally.**
- **Snapshot handling is adapter-specific** — Databento and Rithmic express snapshots differently (0.22).
- **Queue-position tracking is part of reconstruction, not an add-on** (0.7). The builder maintains, for any simulated or real resting order, its exact position, updated on every event. **Where Rithmic reports queue position directly, the engine cross-checks its own computation against the vendor's** — a free and continuous correctness test that research alone cannot provide.
- **Continuous invariants:** bid < ask outside auction/halt, non-negative sizes, monotonic sequence numbers, no double-cancel, no modify/cancel of unknown order IDs, depth consistent with history.
- **On any integrity violation the engine flattens, cancels all working orders, and stands down.**

### 0.16 Single-Position Discipline — One Trade at a Time

At most one open MNQ position at any instant. No scaling in, pyramiding, hedging, or second contract month. **And at most one working entry order** — a working order is a commitment to a position and occupies the same slot.

#### The methodological consequence

An event study **is not the strategy's expectancy under a single-slot constraint and must never be reported as one.** Which signals you receive depends on which came before; the realizable trade set is a path-dependent, non-random subsample.

- **All performance figures come from a sequential, forward-only, single-slot state-machine simulation** including working-order state.
- Event-study statistics are **mechanism diagnostics**, labelled as such.
- **The gap between diagnostic and realizable expectancy is a required reported quantity.**

#### Mandatory occupancy analysis

Signal arrival rate by hour · inter-signal distribution and burstiness · **slot occupancy including time held with an unfilled working order** · blocked-signal count · **expectancy of blocked versus taken signals** — if blocked signals are systematically better, the slot policy is destroying edge · realizable trades per month, feeding 0.8.

#### Arbitration

| Case | Default (null) policy | Alternatives to test |
|---|---|---|
| Same direction, same mechanism, same episode | **Ignore** — one episode, one trade | Reinforcement input to the invalidation function. **Never add contracts** |
| Same direction, different mechanism | **Ignore** | Confirmation input |
| **Opposite direction** | **Ignore** | (a) treat as invalidation → exit, do not re-enter; (b) exit and reverse |
| Any signal while an exit or cancel is in flight | **Ignore, unconditionally** | None |
| **New signal while an entry order works unfilled** | **Cancel-and-replace only if the new signal invalidates the old thesis; otherwise hold** | Tested against the null |

Arbitration policy is a strategy parameter subject to 9.2. **Signals are never queued**; discarded signals are always logged with full feature state.

#### Episode, cooldown, enforcement

Define an **episode** per mechanism — the window in which repeated firings are the same instance — or the engine re-enters the same episode repeatedly and pays full costs each time. **Cooldown after exit** is research-determined; test zero against a range.

```
FLAT → SIGNAL_ACCEPTED → ORDER_WORKING → PARTIALLY_FILLED → IN_POSITION
     → EXIT_WORKING → COOLDOWN → FLAT
```

**Platform reconciliation is continuous** — internal position, working orders, and equity reconciled against Rithmic's reported state; any mismatch halts trading and alerts immediately. **This matters more under v14.0 than before: Rithmic operates server-side risk management with auto-liquidation, so the platform can change position state without the engine acting (0.19).** On restart the engine queries the platform first and adopts the actual position and working orders. Order IDs idempotent; duplicates suppressed at the engine layer; every transition persisted with UTC timestamps.

### 0.17 Operational Safety and Failure Handling

- **Feed staleness while a position or working order is open is an emergency.** Flatten and cancel beyond the configured threshold.
- **Exchange halts and status transitions** consumed from the venue's own status messages; define behaviour for halt-while-flat, halt-while-positioned, and resume (clean book plus fresh warm-up).
- **Contract roll.** Front month only; roll rule identical in research and live; no new entries after a configured time on roll day.
- **Resting catastrophic protective order at all times** at the platform — the disaster hedge against engine death, not the strategy's exit. **Rithmic supports server-side brackets, OCOs, and trailing stops that remain active if the client connection drops** — use them for this purpose deliberately.
- **Kill switches**, each with defined trigger and action: daily loss approaching the governor · consecutive losses · message-rate anomaly · book-integrity violation · latency spike · **platform/engine position, working-order, or equity mismatch** · feed staleness · connection loss · **unexpected server-side liquidation** · no-data watchdog · manual override.
- **The manual kill must be reachable from a phone in Kigali at 02:00.** Write the procedure: flatten, cancel all working orders, stop the engine — in order, with no laptop.
- **Clock synchronization** (NTP minimum) on the VPS.
- **Order rejection handling** — no blind retries; log, alert, stand down.
- **Full audit logging**: every canonical event boundary, signal taken and blocked, working-order lifecycle event, queue-position estimate **and the vendor's reported queue position where available**, feature vector, decision, order, fill, partial fill, cancel, state transition, and safety event.

### 0.18 The Adapter Layer — Now Cross-Vendor

**The rule:** *no code outside the adapter layer ever touches a raw vendor record, from either vendor.*

```
Databento corpus (pre-2026-08-08 normalization) ──► adapter_databento_pre  ──┐
Databento future purchases (post-cutover)       ──► adapter_databento_post ──┼──► CANONICAL EVENTS ──► book builder ──► queue tracker ──► features ──► decisions
Rithmic live stream (R|Protocol)                ──► adapter_rithmic        ──┘
```

- The **canonical event model is owned by this project**, not by either vendor.
- **The canonical model must be defined at the intersection of what both vendors can express.** A field that exists in Databento but not in Rithmic cannot appear in a live-tradable feature — it may inform *understanding* in research, but any strategy rule depending on it is untradeable. **Phase 7 must enforce this explicitly** (0.22).
- **Event boundaries are first-class.** A canonical `Event` is an ordered set of book mutations plus an explicit completion marker. Each adapter derives completion from its own vendor's convention; downstream code never knows which produced it.
- **Non-mutating records are stripped at the adapter.**
- **Open enumerations.** Action codes, instrument classes, statistic types, and status values gain new members over time in both vendors. **Unknown values are logged and passed through as `UNKNOWN` — never crash, never silently coerce.**
- **Complete events only.** Features are computed and decisions made at event boundaries, never mid-event, so behaviour is identical across vendors and the partial-book hazard disappears.
- **Standing rule: the live engine is never started against a vendor or version whose adapter has not passed the fidelity test of 0.22.** Going live is never the first test of anything.

### 0.19 Live Session Contract — Rithmic

Rithmic-specific behaviours the engine must handle explicitly. Each is a real failure mode.

- **Connection lifecycle.** R\|Protocol runs over WebSockets: implement heartbeat handling, detect silent connection death, and reconnect with exponential backoff. **On every reconnect, re-request an order-book snapshot and re-verify position and working orders before resuming.**
- **Subscription confirmation is not optional.** Verify the market-data subscription for the intended front-month instrument was actually accepted, and run a **no-data watchdog** — silence is never interpreted as a quiet market. This is the Rithmic analogue of the symbol-resolution hazard that bit the previous architecture.
- **Conflation and throttling must be verified, not assumed.** Determine from the dev kit and from Rithmic directly whether the market-data stream is ever throttled, conflated, or aggregated under load. **If any conflation occurs on the order-by-order stream, order-level features computed live will not match research**, and the affected features must be identified and either dropped or re-specified. Treat this as a blocking verification item (0.22).
- **Server-side risk and auto-liquidation.** Rithmic provides server-side risk management with auto-liquidation, which Earn2Trade uses to enforce its limits. **The platform can flatten a position without the engine issuing an order.** The engine must detect this immediately through reconciliation (0.16), treat it as a top-severity event, log it, and stand down pending review — never re-enter automatically.
- **Server-side order features.** Trailing stops, brackets, and OCOs execute on Rithmic's servers and survive client disconnection. Use them for the catastrophic protective order (0.17), but **never for strategy exits** — strategy exits are mechanism-driven and must remain in the engine.
- **Order state authority.** The platform, not the engine, is the source of truth for fills and positions. On any disagreement the engine yields, halts, and alerts.
- Every one of these is a named kill-switch trigger, logged with its vendor status code.

### 0.20 Corpus Reality, and the Variant Budget

**The evidence base is: full-year 2020, plus five full months of 2026.** Nothing further will be purchased beyond the 0.22 fixture window.

#### What 2020 is, and is not

2020 is a **structurally atypical year** — pandemic crash, circuit-breaker events, non-representative volatility — and MNQ was younger and materially less liquid. It is six years stale relative to 2026 microstructure.

**Therefore: 2020 is a mechanism-discovery corpus, never a calibration corpus.**

- **Permitted:** does the mechanism exist? Is the causal story visible in order flow? Does "name the loser" hold? Falsification — does it fail where theory says it should? Structural queue dynamics.
- **Forbidden:** fitting thresholds or parameters for 2026 trading; estimating expectancy, win rate, or drawdown for the evaluation; any claim about current tradability.

#### The 2026 months — roughly 105 regime-current trading days

**Phase 2 must first enumerate exactly which five months are present and whether they are contiguous**, because the split design depends on it:

- **If contiguous** (e.g. five consecutive months): use **walk-forward with purging and embargo** across the block, reserving the **final month** as a one-shot holdout touched exactly once.
- **If non-contiguous:** use the **earliest three months for development**, the **fourth for validation and policy selection**, and the **final month as a one-shot holdout**. Gaps between months are a feature — they test regime persistence more honestly than adjacent splits.

**In both designs the final month is touched exactly once, at the very end, after the strategy is completely frozen. There is no second corpus.** If it is spent, every subsequent number is in-sample and must be labelled as such.

#### The variant budget

Roughly 105 current-regime days supports meaningfully more testing than v13's 40 — but not unlimited testing.

- **A pre-declared number of final candidate strategies may reach the holdout month.** The number is fixed in config **before** development begins and is not revised upward. **It may be modestly larger than v13's, and Phase 2 must justify the number from the actual day count rather than inheriting it.**
- Every hypothesis variant, feature variant, arbitration policy, cooldown value, sizing parameter, and governor buffer tried is logged against a **cumulative trial counter** (9.2), reported in every result.
- **When the budget is exhausted, it is exhausted.** Stop and report honestly.

#### Two re-scoping obligations created by v14.0

1. **Cost re-scoping.** Mechanisms previously rejected because they could not clear a $199/month hurdle (0.8) must be **re-examined**, since that hurdle is gone during evaluation. Doing only this permissive direction would be a bias, so:
2. **Fidelity re-scoping.** Every mechanism must be re-checked against **what Rithmic can actually deliver live** (0.22). A mechanism depending on a Databento-only field is a research finding, not a strategy rule.

#### What is missing, stated plainly

No data from 2021–2025: no bear market, no rate-hiking cycle, no 2023–24 regime. **Cross-regime non-stationarity cannot be tested.** Every report carries this limitation rather than implying robustness that has not been demonstrated.

### 0.21 Implementation Language and the Performance Gate

**The parity rule (0.13) decides this before performance does.** A Python research stack with a compiled live engine is two implementations of the same logic — the exact failure mode 0.13 exists to prevent.

| Option | Description | Verdict |
|---|---|---|
| **A. Python everywhere** | One implementation; hot paths optimised with vectorisation, Numba, or Cython | **Start here** |
| **B. Compiled core with bindings** | Book builder, queue tracker, feature engine, decision function in a compiled language, exposed as one library imported identically by research and live | **Correct destination *if* measurement demands it** |
| **C. Python research + separate compiled live engine** | Two implementations | **Rejected — violates 0.13** |

**R\|Protocol strongly favours Option A.** Because it is a wire-line specification over WebSockets and Protocol Buffers rather than a compiled library, **it can be consumed natively from Python with no binding layer** — which is precisely why the user's choice of R\|Protocol over the compiled API is architecturally sound and should be preserved if at all possible.

**But there is a decision fork, and it is not ours to settle from documentation.** Rithmic's Depth-by-Order capability was announced for its compiled API; brokers describe R\|Protocol as offering the same functionality, and Rithmic states all three interfaces access the same platform. **If it emerges from the dev kit's `.proto` definitions that R\|Protocol does not expose order-by-order data and queue position, the live engine would be forced onto the compiled C++/.NET API — which drags the whole project toward Option B and complicates parity.** This is verification item **V1** in 0.22 and must be resolved **before any engine code is written**, because it determines the architecture rather than merely the language.

**The performance gate**, once the fork is resolved:

> If measured per-event processing time at the **peak message rates observed in the corpus** exceeds the latency budget allocated to the decision layer (0.14), port the hot path to a compiled core under Option B. Otherwise remain on Option A.

Weigh two facts honestly: **single-instrument MNQ front-month MBO is a modest workload** — one book, one instrument — where the realistic risk is *jitter* (GC pauses, interpreter overhead at burst peaks) rather than throughput; and **no edge in this project can live below Rithmic's own platform latency floor**, so optimising the decision layer far below it optimises the wrong component. If Option B is triggered, **Rust is recommended over C++** for a solo operator — memory safety eliminates a class of silent order-book corruption in a streaming parser, there is no GC, and deployment is a single static binary. **Correctness of the book builder outranks language preference; a subtly wrong book in a fast language is worse than a correct book in a slow one.**

### 0.22 Cross-Vendor Fidelity — The Central New Risk

**This section is mandatory reading before any engine work begins.** It replaces the single-vendor normalization concern of v12 with a harder problem, and it is the price paid for removing the $199 subscription.

#### The problem

Research runs on **Databento-normalized historical MBO**. Live runs on **Rithmic-normalized MBO**. Both are renderings of the same underlying CME MDP 3.0 feed, but they are produced by different vendors with different design choices. They will differ in at least: field names and message structure · action and event-type codes · order identifier representation and whether CME's own order IDs survive normalization · **event-boundary conventions** · timestamp origin and precision · treatment of implied orders and implied-matching status · **book depth limits** — Databento MBO is unlimited depth; whatever Rithmic delivers must be measured, not assumed · snapshot and recovery semantics · and **whether any conflation or throttling is applied under load**, which for an order-by-order stream would be fatal to fidelity.

**If these differences are not identified and absorbed at the adapter layer, the strategy will behave differently live than in research, silently, and the first evidence will be an unexplained loss.**

#### The mandatory overlap-window fixture

The only rigorous way to close this is a direct comparison of both vendors' rendering of the *same market minutes*:

1. **Capture a full live session from Rithmic** during Stage 0 — raw R\|Protocol messages, persisted unaltered.
2. **Purchase the identical window from Databento historical** — a single short window, on the order of a few dollars. **This is the one permitted data purchase (0.8).**
3. **Run both through their respective adapters** and assert the canonical event streams are identical: same events, same order, same book state at every boundary, same queue positions.
4. **Freeze all three artifacts** — both raw captures and the canonical output — as **golden cross-vendor fixtures** in the repository.
5. **Any change to either adapter, the canonical model, the book builder, or the queue tracker re-runs this test.** It joins the 0.13 parity test in the permanent suite.

> **⏰ Time-critical.** Databento's normalization changes on **2026-08-08**, and the change applies retroactively to their historical API. A window purchased **before** that date arrives in the same normalization as the existing corpus and can be compared to it directly. A window purchased **after** arrives in the new normalization and requires `adapter_databento_post` to be built first. **Neither is wrong — but the choice must be deliberate and recorded, not discovered.** If the fixture is bought after the cutover, the post-cutover adapter becomes a prerequisite rather than a future contingency.

#### Blocking verification items

These are resolved **before** engine architecture is fixed, and their answers are recorded in config. None can be settled from public documentation alone.

| # | Item | Why it blocks | Resolve via |
|---|---|---|---|
| **V1** | Does **R\|Protocol** expose order-by-order data and queue position (Depth by Order), or only the compiled API? | Determines the entire implementation architecture (0.21) | Request the dev kit; inspect the `.proto` definitions; confirm with Rithmic |
| **V2** | Does Rithmic **conflate or throttle** market data under load? | Conflation on an order-by-order stream breaks order-level features (0.19) | Rithmic technical support; empirical measurement in Stage 0 |
| **V3** | What is the **depth limit** of Rithmic's order-by-order stream? | Features depending on depth beyond the limit are untradeable | Dev kit and measurement |
| **V4** | Does **Earn2Trade permit automated order entry**, and does it permit a **custom application connecting to their Rithmic credentials**? | Determines whether Stage 2 exists at all | Written answer from Earn2Trade support |
| **V5** | What are Rithmic's **conformance requirements, timeline, and any fee**? | Gates all production access; unbounded lead time if unplanned | Rithmic, at dev-kit request |
| **V6** | Does the **Rithmic Test** environment carry real CME market data or exchange test-environment data? | Determines whether Stage 0a can validate features at all, or only protocol | Rithmic; empirical inspection |
| **V7** | **Funded-stage data fees** — Rithmic Live per-exchange monthly cost and LiveSim activation fee | Materially changes funded-stage economics (0.8) | Earn2Trade and Rithmic |

**On V6 specifically:** reports conflict on whether the test system carries live CME data or only the exchange's test feed, which is thin and synthetic. **Design Stage 0a to be useful either way** — protocol integration, order lifecycle, reconnect handling, and conformance readiness do not require realistic prices; feature validation does. **Do not plan on validating features in the sandbox until V6 is answered.**

#### The Live-Observability Constraint

A permanent addition to Phase 7: **every feature must be classified as live-observable or research-only.**

- **Live-observable:** computable from canonical events that the Rithmic adapter can actually produce.
- **Research-only:** depends on a Databento field, depth level, or precision that Rithmic does not deliver.

**Research-only features may inform understanding. They may not appear in any strategy rule.** A mechanism whose entire footprint is research-only is a genuine finding about how the market works, and an untradeable one — record it as such rather than quietly shipping it.

---

## 1. PROJECT OBJECTIVE

The objective is to discover and validate a robust systematic MNQ strategy grounded in market microstructure, then **pass the Earn2Trade Gauntlet Mini 50K evaluation and trade the resulting funded account**. Success is not a good backtest; it is a funded account earned by a strategy whose edge survives realistic passive fills, real latency, real costs, cross-vendor fidelity, and the firm's rule set.

Research always precedes trading. Every rule originates from a real market mechanism supported by theory and observable behaviour. Mechanisms are validated on historical MBO, expressed as causal streaming features, and subjected to rigorous statistical testing following López de Prado's principles — realistic cost modelling, walk-forward analysis, out-of-sample validation, robustness testing, and continuous falsification rather than confirmation.

**MBO is the data spine at both ends, but through two vendors.** Databento supplies the historical corpus; Rithmic supplies live data and order routing through a single R\|Protocol connection provided with the Earn2Trade subscription. The system is event-driven end to end: no timeframe, no candle, no bar close. The engine continuously reconstructs the order book and evaluates on every completed event. Under the passive execution doctrine, MBO does something no other data can — **it makes our own queue position observable** — and Rithmic's Depth-by-Order reports it directly in production, giving the research model a continuous live correctness check.

**The economics changed materially in v14.0.** Removing the live data subscription eliminated a fixed hurdle that previously demanded roughly 4.7 net index points every trading day before any profit. During the evaluation, data is covered. That reopens a class of thin-edge, low-frequency mechanisms previously rejected on cost grounds — and obliges an equally rigorous re-check of every mechanism against what Rithmic can actually deliver.

**The evaluation rules are part of the research, not a wrapper.** Sizing derives from distance to the trailing floor. A real-time governor enforces the daily limit and floor on unrealized P&L. The consistency rule shapes how profit accumulates. The strategy is flat and order-free well before the firm's deadline. All simulated from the first backtest onward.

**The evidence base is finite** — 2020 for mechanism discovery, five 2026 months for calibration and a single one-shot holdout. The framework enforces that constraint rather than pretending it away.

**Automation is not part of the research process.** It executes an already-validated strategy consistently and must never influence discovery, validation, or interpretation of the edge.

**Full pipeline (v14.0):**

```
Deep book study (Phase 1)
  → Corpus audit + adapters + reconstruction + queue-tracking validation + latency (Phase 2)
  → MBO research engine, incl. execution-quality tooling (Phase 3)
  → Prioritized research questions (Phase 4)
  → Hypothesis testing under passive fills and evaluation rules (Phase 5)
  → Operating conditions, window, occupancy, order-lifecycle policy (Phase 6)
  → Causal streaming features + live-observability classification (Phase 7)
  → Strategy build: entries, invalidation, governor, sizing, order state machine (Phase 8)
  → Rigorous backtesting + Evaluation Monte Carlo (Phase 9)
  → Live-parity replay validation (Phase 10)
  → Deployment (Phase 11): Stage 0a sandbox → 0b conformance → 0c paper → Stage 1 evaluation → Stage 2 funded
```

---

## 2. PHASE 1 — DEEP BOOK STUDY PROTOCOL

Not skimming, and not summarization. A full, careful, sequential read — the way a serious researcher builds understanding over time, one chapter feeding into the next, arriving at genuine *understanding of the market* rather than a compressed list of bullet points. **The quality of every later phase is capped by this one.**

**Step 0 — Check for existing work.** If a hypothesis framework document exists, read it in full first and treat it as the live state of this phase, not a reference to summarize. Continue building on it in place; preserve its structure — that structure is real synthesis work.

**Step 0.1 — Check exclusions** against 0.12 before investing effort.

**Step 0.2 — Re-scope prior conclusions, in both directions.** Hypotheses previously narrowed because they could not be expressed in OHLCV return to the register. Hypotheses **rejected on fixed-cost grounds must be re-examined**, since that hurdle largely disappeared (0.8, 0.20). And every surviving hypothesis must be re-checked against the current constraint set: **live observability under Rithmic (0.22)**, passive fills (0.7), the drawdown budget and governor (0.2, 0.3), the consistency rule (0.1), the window (0.6), single-slot (0.16), latency (0.14), and corpus limits (0.20). **Doing only the permissive direction is a bias.**

### The reading standard

- **Read in order, cover to cover.** Mechanisms are explained incrementally; the chapter that makes one usable is often three chapters after the one introducing it.
- **Skip nothing that describes a mechanism, participant, incentive, or structural detail** — footnotes and asides included.
- **Read for causation, not description.** Be able to say *why it must be true given how markets are built*, in your own words. If you cannot, re-read.
- **Predict before you confirm.** Write down what the data should look like if the mechanism is real and if it is not, **before** looking. Pre-registration is the main defence against spending irreplaceable evidence on fishing.
- **No partial reads feed the hypothesis register.** Hypotheses from a half-read book stay provisional and are not eligible for Phase 5.

### Procedure

1. **Locate every book.** Record reading order and position in a persistent progress file so a session ending mid-book resumes exactly where it stopped.
2. **Process chapter by chapter, in order, cover to cover.**
3. **Write a chapter note before moving on:** the mechanism(s); **why it should exist**, in your own words; participants and motivations; the expected observable behaviour as a **falsifiable prediction about MBO specifically** — which record types, which timing, which asymmetries, **and what it implies for queue behaviour and passive fill quality**; conditions under which it holds or breaks; **what this chapter changed**, with a before/after confidence delta; and **what it left unresolved**.
4. **Update the cross-reference knowledge map immediately.** Does it reinforce, refine, or **contradict** something earlier? Log contradictions rather than silently picking a side — they are the most productive source of real research questions, usually resolved by a missing conditioning variable. Does combining it with an earlier chapter suggest a hypothesis neither implies alone? Tag those cross-synthesis hypotheses; they are the highest-value output of this phase.
5. **Maintain a mechanism ledger** — every distinct mechanism, with canonical name, plain-language explanation, identified loser, sources, confidence, MBO observability, **live observability status (0.22)**, and status.
6. **Maintain a concept glossary.** Terms used precisely by one author and loosely by another are a common source of false contradiction.
7. **Update the hypothesis document incrementally as ideas occur.** Finalize only when all books are read.
8. **Re-read triggers:** a later chapter contradicts it; a hypothesis from it is entering Phase 5; a Phase 5 result conflicts with its prediction; or the note cannot answer a question that has arisen.

### Phase 1 output, per hypothesis

Name · mechanism stated specifically · why it should exist · participants and the identified loser · falsifiable pre-registered prediction · required MBO fields · how MBO validates it · **speed class and signature duration** · **expected holding time versus the window** · **expected signal frequency and clustering** · **whether it is expressible as a passive entry and what queue position it would require** · **provisional live-observability assessment (0.22)** · **risk profile against a $2,000 trailing floor and $1,100 daily limit** · first-pass real-time computation sketch · grounding chapters and cross-synthesis · status/confidence and any conflict with competing hypotheses.

---

## 3. PHASE 2 — CORPUS AUDIT, ADAPTERS, RECONSTRUCTION, QUEUE TRACKING, LATENCY

**Corpus inventory — the outer bound of every claim.** State precisely what exists: exact date ranges for 2020 and **each of the five 2026 months**; **whether the 2026 months are contiguous**; contract months; session coverage; record counts; message-type distribution; gaps; unusable periods. Every subsequent result cites this inventory.

**Declare the split and the budget now.** Apply the contiguous or non-contiguous design from 0.20, **physically separate the holdout month**, and record the variant budget in config — **justified from the actual day count**, not inherited.

**Adapters (0.18).** Implement `adapter_databento_pre` and route all corpus reads through it. Specify the canonical event model. Sketch `adapter_rithmic` against the dev kit's `.proto` definitions as soon as V1 is resolved.

**Book reconstruction validation (0.15).** Build from canonical events; report match rates against independent products where available, invariant violations by class, and a documented explanation for each mismatch class. **The pipeline does not proceed to Phase 3 until reconstruction is demonstrably correct.**

**Queue-tracking validation (0.7).** Verify the tracker against reconstructed reality: place virtual orders, follow them through cancels and trades, confirm the position estimate matches what the message stream implies. **Report both cancel-provenance bounds.** As blocking as book reconstruction, because every passive-execution result depends on it.

**Event-structure measurement.** Records per event and event durations.

**Latency budget measurement (0.14)**, including the Rithmic order leg where measurable. Where the VPS or Rithmic connection does not yet exist, state the assumption, measure what can be measured, and flag the rest as blocking Phase 11 but not Phases 3–9.

**Session-calendar audit (0.6):** exchange calendar including holiday early closes; confirm HFT derives from the actual close.

**Open the V1–V7 verification log (0.22)** and record status. **V1 is answered before engine architecture is fixed.**

**Data capability table:**

| Hypothesis | Instances 2020 | Instances 2026 dev months | Passive entry feasible? | Live-observable under Rithmic? | Speed class vs. latency | Holding time vs. window | Risk vs. $2,000 floor |
|---|---|---|---|---|---|---|---|

---

## 4. PHASE 3 — MBO RESEARCH ENGINE

Use MBO strictly to investigate market truth (0.10) — never to generate trading rules directly at this stage. Every tool built here becomes part of the shared library the live engine imports (0.13), written to production standards, consuming canonical events only.

**Order flow:** aggressive buying and selling, signed volume, order-flow imbalance, trade-through behaviour, aggressor classification.

**Order lifecycle:** arrival, modification, and cancellation rates; order lifetimes; **queue-position dynamics**; cancel-to-trade ratios; fleeting-order behaviour. *Inaccessible from aggregated data — the core justification for MBO, and the foundation of execution modelling.*

**Liquidity:** depletion, replenishment rate and latency, absorption, price response to absorption, depth resilience.

**Market behaviour:** continuation, reversal, temporary and permanent impact, impact decay profiles.

**Regime:** trend, mean-reversion, volatility, and liquidity regimes.

**Execution quality (first-class):** queue-position simulator; fill-probability estimation conditional on queue position and book state; **post-fill markout computation at multiple horizons**; repricing cost measurement; partial-fill and non-fill accounting; missed-opportunity distribution.

---

## 5. PHASE 4 — PRIORITIZE THE RESEARCH QUESTIONS

Answer these first, in order. Several are blocking, and answering them early conserves irreplaceable corpus.

1. **Is the reconstructed order book provably correct, and is queue-position tracking validated?** *(Blocking.)*
2. **Is V1 resolved — does R\|Protocol expose order-by-order data and queue position?** *(Blocking for architecture, 0.21/0.22.)*
3. **What is the real end-to-end latency including the Rithmic order path, and which mechanisms does it eliminate outright?** *(Blocking — retires whole hypothesis families before any statistics are run.)*
4. **Do candidate mechanisms survive realistic passive fills — specifically, are post-fill markouts positive?** *(Blocking. A negative markout means the fills are adversely selected and the apparent edge is an artifact.)*
5. **Can any candidate produce $3,000 without ever risking a $2,000 floor breach or an $1,100 daily breach, spread across enough days to satisfy the 30% consistency rule?** *(Blocking at project level — this is the actual objective function.)*
6. **Which previously cost-rejected mechanisms become viable now that the fixed-cost hurdle is gone?** *(0.20 re-scoping.)*
7. **Do holding times fit inside the trading window, and what does truncation at 15:00 CT cost?**
8. Does temporary versus permanent price impact exist and is it measurable on MNQ intraday?
9. Can order-flow persistence predict continuation?
10. Can absorption/exhaustion predict reversal?
11. Can order-lifecycle behaviour distinguish informed from uninformed flow?
12. Can regimes be reliably identified, and do independent estimators agree?

**If an existing hypothesis framework flags its own decisive open questions, those take priority.**

---

## 6. PHASE 5 — HYPOTHESIS TESTING PROCEDURE

**Step 1 — Define mathematically**, computably from a forward-only canonical event stream.

**Step 2 — Find historical examples.** Existence and falsification may use 2020; **anything calibrating a 2026 decision uses the development months only.** Never the reserved holdout.

**Step 3 — Measure outcomes** across horizons appropriate to the speed class: mean, median, win rate, distribution shape, drawdown, maximum adverse and favourable excursion, **holding time**, **and post-fill markouts**.

**Step 4 — Compare against baseline:** random periods and similar-volatility periods without the event.

**Step 5 — Falsification, not confirmation.** Search actively for where it fails. Check the Phase 1 pre-registered prediction: did the data match what was predicted *before* looking, or only what was noticed after?

**Step 6 — Classify:** VALIDATED / CONDITIONALLY VALID / WEAK / REJECTED.

**Step 7 — Thesis-invalidation function** (0.4), with cadence, on complete canonical events.

**Step 8 — Passive-execution realizability** (0.7): fill probability, queue position required, partial and missed fills, repricing cost, **post-fill markouts under both cancel-provenance bounds**. A mechanism that works only with assumed market-order fills is not validated.

**Step 9 — Live-observability check** (0.22): is every input available through the Rithmic adapter? If not, the hypothesis is research-only and cannot become a strategy rule.

**Step 10 — Single-slot realizability** (0.16), including working-order occupancy and blocked-signal expectancy.

**Step 11 — Window realizability** (0.6): holding-time distribution, implied LET, truncation cost, expectancy by entry-time bucket.

**Step 12 — Evaluation-rule realizability** (0.1–0.3): worst observed drawdown against $2,000, worst day against $1,100, governor proximity, and whether the daily profit profile can satisfy the consistency rule.

### Methodology requirements

- **Objective-function-first.** Before deep work, ask whether this mechanism could plausibly produce $3,000 across enough days without breaching. If not, stop now.
- **Latency-decay first.** Produce the edge-decay curve early. A mechanism gone by 250 ms is not a candidate.
- **Measure from the decision point, counting what you would miss.**
- **Correct for multiple testing.** Track cumulative trials against the variant budget and report in every result.
- **Use the effective, not raw, sample size.**
- **Evaluate tails, not just averages.**
- **Evaluate realizable paths, not averaged profiles.**
- **Choose horizons deliberately** — very short horizons are contaminated by microstructure noise.
- **Check estimator agreement.** Independent estimators of the same regime that disagree signal a framework problem, not noise.

---

## 7. PHASE 6 — FIND THE CONDITIONS

Never stop at "this pattern works." Find *when* it works.

Analyse against volatility, trend, range conditions, time of day, liquidity regime, book-depth state, message-rate regime, **and queue-depth state at the intended entry price**.

- **Bad:** "Absorption predicts reversal."
- **Good:** "Absorption predicts reversal only when volatility is elevated, price is extended, aggressive selling is decelerating, replenishment latency at the bid is falling, the market is in a mean-reversion regime, the resting queue at our intended entry is thin enough to reach a fillable position within the signal's lifetime, and the signal occurs between 09:15 and 13:30 CT where median holding time fits comfortably inside the window."

**Also determined here, on evidence:** SOB, LET, cooldown, episode definition, arbitration policy, the order-lifecycle policy (0.7.2), sizing fractions `k_dd` and `k_day`, the governor buffer, the consistency day-stop threshold, and whether a self-imposed daily stop improves pass probability.

---

## 8. PHASE 7 — CAUSAL STREAMING FEATURES AND LIVE-OBSERVABILITY CLASSIFICATION

Research code sees a whole file; production sees one event at a time, forever forward.

Per validated mechanism, document: **original mechanism and evidence** · **streaming definition** as an incremental update given one complete canonical event, with bounded forward-only windows and a stated warm-up · **warm-up requirement**, and that the engine does not trade before it · **information-availability proof** — no forward reference, no session-wide statistic, no full-array operation, no dependence on mid-event partial state · **computational budget**, measured per event **at peak rates**, feeding the gate in 0.21 · **expected behaviour and failure conditions** · **window tagging** · **observable invalidation** · **degradation behaviour** on gaps, clears, disconnects, and integrity violations — default: mark stale, refuse to trade.

**Queue-state features are specified here** — position in queue, expected time-to-fill, cancel-pressure ahead — since under 0.7 they are decision inputs, not diagnostics. **Where Rithmic reports queue position directly, specify how the engine reconciles its computed value against the vendor's, and what it does on disagreement.**

**The live-observability classification (0.22) is mandatory and blocking.** Every feature is tagged **live-observable** or **research-only**. Research-only features may inform understanding; **they may not appear in any strategy rule.**

**Every feature is implemented once, in the shared library, used identically by research and production (0.13).**

---

## 9. PHASE 8 — STRATEGY BUILD

- **Entries:** the hypothesis-derived order-flow fingerprint (0.5), gated to SOB–LET (0.6), evaluated on complete canonical events, accepted only when the state machine is `FLAT` and past cooldown (0.16), **placed as limit orders per the order-lifecycle policy (0.7.2)**, and **composed exclusively of live-observable features (0.22)**.
- **Sizing:** from the structural stop under `RISK_CAP(t)` (0.2), guaranteeing the stop sits nearer than `P_gov` (0.3). Failing either test, the trade is skipped.
- **Exits:** the invalidation function (0.4), the governor (0.3), the hard flat (0.6), kill switches (0.17), and the consistency day-stop (0.1). **All risk exits are aggressive orders** (0.7.3). No fixed stop or take-profit distance.
- **Order state machine** (0.16) covering working orders, partial fills, cancels, repricing, with platform reconciliation, restart adoption, idempotent IDs, and full audit logging.
- **Resting catastrophic protective order** at Rithmic, **server-side so it survives client disconnection** (0.17, 0.19).
- **Working-order hygiene:** every resting order carries a maximum lifetime and is unconditionally cancelled at HFT.
- Every rule traceable to a specific Phase 1–7 finding. Nothing added because "it usually helps."

---

## 10. PHASE 9 — RIGOROUS BACKTESTING AND EVALUATION SIMULATION

**9.1 — The backtest is a statistical experiment, not a demo.** The default assumption is that the strategy does *not* work.

**9.2 — Correct for multiple testing.** Log every variant tried. Report cumulative trial count against the variant budget in every result.

**9.3 — Test across regimes.** Where the corpus cannot span enough, state the limitation rather than substituting an aggregate number.

**9.4 — Trades are not independent observations.** Block-aware or clustering-aware evaluation; raw trade count is not effective sample size.

**9.5 — Development/holdout separation is absolute.** The reserved month is touched once, at the end, after the strategy is frozen.

**9.6 — Time-series-safe validation** with purging and embargo; never random splits.

**9.7 — Theory before statistics.** Undirected mining is disallowed — MBO will supply unlimited spurious patterns to anyone willing to look.

**9.8 — Costs are part of the result**, not an adjustment. Net of commission, fees, spread, slippage, **and realistic passive-fill outcomes**.

**9.9 — Every accepted edge maps to a named mechanism.**

**9.10 — Judge on more than return.** Drawdown depth and duration, turnover, parameter sensitivity, comparison against a randomized baseline.

**9.11 — Falsification at the strategy level.**

**9.12 — Research is continuous.** Live results outside the expected distribution send you back to research, not to a parameter dial.

**9.13 — Execution realism under the passive doctrine.** Fills simulated against the reconstructed book with tracked queue position at the latency-adjusted moment, with partial fills, non-fills, repricing costs, and cancel latency. **Reported under both cancel-provenance bounds and, from Stage 0c onward, under the observed simulator model as well.**

**9.14 — Latency sensitivity is a pass/fail gate**: median, p95, 2× p95.

**9.15 — Single-slot sequential simulation is the only valid performance basis**, including working-order state. Event-study numbers are diagnostics, with the diagnostic-versus-realizable gap reported.

**9.16 — Trading-window realism**, including early closes, DST, working-order cancellation, and separately reported truncation cost.

**9.17 — Full evaluation-rule simulation.** Every backtest runs the GAU50 rule set day by day: trailing floor on closing balance, real-time breach detection on unrealized P&L, the governor, the ladder, approved times, and the consistency rule. **A run that breaches at any point is a failed evaluation, reported as such — not as a drawdown statistic.**

**9.18 — The Evaluation Monte Carlo** (0.8). Pass probability, expected days to pass, failure-mode breakdown, reset distribution, Expected Cost-to-Funded. **This, not the equity curve, is the headline result of the project.**

**9.19 — Provenance stamping.** Every result carries corpus inventory, adapter versions, **fill model used**, **live-observability status of every feature involved**, holdout status, and cumulative trial count. A result without provenance is not a finding.

**Only once a strategy passes 9.1–9.19 does it proceed to Phase 10.**

---

## 11. PHASE 10 — LIVE-PARITY REPLAY VALIDATION

1. **Produce the complete production engine** — adapters, canonical model, book builder, queue tracker, feature library, decision function, order state machine, governor, sizing, window controller, kill switches, degradation handling — as one shared implementation (0.13).
2. **Run it in replay mode** over the corpus, forward-only, through the same interface it will use live.
3. **Trade-for-trade reconciliation.** Identical trade count; identical entry and exit timestamps and directions; identical exit *reasons*; per-trade P&L within tolerance; identical sizing decisions **including trades skipped by the governor**; **identical working-order lifecycles** — placements, repricings, cancels, partial fills; **identical blocked-signal logs**. Any discrepancy is investigated to root cause — never averaged away.
4. **Cross-vendor fidelity** (0.22): the overlap-window golden fixture passes, or is scheduled with an explicit blocking dependency on Stage 0.
5. **Deterministic reproducibility.** Two runs produce byte-identical output.
6. **Stress and degradation replay:** injected gaps, duplicates, out-of-order records, disconnects, snapshot re-syncs, clears, feed staleness, **simulated server-side liquidation**, halts, early closes, DST transitions, roll days, and the corpus's highest-volatility periods. In every case: handle correctly or refuse to trade.
7. **Peak-load performance** at the corpus's highest message rates — the measurement that settles 0.21.
8. **Decision gate.** Proceed only if replay matches, fidelity is proven or scheduled, the engine is deterministic, degradation handling is correct, and the Evaluation Monte Carlo shows an acceptable pass probability.

---

## 12. PHASE 11 — LIVE ARCHITECTURE AND DEPLOYMENT

### 12.0 Architecture

```
Rithmic  (R|Protocol API — WebSockets + Protocol Buffers, one session)
   ├── live MBO / Depth by Order  ──►  adapter_rithmic  ──►  CANONICAL EVENTS
   └── order routing  ◄──────────────────────────────────────────┐
                                                                  │
Engine on a US-hosted VPS near Rithmic's gateway                  │
   ├── book builder + queue tracker      (0.15 / 0.7)             │
   ├── feature library                    (Phase 7)               │
   ├── decision function                  (Phase 8)               │
   ├── order lifecycle state machine      (0.7.2 / 0.16)  ────────┘
   ├── sizing under drawdown budget       (0.2)
   ├── real-time equity governor          (0.3)
   ├── window controller (SOB/LET/HFT)    (0.6)
   ├── evaluation-rule monitor            (0.1)
   ├── session-contract monitor           (0.19)
   └── kill switches                      (0.17)
        ↓
Earn2Trade account on Rithmic — evaluation (simulated) → funded
        ↓
Monitoring & alerting → operator in Kigali (supervision, not decision-making)
```

**One vendor, one connection, for both data and execution.** The split-feed reconciliation problem of the previous architecture is gone. What replaces it is the research-versus-live vendor difference, closed at the adapter layer and proven by 0.22.

> **⚠ Blocking prerequisites before any money is spent** — record all answers in config:
> - **V4:** written confirmation from Earn2Trade that automated order entry is permitted, and that a custom application may connect to their Rithmic credentials. Public sources conflict: their prohibited-conduct list bans copy trading and bans using software or AI *to manipulate the environment or gain unfair advantage*, which does not read as a blanket ban on systematic execution; some reviews state automation is prohibited outright; and commercial bridges market automated execution into Earn2Trade accounts. **These cannot all be right.** **If automation is not permitted the project is not blocked — Stage 2 is removed, manual execution becomes permanent, and the edge-decay curve determines which mechanisms survive human speed.**
> - **V5:** Rithmic conformance requirements, timeline, and fees. **Conformance certification is required before connecting to any production system or FCM ID.** This is a real gate with real lead time and must be scheduled, not discovered.
> - **V1:** R\|Protocol Depth-by-Order availability — determines the implementation architecture (0.21).

### 12.1 Stage 0a — Sandbox integration *(zero cost)*

Rithmic offers a free trial and a **test environment that requires no conformance to connect** — the correct place to begin.

- Request the dev kit; **resolve V1, V2, V3, V6 from the `.proto` definitions and direct questions.**
- Build and exercise: connection lifecycle, heartbeats, reconnect with backoff, subscription confirmation, snapshot request and application, order placement, modification, cancellation, partial fills, rejections, and the no-data watchdog.
- Build `adapter_rithmic` and validate it structurally against the canonical model.
- **Do not plan to validate features here until V6 is answered.** If the test environment carries exchange test data rather than real market data, prices are thin and synthetic — adequate for protocol correctness, useless for feature parity.
- Exit criterion: the engine runs a full simulated session end to end without protocol errors, and is judged ready for conformance submission.

### 12.2 Stage 0b — Conformance *(gate)*

Submit the application for Rithmic conformance review. **Basic functionality and stability must be complete before requesting it.** Treat a failure as normal and expected — it means refinement, not a bad application. **No production or FCM connection is possible until this passes**, so it sits on the critical path and must be started early.

### 12.3 Stage 0c — Paper trading on live data *(subscription starts)*

Purchase the Earn2Trade subscription only after Phase 10, Stage 0a, and Stage 0b are complete, and after the activation gates in 0.8. **Confirm at checkout that the purchase date qualifies for the removed minimum-trading-day rule**, and record the actual price and promotional terms.

Earn2Trade provisions **two accounts on the same Rithmic credentials — the evaluation account and a separate practice SIM account** (identifiable by "sim" in the account ID). **Only evaluation-account trades count.** This is the framework's paper-trading environment, and it removes the need for a separate paid demo.

- Run the engine in **signal-only mode** first, executing nothing, across multiple regimes. Log every canonical event boundary, signal, blocked signal, would-be order, and would-be fill.
- **Capture a full live session raw and execute the overlap-window fixture (0.22).** This is the moment the cross-vendor fidelity question is finally answered with evidence.
- **Compare live-generated features against replay-generated features for the same timestamps** — catching bugs that only appear against a live feed: warm-up, reconnects, clock drift, snapshot boundaries, event assembly under load.
- **Characterise the platform's fill simulator (0.7.4)** on the SIM account and re-run Phase 9 under the observed model.
- **Exercise the session contract deliberately (0.19)** — force disconnects, stale feeds, and watchdog trips rather than waiting for them.
- Verify the full lifecycle on the SIM account: passive entry, partial fills, repricing, cancels, server-side protective stop, mechanism-driven management, governor exit, hard flat with working-order cancellation, restart adoption, and behaviour in high volatility.

### 12.4 Stage 1 — The evaluation

Execution mode is whatever V4 permits: fully automated, or engine-signals-with-manual-execution. **If manual, the written checklist must cover order type, size, initial stop, governor level, what to do if the platform is slow at signal time, and how the operator guarantees flat and order-free by 15:00 CT — including who acts if the operator is unavailable.**

Track every trade against the backtest's expected distribution, and track evaluation state — floor, distance-to-floor, daily P&L, consistency ratio — continuously. **A breach is a research event, not just a lost subscription.** Before purchasing a reset, determine whether the failure mode was predicted by the Evaluation Monte Carlo. **If it was not, the model is wrong and the answer is research, not another attempt.**

### 12.5 Stage 2 — Funded

- Choose **LiveSim** (EOD drawdown, simulated fills) or **Live** (continuous trailing drawdown on open equity, real fills). **Materially different risk regimes; the choice must come from simulation, not preference.** Continuous trailing on open equity is strictly harsher, and real fills replace simulator fills — exactly the risk 0.7.4 exists to quantify. Live is irreversible.
- **Funded-stage data fees apply (0.8, V7).** Recompute the cost model before choosing.
- The daily loss limit and approved times persist; the consistency rule does not. **The account is terminated if not traded at least once every five consecutive trading days** — build the availability requirement into the operating routine, including planned absences.
- **Monthly review is permanent:** realized results against expected distribution, ongoing fixed costs against the 80% share, and **fill-quality drift** — the leading indicator that simulator-era performance is not surviving real fills.
- **Vendor-change watch is permanent** for both vendors. Any announced change goes through the adapter and fidelity test **before** its effective date.

---

## 13. SESSION-START PROTOCOL

1. **Navigate the root folder and all subfolders.** Inventory everything — data, books, reading progress, chapter notes, knowledge map, mechanism ledger, hypotheses, validation results, backtests, adapters, engine code.
2. **Re-read this framework in full.** It is the source of truth, not a remembered summary.
3. **Determine the current phase** from what exists, and continue from there.
4. **Re-scope prior conclusions** against the current constraint set (Phase 1, Step 0.2) if not already logged as done — **in both directions**, including the cost re-scoping opened by v14.0.
5. **Report status of:** the **V1–V7 verification log (0.22)**, the overlap-window fixture, the variant budget and cumulative trial count, and the holdout status.
6. If something required is genuinely missing, say exactly what and why the phase cannot proceed — but **look first; ask only if truly absent.**

**Needed once, in config (Appendix A):** V1–V7 answers · actual Earn2Trade subscription and reset prices · SOB / LET / governor buffer / sizing fractions · commission and fee schedule · VPS cost and region · measured latency distribution · exchange session calendar · corpus inventory, split design, variant budget.

---

## 14. EARN2TRADE REFERENCE — GAUNTLET MINI 50K

*Compiled from Earn2Trade's help centre and current rule summaries as of 2026-07-28. **Rules change; verify at checkout and in the help centre**, and treat any conflict between this section and Earn2Trade's own documentation as resolved in their favour.*

### 14.1 Evaluation parameters

| | GAU50 | GAU100 | GAU150 | GAU200 |
|---|---|---|---|---|
| Starting capital | $50,000 | $100,000 | $150,000 | $200,000 |
| Profit goal | **$3,000** | $6,000 | $9,000 | $11,000 |
| EOD drawdown (trailing) | **$2,000** | $3,500 | $4,500 | $6,000 |
| Daily loss limit | **$1,100** | $2,200 | $3,300 | $4,400 |
| Max contracts (ladder) | **6** | 12 | 15 | 16 |

Micros count **10-to-1**. Gauntlet Mini has **no growth plan** — funded size matches evaluation size — and **resets must be purchased**.

### 14.2 Mechanics

- **Trading day 17:00 → 17:00 CT.**
- **EOD drawdown:** floor trails up on end-of-day closing balance, stops at starting capital. **Breaches evaluated in real time**, including on open positions.
- **Daily loss limit:** from session-opening balance, **including unrealized P&L and commissions**.
- **Ladder:** exceeding locks the account for the day; does not fail the evaluation.
- **Approved times:** opens 17:00 CT; **all positions and working orders closed by 15:50 CT.** No overnight.
- **Consistency:** no single day ≥30% of total P&L, evaluation only.
- **Minimum trading days: removed for evaluations purchased on or after 2026-07-06.** Note the interaction in 0.1.
- **Prohibited conduct:** copy trading; exploiting platform errors; spoofing; unrealistic contract volume in a day; coordinating accounts; **using software or AI to manipulate the environment or gain unfair advantage**; trading inconsistent with real futures practice; bypassing geographic or technical restrictions. **See V4 — this list does not clearly resolve the automation question.**
- **Instruments:** CME group futures only.
- **Liquidity caution:** open equity is computed from bid/ask, so wide spreads move unrealized P&L with no trade — directly relevant to the governor buffer (0.3).

### 14.3 Platforms, data, and account provisioning

- **Free during evaluation:** NinjaTrader, Tradovate, TradingView, Finamark, R\|Trader and R\|Trader Pro. Third-party software supported with the trader's own licence: Bookmap, Jigsaw, ATAS, Quantower, MultiCharts, Sierra Chart.
- **Rithmic is the data feed.** Setup: verify email → receive Rithmic data-feed credentials → accept Rithmic exchange agreements → connect. **Two accounts appear: the evaluation account and a practice SIM account** (marked "sim"). **Only evaluation-account trades count** — and the SIM account is the framework's Stage 0c paper environment.
- **Data fees are covered during the evaluation for non-professional traders.** Reported funded-stage costs: **~$140/month per exchange on Rithmic Live**, ~$156 on NinjaTrader Live, and a **one-time $139 activation fee** on LiveSim with non-professional CME status, deducted from the first withdrawal. **Verify all three (V7).**

### 14.4 Funded stage

80/20 split. **LiveSim** — EOD drawdown, simulated, withdrawals capped at $4,000, transitions to Live at $5,000 profit. **Live** — continuous trailing drawdown on open equity, irreversible. Daily loss limit and approved times persist; consistency rule does not. **Trade at least once every five consecutive trading days or the account is terminated.** Daily loss limits may be removable once the floor reaches starting balance. Withdrawals weekly.

### 14.5 Current promotion (verify before relying on it)

Minimum-trading-day removal applies to evaluations **purchased on or after 2026-07-06**. Code **FLEX50**: 50% off subscriptions for the first 180 days including purchase date, with discounted resets over the same period — **GAU50 resets $75**. Valid through **2026-08-02 (EOD CT)**. Subscriptions auto-renew every 30 days until pass or cancellation. All evaluations use a virtual account.

---

## 15. RITHMIC REFERENCE

*Compiled 2026-07-28. Items marked **V*n*** are unresolved and must be answered directly (0.22).*

### 15.1 The API suite

Rithmic offers three programmatic interfaces to the same R\|Trade Execution Platform, differing in language support, latency profile, and infrastructure requirements:

| Interface | Form | Notes |
|---|---|---|
| **R\|API+** | Compiled libraries, C++ and .NET | .NET is Windows-only; C++ runs on Windows, macOS, Linux. **Depth by Order was introduced here** |
| **R\|Protocol API** | Wire-line spec, **WebSockets + Google Protocol Buffers** | **Language- and OS-agnostic**; built for web, mobile, and cloud-deployed algorithmic systems. Typical latency reported **under 1 ms**, on par with the compiled API. **This is the project's chosen interface** |
| **R\|Diamond API** | Ultra-low latency, Linux only | Requires colocation; direct connection to exchange-facing gateways |

All three provide a normalized view of market data, reference data, order management, and execution reports across supported exchanges, with **microsecond timestamps** for platform market-data receipt and order submission and exchange-published timestamps from milliseconds to nanoseconds.

### 15.2 Market data

- **Rithmic supplies Market By Order (MBO) data for CME futures** — individual orders rather than aggregated levels — alongside top-of-book and full market depth.
- **Depth by Order™** was introduced in R\|API+ v10 specifically to expose **position in the order queue** for instruments on exchanges publishing order priority, which CME does through its MBO messages, plus information on the implied book. **Whether R\|Protocol exposes the same messages is V1** — brokers describe R\|Protocol as offering the same functionality, and Rithmic states all interfaces reach the same platform, but this must be confirmed from the `.proto` definitions before architecture is fixed.
- **Conflation/throttling status is V2**; **depth limit is V3.** Both must be measured, not assumed.
- Historical tick data is available through the API suite back to December 2011 — **not an MBO corpus and not a substitute for the Databento history**, but potentially useful for reference checks.

### 15.3 Development path and the conformance gate

1. **Request a dev kit**, specifying which interfaces are needed.
2. **Develop against Rithmic Test — no conformance required to connect.** *(Whether this environment carries real CME data or exchange test data is **V6**.)*
3. **Submit for conformance review.** Basic functionality and stability must be complete first. **Conformance is required to connect to production systems and any FCM ID**, so it gates all Earn2Trade access.
4. **After conformance passes**, work with the FCM or broker for credentials and fees.

Rithmic also offers a **free trial** (commonly cited as 14 days, with a separate 30-day paper environment tied to a live user ID; **durations and eligibility are V5/V6** — Rithmic's own FAQ addresses whether a second trial is possible, implying limits). Non-professional status must be selected during registration to avoid professional data charges.

### 15.4 Platform behaviours the engine must respect

- **Server-side risk management with auto-liquidation** — the platform can flatten positions independently; the engine must detect and stand down (0.19).
- **Server-side trailing stops, brackets, and OCOs** that remain active if the client disconnects — used for the catastrophic protective order only, never for strategy exits.
- **Order storage server-side**, so orders persist independently of client connectivity.
- **Colocation** available adjacent to Rithmic's exchange-facing gateways for latency-sensitive automated systems.

---

## 16. DATABENTO REFERENCE — HISTORICAL ONLY

*Databento's role is now limited to the owned corpus plus the single overlap-window fixture of 0.22. No live subscription exists or will be purchased.*

### 16.1 Corpus

Local DBN MBO files: **full-year 2020 plus five full months of 2026**, produced under the **pre-2026-08-08 normalization**. Frozen and non-renewable (0.20).

### 16.2 The 2026-08-08 normalization change — now narrowly scoped

The change applies to Databento's live feed and **retroactively to their historical API**. Because there is no live Databento dependency, its impact is now limited to **future historical purchases**:

- **End-of-event semantics.** Records publish per packet rather than buffered until event completion, and event end is marked by a **separate record carrying the terminal flag with a "none" action** and no price, size, or order ID. Any book builder treating the terminal-flagged record as the last book update will break.
- **Price limits enter the statistics schema; implied-matching status enters the status schema** — additive enum values, the reason 0.18 requires open-set tolerance.
- Also: per-leg instrument definitions and a new FX-spot instrument class.

**The one consequence that still matters:** the overlap-window fixture (0.22). **Purchased before 2026-08-08**, it arrives in the same normalization as the corpus and needs only `adapter_databento_pre`. **Purchased after**, it arrives in the new normalization and makes `adapter_databento_post` a prerequisite. Either path is acceptable; **the choice must be deliberate and recorded.**

### 16.3 If more history is ever purchased

Any future Databento purchase after the cutover requires `adapter_databento_post`, and the resulting data must be conformance-tested against the existing corpus before being mixed with it. Contiguous 2021–2025 history would materially improve the project's statistical position (0.20) — recorded as information, not as a requirement.

---

## APPENDIX A — REQUIRED PROJECT CONFIG FILE

```yaml
verification_log:                   # 0.22 — BLOCKING; none resolvable from public docs
  V1_rprotocol_depth_by_order:      # exposes order-by-order + queue position?
  V1_answer_source:
  V1_answer_date:
  V2_conflation_or_throttling:      # any conflation on the MBO stream?
  V3_depth_limit:
  V4_e2t_automation_permitted:      # written answer from Earn2Trade
  V4_e2t_custom_app_permitted:
  V5_conformance_requirements:
  V5_conformance_timeline:
  V5_conformance_fee:
  V6_rithmic_test_data_realism:     # real CME data or exchange test data?
  V7_funded_stage_data_fees:

prop_firm:                          # 0.1 / Section 14
  firm: Earn2Trade
  program: Gauntlet Mini
  account: GAU50
  starting_capital_usd: 50000
  profit_goal_usd: 3000
  eod_trailing_drawdown_usd: 2000
  daily_loss_limit_usd: 1100
  max_contracts_standard: 6
  micro_ratio: 10
  consistency_max_day_share: 0.30
  firm_flat_deadline_ct: "15:50"    # positions AND working orders
  trading_day_start_ct: "17:00"
  minimum_trading_days: 0           # confirm at checkout
  purchase_date:
  subscription_price_usd:
  reset_price_usd: 75
  promo_code: FLEX50
  sim_account_id:                   # practice account provisioned alongside evaluation
  evaluation_account_id:

data_architecture:                  # 0.9
  historical_vendor: databento
  historical_format: dbn_mbo
  live_vendor: rithmic
  live_interface: r_protocol_api
  live_transport: websockets_protobuf
  execution_vendor: rithmic         # same connection as live data

risk:                               # 0.2 / 0.3
  k_dd:
  k_day:
  governor_buffer_usd:
  self_imposed_daily_stop_usd:
  max_consecutive_loss_budget:

instrument:
  symbol: MNQ
  point_value_usd: 2.00
  tick_size_points: 0.25
  tick_value_usd: 0.50
  front_month_only: true
  roll_rule:

trading_window:                     # 0.6 — exchange time
  timezone: America/Chicago
  operator_timezone: Africa/Kigali
  session_open_buffer_minutes:
  last_entry_time:
  hard_flat_time: "15:00"
  flat_start_buffer_seconds:
  cancel_all_working_orders_at_hft: true
  early_close_calendar:
  hard_flat_rule: "session_close(day) - 60 minutes"

execution:                          # 0.7
  entry_order_type: limit
  risk_exit_order_type: market
  profit_exit_order_type:
  max_working_order_lifetime_s:
  reprice_policy:
  cancel_policy:
  cancel_provenance_bounds: [optimistic, pessimistic]
  simulator_fill_model_characterised: false
  use_server_side_protective_stop: true

single_position:                    # 0.16
  max_concurrent_positions: 1
  max_concurrent_working_entry_orders: 1
  arbitration_policy:
  episode_definition:
  cooldown_seconds:

corpus:                             # 0.20 — fixed, finite, non-renewable
  path:
  coverage_2020: "full year"
  coverage_2026_months:             # enumerate exactly which five
  months_contiguous:                # true/false — determines split design
  discovery_only_slice: "2020"
  development_months:
  validation_month:
  holdout_month:
  holdout_status: untouched
  variant_budget:                   # declared BEFORE development; justified from day count
  cumulative_trial_count: 0
  normalization_version: pre_2026_08_08

adapters:                           # 0.18
  adapter_databento_pre: required
  adapter_databento_post: conditional   # only if history purchased after 2026-08-08
  adapter_rithmic: required
  canonical_model_version:
  overlap_fixture_captured: false       # 0.22
  overlap_fixture_purchase_date:
  overlap_fixture_normalization:
  fidelity_test_last_passed:

live_session:                       # 0.19
  heartbeat_timeout_s:
  reconnect_backoff_policy:
  resnapshot_on_reconnect: true
  no_data_watchdog_seconds:
  feed_staleness_flatten_threshold_ms:
  treat_subscription_failure_as_fatal: true
  server_side_liquidation_action: halt_and_alert

implementation:                     # 0.21
  language: python                  # revisit only if V1 forces the compiled API
  compiled_core: false
  peak_event_rate_measured:
  per_event_budget_us:
  gate_last_evaluated:

costs:                              # 0.8
  commission_per_side_usd:
  exchange_fees_per_side_usd:
  regulatory_fees_per_side_usd:
  databento_live_usd: 0             # REMOVED in v14.0
  evaluation_data_fees_usd: 0       # covered by Earn2Trade during evaluation
  funded_rithmic_data_fee_usd:      # ~140/month per exchange — verify (V7)
  livesim_activation_fee_usd:       # ~139 one-time — verify (V7)
  vps_usd:
  contingency_usd:
  overlap_fixture_spend_usd:
  research_costs_sunk_usd:

infrastructure:                     # 0.14
  engine_host_provider:
  engine_host_region:               # near Rithmic gateway, not Kigali
  operator_location: Kigali, Rwanda
  clock_sync: ntp
  latency_measured: false
  latency_median_ms:
  latency_p95_ms:
  latency_p99_ms:
  rithmic_order_path_ms:
  latency_measurement_date:
```

---

*End of framework. This document is the standing source of truth. Re-read in full at the start of every session. The standing session prompt lives in `SESSION_PROMPT.md`.*
