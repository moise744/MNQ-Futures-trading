# MNQ New-Extreme Drought Conditioning — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.271)
**Status:** Track B, OHLC-native price-structure search per owner redirect (2026-09-10). Budget-free Discovery-phase screen, no variant budget consumed. **NULL for the discrimination hypothesis.**

## 1. Motivation

Motivated by the book's own asymmetric-dynamical-liquidity account (`books/trades-quotes-and-prices`, distilled into RESEARCH_RULES.md §25's book-grounded directions, v22.0-4): the market's own most EXPECTED outcome carries the SMALLEST impact, while a genuine SURPRISE carries more. Applied here to a genuinely new dimension: DROUGHT LENGTH — how long (in bars) has it been since the market last made a fresh 60-bar high (or low)? Distinct from every prior surprise-conditioning screen (v22.3, conditioned an extreme move's own magnitude by preceding-trend agreement) and from the level-fatigue screen (v22.109/110, NULL, which conditioned on same-day touch count of a fixed prior-day level, not on time-since-last-break of a rolling window).

**Mechanism, both tested equally**: SURPRISE-CONTINUATION (a long-drought break reflects a genuine, still-unpriced shift that should carry more follow-through than a routine, already-anticipated break) vs. SURPRISE-EXHAUSTION (a long-awaited breakout tends to overextend on pent-up positioning and snap back, while a routine break in an already-fast trend has more genuine momentum).

## 2. Construction

`scripts/mnq_new_extreme_drought_conditioning_evidence_gathering.py`. RTH-only, pure OHLC. Rolling 60-bar high/low computed causally per-day over strictly prior bars (matching the already-verified A/D-line-divergence convention, v22.29). Drought = bars elapsed since the immediately preceding same-direction fresh-extreme event (a plain bar count over the full RTH sequence). Events split into within-block, rank-based terciles (SHORT/MEDIUM/LONG drought). Forward return signed onto the new-extreme's own direction, 5/10/15-minute horizons. Standard dev 2020-2022/validation 2023-2025 split.

## 3. Result

34,581 dev / 32,643 validation new-extreme events (a frequent, well-powered signal on a 60-bar window).

| Block | Tercile | Horizon | n | mean_signed_ret | p |
|---|---|---|---|---|---|
| Dev | SHORT | 5/10/15m | 11,527 | −0.00006/−0.00013/−0.00015 | **0.0293/0.0173/0.0227 (SIG, reversal)** |
| Dev | MEDIUM | 5/10/15m | ~11,520 | −0.00003/−0.00005/−0.00005 | 0.26/0.20/0.43 (ns, reversal) |
| Dev | LONG | 5/10/15m | 11,527 | −0.00005/−0.00007/−0.00008 | **0.0007/0.0040/0.0080 (SIG, reversal)** |
| Val | SHORT | 5/10/15m | 10,881 | −0.00003/−0.00002/−0.00003 | 0.076/0.483/0.358 (ns, reversal) |
| Val | MEDIUM | 5/10/15m | 10,881 | −0.00002/−0.00003/−0.00002 | 0.46/0.55/0.75 (ns, reversal) |
| Val | LONG | 5/10/15m | ~10,880 | −0.00002/−0.00003/−0.00003 | 0.085/0.126/0.295 (ns, reversal) |

All 6 tercile/block combinations lean REVERSAL — no sign flip anywhere, consistent with the already-established general texture (v22.29: "any fresh extreme mean-reverts a little" regardless of confirmation status). But the drought-length discrimination hypothesis predicted a monotonic SHORT→LONG scaling (either direction), and neither is supported: development shows a U-shape (SHORT and LONG both significant, MEDIUM is not), and validation shows no tercile individually significant at all — the drought variable does not cleanly separate a stronger or weaker reaction.

## 4. Classification

**NULL for the discrimination hypothesis** — drought length does not discriminate the forward reaction to a fresh 60-bar extreme. Reproduces, rather than extends, the already-established general finding that a fresh price extreme mean-reverts modestly (v22.29) — the "surprise" framing does not add discriminating power beyond that general effect.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
