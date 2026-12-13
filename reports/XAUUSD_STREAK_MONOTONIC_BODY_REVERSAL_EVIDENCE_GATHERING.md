# XAU/USD — Cross-Instrument Replication: Monotonic-Body Streak Reversal

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.78)
**Status:** Discovery-phase screen. Budget-free (Part II §II.12) — no variant budget consumed (XAU/USD-OHLC ledger, 0/60 used). **A genuinely clean statistical replication of MNQ's own strongest recent finding, with a materially weaker net-of-cost picture.**
**Scripts:** `scripts/xauusd_streak_monotonic_body_reversal_evidence_gathering.py`, `scripts/xauusd_streak_monotonic_body_replication_and_mae_mfe.py`

## 1. Motivation

A cross-instrument replication test of MNQ's own newly-found monotonic-body streak-reversal candidate (`MNQ_STREAK_MONOTONIC_BODY_REVERSAL`, v22.76-77, PROMISING/EXPLORATORY). Explicitly NOT an assumption the MNQ result transfers (Part I §2/§22) — built and tested fresh on XAU/USD's own NY-session data, with independently-reasonable parameter choices.

## 2. Mechanism

Identical to the MNQ version — a monotonic body-size progression (whether expanding or shrinking) reflects a directional push that has run its own natural course, favoring reversal.

## 3. Construction

NY-session-only, pure OHLC. Identical streak/shape logic to the MNQ script. Forward return signed onto streak direction, pooled across accelerating+decelerating (matching the MNQ screen's own pooled follow-up population). Standard dev 2020-2022 / validation 2023-2025 split.

## 4. Results

### Gross signed return

| Block | Horizon | n | mean | p |
|---|---|---|---|---|
| Dev | 5m | 10,262 | −0.000230 | 0.0000 |
| Dev | 10m | 10,262 | −0.000221 | 0.0000 |
| Dev | 15m | 10,262 | −0.000225 | 0.0000 |
| Val | 5m | 10,130 | −0.000193 | 0.0000 |
| Val | 10m | 10,130 | −0.000193 | 0.0000 |
| Val | 15m | 10,129 | −0.000195 | 0.0000 |

**All 6 cells decisively significant, same sign — the mechanism GENERALIZES to XAU/USD.**

### Per-year replication (15-minute horizon)

| Year | n | mean | p |
|---|---|---|---|
| 2020 | 3,426 | −0.000276 | 0.0000 |
| 2021 | 3,375 | −0.000169 | 0.0000 |
| 2022 | 3,461 | −0.000230 | 0.0000 |
| 2023 | 3,339 | −0.000189 | 0.0000 |
| 2024 | 3,388 | −0.000190 | 0.0000 |
| 2025 | 3,415 | −0.000207 | 0.0000 |

**6 of 6 years individually significant at p=0.0000 — the cleanest possible replication this program has produced on any candidate, on either instrument.**

### Trade-level MAE/MFE and net-of-real-cost

| Block | n | MAE | MFE | MFE/MAE | Gross net ret | Win rate | Net-of-cost ret | Net-of-cost p | Net-of-cost win rate |
|---|---|---|---|---|---|---|---|---|---|
| Dev | 10,262 | 1.2498 | 1.9470 | 1.558 | +0.4018 | 59.4% | +0.0086 | 0.7560 (n.s.) | 47.7% |
| Val | 10,129 | 1.7665 | 2.6843 | 1.520 | +0.5227 | 58.3% | +0.0901 | **0.0260 (SIG)** | 48.8% |

Net-of-cost uses the corpus's own real, bar-level bid/ask spread (per Part II §II.3's XAU/USD cost-realism standard), one round-turn spread crossing subtracted per trade.

## 5. Interpretation

**A genuinely nuanced result: the cleanest possible statistical replication, paired with a materially weaker net-of-cost picture than either of this program's other two star candidates.** The MFE/MAE ratio (1.558 dev, 1.520 validation) is remarkably close to the MNQ version's own (1.552, 1.461) — strong evidence this is a real, structurally similar cross-market phenomenon, not an MNQ-specific artifact. The 6/6-year replication, every single year significant at p=0.0000, is the cleanest this program has ever produced.

**However, net of XAU/USD's own real spread cost, the picture is much weaker than the gross statistics suggest.** Development's own net-of-cost mean is essentially zero (+0.0086) and far from significant (p=0.7560) — the real spread consumes roughly 98% of the gross edge. Validation clears significance (p=0.0260) but the net-of-cost win rate stays below 50% in both blocks (47.7%, 48.8%) — expectancy here comes entirely from the size of wins vs. losses (matching the favorable MFE/MAE ratio), not from a favorable win rate. This contrasts with the MNQ version, where the disclosed 1.5-point cost consumed only ~29-30% of the gross edge and BOTH blocks cleared net-of-cost significance individually.

**A plausible, disclosed explanation**: XAU/USD's own real transaction cost (median spread ≈0.37-0.41 price units) is a much larger fraction of this specific pattern's own small gross edge (≈0.40-0.52 units) than MNQ's disclosed cost is of its own considerably larger gross edge (≈5 points vs. 1.5-point cost) — the underlying mechanism appears genuinely real and cross-market, but XAU/USD's own execution economics make it far less tradable in its current, unrefined form.

**Classified PROMISING/EXPLORATORY for the statistical-existence claim (Question A/B) — genuinely strong, arguably the cleanest replication in the program's own history.** Explicitly NOT yet established as tradable on XAU/USD (Question C) — development's own net-of-cost result is not significant and near breakeven. This is valuable, honest cross-market confirmatory evidence for the underlying mechanism (strengthening confidence in the MNQ finding's own genuineness), while tempering any claim that the XAU/USD side is independently combinable as a diversification candidate without further refinement (e.g., a size-selectivity filter analogous to `MNQ_CAA1`'s own volume-tercile screen, not pursued here to avoid post-hoc rescue, Part I §12).

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout (XAU/USD-OHLC ledger, 0/60 used).
