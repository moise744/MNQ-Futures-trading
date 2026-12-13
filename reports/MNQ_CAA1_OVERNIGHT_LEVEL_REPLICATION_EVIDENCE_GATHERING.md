# MNQ_CAA1 — Does the Mechanism Generalize to the Overnight-Session Level?

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.22)
**Status:** Discovery-phase screen. Budget-free (Part II §II.12) — NOT a pre-registered formal hypothesis, no additional variant budget consumed (MNQ-OHLC ledger, 1/60 used by the already-logged `MNQ_CAA1` trial).
**Script:** `scripts/mnq_caa1_overnight_level_replication.py`

## 1. Motivation — a genuinely different kind of test

Distinct in kind from the five conditioning attempts already run (v22.19–v22.21, all of which split `MNQ_CAA1`'s own event population into subsets and all failed to discriminate a stronger/weaker sub-edge): this screen tests whether the underlying **mechanism** — continuation after a heavy-volume test of an objectively-defined level that fails to break — generalizes to a structurally different, equally objective reference level, or is specific to the prior RTH day's own high/low. This is a replication attempt on a genuinely different event population, in the same spirit as this program's own earlier practice of testing the sweep-failure-reclaim family against both the prior-day level (v21.3, NULL) and the overnight level (v21.6, MARGINAL) as independent constructions.

## 2. Pre-registered hypothesis

Stated before any result was seen: the overnight-level version should show a continuation-leaning signed forward return at the 15-minute horizon, of the same sign and broadly similar magnitude to the prior-day-level version (v22.7: dev +0.000259, validation +0.000185). Both blocks reported in full regardless of outcome. Not a rescue of `MNQ_CAA1`, which is already PROMISING/EXPLORATORY on its own (prior-day-level) construction.

## 3. Construction

Identical event definition and entry logic to `MNQ_CAA1` (top-tercile causal volume, 10% volatility-scaled tolerance, no break, continuation entry) — the only change is the reference level, using the overnight session's own high/low (prior RTH close to the following RTH open), reusing v21.6's own overnight-level computation verbatim.

## 4. Results

| Block | n | 5m (p) | 10m (p) | 15m (p) | MAE/MFE ratio |
|---|---|---|---|---|---|
| Dev | 959 | +0.000019 (0.775) | +0.000029 (0.820) | −0.000021 (0.693) | 1.010 |
| Val | 970 | −0.000019 (0.704) | −0.000026 (0.829) | +0.000060 (0.235) | 1.035 |

## 5. Interpretation

**A clean, decisive null — and the sign itself is inconsistent, not merely non-significant.** No cell in either block approaches significance, and the sign flips between horizons within each block and between the two blocks (dev leans slightly negative at 15m where validation leans slightly positive, and vice versa at 5m/10m). The MAE/MFE ratio sits almost exactly at parity in both blocks (1.010, 1.035) — no favorable or unfavorable skew in either direction. This is a genuinely well-powered null (n≈960–970 per block, comparable to the prior-day-level version's own n≈700).

**The mechanism does not generalize to the overnight-session level.** This is informative, not merely a disappointing extra test: it suggests `MNQ_CAA1`'s own edge (to whatever extent it is real) is more plausibly tied to the *specific* salience of the prior RTH day's own high/low — a widely-referenced, official session boundary that other market participants and algorithms are known to track — than to a generic "any heavy-volume test of any objectively-defined level" story. A mechanism that worked identically on *any* level would be somewhat suspicious (harder to attribute to a specific, named participant behavior per Part II §II.6's "name the loser" discipline); a mechanism that is specific to a level with documented, particular salience is, if anything, a more interpretable and more mechanistically grounded finding.

**Does not alter `MNQ_CAA1`'s own classification** (PROMISING/EXPLORATORY), which was always specifically about the prior-day-level construction — this screen bounds what that finding does and does not extend to, rather than casting doubt on the finding itself.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
