# MNQ Volume-Bar Streak Persistence — Alternative-Sampling Directional Discovery Track

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.306+)
**Status:** New track — alternative-sampling directional discovery for MNQ (owner-directed, 2026-09-10). Screen #1. Budget-free Discovery-phase screen, no variant budget consumed. **NULL.**

## 0. Track scope and data-availability disclosure

The owner directed a dedicated track testing whether fixed 1-minute clock-time sampling hides directional information visible under activity-based sampling (volume bars, dollar bars, tick bars, tick-imbalance bars). Before any hypothesis testing, the project's own canonical MNQ corpus was checked for what it actually supports: `open/high/low/close/volume` per 1-minute bar, **no trade-count field**. Since MBO/order-book data (which would carry a genuine per-trade tick count) is explicitly out of scope for this track:

- **Volume bars** and **dollar bars** are genuinely constructible from OHLCV alone — implemented in `engine/features/alt_bars.py`.
- **Tick bars** are NOT genuinely constructible without a trade-count field or MBO data — classified BLOCKED for this environment rather than forced into a misleading "N-minute-bars-disguised-as-tick-bars" approximation.
- **Tick-imbalance bars** are approximated using the already-validated Bulk Volume Classification (BVC) signed-volume construction from VPIN (v22.160), explicitly labeled a "BVC-based volume-imbalance bar," not a literal trade-level tick-imbalance bar.

`engine/features/alt_bars.py` implements causal, day-boundary-respecting bar construction with a trailing (never-forward-looking) daily threshold. Validated via a synthetic boundary case (`scripts/alt_bars_boundary_case_validation.py`) — OHLC aggregation correctness, day-boundary reset (no cross-day bars), threshold causality (a day's own threshold provably does not depend on that day's own activity), and a real-data smoke test — all checks passed before any hypothesis was tested.

## 1. Motivation

Screen #1: does sampling by VOLUME rather than clock time reveal a directional-persistence effect that fixed 1-minute bars hide or dilute? A volume bar represents constant trading activity; a streak of N consecutive same-direction volume bars reflects sustained one-sided pressure per unit of participation, unlike a 1-minute-bar streak (which mixes busy and quiet periods of equal clock duration but very different information content — the exact critique motivating volume/dollar bars in the literature).

**Mechanism, both tested equally**: CONTINUATION (the streak reflects a genuine, still-unfolding imbalance) vs. REVERSAL/EXHAUSTION (a streak this activity-dense is more likely near its own climax).

## 2. Construction

`scripts/mnq_volume_bar_streak_persistence_evidence_gathering.py`. Causal volume bars built over the full 2020-2025 RTH corpus (trailing 20-day average daily volume / 60 target bars/day, `engine/features/alt_bars.build_volume_bars`) — 83,108 total bars. Fires at the volume bar that FIRST completes a streak of ≥3 consecutive same-direction bars, using only that bar and prior bars (causal-by-design, learned directly from `MNQ_SMBR1`'s own confirmed lookahead flaw). Forward return measured in volume-bar units (1/3/5 bars forward — a genuine, disclosed feature of this representation, not clock-time minutes). Standard dev 2020-2022/validation 2023-2025 split, on the bar's own end timestamp.

## 3. Result

| Block | Horizon | n | mean_signed_ret | p |
|---|---|---|---|---|
| Development | 1 vol-bar | 5,216 | −0.000061 | **0.0307 (SIG, reversal)** |
| Development | 3 vol-bar | 5,216 | −0.000019 | 0.7060 (ns, reversal) |
| Development | 5 vol-bar | 5,216 | −0.000078 | 0.1233 (ns, reversal) |
| Validation | 1 vol-bar | 5,192 | +0.000058 | **0.0033 (SIG, continuation)** |
| Validation | 3 vol-bar | 5,191 | −0.000007 | 0.8993 (ns, reversal) |
| Validation | 5 vol-bar | 5,191 | −0.000008 | 0.9040 (ns, reversal) |

The 1-volume-bar horizon shows a genuine sign flip — BOTH blocks individually significant, in OPPOSITE directions — not a fade of a real effect. The 3- and 5-volume-bar horizons show no significance in either block, both leaning weakly reversal.

## 4. Classification

**NULL** — the 1-bar-horizon instability matches the same shape already documented for the 1-minute sign-autocorrelation screen (v19.20: dev decisively continuation, validation decisively reversal, both p<0.05) — a genuine regime-instability signature, not a real directional edge. Volume-bar sampling does not rescue this construction; if anything it reproduces the identical instability already found on time bars.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched.
