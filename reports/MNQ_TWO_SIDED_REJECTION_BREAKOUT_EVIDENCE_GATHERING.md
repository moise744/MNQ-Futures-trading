# MNQ Two-Sided Rejection Breakout — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.278)
**Status:** Track B, OHLC-native price-structure search per owner redirect (2026-09-10). Budget-free Discovery-phase screen, no variant budget consumed. **NULL — decisively, no significant cell anywhere.**

## 1. Motivation

A genuinely fresh single-bar candle geometry: a "two-sided rejection" bar — a bar with a substantial wick on BOTH ends (the body sits near the middle of its own range), reflecting a bar that tested both directions within itself and was rejected both times. Distinct from the single-sided rejection candle (v19.3, NULL, one long wick only), the Doji cluster (v22.273/274, small body, no wick-size requirement, multi-bar), and the conviction bar (v22.259/267, large range + close near an extreme — the opposite geometry).

**Mechanism, both tested equally**: CONTINUATION (whichever side eventually breaks does so because that side's own resting liquidity was already partially consumed by the bar's own two-sided test) vs. REVERSAL (the eventual breakout is itself a fakeout on the same bar's own already-exhausted liquidity).

## 2. Construction

`scripts/mnq_two_sided_rejection_breakout_evidence_gathering.py`. RTH-only, pure OHLC. Two-sided rejection bar: upper-wick ratio ≥ 0.30 AND lower-wick ratio ≥ 0.30 (both substantial). Breakout = first subsequent bar (same day) closing beyond that bar's own high/low. Forward return signed onto breakout direction, 5/10/15-minute horizons. Standard dev 2020-2022/validation 2023-2025 split.

## 3. Result

| Block | Horizon | n | mean_signed_ret | p |
|---|---|---|---|---|
| Development | 5m | 31,748 | +0.000000 | 0.9820 (ns) |
| Development | 10m | 31,747 | −0.000004 | 0.7900 (ns, reversal) |
| Development | 15m | 31,746 | −0.000005 | 0.7353 (ns, reversal) |
| Validation | 5m | 32,914 | −0.000004 | 0.5413 (ns, reversal) |
| Validation | 10m | 32,912 | −0.000006 | 0.5480 (ns, reversal) |
| Validation | 15m | 32,912 | −0.000004 | 0.7933 (ns, reversal) |

No cell approaches significance anywhere on a very large sample (n≈31,700-32,900/block). Point estimates are essentially zero throughout — a decisively negative result, not merely underpowered.

## 4. Classification

**NULL** — a genuinely decisive absence of effect. The single-bar two-sided-rejection geometry carries no detectable directional information about its own eventual breakout.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
