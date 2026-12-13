# Research Map: Does a Durable, Competition-Resistant MNQ Behavioral Mechanism Exist?

**Requested by the owner**: starting from market mechanisms, not indicators or models, map the space of
participant behaviors/constraints/incentives that could create a repeatable inefficiency competition has not
removed — cross-checked against everything already tested. **Analysis only. No implementation.**

## 0. What makes an inefficiency durable — the lens applied to every candidate below

Drawn from standard limits-to-arbitrage reasoning (risk that can't be hedged, capacity too small for large
capital to bother with, forced/mandate-driven trading unrelated to price, information/timing constraints) —
not a candidate itself, but the test every candidate below must pass on **both** halves: a reason the
behavior exists, *and* a reason sophisticated capital hasn't already competed it away.

## 1. Full inventory — every mechanism category, checked against what this project has already tested

| Category | Already tested as | Verdict |
|---|---|---|
| Forced calendar/institutional flow (pension contributions, index-fund flows) | Hypothesis H (turn-of-month) | Exhausted — falsified |
| Forced contract-roll rebalancing (systematic funds/CTAs) | Considered in the prior edge-discovery review | Exhausted — deprioritized on power grounds (~24 events) |
| Scheduled macro-event risk premium / reaction | Hypothesis F (pre-FOMC drift); considered post-announcement reversion in the prior review | Exhausted — falsified / high staleness |
| Execution-benchmark mechanical flow (VWAP-tracking algos) | Hypothesis L | Exhausted — falsified |
| Cash-market open information-synthesis lag | Hypothesis C (opening-range breakout) | Exhausted — falsified |
| Cash-market close / auction convergence (arbitrage, benchmark-to-close funds) | Named in the prior review, not yet tested | Not exhausted, but low-confidence given family's 4/4 record; needs unowned cash-index data for its clean form |
| Detected-shock/regime-recognition lag (slow capitulation) | Hypothesis B | Exhausted — falsified |
| Transient liquidity-impact reversion | Hypothesis G; idea #1-refined (MBO); idea #7 (MBO) | Exhausted — falsified / cost-unviable across three independent measurements |
| Regime-conditioned joint feature interaction | ML1, ML2 | Exhausted — falsified, MDA/SFI show no individual or joint signal |
| Passive-fill adverse selection / execution-quality conditioning | Idea #8, idea #10; full execution-quality evaluation this session | Exhausted — negative on the dimension that matters, structurally bounded by the spread regardless |
| Estimation-lag-limited regime-flag trading | Idea #12/13-reframed | Exhausted — answered twice (calm and stress days), too slow to act on |
| Options-dealer gamma exposure / strike pinning | Never tested | **Blocked on data** — requires options open-interest/strike data not owned; needs owner authorization before evaluation |
| Cross-instrument/single-name lead-lag (ES, NDX constituents) | Never tested | **Blocked on data** — requires other-instrument data not owned; also very high staleness (heavily arbitraged, co-located) |
| Quarter/fiscal-year-end tax-loss-harvesting or window-dressing flows | Never tested directly, but same family as H | Considered — same or worse power problem than H (4 or fewer occurrences/year); not recommended |
| Overnight/thin-session mispricing persistence until liquidity returns | Conceptually overlaps Hypothesis C | Exhausted by close analogy — C already tested the "information gets absorbed once liquidity returns" mechanism and it failed |

**Twelve of fourteen categories in this map are already closed, either by a direct test or by a
previously-demonstrated structural limitation (power, staleness, data ownership) this project itself
established.** Two remain genuinely open in some form: the closing-auction candidate already logged (low
confidence, carried over unchanged from the prior review, not re-litigated here), and one new candidate below.

## 2. The one genuinely new candidate: participant-composition-specific forced capitulation

### 2.1 Who creates the behavior, and what are their constraints?

MNQ is a *Micro* E-mini contract, deliberately sized at 1/10th of NQ specifically to be accessible to small
retail accounts — and is also the instrument several prop-evaluation programs (this project's own researched
example, Earn2Trade's Gauntlet Mini, among others) use for their funded-account evaluations. Both populations
— retail traders on small personal accounts, and prop-evaluation candidates — are bound by **externally
fixed, non-negotiable, price-independent stop conditions**: a personal account's own risk budget (this
project's own §0.1 logic — a fixed dollar loss ends that day's trading, or the account itself), or a prop
program's daily loss limit and trailing drawdown (this project's own researched example: GAU50's $1,100 daily
limit, $2,000 trailing floor). Unlike ES or full-size NQ, whose volume is dominated by institutional and
professional participants with discretionary, capital-flexible risk management, **MNQ's participant mix
plausibly contains a structurally larger share of traders who are mechanically forced to stop trading once a
specific, small, externally-fixed dollar loss is reached** — not a stop-loss on a single position (already
explored via idea #6, and excluded as adversarial), but an **account-level, daily-cumulative** constraint
affecting a whole population simultaneously once the day's move is large enough.

### 2.2 Why should the behavior repeat?

These constraints are structural and recurring by construction — every trading day, a large population of
small-account and evaluation participants carries the same kind of fixed daily-loss ceiling, re-set fresh
each session. Any sufficiently large adverse intraday move plausibly pushes a meaningful fraction of this
population past their own daily limit at similar times, producing a **cluster of forced, non-discretionary
flattening** (some by their own stop orders, some by broker/prop-firm risk systems) concentrated in the same
window — a repeating structural feature of *this specific contract's* participant base, not a one-off event.

### 2.3 Why hasn't competition removed it?

Two independent reasons, both required for this to be plausible, not just possible: (1) **the total dollar
size of any single occurrence is small** — a capitulation wave among small retail/evaluation accounts on a
*micro* contract represents a modest absolute order-flow imbalance, likely too small in notional terms to
justify a large fund building dedicated monitoring/execution infrastructure to harvest it systematically,
even though the more liquid NQ/ES could technically be used to trade the same signal; (2) **the trigger is
only observable in real time as it happens, not in advance** — sophisticated capital would need to react
within the same short window the capitulation itself unfolds, which favors a small, fast-reacting participant
over a large fund's slower decision/execution process. Both of these are the specific kind of "capacity too
small, timing too tight for big capital to bother" argument that limits-to-arbitrage reasoning identifies as
a genuine, persistent barrier — not merely an assumption of inefficiency.

### 2.4 The tradable hypothesis, stated precisely

**Once MNQ's intraday adverse move from the session open exceeds a threshold large enough to plausibly force
a meaningful share of small-account/evaluation participants to their daily loss limit, the following
short-horizon price action shows exhaustion/reversion characteristics (reduced continuation, or measurable
reversion) distinct from ordinary volatility of the same magnitude without this specific population
context.** Must occur at a **pre-specified, externally-derived threshold** (e.g., calibrated to a known
prop-evaluation daily-loss-limit magnitude converted to MNQ points, not fitted to this project's own data) —
this is the specific design choice that distinguishes it from Hypothesis B/G/idea #12, all of which detected
shocks from the price series itself with data-derived or generically-chosen thresholds.

### 2.5 What would confirm or falsify it, specified before any implementation

**Confirms**: forward returns/volatility following a threshold-crossing day show a statistically distinguishable
pattern (reduced continuation or measurable reversion) versus a matched-magnitude control (days with a
similar-sized move that does not cross the specific externally-derived threshold, to isolate the threshold's
specific role from move-size alone). **Falsifies**: no distinguishable difference from the matched-magnitude
control, or a pattern indistinguishable from what Hypothesis B/G/idea #12 already found (in which case this
would be evidence the "MNQ-specific participant composition" story adds nothing beyond generic post-shock
dynamics already tested and rejected).

### 2.6 Has this been tested already? An honest, explicit comparison, not an assumption of novelty

**Not tested in this specific form** — but it shares deep structural kinship with three already-falsified
hypotheses (B, G, idea #12/13), and this must weigh heavily against it, not be waved past. The claimed point
of difference is narrow and specific: (a) the threshold is derived from an **external, known institutional
fact** (real prop-firm/personal-account loss-limit magnitudes) rather than fit to price data, reducing
threshold-artifact risk; (b) the causal story is about a **specific participant population's** structural
constraint (small accounts on a micro-sized, retail/evaluation-skewed contract), not a generic
"regime-recognition lag" or "liquidity-provision inventory" story. Whether this distinction is *economically*
meaningful — i.e., whether MNQ's participant composition is actually different enough from what Hypothesis
B/G/idea #12 already implicitly tested (their tests also ran on MNQ) — is an **unverified assumption**, not an
established fact. The strongest available evidence for or against it (CFTC Commitment of Traders reports,
which break futures positioning into reportable/non-reportable categories, a reasonable retail proxy) is
**public and free, but not currently owned or used by this project** — a small, disclosed new-data
consideration, smaller in cost than options or cross-instrument data, but still a genuine gap, not an
assumption to skip.

### 2.7 Honest verdict on this candidate

**Genuinely novel in its specific causal story, but not high-confidence, and not yet ready for a
pre-registration.** Two concrete gaps must be resolved before this could be responsibly tested, not glossed
over: (1) some external evidence (even indirect, e.g., CFTC COT non-reportable share for MNQ vs. NQ/ES,
if such a comparison is meaningfully available) that MNQ's participant composition is actually different
enough to expect this contract to behave differently from what B/G/idea #12 already tested; (2) an
explicit resolution of the same power-vs-plausibility tension that weakened several already-failed siblings
(F, H, the roll-window candidate) — a threshold large enough to force *many* participants out is plausibly
rare (few occurrences, power problem); a threshold small enough to occur often is plausibly too small to force
mass capitulation (mechanism-plausibility problem) — this tension must be reasoned through explicitly with
real numbers before a pre-registration, not discovered afterward.

## 3. Overall conclusion

**No candidate in this map currently clears this project's own bar for an active pre-registration.** Twelve
of fourteen swept categories are already closed by direct test or by structural limitations (power, staleness,
data) this project itself established. The closing-auction candidate from the prior review remains the
best-formed *already-logged* option, unchanged. The one new candidate identified here — participant-
composition-specific forced capitulation — is the most theoretically distinct addition to this project's
mechanism catalog from this exercise, but requires resolving two specific, named gaps (external evidence of a
genuinely different participant mix; an explicit power-vs-plausibility threshold argument) before it would be
responsibly testable, not because of a lack of engineering readiness but because of a lack of resolved
evidence. **This project has not found, and this review does not manufacture, a currently-defensible,
ready-to-test durable MNQ edge.** The honest state of the research program remains: closed, pending either
new external evidence (e.g., a COT-based participant-composition check) or a genuinely resolved version of
the calibration tension named above.
