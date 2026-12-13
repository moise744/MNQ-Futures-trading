# MNQ Roll-Implied-Spread Magnitude Classifier — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.289)
**Status:** Track B, OHLC-native price-structure search per owner redirect (2026-09-10). Budget-free Discovery-phase screen, no variant budget consumed. **PROMISING/EXPLORATORY for magnitude, decisively — a genuine two-gate pass with 6/6-year replication, zero dissent.**

## 1. Motivation

A genuinely fresh, academically-grounded, OHLC-ONLY (no volume needed) microstructure estimator never used anywhere in this program: Roll's (1984) implied effective bid-ask spread, estimated purely from the serial covariance of consecutive price changes: `spread_hat = 2 * sqrt(max(0, -Cov(dP_t, dP_{t-1})))`. The classical bid-ask-bounce account gives consecutive price changes a negative serial covariance purely from mechanical bouncing between the bid and ask, with the covariance's own magnitude directly informative about the effective spread — a genuinely different data channel from every volume-based liquidity/toxicity proxy already used in this program (VPIN, the activity-clustering ratio, overnight volume), since it requires no volume data at all.

**Mechanism (Question A/magnitude only, §6 — no directional claim)**: an elevated Roll-implied spread reflects a genuinely less liquid, more uncertain trading environment — plausibly a precursor to, or coincident indicator of, larger subsequent realized price moves, the same "coiled spring" account already validated via several independent data channels this program has used.

## 2. Construction

`scripts/mnq_roll_implied_spread_volatility_evidence_gathering.py`. RTH-only, pure OHLC. Trailing 20-bar rolling covariance of consecutive 1-minute close-to-close price changes, computed per-day (no cross-day contamination), shifted by one bar (strictly-prior-bars-only, no lookahead). Roll spread estimate terciled within each block; target = forward realized volatility (std of log returns) at 5/10/15-minute horizons. Standard dev 2020-2022/validation 2023-2025 split.

## 3. Pooled result — a decisive two-gate pass

| Block | Horizon | high_mean | low_mean | diff | p |
|---|---|---|---|---|---|
| Development | 5m | 0.000532 | 0.000444 | +0.000089 | **0.0000 (SIG)** |
| Development | 10m | 0.000567 | 0.000466 | +0.000101 | **0.0000 (SIG)** |
| Development | 15m | 0.000583 | 0.000476 | +0.000107 | **0.0000 (SIG)** |
| Validation | 5m | 0.000429 | 0.000376 | +0.000052 | **0.0000 (SIG)** |
| Validation | 10m | 0.000445 | 0.000398 | +0.000047 | **0.0000 (SIG)** |
| Validation | 15m | 0.000454 | 0.000406 | +0.000047 | **0.0000 (SIG)** |

Both blocks decisively significant at all 3 horizons, same sign (elevated Roll-implied spread → larger forward realized volatility), on very large samples (n≈94,000-129,000 per tercile per block, n≈282,000-283,000 bars total per block).

## 4. Year-by-year replication (10-minute horizon)

`scripts/mnq_roll_implied_spread_replication_by_year.py`:

| Year | diff | p |
|---|---|---|
| 2020 | +0.000135 | **0.0000 (SIG)** |
| 2021 | +0.000054 | **0.0000 (SIG)** |
| 2022 | +0.000065 | **0.0000 (SIG)** |
| 2023 | +0.000036 | **0.0000 (SIG)** |
| 2024 | +0.000031 | **0.0013 (SIG)** |
| 2025 | +0.000068 | **0.0000 (SIG)** |

**6 of 6 individual years significant, zero dissent** — matching the cleanest-possible replication shape this program has produced (comparable to the activity-clustering ratio, range-persistence, and VPIN classifiers).

## 4b. Directional companion test — NULL, exactly as pre-registered

`scripts/mnq_roll_implied_spread_direction_evidence_gathering.py`, matching this program's own established diligence pattern (every strong magnitude classifier gets its own directional companion test, e.g. VPIN v22.160, XAU BVC v22.224) — pre-registered expectation disclosed up front: the magnitude finding was expected NOT to imply a directional one.

| Block | Horizon | n | mean_ret | p |
|---|---|---|---|---|
| Development | 5m | 28,272 | −0.000040 | 0.1673 (ns, down) |
| Development | 10m | 28,272 | −0.000078 | 0.1307 (ns, down) |
| Development | 15m | 28,272 | −0.000104 | 0.1487 (ns, down) |
| Validation | 5m | 28,164 | +0.000021 | 0.3500 (ns, up) |
| Validation | 10m | 28,164 | +0.000024 | 0.5040 (ns, up) |
| Validation | 15m | 28,164 | +0.000040 | 0.4307 (ns, up) |

No cell approaches significance, and the sign flips entirely between blocks — exactly as pre-registered. The magnitude finding (§3-4) is unaffected.

## 5. Classification

**PROMISING/EXPLORATORY for magnitude, decisively** — a genuine two-gate pass corroborated by full 6/6-year replication with no exceptions, using a genuinely novel, academically-grounded data channel (Roll's own implied-spread estimator) not previously used anywhere in this program. **Explicitly Question A (magnitude) only — no directional claim.** A fifth independent confirmation of the "coiled spring"/illiquidity-precedes-volatility account, via a data channel requiring no volume at all — directly, cleanly applicable to any OHLC-only instrument or future dataset lacking reliable volume.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
