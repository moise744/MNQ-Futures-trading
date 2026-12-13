# MNQ BVC Flow-Streak Reversal — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.370)
**Track:** Track B, autonomous continuation (order-flow-proxy sequence, second genuinely fresh shape this segment)
**Status:** Discovery-phase screen — NOT a pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger, 3/60 used, unaffected). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched.

## 1. Motivation

Distinct from every prior BVC/VPIN construction in this program: VPIN toxicity LEVEL (v22.160/291/294-295, a magnitude classifier); signed-imbalance DIRECTION alone (v22.160/224, both NULL, tests only the imbalance's own current sign, never whether it has just reversed); the flow-price DISAGREEMENT screen just closed this segment (v22.369, NULL, tests price vs. flow disagreement within a single window, never flow's own internal persistence/reversal dynamics across multiple windows). Also distinct from every price-streak-reversal construction this program has run (v19.2 MARGINAL; `MNQ_SMBR1` BLOCKED for a confirmed retrospective-lookahead flaw, v22.100; v22.234's own causal-by-design NULL) — all of those count consecutive PRICE direction, never FLOW direction. This screen asks whether the underlying estimated order flow's own internal reversal dynamics carry directional information, a genuinely new sequence shape for the already-validated BVC infrastructure.

## 2. Mechanism, named loser (Part II §II.6) — both tested with equal seriousness

- **SHIFT-CONTINUES** (order-flow-shift-precedes-price account): a genuine reversal in the underlying informed order flow, after it has run one direction long enough to move real size (≥3 consecutive same-signed 5-minute windows), is itself informative — price should subsequently move in the NEW flow's own direction. Named loser: traders anchored to the old (now-stale) flow-direction narrative, still positioned with the prior streak.
- **FLIP-IS-NOISE** (false-flip account): a single window's own flow-sign flip after an established run is more likely measurement noise (a BVC proxy artifact, or a single large offsetting print) than a genuine regime change — price should instead continue the OLD (pre-flip) streak direction. Named loser: traders who over-react to a single noisy flow reading and abandon a still-valid directional position.

Both accounts stated before any result was seen; both reported in full below regardless of outcome.

## 3. Construction

RTH-only, OHLC+volume, MNQ continuous front-month (roll-adjusted). Per-bar BVC buy fraction = Φ(ΔP/σ), σ = a causal trailing-50-bar rolling std of 1-minute close-to-close changes (identical convention to v22.160/224/369). Non-overlapping 5-minute windows, re-starting at each RTH day's own open (identical convention to v22.369). `window_signed_vol = Σ (2·buy_frac − 1) · volume`; `window_flow_dir = sign(window_signed_vol)`. A flow streak of length ≥3 (`MIN_STREAK`) ends when the immediately following window's own flow direction flips sign. **Fully causal by construction**: the flip fires at the flipping window's own end, using only that window's own already-completed data and the already-completed preceding run — no later window is required to confirm it, learning directly from `MNQ_SMBR1`'s own confirmed retrospective-lookahead lesson (v22.100). Forward return measured from the flip window's own end, over the next 5/10/15 minutes, signed onto both the NEW flow direction (SHIFT-CONTINUES test) and the OLD pre-flip direction (FLIP-IS-NOISE test). Standard dev 2020-2022 / validation 2023-2025 split, established from the first run.

## 4. Result

| Block | n events | Horizon | SHIFT-CONTINUES mean | p | FLIP-IS-NOISE mean | p |
|---|---|---|---|---|---|---|
| Dev | 7,189 | 5m | −0.000002 | 0.919 | +0.000002 | 0.919 |
| Dev | | 10m | −0.000050 | 0.089 | +0.000050 | 0.089 |
| Dev | | 15m | −0.000042 | 0.202 | +0.000042 | 0.202 |
| Val | 7,154 | 5m | −0.000020 | 0.156 | +0.000020 | 0.156 |
| Val | | 10m | −0.000021 | 0.293 | +0.000021 | 0.293 |
| Val | | 15m | +0.000006 | 0.849 | −0.000006 | 0.849 |

(The two accounts are mechanically mirror images by construction — identical |p|, opposite sign.)

No cell in either block approaches significance (closest, dev 10m, p=0.089, a genuine near-miss favoring FLIP-IS-NOISE). Development leans FLIP-IS-NOISE at 10m/15m; validation leans FLIP-IS-NOISE at 5m/10m but flips (negligibly) toward SHIFT-CONTINUES at 15m. A mild, non-significant, partially-consistent lean toward FLIP-IS-NOISE across most cells, but never clearing significance anywhere, and not stable across horizons within either block.

## 5. Classification

**NULL.** A large, well-powered event population (14,344 total flips, ~7,150-7,190/block, roughly 12% of all windows) shows no detectable, reliable directional tendency for either account. Neither SHIFT-CONTINUES nor FLIP-IS-NOISE is supported.

## 6. Interpretation

A second consecutive NULL for a genuinely fresh BVC-proxy sequence shape this segment (following v22.369's own flow-price disagreement NULL). Consistent with this program's own book-grounded competitive-liquidity-erosion account (v22.0): a flow-streak reversal is itself a real-time-observable, detectable event, and neither a bet that it's genuine nor a bet that it's noise shows an exploitable edge. Also consistent with the BVC proxy's own inherent estimation noise (a statistical approximation of aggressor flow from OHLC+volume alone) diluting whatever true signal a literal trade-level order-flow-reversal construction might carry. Does not alter the classification of any other BVC/VPIN-based finding in this program, all of which stand on their own evidence.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
