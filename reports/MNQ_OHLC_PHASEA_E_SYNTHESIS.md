# OHLC-Based Technical Edge Discovery Program — MNQ Phase A–E Synthesis

**RESEARCH_RULES.md v19.16. Consolidated synthesis of the program's first 14 Discovery-phase screens, at the owner's
own explicit request, before deciding whether/how to continue.** All work summarized here is Discovery-phase
(Part II §II.12) — no formal hypothesis has been pre-registered, no MNQ-OHLC variant budget has been spent
(0/60 used), and nothing below constitutes a claim of a validated trading edge.

## 1. What was tested

Fourteen genuinely distinct constructions across five phases of Part I §25's own research order, each following
the identical discipline: RTH-only (09:30–16:00 ET), pure OHLC (no volume, no MBO), a frozen construction tested
against a chronological development block (2020-2022) and a genuinely untouched validation block (2023-2025),
with promising or suspicious results checked further via parameter-robustness and year-by-year replication
before being described as encouraging (Part I §10/§11).

| # | Phase | Construction | Classification | Key result |
|---|---|---|---|---|
| 1 | A | Extreme-move z-score reversal | MARGINAL | Dev significant all 3 horizons (p≤0.0067); validation same-signed, fades (p≥0.48) |
| 2 | A | Consecutive-bar streak persistence | MARGINAL (weaker) | Dev significant streaks 3-4 (p≤0.015); validation patternless, tiny effects (~3-5bp) |
| 3 | A | Rejection/pin-bar candle geometry | NULL | No signal in either block, any horizon (best p=0.12) |
| 4 | A | Range compression → breakout | MARGINAL (weaker) | Dev significant "fade" (p≤0.0033); validation fully sign-flips |
| 5 | A | Prior-day high/low breakout | NULL (low power) | No significance; n≈570/block, weakest-powered screen |
| 6 | B | Swing-structure break (fractal K=3) | MARGINAL (downgraded) | Passed dev+val gates at 5m/10m + a K=2/K=5 robustness check — but year-by-year replication showed pooled significance was substantially one year (2020) + a pooling artifact of 3 weak years |
| 7 | B | Trend-structure transition (HH/HL vs LH/LL) | NULL | No significance anywhere, patternless signs |
| 8 | B | Reclaim after swing-structure break | MARGINAL | Dev significant 5m/15m (p≤0.025); validation stays signed but never significant |
| 9 | C | Opening-range breakout (15min) | NULL | No significance at 4 horizons, either block — consistent with the staleness gate |
| 10 | C | Day-of-week (Monday) | MARGINAL | Dev-insignificant/validation-significant asymmetry (Part I §10's own suspicious shape); year-by-year replication showed validation's significance was substantially one year (2023) |
| 11 | C | Closing-window behavior | NULL | No significance; sign flips between blocks |
| 12 | D | Volatility-regime × extreme-move mechanism | MARGINAL | Dev HIGH-vol decisively significant (p≤0.0020) vs. LOW-vol weak; validation clears no cell in either regime |
| 13 | D | Volatility-regime × swing-structure break | MARGINAL | Identical shape to #12 on an unrelated mechanism — dev HIGH-vol significant (p≤0.026), validation borderline (best p=0.0500) |
| 14 | E | Multi-timeframe (15m HTF + 1m LTF pullback) | NULL (high power) | No significance anywhere at n>141,000/block — among the cleanest nulls in the program |

**Tally: 0 SUPPORTED, 0 PROMISING/EXPLORATORY (one reached that bar transiently at #6, honestly downgraded),
6 MARGINAL, 6 NULL, 2 lower-power NULL.**

## 2. The central cross-cutting finding: this program's weak signals concentrate in an unusual 2020-2022 volatility regime

This is the single most load-bearing, well-evidenced conclusion from the first 14 screens, built from several
independent angles rather than one result:

- **Three of five Phase A screens** (#1, #2, #4) that showed any development-block signal at all shared the
  same shape: a real, if small, reversal/fade effect that faded or reversed under validation.
- **Screen #6 (swing-structure break)** made this concrete and quantitative: its own pooled development
  significance was traced, via year-by-year replication, substantially to 2020 alone (the COVID crash and
  V-shaped recovery); its pooled validation significance was a pooling artifact of three individually
  insignificant years.
- **Screen #10 (day-of-week/Monday)** independently reproduced the identical shape on a completely unrelated
  construction: validation's own pooled significance traced substantially to 2023 alone.
- **Screens #12 and #13 (Phase D, volatility-regime conditioning)** made the mechanism explicit and
  directly testable: on two structurally unrelated base mechanisms, the development-block effect was
  overwhelmingly concentrated in the HIGH-volatility half of each block's own days, while the LOW-volatility
  half showed little or nothing. Validation's own HIGH-vol regime came close in one case (p=0.0500) but neither
  cleared significance.

**Taken together**: this is not one candidate's own idiosyncratic failure. It is a consistent pattern, observed
independently via at least four different analytical routes (pooled-vs-split comparison, year-by-year
replication ×2, and direct volatility-regime conditioning ×2), that whatever small reversal/mean-reversion
tendencies exist in this 2020-2025 MNQ 1-minute dataset are disproportionately artifacts of a handful of
unusually volatile episodes — principally the COVID crash/recovery (2020) and, to a lesser extent, the 2022
rate-hiking selloff — rather than a stable, generally-present market behavior. This is now a well-evidenced
**reasonable hypothesis** (Part VI classification) about the dataset's own character, not yet a tested claim in
its own right — Section 4 below discusses what a direct test would require.

## 3. A secondary methodological finding, now doubly confirmed

Two independent within-program instances (screens #6 and #10) showed that **a candidate passing one honest
dev/validation split is not immune to a second, finer split still overstating the same result** — this is now
recorded as a standing lesson (`feedback_check_split_sample_before_trusting_pooled_result`, updated twice this
session) that generalizes beyond this specific program. Both instances were caught by the identical
pre-committed discipline: run a year-by-year replication before reporting any split-passing result as
encouraging. This discipline earned its keep twice in one session and should remain standard practice for any
future split-passing MNQ or XAU/USD candidate.

## 4. What has NOT been tested (honest scope statement)

- **Phase E is sampled with only one construction** (HTF-trend/LTF-pullback); Part I §25's own family includes
  further multi-timeframe pairings not yet tried (e.g. a longer HTF, a more selective LTF entry).
- **Phase F (controlled combinations)** has not been started at all — combining already-individually-tested
  components (e.g. price + volatility, price + time) per Part I §25's own explicit ordering, which requires
  each component to have "earned its own place individually" first; given the current record, no individual
  Phase A-C component has cleared that bar convincingly enough to justify a combination yet.
- **Phase G (ML-assisted discovery)** has not been started; per Part I §25, it comes only after manual phases
  are genuinely worked through.
- **The volatility-regime-concentration hypothesis itself has not been directly, formally tested** — Sections 2
  above describes an emergent pattern across several *different* screens' own incidental findings, not a single
  purpose-built test of "does a 2020-2022-style volatility regime, specifically, carry a detectable directional
  signal on its own terms." That would be a natural, well-motivated next candidate if this program continues.
- **XAU/USD's own independent track has not been started at all** — per Part I §25, its own research order only
  begins "after the MNQ track is sufficiently developed," and no parameters or findings from MNQ transfer.
- **Realistic cost-net analysis has not been performed on any candidate** — moot at this stage since none has
  cleared the bar for SUPPORTED, but worth noting explicitly: even the strongest historical dev-block point
  estimates in this record (2-6 basis points at 5-15 minute horizons) are in the range that would plausibly not
  survive realistic MNQ spread/commission/slippage costs even if statistically confirmed.

## 5. Honest overall assessment (Part VI communication standards)

**Established fact**: 14 genuinely distinct, no-lookahead-verified constructions have been tested against a
consistent dev/validation split; none has survived to SUPPORTED. **Statistical evidence**: the
volatility-regime-concentration pattern is real and independently corroborated across multiple analytical
routes, as described in Section 2. **Reasonable hypothesis, not yet tested directly**: this program's OHLC-only
data, at 1-minute resolution, on RTH MNQ 2020-2025, does not appear to contain an easily-discoverable,
temporally-stable directional edge via the specific mechanisms tried so far — the positive-looking exceptions
found are best explained as artifacts of an unusually volatile few years rather than durable structure. This is
a genuinely valuable research product in its own right (Part I §1's own "a well-documented no is valuable"
standard) — but it is a documented negative result on the specific space searched, not proof that no OHLC-only
edge exists anywhere in the broader technical-analysis family list.

## 6. Options for the owner's own next decision

This document does not recommend one option over another — that choice belongs to the owner, per the
session-start protocol's own emphasis on owner direction for major redirects:

1. **Continue MNQ Discovery** — a purpose-built test of the volatility-regime hypothesis itself (Section 4),
   further Phase E multi-timeframe variants, or Phase F combinations once a stronger individual component
   exists to combine.
2. **Begin the XAU/USD track** — genuinely independent research, no parameter inheritance from MNQ, following
   its own Phase A-G order from scratch.
3. **Extend MNQ's own data coverage first** — the corpus is currently capped at 2025-12 with no Databento
   credentials available in this environment to extend it; obtaining fresh credentials would allow testing
   whether the 2020-2022-concentration finding is itself an artifact of the specific historical window studied,
   or a genuine, ongoing feature of calmer post-2022 markets specifically.
4. **Pause entirely** and revisit this program at a later date, with this synthesis as the standing record of
   what has and has not been tried.

No MNQ-OHLC variant budget has been consumed by any of this session's work (0/60 remains) — every option above
starts from a genuinely fresh position, not a depleted one.
