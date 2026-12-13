# MNQ Overnight Session-Split Breakout (Asian-Equivalent/European-Equivalent) — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.262)
**Status:** Track B, refocused on genuinely fresh OHLC-native price-structure mechanisms per owner redirect (2026-09-10). Budget-free Discovery-phase screen, no variant budget consumed. **Classified NULL.**

## 1. Motivation

A fresh application of the OTHER mechanism family that has produced a real success in this program — session-transition liquidity (`XAUUSD_ARLB1`'s own Asian-range/London-breakout fade) — to MNQ's own overnight Globex structure, which carries an analogous global liquidity rhythm (thin during US-evening/Asian trading hours, picking up during European trading hours). Genuinely distinct from every already-tested overnight construction (all of which treat the entire overnight window as a single block) — this is the first screen to split MNQ's own overnight session into two sub-windows and test whether the range set during the quieter one gets swept during the more active one.

**Mechanism, named loser, both tested equally**, the same account already validated for `XAUUSD_ARLB1`: FADE (the thinner Asian-equivalent session's own range reflects a level easily swept by the deeper European session's own opening participants) vs. CONTINUATION (a genuine information-driven move that the market continues pricing in).

## 2. Construction

`scripts/mnq_overnight_session_split_breakout_evidence_gathering.py`. Asian-equivalent window = 20:00-01:00 ET (US-evening/Asian trading hours); European-equivalent window = 02:00-08:00 ET (pre-RTH European trading hours). Breakout = the first bar in the European-equivalent window whose own close breaks the Asian-equivalent window's own high/low. Standard dev 2020-2022/validation 2023-2025 split.

## 3. Result — a clean null, sign-consistent at each horizon

| Block | Horizon | n | mean_signed_ret | p |
|---|---|---|---|---|
| Development | 15m | 875 | +0.000024 | 0.5153 (continuation, ns) |
| Development | 30m | 875 | +0.000003 | 0.9800 (continuation, ns) |
| Development | 60m | 875 | −0.000089 | 0.1573 (fade, ns) |
| Validation | 15m | 951 | +0.000015 | 0.5440 (continuation, ns) |
| Validation | 30m | 951 | +0.000043 | 0.2600 (continuation, ns) |
| Validation | 60m | 951 | −0.000020 | 0.5780 (fade, ns) |

Sign-consistent at each individual horizon across both blocks (continuation-leaning at 15m/30m, fade-leaning at 60m) — but no cell approaches significance anywhere.

## 4. Classification

**NULL.** Unlike XAU/USD's own Asian-to-London transition (the deepest liquidity gap in gold's own 24-hour trading day), MNQ's own analogous overnight sub-session split shows no detectable directional tendency at these thresholds — plausibly because MNQ's own overnight liquidity, while thinner than RTH, never reaches the same degree of near-total absence that characterizes gold's own Asian session specifically.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
