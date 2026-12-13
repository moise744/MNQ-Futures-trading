# MNQ Tweezer Top/Bottom — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.348+)
**Status:** Track B, an eleventh fresh BASE mechanism this segment. Budget-free Discovery-phase, no variant budget consumed. **Statistical existence (Questions A/B): PROMISING/EXPLORATORY, decisively. Tradability (Question C): REJECTED, decisively — net of realistic cost, both blocks are significantly negative, and the trade-level MAE/MFE shows no favorable excursion profile to exploit.**

## 1. Motivation

Tests the classical "Tweezer Top" / "Tweezer Bottom" candlestick pattern — two consecutive bars whose own highs (or lows) closely match — genuinely distinct from every other level-matching construction already tested this program: double-top/bottom neckline (v22.184, NULL, uses two CONFIRMED SWING points, potentially bars apart) and level fatigue/repeated tests (v22.109/318, which bucket touches of an already-established multi-bar level, not a fresh two-bar match).

**REVERSAL account** (classical reading): two consecutive bars failing to extend beyond a just-set extreme signals fresh, immediate rejection at that exact price. **CONTINUATION account** (staleness gate): a widely-taught pattern; if priced in, the brief pause is consolidation before the shared extreme is broken. Both tested equally.

## 2. Construction

`scripts/mnq_tweezer_pattern_evidence_gathering.py`. RTH-only, pure OHLC. Tolerance = 0.10× a causal, trailing 20-bar average bar range. Tweezer-top event: bar i and bar i-1 both have their own high within tolerance (matched highs); tweezer-bottom: matched lows. Fires at bar i's own close — fully causal.

## 3. Primary Result

| Block | REVERSAL | CONTINUATION |
|---|---|---|
| Dev (n=76,344) | **SIG at all 3 horizons** (5m p=0.0000, 10m p=0.0040, 15m p=0.0040) | mirror image |
| Validation (n=76,903) | 5m ns (p=0.4520), **10m SIG (p=0.0413)**, 15m ns (p=0.2807) | mirror image |

At the 10-minute horizon, BOTH blocks are independently significant with the SAME sign (REVERSAL/fade) — a genuine two-gate pass, though the gross log-return magnitude is tiny (~0.0013% per 10 minutes).

## 4. Year-by-year replication (10m, REVERSAL)

6 of 6 years reversal-signed, zero dissent: 2020 p=0.0227 (SIG), 2021 p=0.0840, 2022 p=0.2247, 2023 p=0.0100 (SIG), 2024 p=0.3600, 2025 p=0.5867. Full sign consistency across every year.

## 5. Parameter-robustness grid (10m, REVERSAL, pooled 2020-2025)

Tolerance fraction swept {0.05, 0.10 (original), 0.15, 0.20}: all 4 cells positively signed, 3/4 individually significant (the tightest, 0.05, a near-miss at p=0.0840, not a sign reversal). The original choice sits well within the stable region, matching 0.15 almost exactly in magnitude.

## 6. Trade-level MAE/MFE and realistic-cost check (10m, fade entry)

| Block | Mean MFE | Mean MAE | MFE/MAE | Gross mean | Win rate | Net of 1.5pt cost |
|---|---|---|---|---|---|---|
| Dev | 18.500pt | 17.926pt | 1.032 | +0.3266pt (p=0.0033) | 50.0% | **−1.1734pt (p=0.0000, SIGNIFICANT)** |
| Validation | 19.894pt | 19.551pt | 1.018 | +0.2292pt (p=0.0673) | 49.7% | **−1.2708pt (p=0.0000, SIGNIFICANT)** |

MFE/MAE sits at essentially exact parity in both blocks (1.018-1.032) — no favorable excursion shape, consistent with the "competitive equilibrium prices a naive pattern to near break-even" signature this program has read elsewhere (e.g. v21.4). Win rate is a coin flip (~50%). Net of the disclosed 1.5-point MNQ round-turn cost, BOTH blocks are decisively, significantly NEGATIVE — not a power limitation (p=0.0000 in both), a clean rejection: the gross edge (0.23-0.33 points) is far too small relative to the cost floor to begin with.

## 7. Classification

**Statistical existence (Questions A/B): PROMISING/EXPLORATORY, decisively** — a genuine two-gate pass at 10m on an enormous, well-powered sample (n≈76,000/block), 6/6-year sign consistency with zero dissent, and a clean parameter-robustness pass. One of the more thoroughly-corroborated non-two-gate-failing directional findings this program has produced at the gross-statistics level.

**Tradability (Question C): REJECTED, decisively** — MFE/MAE at parity in both blocks, gross edge far too small (0.23-0.33 points) to clear the disclosed 1.5-point round-turn cost, net-of-cost mean significantly negative in both blocks. Joins the program's own established family of statistically-real-but-untradable candidates (hourly-mark reversal v22.57-60, Three Soldiers/Crows v22.122, spread-spike-direction v22.156).

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched.
