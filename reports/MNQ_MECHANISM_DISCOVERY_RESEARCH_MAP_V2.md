# MNQ Market Mechanism Discovery Research Phase — Comprehensive Research Map

**Mission, restated**: determine whether a genuinely defensible market mechanism exists that could realistically
support a durable intraday MNQ edge — not to produce a strategy. Willing, and prepared, to conclude that none
does. **No implementation. No hypothesis is proposed merely to continue researching.**

---

## Section 1 — Executive Summary

This project has now tested fifteen hypotheses (twelve univariate OHLCV, two multivariate/ML, one
mechanism-first participant-composition test), the entire sixteen-mechanism MBO program plus two fresh
execution-regime re-examinations, a dedicated execution-quality-as-edge evaluation, and — earlier this
session — a first mechanism-landscape sweep that surfaced one genuinely new, externally-verified candidate
(participant-composition capitulation) which was then formally tested and falsified. This document applies a
stricter standard than that earlier sweep — explicit competition/exploitability analysis and an explicit
loser requirement for every candidate, not just a mechanism story — and re-examines the landscape accordingly.

**Verdict: (B) Interesting mechanisms exist, but none currently justify testing.** Several candidates have
real, statable economic logic. None simultaneously clears economic foundation, a clear loser, genuine novelty,
*and* survives competition analysis against participants with structural advantages (colocation, direct
cash-market access, real-time cost-of-carry modeling, or professional options-flow monitoring) this project
cannot replicate. This is stated as a legitimate, informative research outcome, not a failure to find one.

---

## Section 2 — Previously Researched Areas That Remain Closed

Each closed by a specific, completed test — not by assumption. Cited once here; not re-derived.

| Area | Closed by |
|---|---|
| Passive-fill / execution quality, adverse selection | Idea #8, idea #10, this session's execution-quality-as-edge evaluation |
| Queue-position / round-number liquidity structure | Idea #7 (H7a validated structurally, H7c non-replicating, Step 8 not supported), idea #14/H22 |
| Transient liquidity-impact reversion | Hypothesis G, idea #1-refined (replicated signal, cost-unviable even under corrected aggressive-entry accounting), idea #7 |
| Detected-shock/regime-recognition lag | Hypothesis B |
| Opening-range / cash-open information synthesis | Hypothesis C |
| Scheduled macro-event risk premium | Hypothesis F |
| Calendar/scheduled institutional flow (turn-of-month) | Hypothesis H |
| Execution-benchmark (VWAP-tracking) mechanical flow | Hypothesis L |
| Regime-conditioned joint feature interaction (incl. volatility-state) | ML1, ML2 — MDA/SFI show zero individual or joint signal from any tested feature, including volatility |
| Entropy/predictability-state conditioning | Hypotheses J, K |
| Signed order-flow persistence, net order flow | Idea #18, idea #15 |
| Hidden/iceberg order detection | Idea #4 — untestable, qualifying pattern essentially never occurs in this corpus |
| Estimation-lag-limited regime flagging | Idea #12/13-reframed |
| Participant-composition-specific forced capitulation | **Hypothesis M (this session)** — real, externally-verified premise (CFTC COT evidence), specific 330-point/1-minute-bar operationalization falsified; aggregate result diagnosed as likely a 2020-specific historical episode, not a persistent regularity |
| Contract-roll forced rebalancing | Considered, deprioritized on power grounds (~24 events/year) |
| Quarter/year-end tax-loss or window-dressing flows | Considered, same power problem as Hypothesis H |
| Cross-instrument lead-lag (ES, NDX constituents) | Considered, blocked on unowned data and very high staleness (co-located arbitrage) |

**Fifteen hypotheses, sixteen MBO mechanisms, two ML attempts, and the full execution-quality question are
closed.** None are reopened here without a stated reason below.

---

## Section 3 — Complete Mechanism Landscape (Full Analysis)

### 3.1 Cash-index closing-auction convergence

- **Mechanism**: index arbitrageurs and closing-benchmarked funds must reconcile the futures price with the
  cash Nasdaq-100's mechanically fixed closing-cross print, creating concentrated, price-insensitive order
  flow in a narrow window around 15:50–16:16 ET.
- **Participants**: cross-market index-arbitrage desks (bank prop/agency trading, dedicated arb funds);
  passive funds benchmarked to the "official close."
- **Incentives/constraints**: arbitrageurs profit from correcting basis mispricing and must act precisely at
  the mechanical close, not at a discretionary time; benchmarked funds are constrained by their own mandate
  to minimize tracking error against an external, uncontrollable price-setting event.
- **Loser identification**: **weak.** The clearest candidate is whoever transacts away from fair value during
  the mechanical volume spike, but this is a generic "someone on the other side of a temporary mispricing"
  story, not a specific, named, structurally-disadvantaged population (contrast with Hypothesis M's
  forced-retail-stop-out story or Hypothesis L's momentum-chaser story). Per this project's own downgrade
  rule, a mechanism without a crisp loser is weakened.
- **Persistence**: real and recurring — the cash market's closing cross happens every trading day by exchange
  design; this does not erode with repetition.
- **Competition analysis — decisive.** Index arbitrage is one of the most professionally competed
  strategies in electronic markets: bank and dedicated-arb desks hold direct, low-latency access to the cash
  basket, real-time financing-rate and dividend data for accurate cost-of-carry computation, and
  co-located execution. A small systematic trader reacting to public MNQ price data alone has **no
  structural advantage** here and would be trading the *residue* of a mispricing sophisticated capital
  already prices in real time. **This is very likely an already-efficiently-exploited mechanism, not a
  realistic opportunity** — a materially harsher verdict than this candidate received in the prior,
  less rigorous sweep this session, revised here specifically because that sweep did not apply an explicit
  competition-infrastructure test.
- **Novelty**: genuinely distinct from C/F/H/L (confirmed in the prior review).
- **Testability**: the mechanism's own clean test needs unowned cash-index data; an MNQ-only proxy
  (anomalous volume/volatility in the window) is testable but does not test convergence itself, only a
  correlated symptom.
- **Realistic exploitability for a small MNQ trader**: low — no colocation, no direct cash-basket access,
  no real-time financing-rate feed.
- **Research decision: Real mechanism but likely competed away.**

### 3.2 Options-dealer gamma exposure / strike-level pinning (incl. 0DTE flows)

- **Mechanism**: dealers short gamma near large open-interest strikes must buy into rallies and sell into
  declines to stay delta-hedged, creating price "pinning" toward high-open-interest strikes near expiration.
- **Participants**: options market makers/dealers (named, specific); retail/institutional options buyers on
  the other side of dealer gamma.
- **Incentives/constraints**: dealers must hedge to remain risk-neutral: a structural, not discretionary,
  requirement.
- **Loser identification**: reasonably clear — directional options buyers whose flow creates the dealer
  gamma imbalance in the first place, though the actual "loser" in the futures-pinning trade is really
  whoever trades against the mechanical hedging flow without pricing it in.
- **Persistence**: real, recurring, and has grown as 0DTE options volume has grown market-wide in recent
  years (a documented, publicly discussed structural trend, most prominent on SPX/QQQ, plausibly present to
  a lesser extent on NDX-linked instruments).
- **Competition analysis**: dealer gamma/pinning effects are now **heavily monitored and traded** by
  professional options-flow desks and specialized retail-facing gamma-exposure data vendors — this is one
  of the most publicly discussed "edges" in current options-adjacent trading discourse, a real staleness
  concern on top of the competition concern.
- **Novelty**: never tested in this project.
- **Testability**: **blocked** — requires options open-interest/strike data this project does not own; would
  need explicit owner authorization for a new data source before even a preliminary check is possible.
- **Realistic exploitability**: low even with data, given how monitored this has become.
- **Research decision: Insufficient evidence (data-blocked); likely competed away even if unblocked.**

### 3.3 Multi-day margin-call-driven forced liquidation at the next session's open

- **Mechanism**: sustained multi-day adverse moves deplete small/leveraged accounts' maintenance margin,
  triggering broker-initiated forced liquidation — typically executed at or near the *next* session's open,
  not intraday-reactively within the same session (the key structural difference from Hypothesis M's
  same-day, self-directed daily-loss-limit story).
- **Participants**: small leveraged retail accounts; futures commission merchants/brokers executing forced
  liquidation on the FCM's own initiative, not the client's.
- **Loser identification**: the margin-called account holder, clearly.
- **Persistence**: real, recurring in principle — margin mechanics are structural, not discretionary.
- **Novelty relative to Hypothesis M — the decisive weakness**: this targets the **same underlying
  population** Hypothesis M already tested (small, retail-skewed MNQ accounts, per the same CFTC COT
  evidence), differing only in the specific *trigger timing* (multi-day cumulative loss vs. single-session
  loss) and *mechanism of forced exit* (broker-initiated vs. self-directed stop). Hypothesis M already found
  no significant reversion signature from this population's forced selling at the single-session
  timescale, and diagnosed its one apparent positive result as a likely one-off 2020 artifact. A slower,
  multi-day version of essentially the same population-behavior story does not clear this project's own
  novelty bar ("do not revisit closed hypotheses simply because another parameter or variation could be
  tried") — the trigger-timing change is exactly this kind of variation, not a genuinely new mechanism
  explanation.
- **Research decision: Already substantially addressed and closed by close analogy to Hypothesis M** — would
  need a genuinely new reason (not just a different timescale of the same population story) to reopen.

### 3.4 CTA / risk-parity systematic vol-targeting deleveraging

- **Mechanism**: vol-targeting systematic funds mechanically scale position size inversely to realized
  volatility; a volatility spike forces gradual, multi-day deleveraging regardless of the fund's view.
- **Participants**: CTAs, risk-parity funds (named, specific, real, well-documented in the trading-strategy
  literature this project's own book corpus discusses).
- **Loser identification**: unclear — deleveraging is a *symptom* of risk management, and identifying who
  specifically loses from *anticipating* it (as opposed to who loses from the original volatility event
  itself) is not crisp.
- **Novelty relative to ML1/ML2 — the decisive weakness**: ML1 and ML2 both included volatility-state
  features (close-to-close and, in ML2, realized volatility) in a joint model explicitly testing whether
  such features carry predictive information for subsequent returns, at daily resolution. MDA/SFI found
  **zero** individual or joint predictive value from either volatility feature. While ML1/ML2's framing
  (a black-box joint model, single-day-ahead prediction) differs from this candidate's more specific
  "multi-day continuation after a vol spike" framing, the volatility-conditioning premise itself has already
  been tested and found empirically uninformative in this project's own data, undercutting the prior for a
  more narrowly-framed version behaving differently.
- **Research decision: Already substantially addressed and closed by close analogy to ML1/ML2's own
  feature-importance findings** — not a clean escape from that closure.

### 3.5 Disposition-effect / trapped-trader volume-profile mechanism

- **Mechanism**: participants who bought near a prior local high are reluctant to realize losses (the
  disposition effect, a well-documented behavioral-finance bias), creating latent, price-level-specific
  resistance/support tied to where recent volume concentrated.
- **Participants**: retail and discretionary traders holding underwater positions.
- **Loser identification**: reasonably clear in principle (the disposition-affected holder eventually
  capitulates or is proven wrong).
- **Novelty**: genuinely distinct in kind from idea #7's queue-formation mechanism (this is about aggregate
  cost-basis distribution, not displayed order-book depth) and from anything else tested.
- **Testability — the decisive weakness**: operationalizing "where the population's cost basis is
  concentrated" from OHLCV or even MBO data requires strong, largely unverifiable assumptions about
  aggregate holding behavior; this project has no direct way to observe position cost-basis distribution,
  only price and (for MBO) order-flow. A volume-profile proxy (e.g., point-of-control from traded volume) is
  a common technical-analysis heuristic, not a verified measure of actual trapped positions — reintroducing
  exactly the "historical pattern presented as if it were a mechanism" problem this research phase is
  designed to avoid.
- **Research decision: Insufficient evidence / not readily testable with available data or methods** given
  this project's own standard for what counts as measuring the mechanism rather than a proxy for it.

### 3.6 Pattern Day Trader (PDT) rule constraints on small accounts

- **Mechanism candidate**: US securities accounts under $25,000 equity are restricted to 3 day-trades per 5
  business days (FINRA Rule 4210), plausibly forcing small-account traders into specific, correlated
  behavior (holding positions overnight to avoid consuming a day-trade, or concentrating trades into
  perceived best setups).
- **Applicability check, done before any further development — decisive and disqualifying**: **the PDT rule
  applies to securities (equities and equity options) margin accounts regulated by FINRA/SEC. It does not
  apply to futures accounts, which are regulated by the CFTC/NFA and have no PDT-equivalent restriction.**
  MNQ is a futures contract; a retail MNQ trader is not subject to PDT regardless of account size. This
  mechanism does not apply to the instrument this project trades.
- **Research decision: Factually inapplicable — excluded**, not merely deprioritized. Recorded here so a
  future session does not re-propose it without first checking this same fact.

### 3.7 Exchange matching-engine priority (FIFO queue position)

- **Mechanism**: CME's FIFO (price-time priority) matching engine rewards whoever reaches the front of a
  price-level queue first.
- **Competition analysis**: this is precisely the mechanism this project's own v14.0 cycle already
  identified as decisively colocation/speed-dominated ("MNQ's best bid/offer is dominated by co-located
  speed — queue-position competition is structurally hard to win at retail scale") — the founding reason
  v15.0 pivoted away from queue-position-dependent strategies at all.
- **Research decision: Already addressed and closed** (v14.0's own foundational finding, reaffirmed by this
  project's own idea #7/#14 results this cycle).

---

## Section 4 — Highest-Quality Surviving Mechanisms

**None fully survive all seven acceptance criteria.** Ranked by how far each got before failing a specific
criterion, most promising first:

1. **Cash-index closing-auction convergence** (§3.1) — clears economic foundation, participant
   identification, incentive/constraint analysis, persistence, and novelty. **Fails competition analysis**
   (heavily professionally arbitraged, requires infrastructure this project cannot replicate) and has a
   **weak loser identification**. The strongest mechanism story in this landscape, but not a realistic
   opportunity as scoped.
2. **Options-dealer gamma/pinning** (§3.2) — clears economic foundation, participants, incentives, loser,
   persistence, novelty. **Fails testability** (data-blocked) and **likely fails competition analysis** even
   if data were obtained (a currently well-monitored, publicly discussed phenomenon).

Neither is recommended for hypothesis development at this time.

---

## Section 5 — Mechanisms Rejected, and Why

| Mechanism | Rejected because |
|---|---|
| Multi-day margin-call forced liquidation | Same population/story as already-falsified Hypothesis M, differing only in trigger timing — insufficient novelty |
| CTA/risk-parity vol-targeting deleveraging | Volatility-conditioning premise already tested and found uninformative by ML1/ML2's own feature-importance results |
| Disposition-effect/trapped-trader volume profile | Not testable with available data without unverifiable assumptions — a proxy-for-a-mechanism problem |
| PDT-rule-driven forced behavior | Factually inapplicable — PDT does not govern futures accounts |
| FIFO queue-position priority | Already closed — the founding, decisive finding behind this project's own v15.0 pivot |
| Everything in Section 2 | Directly tested and falsified, or considered and deprioritized on this project's own previously-established power/staleness/data grounds |

---

## Section 6 — Recommended Next Research Actions

**No new hypothesis is recommended.** Two narrow, low-cost actions would change the calculus if the owner
wants to keep this specific door open, named for completeness, not urged:

1. If the owner wants to seriously pursue the closing-auction candidate despite its competition weakness, the
   correct next step is *not* a pre-registration — it is first assessing whether any structural niche
   specifically favors a small, non-colocated trader in that window (none identified in this review).
   Absent that, further work here has a poor risk/reward profile.
2. If the owner wants to pursue options-dealer gamma effects, the correct first step is a scoped
   authorization decision for options open-interest data, followed by a *separate* competition-plausibility
   check (is retail-facing gamma-exposure data already commoditized enough that no edge remains) before any
   pre-registration — not proceeding directly to hypothesis design.

Otherwise: remain in the standing Post-Closure Evaluation state per RESEARCH_RULES.md §5.

---

## Section 7 — Final Conclusion

**(B) Interesting mechanisms exist, but none currently justify testing.**

The closing-auction convergence mechanism has the strongest economic logic of anything surfaced in this
review, but fails on competition grounds this project cannot overcome (no colocation, no direct cash-basket
access) and has a comparatively weak loser identification. Dealer-gamma effects are real but both
data-blocked and increasingly crowded. Every other candidate considered either duplicates an
already-tested-and-falsified mechanism family under a different name (margin-call timing vs. Hypothesis M;
vol-targeting deleveraging vs. ML1/ML2's own feature-importance findings), fails a factual applicability
check (PDT), or cannot be tested without assumptions strong enough to undermine the mechanism-not-pattern
standard this research phase set out to enforce. This project has now swept market microstructure,
institutional behavior, derivatives structure, dealer behavior, market design, forced-trading, and
behavioral-constraint categories twice, at increasing levels of rigor, and has not found a mechanism that
is simultaneously novel, well-evidenced, testable with available resources, and realistically exploitable by
a small, non-colocated systematic trader. Stopping here, without manufacturing a hypothesis, is the correct
and disciplined outcome of this research phase.
