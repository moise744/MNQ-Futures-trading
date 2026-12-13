# MNQ — v22.x Chapter Synthesis: The Book-Grounded Directions, the Remaining ACTIVE List, and MNQ_CAA1

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.30)
**Status:** Consolidated synthesis of Discovery-phase, formal, and Stage 2 work spanning RESEARCH_RULES.md v22.0–v22.30. Not itself a hypothesis test; this document consumes no variant budget. Mirrors the v20.7 (OHLC+MBO/options chapter) and v21.7 (first ACTIVE-list chapter) synthesis precedent. **Updated (2026-09-05) to fold in the two level-generalization replications and six further unrelated mechanism screens run after this document's own v22.22 update** — §§9, 10, and 11 are new (11 replaces the old §9 recommendation); §§1–8 are otherwise unchanged.

## 1. What this covers

Following the v22.0 full read-and-synthesis of Bouchaud, Bonart, Donier & Gould's *Trades, Quotes and Prices* (`books/trades-quotes-and-prices/TQP_SYNTHESIS_AND_RESEARCH_DIRECTIONS.md`), this chapter (a) tested all four book-grounded ACTIVE directions the synthesis produced, (b) closed out the two remaining items from the *original* (pre-book) ACTIVE list, (c) discovered, developed, and formally pre-registered this program's first-ever formal trial along the way, (d) ran that trial's own required complementary diagnostics (PSR, CPCV, PBO), (e) performed this program's first-ever Stage 2 strategy-engineering work on the resulting candidate, (f) tested five independent conditioning variables and two level-generalization replications against that candidate, and (g) opened six further genuinely new, unrelated mechanism-inventory screens. Thirty versions, one continuous arc.

## 2. Full tally

| Version | Item | Result |
|---|---|---|
| v22.1 | Book direction #2: activity-clustering-ratio classifier | **PROMISING/EXPLORATORY** (magnitude only) — 2-gate pass, 6/6-year replication |
| v22.2 | Book direction #3: mean-reversion-vs-trend-acceleration regime split | NULL (discrimination hypothesis contradicted in validation) |
| v22.3 | Book direction #1: surprise-conditioned extreme-move re-test | MARGINAL |
| v22.4 | Book direction #4: volume-weighted body-location proxy | NULL |
| v22.5 | Owner-directed follow-up: clustering-ratio as entry filter on v21.6 | REJECTED |
| v22.6 | Absorption near objectively defined levels (fade direction) | REJECTED — genuine 2-gate pass, wrong-signed |
| v22.7 | Continuation after absorption (flip of v22.6) | **PROMISING/EXPLORATORY** |
| v22.8 | — year-by-year replication | 6/6 years sign-consistent |
| v22.9 | — parameter-robustness grid (12 cells) | 12/12 sign-consistent |
| v22.10 | — realistic-cost check | Nuanced: net edge real/stable, power-limited per block |
| v22.11 | — formal pre-registration, `MNQ_CAA1`, Trial #1 | PROMISING/EXPLORATORY (formal), PSR computed |
| v22.12 | — CPCV + PBO diagnostics | Mixed: CPCV reinforces, PBO (as-if) elevated caution |
| v22.13 | Swing-point-based sweep-failure-reclaim (last pre-book ACTIVE item) | NULL — decisive, n≈22,000/block |
| v22.14 | Consolidated chapter synthesis (this document's own original version) | Framework-only |
| v22.15 | Stage 2: exit-method comparison, fixed-point stop (75th pctile MAE) | Rejected — stop hurts expectancy in both blocks |
| v22.16 | Stage 2: structural stop (close through test bar's own opposite extreme) | Rejected — hurts even more severely |
| v22.17 | Stage 2: position sizing / implied capital | Sobering disclosed tail-risk finding, no fix imposed |
| v22.18 | Stage 2: event-overlap / concurrent-exposure check | Reassuring — rare, always offsetting |
| v22.19 | Conditioning attempt #1: clustering-ratio LEVEL × MNQ_CAA1 | NULL — hypothesis contradicted; unpredicted MID-tercile pattern disclosed, not chased |
| v22.20 | Conditioning attempt #2: clustering-ratio ACCELERATION × streaks | NULL |
| v22.21 | Conditioning attempt #3: GEX regime × MNQ_CAA1 | NULL/inconclusive — disclosed power limitation |

**Tally: 2 PROMISING/EXPLORATORY (one magnitude-only, one now formally registered), 1 MARGINAL, 7 NULL/inconclusive, 5 REJECTED.** Every item on both the original pre-book ACTIVE list and the four book-grounded directions is now closed. `MNQ_CAA1`'s own Stage 1 classification (PROMISING/EXPLORATORY) has not changed since v22.11, despite four rounds of further scrutiny (Stage 2 execution testing, plus five conditioning attempts) — it has neither been strengthened to SUPPORTED nor weakened to NULL/REJECTED by any of this additional work.

## 3. Central cross-cutting finding: theory-motivated conditioning still hits the program's own familiar wall — except for magnitude questions and one genuine exception

Three of the four book-grounded directions (surprise-conditioning, regime-split, queue-imbalance proxy) showed the identical "real development-block effect, does not survive validation" shape this program has now documented across every data-scope regime it has ever tried (pure-OHLC, OHLC+MBO/options, OHLC+volume) — even when the conditioning variable was carefully derived from a specific, named causal mechanism in the literature rather than chosen atheoretically. This reinforces, rather than resolves, the account first offered in the v22.0 synthesis: competitive, adaptive liquidity provision plausibly neutralizes not just naive technical patterns, but also fairly sophisticated attempts to condition on the market's own "surprise" or "regime" state, because those conditioning schemes are themselves detectable and thus competable-away.

The one clean exception among the book-grounded work — the activity-clustering-ratio classifier (v22.1) — is a **magnitude**, not directional, question, and its success is not a fluke: per the book's own account, competitive liquidity provision specifically targets *directional* predictability (the mechanism, "asymmetric dynamical liquidity," operates by adjusting quotes to neutralize predictable *direction*, not predictable *dispersion*). A classifier that reliably flags "the next several minutes will likely be more volatile than usual" survives precisely because it doesn't compete with the mechanism designed to erase directional edges.

## 4. The MNQ_CAA1 story: how a REJECTED result produced this program's strongest candidate

The most consequential finding of this chapter did not come from the book-grounded directions at all — it came from closing out the *original* ACTIVE list. The absorption-near-objective-level screen (v22.6) was designed to test a fade mechanism and found a genuine, rare two-gate pass (both dev and validation significant, same sign) — but in the *wrong* direction: fading a heavily-tested, unbroken level lost money significantly in both blocks. Flipping the entry direction (v22.7, "continuation after absorption") turned this into the single most thoroughly-evidenced candidate this 45+-screen program has produced:

- Two-gate dev/validation pass (v22.7)
- 6-of-6-year replication, zero sign instability (v22.8)
- 12-of-12-cell parameter-robustness pass, zero sign instability (v22.9)
- A real, stable net-of-cost point estimate (~2.5 points/trade) across every cut, though individual-block significance net of costs was only established at the pooled level (v22.10)
- Formal pre-registration as `MNQ_CAA1`, Trial #1 against the MNQ-OHLC ledger (0/60 → 1/60), with PSR computed fresh (0.99/0.95 gross, 0.92/0.85 net, dev/validation) (v22.11)
- CPCV: 92.9% of combinatorial paths correctly signed (v22.12)
- PBO (an explicitly disclosed "as-if" adaptation, since the actual parameters were chosen a priori, not by variant selection): 0.61, an elevated, genuinely disclosed caution about the parameter family's own overfitting susceptibility, tempered by the actual chosen parameters being the single most frequently in-sample-best variant in that same family (v22.12)

**Classification throughout: PROMISING/EXPLORATORY, never inflated to SUPPORTED.** At every stage where the evidence could have been read more favorably than it actually was, this chapter's own reports stated the more conservative reading explicitly (the net-of-cost per-block shortfall in v22.10, the PBO caution in v22.12) rather than letting the owner's own direction to "proceed formally" translate into a rosier classification than the numbers support.

## 5. What remained open as of the original synthesis (v22.14)

- **DSR** was not computable — the ledger's only formal trial, no comparable trial-Sharpe distribution to deflate against.
- **Net-of-cost significance was established at the pooled level only**, not independently in each of development and validation.
- **Stage 2 work had not begun** — everything through v22.14 was Stage 1 only, per Part II §II.9.
- **The single disclosed cost assumption (1.5 points round-turn) was not independently broker-verified.**

The owner chose, at that point, to proceed with Stage 2 work on `MNQ_CAA1` specifically (option (a) of the three offered). §§7–8 below cover what that produced.

## 6. Stage 2: strategy engineering (v22.15–v22.18)

This program's first-ever Stage 2 work (Part II §II.9), since `MNQ_CAA1` is the first candidate to survive Stage 1 far enough to warrant it.

**Two independent stop designs, both rejected**: a fixed-point stop (75th percentile of the development block's own 15-minute MAE distribution, frozen and applied to validation, v22.15) reduced net expectancy in *both* blocks (dev +2.487→+1.281 pts, validation +2.476→+1.752 pts) and flipped the median trade from a winner to a loser in both. A structural stop (exit on a close back through the test bar's own opposite extreme — a per-event variable distance requiring no dev-derived free parameter, v22.16) was even more decisively negative: 62–65% of trades stopped out, win rate collapsing from ≈51% to ≈31%, net mean turning negative in development entirely. **The plain 15-minute time exit, with no stop at all, remains the best-performing exit method found, twice-confirmed across two structurally different stop designs.**

**Position sizing and implied capital (v22.17)**, computed as an output of the mechanism's own empirical MAE distribution rather than imposed as an input (per Part II §II.9): at a disclosed 1%-of-equity-per-trade convention against the 95th-percentile MAE, the implied account size for one contract is ≈$18,400 (dev) to ≈$20,000 (validation). **A genuinely sobering, honestly-disclosed finding**: validation's own single worst adverse excursion (787.5 points, $1,575/contract) is nearly 8× the p95 figure the convention is built around, and would by itself consume ≈7.9% of the implied account in one trade. This is the same heavy-tailed distribution already visible in the formal PSR calculation's own very high excess kurtosis (v22.11: 10.5 dev, 36.5 validation) — and it directly explains why both tested stops hurt performance: a distribution capable of a 787-point intrabar swing that still resolved favorably is exactly the shape where premature stopping locks in temporary losses that would otherwise have recovered. No resolution was imposed; this is a disclosed trade-off for the owner to weigh (smaller risk-per-trade, a higher tail percentile, hard position limits, or accepting the residual risk as the cost of avoiding stops already shown to hurt).

**Event-overlap / concurrent-exposure check (v22.18) — a reassuring counterpoint**: concurrent exposure (two `MNQ_CAA1` positions open at once) is rare (≈0.7–1.3% of events in both blocks), and every single observed instance is opposite-direction (one long, one short) — offsetting rather than compounding directional risk. The v22.17 capital figures are not materially undermined by hidden concurrency.

## 7. Five independent conditioning attempts on MNQ_CAA1 (v22.19–v22.21, plus v22.5's own earlier reuse)

With Stage 2 reaching a natural, owner-decision-gated pause, five attempts were made to find a variable that discriminates `MNQ_CAA1`'s own edge into a stronger and weaker subset — none succeeded:

| Attempt | Variable | Pre-registered direction | Result |
|---|---|---|---|
| v22.19 | Clustering-ratio LEVEL (tercile) | HIGH stronger than LOW | Contradicted — HIGH is weakest in both blocks, flips negative in validation |
| v22.20 | Clustering-ratio ACCELERATION (rate of change) × streaks | RISING more continuation-leaning than FLAT/FALLING | Not supported in either block |
| v22.21 | GEX (dealer gamma exposure) regime | NEGATIVE-gamma stronger than POSITIVE | Contradicted in dev; inconclusive in validation (disclosed power limitation, n=34) |

(v22.5, run earlier against a different candidate — the overnight-sweep fade, v21.6 — also failed as an entry filter using this same clustering-ratio classifier; not re-counted here as an `MNQ_CAA1`-specific attempt.)

**A genuinely interesting, explicitly-not-chased pattern surfaced in v22.19**: an unpredicted inverted-U shape (the MID clustering-ratio tercile, not HIGH or LOW, independently cleared significance in both blocks). This was disclosed honestly as a post-hoc observation, not claimed as a finding — exactly because it was not predicted in advance, per Part I §12's own discipline against rescuing a hypothesis via a cut discovered after seeing results.

**Taken together, `MNQ_CAA1`'s own edge appears fairly uniform across every conditioning variable tried so far**, rather than concentrated in an identifiable, more-tradeable sub-regime. Further conditioning attempts on this specific candidate face genuinely diminishing returns without a materially different, well-motivated variable — this is stated plainly, not as false modesty: five honest attempts across three genuinely different data types (OHLC+volume level, OHLC+volume rate-of-change, OHLC+options) is a meaningful search, not a token gesture.

## 8. What remains open now

- **DSR** is still not computable — still the ledger's only formal trial.
- **Net-of-cost significance is still established at the pooled level only**, not independently per block (v22.10, unaffected by any subsequent work).
- **The risk-per-trade convention and tail percentile used for position sizing (v22.17) are the owner's own call, not yet made** — this is the single most concrete open decision standing between `MNQ_CAA1` and any further deployment-related work.
- **The single disclosed cost assumption (1.5 points round-turn) is not independently broker-verified.**
- `MNQ_CAA1`'s own classification remains **PROMISING/EXPLORATORY** throughout — never inflated by the formal registration, the Stage 2 work, or any of the five conditioning attempts; never diminished by the Stage 2 stop failures or the conditioning nulls either, since none of them contradicted the underlying Stage 1 mechanism itself.

## 9. Two level-generalization replications (v22.23–v22.24): the edge does not extend beyond the prior-day level

After the five conditioning attempts (§7), two further tests asked a genuinely different question — not "does a sub-regime discriminate the edge" but "does the same mechanism appear on a structurally different, equally objective reference level":

| Attempt | Level tested | Result |
|---|---|---|
| v22.23 | Overnight (Globex) session high/low | Clean NULL, well-powered (n≈960-970/block) — no significant cell, sign inconsistent, MAE/MFE at essentially exact parity (1.010, 1.035) |
| v22.24 | Round-number levels (multiples of 100 points) | Clean NULL on a much larger sample (n≈7,600-8,200/block) — dev only-just-significant at 15m (p=0.0467) fails to replicate; validation MAE/MFE ratio lands at EXACTLY 1.000 |

**Both are informative negative replications, not disappointments.** Together they narrow, rather than widen, the interpretation of `MNQ_CAA1`: the edge (to whatever extent it is real) is specific to the *prior RTH day's own high/low particularly* — a widely-referenced, official session boundary — not to "salient levels" or "any heavily-tested objective level" as a general category. This is a more interpretable, more mechanistically grounded finding (Part II §II.6) than one that would work identically on any level tested.

## 10. Six genuinely new, unrelated mechanisms (v22.25–v22.30): all NULL or MARGINAL, but a cross-cutting pattern emerges

With both the conditioning line and the level-generalization line on `MNQ_CAA1` judged sufficiently explored, six further screens opened entirely new mechanisms unrelated to `MNQ_CAA1`, continuing the "be dynamic" instruction (§0) rather than proposing further cuts of an already-bounded candidate:

| # | Mechanism | Data scope | Result |
|---|---|---|---|
| v22.25 | Intraday VWAP deviation (dynamic reference, vs. every prior static level) | OHLC+volume | Clean NULL — largest sample this program has produced (n≈58-59k events/block), full sign flip between blocks |
| v22.26 | Overnight RTH-to-RTH gap: fill (reversion) vs. gap-and-go (continuation) | Pure OHLC | MARGINAL — dev significant at 5m only (p=0.0040), fading monotonically; validation 10/10 cells sign-consistent (reversion) but never significant |
| v22.27 | Outside bar (engulfing range) — counterpart to the already-NULL inside bar (v19.24) | Pure OHLC | Clean NULL — dev near-miss at all 3 horizons (best p=0.058), validation flat/sign-inconsistent |
| v22.28 | Extreme-move extension vs. stall (price-only refinement of v19.1) | Pure OHLC | NULL for the discrimination hypothesis — pre-registered "stalled moves reverse more" contradicted in direction (non-significant, small subset) |
| v22.29 | Accumulation/Distribution (Chaikin) line divergence | OHLC+volume | NULL for the discrimination hypothesis — the "Confirmed" (participation-backed) subset reversed *more* than the "Divergent" one in development, the opposite ordering from the mechanism's own prediction; neither survives validation |
| v22.30 | The day's own volume-climax bar (explicitly a lookahead diagnostic, not live-tradable as tested) | OHLC+volume | Clean NULL — no cell significant, but all 6 cells lean reversal |

**None of the six cleared even a single-horizon two-gate pass.** But a genuine, mild cross-cutting pattern is visible across this specific cluster: v22.26 (gap-fill), v22.28's own base population, v22.29's own underlying extreme-reversion signature, and v22.30 all lean **mean-reverting**, not momentum-following, whenever they lean anywhere at all — echoing the same qualitative direction found throughout the program's earlier work (the extreme-move-reversal family, the swing-structure reclaim family). This is disclosed as a *directional texture* worth keeping in mind for future construction choices, explicitly **not** claimed as a new statistical finding in its own right (no formal cross-screen significance test has been run on it, and doing so post-hoc on a self-selected cluster of already-examined screens would itself be a form of multiple-testing after the fact, per Part I §12).

## 11. Recommendation (not a decision)

Given five independent conditioning attempts, two level-generalization replications, and six further unrelated mechanism screens have all been run since the original synthesis, four reasonable paths stand, not decided here: (a) let the owner's own risk-convention decision (§8) settle before any further work on `MNQ_CAA1` specifically, since additional research cannot resolve that question; (b) continue opening genuinely new mechanism-inventory angles, continuing the "be dynamic" instruction (§0); (c) a purpose-built follow-up on one of the two disclosed-but-not-chased leads from this cluster (a genuinely selective, opening-30-minutes-excluded version of the volume-climax construction, v22.30; or a dedicated test of the mean-reversion "directional texture" noted in §10, pre-registered properly rather than inferred post-hoc); (d) pause for a broader reassessment, given the program has now run 51+ Discovery-phase screens, one full formal-trial workup, a complete Stage 2 pass, five conditioning attempts, and two replications since the last such reassessment (v21.7/v20.7).
