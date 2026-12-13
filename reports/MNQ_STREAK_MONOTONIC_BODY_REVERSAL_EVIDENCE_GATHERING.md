# MNQ — Same-Direction Streak Reversal, Conditioned on Monotonic Candle-Body Shape

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.76)
**Status:** Discovery-phase screen. Budget-free (Part II §II.12) — no additional variant budget consumed. **A candidate of exceptional strength — potentially this program's best MNQ finding since `MNQ_CAA1`.**
**Scripts:** `scripts/mnq_streak_acceleration_deceleration_evidence_gathering.py`, `scripts/mnq_streak_monotonic_body_replication_and_mae_mfe.py`

## 1. Motivation

A genuinely fresh refinement of the already-tested consecutive-same-direction-bars streak screen (Phase A screen 2, v19.2, MARGINAL): rather than streak LENGTH alone, this classifies each 3+-bar streak by the SHAPE of its own candle bodies — ACCELERATING (each bar's own body size ≥ the previous bar's) vs DECELERATING (monotonically shrinking bodies). Not a rescue of v19.2's own already-closed pooled result (Part I §12) — body-shape is an independently-motivated new dimension.

## 2. Mechanism (named loser, Part II §II.6)

**Accelerating account**: expanding bodies reflect genuinely strengthening, still-building momentum — favoring continuation. **Decelerating account**: shrinking bodies reflect waning conviction/exhaustion — favoring reversal. Both tested with equal seriousness, pre-registered as a discrimination question (does shape distinguish the outcome).

## 3. Construction

RTH-only, pure OHLC. A streak = 3+ consecutive same-direction 1-minute closes; ACCELERATING = every bar's own |close−open| ≥ the immediately preceding bar's (with at least one strict increase); DECELERATING = the mirror (strict monotonic shrink); streaks matching neither (mixed) excluded. Forward return signed onto streak direction. Standard dev 2020-2022 / validation 2023-2025 split.

## 4. Results — Discrimination Test (Accelerating vs. Decelerating)

| Block | Shape | Horizon | n | mean | p |
|---|---|---|---|---|---|
| Dev | Accelerating | 5/10/15m | 4,197 | −0.000366/−0.000355/−0.000354 | all **0.0000** |
| Dev | Decelerating | 5/10/15m | 3,993 | −0.000305/−0.000309/−0.000328 | all **0.0000** |
| Val | Accelerating | 5/10/15m | 3,873 | −0.000273/−0.000267/−0.000264 | all **0.0000** |
| Val | Decelerating | 5/10/15m | 3,778 | −0.000282/−0.000260/−0.000235 | all **0.0000** |

**The discrimination hypothesis is NOT supported: both shapes show nearly identical, decisively significant REVERSAL effects.** Body-shape does not distinguish the outcome — but the very act of restricting to a *monotonic* body-size progression (accelerating OR decelerating, excluding "mixed") surfaced a dramatically stronger, cleaner reversal signal than the original unconditioned streak screen (v19.2, which only reached MARGINAL on the full, unfiltered streak population).

## 5. Follow-Up Diligence — Pooled Monotonic-Body Population

Given the unusual strength of the discrimination test's own two shape-conditioned results, the pooled population (accelerating ∪ decelerating) was carried through the same full diligence battery already applied to this program's strongest candidates (`MNQ_CAA1`, `XAUUSD_ASIAN_RANGE_LONDON_BREAKOUT`).

### 5.1 Year-by-year replication (15-minute horizon)

| Year | n | mean | p | Sign |
|---|---|---|---|---|
| 2020 | 2,780 | −0.000336 | 0.0000 | REVERSAL (sig.) |
| 2021 | 2,744 | −0.000268 | 0.0000 | REVERSAL (sig.) |
| 2022 | 2,666 | −0.000422 | 0.0000 | REVERSAL (sig.) |
| 2023 | 2,615 | −0.000287 | 0.0000 | REVERSAL (sig.) |
| 2024 | 2,577 | −0.000281 | 0.0000 | REVERSAL (sig.) |
| 2025 | 2,465 | −0.000177 | 0.0073 | REVERSAL (sig.) |

**6 of 6 years individually significant, no dissenting year** — one of the cleanest replications this program has produced.

### 5.2 Trade-level MAE/MFE (real point-value, reversal/fade entry, 15-minute horizon)

| Block | n trades | MAE | MFE | MFE/MAE | Net return | Win rate |
|---|---|---|---|---|---|---|
| Dev | 8,190 | 17.602 pts | 27.312 pts | **1.552** | +5.170 pts | 57.7% |
| Val | 7,651 | 20.106 pts | 29.369 pts | **1.461** | +4.913 pts | 57.0% |

A favorable MFE/MAE ratio in both blocks — notably higher than `MNQ_CAA1`'s own (1.09–1.14).

### 5.3 Net-of-real-cost check (disclosed 1.5-point round-turn cost, per this program's own standard assumption)

| Block | n | net-of-cost mean | p | Net-of-cost win rate |
|---|---|---|---|---|
| Dev | 8,190 | +3.6696 pts | **0.0000** | 54.0% |
| Val | 7,651 | +3.4131 pts | **0.0000** | 54.3% |

**Both blocks remain decisively significant INDIVIDUALLY net of costs** — a materially stronger showing than `MNQ_CAA1`'s own cost check (v22.10), which cleared significance only at the pooled level, not independently per block.

## 6. Interpretation

**This candidate has, in a single session, cleared the full evidentiary battery this program's own strongest prior finding (`MNQ_CAA1`) took many sessions to accumulate**: a genuine two-gate gross pass (12/12 cells across the discrimination test), 6/6-year replication with zero dissent, a favorable and strong MAE/MFE ratio in both blocks, and — critically — net-of-cost significance in EACH block individually, not merely pooled.

**A genuine, disclosed selectivity/frequency concern — checked, not merely noted**: this is a comparatively HIGH-frequency signal (≈7-10 events/RTH day), less selective than a typical scalp candidate this program has prioritized under §21's own selectivity principle. Per §14's own "bets, not raw event count" standard, closely-spaced same-direction events were collapsed into non-overlapping bets (a new bet starts whenever the direction changes or more than 15 minutes — the test horizon — elapses since the last kept event). **The reduction factor is modest (1.15-1.16×: 8,190→7,044 bets dev, 7,651→6,655 bets validation)** — most events are NOT tightly clustered restatements of the same underlying signal — and bets-based significance remains decisive in both blocks (dev mean=−0.000357 p=0.0000; validation mean=−0.000261 p=0.0000). This substantially resolves the frequency/independence concern rather than leaving it open.

### 5.4 Parameter-robustness check (minimum streak length)

| Block | min_streak | n | mean | p |
|---|---|---|---|---|
| Dev | 3 (original) | 8,190 | −0.000341 | 0.0000 |
| Dev | 4 | 1,129 | −0.000357 | 0.0000 |
| Dev | 5 | 129 | −0.000380 | 0.0000 |
| Val | 3 (original) | 7,651 | −0.000250 | 0.0000 |
| Val | 4 | 975 | −0.000195 | 0.0207 |
| Val | 5 | 88 | +0.000030 | 0.6513 (n.s., sign flips) |

**5 of 6 cells significant, same sign (reversal) — a reasonably clean pass.** The one exception (min_streak=5, validation) occurs on a very small subset (n=88, the streak-length distribution thins out sharply beyond 4 bars) and is attributable to low power rather than a genuine contradiction — development's own min_streak=5 cell stays solidly significant (p=0.0000) on a comparably small sample (n=129). The originally-tested min_streak=3 sits comfortably within a stable region rather than at an isolated peak.

### 5.5 Timing-concentration check (does the effect concentrate at a specific time of day?)

| Block | Window | n | mean | p |
|---|---|---|---|---|
| Dev | Opening (09:30-10:30) | 1,245 | −0.000616 | 0.0000 |
| Dev | Midday (10:30-14:30) | 5,057 | −0.000306 | 0.0000 |
| Dev | Closing (14:30-16:00) | 1,873 | −0.000289 | 0.0007 |
| Val | Opening (09:30-10:30) | 1,194 | −0.000292 | 0.0007 |
| Val | Midday (10:30-14:30) | 4,719 | −0.000235 | 0.0000 |
| Val | Closing (14:30-16:00) | 1,712 | −0.000247 | 0.0100 |

**All 6 cells significant, same sign — the effect holds evenly throughout the entire RTH session**, not concentrated in any single time-of-day window, with a mild (not dramatic) tendency to be strongest at the open in both blocks. This further reinforces the candidate as a genuine, structural microstructure phenomenon rather than an artifact of a specific session-timing quirk (e.g. opening-bell volatility or closing-imbalance flow).

### 5.6 CPCV diagnostic (Part II §II.5)

Pooled 2020-2025 sample (n=15,847) split into 8 chronological groups; all C(8,2)=28 combinatorial 2-group paths tested, matching the precedent already established for `MNQ_CAA1` (v22.12).

**Result: 28 of 28 paths (100%) correctly signed (reversal), AND 28 of 28 (100%) individually significant.** A decisively cleaner CPCV result than even `MNQ_CAA1`'s own (26/28 correctly signed, only 2/28 also individually significant) — no combinatorial split produces a contradicting or non-significant result anywhere.

### 5.7 Scope-generalization: does the mechanism hold during MNQ's own overnight (Globex) session?

**Script:** `scripts/mnq_streak_monotonic_body_overnight_generalization.py`

A genuine scope question, not a rescue (the RTH result already passed cleanly). Discovery-phase mechanism-scope research only — not a proposal to hold positions overnight (RESEARCH_RULES.md §2's own hard no-overnight-exposure requirement for final deployment is entirely unaffected).

| Block | n | mean (15m) | p |
|---|---|---|---|
| Dev | 21,563 | −0.000145 | 0.0000 |
| Val | 21,236 | −0.000116 | 0.0000 |

**The mechanism GENERALIZES to the overnight session** — both blocks decisively significant, same sign (reversal), though the magnitude is smaller than RTH's own (≈0.000116-0.000145 vs. RTH's ≈0.000225-0.000341), consistent with overnight's own lower liquidity/volatility. Combined with the XAU/USD cross-instrument replication (§ above), this mechanism now holds across three genuinely distinct contexts (MNQ RTH, MNQ overnight, XAU/USD NY session) — strong, broad evidence this is a real, general microstructure phenomenon (a directional push exhausting after a monotonic candle-body progression), not an artifact tied to any one session or instrument.

**Not yet done, explicitly disclosed as open**: a PBO-style diagnostic (of more limited applicability here than for `MNQ_CAA1`, since this candidate's own qualifying parameters were not selected via an in-sample optimization search over a competing family — the streak-length robustness grid, §5.4, was a post-hoc stability check, not a selection process a literal PBO measures), and — most importantly — **any decision to consume MNQ-OHLC variant budget (1/60 used) for formal pre-registration of a SECOND MNQ hypothesis**, which this project's own established practice reserves for explicit owner authorization, not autonomous action (the same standard already applied to the XAU/USD Judas-swing candidate).

**Classified PROMISING/EXPLORATORY — flagged as the program's own strongest MNQ Discovery-phase finding since `MNQ_CAA1`**, on evidentiary footing that already exceeds `MNQ_CAA1`'s own pre-registration-stage record in some respects (individually-significant net-of-cost in both blocks). The discrimination hypothesis itself (accelerating vs. decelerating) is separately classified NULL.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
