# MNQ Daily Lag-1 Return Autocorrelation, Volume-Timing Conditioned — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.363+)
**Status:** Track B, a twenty-first fresh BASE mechanism this segment. Budget-free Discovery-phase, no variant budget consumed. **MARGINAL for REVERSAL (unconditioned); the AFTERNOON-heavy conditioning shows a modestly encouraging, non-two-gate-passing discrimination.**

## 1. Motivation

Tests the simplest possible daily-resolution construction never yet tested on its own — yesterday's own full-session return predicting today's own full-session return (a plain lag-1 daily autocorrelation). Genuinely distinct from the already-tested 3-day streak-continuation screen (v22.137, NULL, requires a streak reaching length 3) and week-over-week return persistence (v22.242, NULL, weekly not daily resolution). Paired with a genuinely fresh conditioning variable: whether yesterday's own volume was concentrated in the AFTERNOON or the MORNING.

**CONTINUATION account:** a genuine directional day reflects real information continuing to be priced in. **REVERSAL account:** a full session's own move is often overextended by the close, correcting the next day. Both tested equally, and for both volume-timing regimes.

## 2. Construction

`scripts/mnq_daily_lag1_return_volume_timing_evidence_gathering.py`. Daily resolution. prior_day_dir = sign(yesterday's own full-session return); volume_skew = (afternoon volume − morning volume) / total volume (RTH-open/10:30 ET split), terciled. Forward return = today's own full RTH-session return.

## 3. Result

**Unconditioned:**

| Block | REVERSAL |
|---|---|
| Dev (n=774) | **SIG** (p=0.0067) |
| Validation (n=773) | ns, same (reversal) sign (p=0.5847) |

**Volume-timing conditioned (REVERSAL account):**

| Tercile | Dev | Validation |
|---|---|---|
| MORNING_heavy | ns (p=0.8227) | ns (p=0.3720, wrong-signed) |
| MID | ns (p=0.5567) | ns (p=0.8033) |
| AFTERNOON_heavy | **SIG** (p=0.0007) | ns, correctly signed, largest magnitude of the three (p=0.1860) |

The AFTERNOON-heavy tercile carries essentially all of the development-block signal, and remains the largest-magnitude, correctly-signed cell in validation — not individually significant, but a genuinely more encouraging shape than the other two terciles, which show no consistency at all.

## 4. Classification

**MARGINAL for the unconditioned REVERSAL account** — the program's own well-established "real dev effect, fades in validation" shape. **The AFTERNOON-heavy conditioning is a modestly encouraging, non-two-gate-passing discrimination** — the account (late-session volume reflects genuine conviction that carries overnight, then over-extends and reverses) held its own ordering in both blocks, though validation's own cell does not clear significance. Not escalated to year-by-year replication or robustness work this session.

## 5. Follow-up: year-by-year replication of the AFTERNOON-heavy cell

`scripts/mnq_daily_lag1_afternoon_heavy_replication_by_year.py`. A deliberate exception per the established precedent (v19.21, v22.49-50) of checking a candidate whose own ordering held consistently across both blocks before drawing further conclusions.

| Year | n | Mean | Sign | p-value |
|---|---|---|---|---|
| 2020 | 125 | +0.003845 | reversal | **0.0000 SIG** |
| 2021 | 57 | +0.001005 | reversal | 0.6453 |
| 2022 | 103 | +0.000734 | reversal | 0.4300 |
| 2023 | 71 | −0.000593 | continuation | 0.5033 |
| 2024 | 69 | −0.000302 | continuation | 0.9707 |
| 2025 | 90 | +0.002681 | reversal | 0.1153 |

4 of 6 years lean reversal, 2 dissent (2023, 2024, both weakly). Only 2020 is individually significant, and its own effect size (+0.003845) is 3-5× larger than any other year — the pooled development-block significance for this tercile (p=0.0007) traces substantially to 2020 alone, the classic single-year-concentration pattern this program has repeatedly calibrated against (v19.30's own placebo diagnostic: ~26.5% chance of at least one nominally-significant year purely by chance across six independent tests).

**Revised interpretation**: the AFTERNOON-heavy discrimination is tempered, not retracted — a real texture worth disclosing (4/6 years correctly signed), but the pooled development significance is not a robust, broadly-reproducible effect; it is substantially a 2020-specific phenomenon. Does not change the overall MARGINAL classification, but the "modestly encouraging" characterization from the primary result is downgraded to a weaker, single-year-driven signal.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched.
