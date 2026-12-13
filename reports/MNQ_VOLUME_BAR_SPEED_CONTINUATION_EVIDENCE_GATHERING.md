# MNQ Volume-Bar Speed (Fill-Rate) Continuation — Alternative-Sampling Directional Discovery Track

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.308+)
**Status:** Alternative-sampling directional discovery track for MNQ (owner-directed, 2026-09-10). Screen #3. Budget-free Discovery-phase screen, no variant budget consumed. **MARGINAL (FAST subset, 1-bar horizon); NULL (SLOW subset, all horizons).**

## 1. Motivation

A genuinely activity-native mechanism with NO fixed-time-bar analogue at all: the SPEED at which a volume bar fills (real elapsed clock time to accumulate the bar's own fixed volume threshold). This state variable does not exist in clock-time bar space (every 1-minute bar takes exactly one minute by construction) — it is a direct, distinctive product of sampling by activity instead of time.

**Mechanism, both tested equally, both speed regimes**: CONTINUATION (a burst of urgent, concentrated one-sided flow reflects genuine, still-unfolding urgency) vs. EXHAUSTION/REVERSAL (the burst itself is the climax, absorbed once the bar closes).

## 2. Construction

`scripts/mnq_volume_bar_speed_continuation_evidence_gathering.py`. Reuses `build_volume_bars()` verbatim (83,108 bars). Bar duration = real elapsed seconds between the bar's own start and end timestamps; causally z-scored against a trailing 1,100-bar window of prior durations. FAST = bottom decile (fills quickly, median 120s vs. 300s overall); SLOW = top decile (fills slowly, median 840s). Direction = sign(close − open). Forward return in volume-bar units (1/3/5 bars forward), signed onto the triggering bar's own direction.

## 3. Result

**FAST subset**:

| Block | Horizon | n | mean | p |
|---|---|---|---|---|
| Development | 1 vol-bar | 4,092 | +0.000005 | 0.7873 (ns, continuation) |
| Development | 3 vol-bar | 4,092 | +0.000019 | 0.6340 (ns, continuation) |
| Development | 5 vol-bar | 4,092 | +0.000049 | 0.3907 (ns, continuation) |
| Validation | 1 vol-bar | 4,141 | +0.000077 | **0.0007 (SIGNIFICANT, continuation)** |
| Validation | 3 vol-bar | 4,141 | +0.000058 | 0.1100 (ns, continuation) |
| Validation | 5 vol-bar | 4,141 | +0.000046 | 0.3147 (ns, continuation) |

The 1-bar horizon hits the dev-insignificant/validation-significant same-sign asymmetry Part I §10 flags as suspicious — escalated immediately to a year-by-year check.

**SLOW subset**:

| Block | Horizon | n | mean | p |
|---|---|---|---|---|
| Development | 1 vol-bar | 4,092 | −0.000087 | **0.0053 (SIGNIFICANT, reversal)** |
| Development | 3 vol-bar | 4,092 | −0.000018 | 0.8647 (ns, reversal) |
| Development | 5 vol-bar | 4,092 | +0.000012 | 0.7573 (ns, continuation) |
| Validation | 1 vol-bar | 4,142 | −0.000012 | 0.5147 (ns, reversal) |
| Validation | 3 vol-bar | 4,142 | +0.000018 | 0.6080 (ns, continuation) |
| Validation | 5 vol-bar | 4,142 | +0.000041 | 0.4353 (ns, continuation) |

Development's own 1-bar reversal fades (not flips) in validation — the program's own standard MARGINAL-but-not-escalated shape (validation stays same sign, non-significant), not the suspicious asymmetry.

## 4. Year-by-year replication (FAST subset, 1 volume-bar)

`scripts/mnq_volume_bar_speed_fast_replication_by_year.py`.

| Year | n | mean | p | Lean |
|---|---|---|---|---|
| 2020 | 1,306 | −0.000058 | 0.2800 | reversal (dissent) |
| 2021 | 1,393 | +0.000050 | 0.1660 | continuation |
| 2022 | 1,395 | +0.000029 | 0.5620 | continuation |
| 2023 | 1,364 | +0.000041 | 0.2347 | continuation |
| 2024 | 1,401 | +0.000059 | **0.0413 (SIGNIFICANT)** | continuation |
| 2025 | 1,377 | +0.000044 | 0.3593 | continuation |

5 of 6 years lean continuation (only 2020 dissents), only 2024 individually significant — a reasonably sign-consistent, power-limited replication (n≈1,300-1,400/year), not the "pooled significance traces to one unusual year" contradiction pattern this program has repeatedly calibrated against.

## 5. Classification

**FAST subset, 1-bar horizon: MARGINAL** — a real, sign-consistent shape (5/6 years agree) that does not clear the two-gate standard (development's own pooled result never approaches significance) — flagged as a modestly more encouraging candidate than most non-two-gate-passing screens in this program, given the year-by-year consistency, but not escalated further this session. Longer horizons (3/5 bars) show no comparable pattern.

**SLOW subset: NULL** — the one significant development cell (1-bar reversal) fades to non-significance in validation without a suspicious asymmetry requiring escalation.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched.
