# MNQ Chop-Break (End of an Alternating-Bar Run) — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.263)
**Status:** Track B, refocused on genuinely fresh OHLC-native price-structure mechanisms per owner redirect (2026-09-10). Budget-free Discovery-phase screen, no variant budget consumed. **Classified NULL.**

## 1. Motivation

A genuinely novel candle-sequence construction never tested in this program: a "chop break" — the first bar that ends a run of ALTERNATING-direction bars (up-down-up-down..., a classic indecision/chop market state, explicitly named in RESEARCH_RULES.md's own price-behavior family list but never itself isolated as a construction) by closing in the SAME direction as the immediately preceding bar. Genuinely distinct from every already-tested streak construction (all of which test the continuation of a same-direction run, never the end of an alternating one).

**Causal design**, learned directly from the SMBR1/single-bar-absorption lessons: fires at the exact bar that breaks the chop, using only that bar and all prior bars, no forward-looking confirmation required.

**Mechanism, named loser, both tested equally**: CONTINUATION (a chop state reflects a genuine standoff between buyers and sellers; the first bar to break it reflects one side finally gaining the upper hand, the start of a new directional move) vs. REVERSAL/RESUMED-CHOP (the market simply reverts to alternating, the "break" being noise rather than a genuine resolution).

## 2. Construction

`scripts/mnq_chop_break_evidence_gathering.py`. RTH-only, pure OHLC. A chop run of length 4 requires 4 consecutive bars whose own directions strictly alternate; the break event is the very next bar whose own direction matches the run's own final bar; forward return signed onto the break bar's own direction. Standard dev 2020-2022/validation 2023-2025 split.

## 3. Result — a decisive, well-powered null

| Block | Horizon | n | CONTINUATION mean | p |
|---|---|---|---|---|
| Development | 5m | 16,034 | −0.000004 | 0.7533 |
| Development | 10m | 16,034 | +0.000007 | 0.6240 |
| Development | 15m | 16,034 | −0.000009 | 0.6427 |
| Validation | 5m | 17,262 | −0.000003 | 0.7880 |
| Validation | 10m | 17,262 | −0.000017 | 0.2480 |
| Validation | 15m | 17,262 | −0.000014 | 0.4480 |

(REVERSAL is the exact mirror of CONTINUATION by construction.) On a very large, well-powered sample, no cell approaches significance anywhere, and the point estimates are negligible in both blocks.

## 4. Classification

**NULL**, decisively. Breaking a strict alternating-bar chop pattern carries no detectable directional information at these short horizons.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
