# XAU/USD Expanding Wedge (Megaphone) Breakout — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.180)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. XAU/USD-OHLC ledger unaffected (1/60 used).

## 1. Motivation

The expanding-wedge (megaphone) construction just tested on MNQ (v22.179, MARGINAL), applied fresh to XAU/USD — the first swing-point-based construction attempted on this track. Built and parameterized independently per Part I §2/§22, no assumption the MNQ result transfers.

**Mechanism, named loser, both tested equally**: identical framing to the MNQ screen — EXHAUSTION/REVERSAL vs. ACCELERATION/CONTINUATION.

## 2. Construction

`scripts/xauusd_expanding_wedge_breakout_evidence_gathering.py`. NY-session-only bars; reuses the identical generic fractal-confirmation swing-detection logic from the MNQ screens verbatim (K=3); expanding-wedge event fires when the last two confirmed swing highs increase AND the last two confirmed swing lows decrease simultaneously; breakout = whichever boundary price closes beyond first.

## 3. Result

| Block | n | 5m | 10m | 15m |
|---|---|---|---|---|
| Development (2020-2022) | 21,185 | −0.000029 (p=0.0407, SIG) | −0.000022 (p=0.351) | −0.000004 (p=0.882) |
| Validation (2023-2025) | 21,558 | +0.000001 (p=0.923) | +0.000004 (p=0.869) | +0.000011 (p=0.695) |

Development shows only a weak, single-horizon significant effect (5m) that fades immediately by 10m and is essentially zero by 15m — much weaker than MNQ's own result (which was significant at all 3 horizons). Validation shows no effect at any horizon and drifts toward the opposite (continuation) sign.

## 4. Classification

**NULL.** MNQ's own MARGINAL finding does not generalize to XAU/USD — the mechanism appears specific to MNQ (or at minimum does not transfer via this exact construction), informative about scope rather than evidence against the MNQ finding, which stands unchanged.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
