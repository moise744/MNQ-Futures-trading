# MNQ BVC Flow-Price Disagreement — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.369)
**Track:** Track B, autonomous continuation (order-flow-proxy sequence, genuinely fresh shape)
**Status:** Discovery-phase screen — NOT a pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger, 3/60 used, unaffected). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched.

## 1. Motivation

Every prior BVC/VPIN construction in this program tested either a MAGNITUDE claim (VPIN toxicity level → forward realized volatility, v22.160, PROMISING/EXPLORATORY) or a DIRECTION claim using the imbalance's own sign alone (signed-imbalance direction, v22.160/224, both NULL). Neither ever asked the specific question a real order-flow/price-disagreement construction asks: does a window's own PRINTED PRICE direction disagreeing with its own ESTIMATED FLOW direction predict which one "wins" going forward? This is the OHLC+volume-native analogue of the already-parked real-MBO order-flow/price-disagreement lead (v21.2, PARKED — required actual MBO data, `MNQ_ORDER_FLOW_PRICE_DISAGREEMENT_EVIDENCE_GATHERING.md`), made testable here via the already-validated BVC (Bulk Volume Classification) proxy instead of reopening MBO.

## 2. Mechanism, named loser (Part II §II.6) — both tested with equal seriousness

- **PRICE-WINS**: the printed price change is the "real" signal despite an estimated flow disagreement (the BVC proxy is a noisy, imperfect approximation of true aggressor flow) — forward return should continue the window's own PRICE direction. Named loser: traders who chase the (noisy) flow-implied direction against the market's own already-realized price action.
- **FLOW-WINS**: a window where price rose (fell) on estimated net-SELLING (net-BUYING) volume is a genuine "weak rally"/"weak decline" signature (Wyckoff-adjacent) — the printed price change was misleading (e.g., driven by a thin sequence of prints), and the underlying flow's own direction is the more informative signal, so forward return should continue the FLOW's own direction (reversing the printed price change). Named loser: traders who chase the printed price move without checking whether the flow behind it agrees.

Both accounts stated before any result was seen; both reported in full below regardless of outcome.

## 3. Construction

RTH-only (09:30–16:00 ET), OHLC+volume, MNQ continuous front-month (roll-adjusted). Per-bar BVC buy fraction = Φ(ΔP/σ), σ = a causal trailing-50-bar rolling std of 1-minute close-to-close changes (identical convention to v22.160/224). Non-overlapping 5-minute windows within each RTH day (re-starting at each day's own open, no cross-day windows): `window_price_ret = log(close_end) − log(open_start)`; `window_signed_vol = Σ (2·buy_frac − 1) · volume` over the window's own bars. A disagreement event fires when `sign(window_price_ret) ≠ sign(window_signed_vol)`, both nonzero. Forward return is measured from the window's own END bar, over the next 5/10/15 minutes, signed onto each of the two competing directions in turn. Standard dev 2020-2022 / validation 2023-2025 split, established from the first run per this program's own convention.

## 4. Result

| Block | n events (of total windows) | Horizon | PRICE-WINS mean | PRICE-WINS p | FLOW-WINS mean | FLOW-WINS p |
|---|---|---|---|---|---|---|
| Dev | 3,918 (of 60,243) | 5m | +0.000032 | 0.306 | −0.000032 | 0.306 |
| Dev | | 10m | −0.000004 | 0.857 | +0.000004 | 0.857 |
| Dev | | 15m | +0.000008 | 0.864 | −0.000008 | 0.864 |
| Val | 4,344 (of 60,018) | 5m | −0.000026 | 0.218 | +0.000026 | 0.218 |
| Val | | 10m | −0.000044 | 0.102 | +0.000044 | 0.102 |
| Val | | 15m | −0.000031 | 0.270 | +0.000031 | 0.270 |

(PRICE-WINS and FLOW-WINS are mechanically mirror images of each other by construction — identical |p|, opposite sign — reported both explicitly per the pre-registered "both tested with equal seriousness" discipline.)

No cell in either block, either account, approaches significance (best p=0.102, validation 10m, favoring FLOW-WINS — a genuine near-miss but not a pass). Development shows essentially no effect at any horizon (all p≥0.31, point estimates near zero). Validation leans mildly toward FLOW-WINS at all 3 horizons but never clears significance. **The two blocks do not even agree in sign** at 5m (dev leans PRICE-WINS, validation leans FLOW-WINS) — a genuine inconsistency, not a fading real effect.

## 5. Classification

**NULL.** A well-powered sample (n=3,918 dev / 4,344 validation, out of ~60,000 windows/block, a genuine ~6.5-7% disagreement-event rate) shows no detectable, cross-block-consistent tendency for either the printed price or the estimated flow to "win" a disagreement window. Neither the PRICE-WINS nor the FLOW-WINS account is supported.

## 6. Interpretation

Consistent with this program's own book-grounded competitive-liquidity-erosion account (v22.0): a BVC-estimated flow-price disagreement is itself a detectable, real-time-observable event, and a naive bet on either side of it shows no exploitable edge — exactly what adaptive liquidity provision would be expected to neutralize if either side were reliably informative. Also consistent with the BVC proxy's own inherent noise (a statistical estimate of aggressor flow from OHLC+volume alone, not literal trade-level classification) diluting whatever true signal a genuine MBO-based order-flow/price-disagreement construction might carry — the original parked MBO lead (v21.2) remains parked and untested at the fidelity it would actually require.

Does not alter the classification of any other BVC/VPIN-based finding in this program (v22.160, v22.224, all standing on their own evidence).

## 7. Data-quality note

One engineering fix applied before trusting any result: the initial script attempted to aggregate the RTH DataFrame's own named index (`ts_event`) as if it were a column via `groupby().agg(end_ts=(index_name, "last"))`, which raised a `KeyError` (an index is not addressable as a column inside a `.agg()` dict). The unused `end_ts` aggregation was removed; the window's own end timestamp was already correctly obtained via `win.index = grp.apply(lambda g: g.index[-1])`, unaffected by the bug. No result was seen before this fix.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
