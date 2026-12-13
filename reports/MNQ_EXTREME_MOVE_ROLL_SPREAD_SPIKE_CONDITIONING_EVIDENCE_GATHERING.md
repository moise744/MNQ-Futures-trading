# MNQ Extreme-Move Reversal × Roll-Spread-Spike Conditioning — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.304+)
**Status:** Track B, OHLC-native microstructure search. Budget-free Discovery-phase screen, no variant budget consumed. **MARGINAL for the discrimination hypothesis.**

## 1. Motivation

A genuinely fresh conditioning of the program's own very first Discovery-phase base candidate (v19.1, extreme 5-minute-return-z-score reversal, MARGINAL) — using the newly-built Roll-implied-spread SPIKE classifier (v22.302) as the conditioning variable. Distinct from v22.3's own trend-context conditioning and v19.14's own volatility-LEVEL conditioning (both already tested on this identical base candidate).

**Pre-registered hypothesis, both tested equally**: SPIKE-accompanied extreme moves (a Roll-spread spike coincides with the extreme move) reflect a genuinely climactic, illiquid, forced-flow event — favoring a STRONGER reversal — vs. NO-SPIKE extreme moves, reflecting a genuine, orderly, informational move with normal liquidity — favoring a WEAKER reversal (or none).

## 2. Construction

`scripts/mnq_extreme_move_roll_spread_spike_conditioning_evidence_gathering.py`. Reuses v19.1's own frozen `to_rth`/`build_signal` verbatim for the base extreme-move signal; reuses v22.302's own bug-fixed Roll-spread-spike z-score, joined on the shared RTH index. Extreme-move bars split into SPIKE (top-decile spread_spike_z at the extreme bar) vs. NO-SPIKE subsets. Standard dev 2020-2022/validation 2023-2025 split.

## 3. Result

**Development**:

| Subset | Horizon | n | r | p |
|---|---|---|---|---|
| SPIKE | 5m | 5,645 | −0.0611 | **0.0047 (SIG)** |
| SPIKE | 10m | 5,645 | −0.0748 | **0.0087 (SIG)** |
| SPIKE | 15m | 5,645 | −0.0706 | **0.0093 (SIG)** |
| NO-SPIKE | 5m | 50,799 | −0.0191 | **0.0227 (SIG)** |
| NO-SPIKE | 10m | 50,799 | −0.0159 | 0.0887 (ns) |
| NO-SPIKE | 15m | 50,799 | −0.0156 | 0.1027 (ns) |

Development cleanly confirms the pre-registered ordering: the SPIKE subset is significant at ALL 3 horizons with a larger point estimate (r=−0.061 to −0.075) than NO-SPIKE (significant only at 5m, r=−0.019, fading by 10m/15m) — a genuine discrimination, not merely a reproduction of the base effect.

**Validation**:

| Subset | Horizon | n | r | p |
|---|---|---|---|---|
| SPIKE | 5m | 5,631 | +0.0117 | 0.8213 (ns) |
| SPIKE | 10m | 5,631 | −0.0296 | 0.3647 (ns) |
| SPIKE | 15m | 5,631 | −0.0008 | 0.9553 (ns) |
| NO-SPIKE | 5m | 50,698 | −0.0005 | 0.9320 (ns) |
| NO-SPIKE | 10m | 50,698 | −0.0022 | 0.8447 (ns) |
| NO-SPIKE | 15m | 50,696 | −0.0024 | 0.8373 (ns) |

Neither subset clears significance anywhere in validation — the same recurring "real dev effect, fades in validation" shape already extensively documented for this base candidate (v19.1) and most of its own conditioning attempts (v22.3, v19.14).

## 4. Classification

**MARGINAL** — a genuine, clean confirmation of the pre-registered discrimination ordering in development (SPIKE > NO-SPIKE in both magnitude and significance breadth), but does not survive validation at either subset. Does not reopen or alter v19.1's own MARGINAL classification, which stands unchanged; adds a modestly more encouraging development-block shape than most conditioning attempts this program has tried on this base candidate, comparable to v22.3's own surprise-conditioning result.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used).
