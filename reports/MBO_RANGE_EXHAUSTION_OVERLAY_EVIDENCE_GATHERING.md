# MBO Microstructure Track — Intraday Range-Exhaustion Overlay Experiment

**Status: NULL, both buckets — a genuine sign instability between periods, not a confirmed finding.** This is the second (and, per the original owner directive, final) overlay experiment explicitly requested alongside the H_S-specific one — does real order-flow reveal whether an apparent pause after an extreme move is genuine exhaustion or a false pause with pressure still building? At the primary 5-minute horizon, one bucket (FALSE_PAUSE) shows a decisively significant effect in *both* periods individually — but with opposite signs, the exact shape this project's own methodology treats as a clean NULL rather than a promising lead.

Script: `scripts/mbo_range_exhaustion_overlay_evidence_gathering.py`. Reuses the already-cached 5-minute bin data from Hypothesis Family #1 (`reports/_mbo_cache/absorption_bins_2020/2026.parquet`) — no new MBO file loading needed.

## 1. What this tests

Owner directive: "does MBO distinguish genuine order-flow exhaustion/absorption from a temporary pause before continuation." Fully causal construction: an extreme-flow bar (top-decile |signed_flow|) followed immediately by a bar where price visibly stalls (|bar_return| in the bottom tercile) — a "pause." Among pauses, split by whether order-flow *intensity* (not direction) during the pause bar itself was still elevated (FALSE_PAUSE, top tercile) or had also tapered off (TRUE_EXHAUSTION, bottom tercile). Forward return at 5/15/30 minutes, signed onto the original extreme move's own direction.

**Pre-registered, both directions with equal seriousness**: FALSE_PAUSE (flow never really stopped) → CONTINUATION predicted. TRUE_EXHAUSTION (flow itself tapered) → REVERSAL/no-follow-through predicted.

## 2. Results

| period | bucket | horizon | n | mean | p |
|---|---|---|---|---|---|
| 2020 | FALSE_PAUSE | 5m | 11 | **+6.64** | **0.000** |
| 2020 | FALSE_PAUSE | 15m | 11 | −0.77 | 0.847 |
| 2020 | FALSE_PAUSE | 30m | 11 | −5.95 | 0.718 |
| 2020 | TRUE_EXHAUSTION | 5m | 33 | −0.46 | 0.805 |
| 2020 | TRUE_EXHAUSTION | 15m | 33 | +2.33 | 0.306 |
| 2020 | TRUE_EXHAUSTION | 30m | 33 | +5.18 | 0.295 |
| 2026 | FALSE_PAUSE | 5m | 12 | **−6.94** | **0.000** |
| 2026 | FALSE_PAUSE | 15m | 12 | **−13.38** | **0.019** |
| 2026 | FALSE_PAUSE | 30m | 12 | **−26.23** | **0.000** |
| 2026 | TRUE_EXHAUSTION | 5m | 39 | +6.10 | 0.050 |
| 2026 | TRUE_EXHAUSTION | 15m | 39 | +1.79 | 0.596 |
| 2026 | TRUE_EXHAUSTION | 30m | 38 | −2.57 | 0.789 |

## 3. Interpretation — a textbook sign-instability case

**FALSE_PAUSE at the primary 5-minute horizon**: both periods are individually, decisively significant (p=0.000 each) — but 2020 is *positive* (+6.6, matching the continuation prediction) while 2026 is *negative* (−6.9, contradicting it). This is not a fading effect (like most results this project finds) — it's an outright reversal in direction, each half independently confident about the opposite thing. 2026's own FALSE_PAUSE bucket additionally shows a striking, monotonically worsening pattern out to 30 minutes (−6.9 → −13.4 → −26.2, all significant) — internally consistent within 2026 alone, but with nothing in the 2020 data supporting that shape (2020's own 15m/30m cells are non-significant and near zero).

**TRUE_EXHAUSTION**: no cross-period-consistent significant cell. 2026's own 5m sits right at the conventional boundary (p=0.050) but is not corroborated by 2020's own 5m reading (p=0.805, essentially zero).

Per this project's own standing discipline (a decisively significant single-period result with a sign flip in the other period is classified NULL, not escalated — the same shape already applied earlier this session to the sign-only lag-1 autocorrelation precedent, v19.20), **neither bucket is treated as a real finding.**

## 4. Classification

**NULL for both the FALSE_PAUSE/continuation and TRUE_EXHAUSTION/reversal accounts.** The order-flow-intensity-during-a-pause signal does not reliably distinguish genuine exhaustion from a false pause across the two available periods — whatever drove 2020's and 2026's own opposite-signed FALSE_PAUSE results, it is not a stable, generalizable property of this construction.

## 5. Limitations, disclosed

- Only the already-cached 40-sampled-day-per-period data was used (not the full corpus) — a genuine power limitation on top of the small n each bucket already has (11–39 events per cell).
- This closes the original directive's own second explicitly-named overlay experiment (distinct from the H_S-specific ones, `reports/MBO_HS_OVERLAY_EVIDENCE_GATHERING.md` and `reports/MBO_HS_VAL_DEPTH_OVERLAY_EVIDENCE_GATHERING.md`) — both overlay experiments the owner originally asked for are now answered, both honestly NULL/BLOCKED/REJECTED rather than positive findings.
