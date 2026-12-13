# MNQ "Turtle Soup" Failed-20-Day-Channel-Breakout Fade — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.151)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. MNQ-OHLC ledger unaffected (2/60 used).

## 1. Motivation

Continuing the owner-directed search for a fourth independent directional edge. A genuinely fresh, classical, named setup never tested in this program: Linda Bradford Raschke's own "Turtle Soup" — a fade of a FAILED breakout of the rolling 20-trading-day Donchian channel (the same lookback window as the original Turtle Trading system). Distinct from every already-tested level construction on MNQ (prior-day high/low, overnight high/low, fractal swing points, round numbers, POC — all single-session or locally-adaptive levels), this uses a multi-week rolling channel, a genuinely different scale.

**Mechanism, named loser:** a day intruding beyond the 20-day channel intraday but closing back inside it reflects a failed breakout attempt by trend-followers, who are trapped and become the losing counterparty as price reverts (REVERSAL/fade). A CONTINUATION account (the failed close is transient noise, underlying pressure resumes) was tested with equal seriousness. Staleness-gate expectation disclosed up front — a decades-old, heavily-publicized named pattern.

## 2. Construction

`scripts/mnq_turtle_soup_failed_breakout_evidence_gathering.py`. RTH-only, pure OHLC, daily bars. Channel = trailing 20-day high/low, shifted by 1 day (causal, no lookahead). Failed-breakout-up: today's high > channel high AND today's close ≤ channel high (fade short). Failed-breakout-down is the mirror (fade long). Entry at today's close; forward return over 1/3/5 trading days signed onto the fade's own direction.

## 3. Result — a clean, sign-consistent null

193 total failed-breakout days flagged across 1,548 trading days (2020-2025).

| Block | Horizon | n | mean | p | Lean |
|---|---|---|---|---|---|
| Dev (2020-2022) | 1d | 91 | −0.000923 | 0.1887 | fade fails / continuation |
| Dev | 3d | 91 | −0.001349 | 0.4693 | fade fails / continuation |
| Dev | 5d | 91 | −0.001395 | 0.3433 | fade fails / continuation |
| Validation (2023-2025) | 1d | 102 | −0.000173 | 0.1907 | fade fails / continuation |
| Validation | 3d | 102 | −0.000434 | 0.5707 | fade fails / continuation |
| Validation | 5d | 102 | −0.001362 | 0.4287 | fade fails / continuation |

No cell significant in either block at any horizon, and all 6 cells lean the SAME direction (against Raschke's own claimed fade — i.e., the failed breakout mildly, non-significantly tends to continue rather than reverse) with no sign flip between blocks. Not escalated to year-by-year replication per established practice (reserved for cells that clear significance in at least one block).

## 4. Classification

**NULL.** Consistent with the staleness gate (Part II §II.7) for one of the most widely-known named setups in classical technical-analysis/systematic-trading literature. The sign-consistent (if non-significant) lean toward continuation rather than the classically-claimed reversal is disclosed honestly but not escalated into a fresh continuation hypothesis (Part I §12) — any future test of that direction should be independently pre-registered.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
