# MNQ — Order-Flow/Price Disagreement (OHLC+MBO) — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v21.0+)
**Data layer:** `OHLC+MBO` (Part I §3)
**Status:** Discovery-phase screen, single-block only (2020). **Parked/deprioritized per an owner-directed instruction issued immediately after this screen's own result was computed** — MBO data is being set aside for MNQ mechanism-inventory work going forward, given its severe coverage limitation (see RESEARCH_RULES.md §3 note, v21.2). Not a formal hypothesis; consumes no variant budget. Preserved here per this project's own "never delete a finding" discipline (§23), not actively pursued further right now.
**Script:** `scripts/mnq_order_flow_price_disagreement_evidence_gathering.py`

## 1. Motivation

The first mechanism-inventory candidate built directly from the v21.0 economic-materiality reframing's own priority list (RESEARCH_RULES.md §25): "aggressive buying/selling that fails to move price" / "order-flow/price disagreement." **Mechanism, both directions tested, neither assumed (Part II §II.6):** (a) delayed continuation — flow is genuinely informed but temporarily absorbed by a deep book; once absorption exhausts, price catches up with the flow's own direction; (b) absorption fade — the aggressive flow is itself uninformed/forced and is genuinely absorbed by a better-informed passive counterparty; once the aggressor gives up, the absorber's own pressure dominates.

## 2. Construction, including a real construction bug caught and fixed

5-minute causal OFI, top-decile |OFI| = "extreme flow." **First attempt** defined "disagreement" as extreme flow where the simultaneous 5-minute price move had the "wrong" sign (or was exactly zero) relative to OFI's own implied direction. This produced a near-degenerate classification — 98.7% of extreme-flow bars qualified as "disagreement," revealing the sign-based test wasn't distinguishing a genuine absorption event from ordinary noise (5-minute OFI and 5-minute price change are simply weakly coupled in general on this instrument, consistent with the unconditional raw-OFI screen's own null, v20.1). **Fixed** by requiring the price-move side to be small in *magnitude* (bottom tercile of |price move| among extreme-flow bars), not merely wrong-signed — the more literal operationalization of "failed to move price." A comparison group (top-tercile |price move| — flow genuinely reflected in price) was also computed for contrast.

## 3. Results (2020 only, 3,305 disagreement events)

| Horizon | WITH-flow (continuation) | p | FADE-flow (absorption) | p |
|---|---|---|---|---|
| 5m | +0.000024 | **0.0433** | -0.000024 | 0.0433 |
| 10m | +0.000036 | 0.0693 | -0.000036 | 0.0693 |
| 15m | +0.000031 | 0.2040 | -0.000031 | 0.2040 |

**MAE/MFE (real point values, 15-minute horizon), built in from the start per §15's own new standard:**

| Direction | MFE mean | MAE mean | Ratio | MFE≥2pts & MAE<1pt |
|---|---|---|---|---|
| WITH-flow (continuation) | 7.048 | 6.505 | **1.084** | 12.3% |
| FADE-flow (absorption) | 6.505 | 7.048 | 0.923 | 10.4% |

## 4. Interpretation

The continuation direction is significant at 5m (p=0.0433), a near-miss at 10m (p=0.0693), and directionally consistent (though not significant) at 15m — supporting story (a), delayed continuation, over the fade story. The MAE/MFE profile for the continuation direction is modestly favorable (ratio 1.084, above parity) and shows a materially higher rate of favorable trades (12.3%) than the swing-break-order-flow reconsideration found anywhere (5.4–5.7%, `MNQ_SWING_BREAK_ORDER_FLOW_MAE_MFE_RECONSIDERATION.md`).

**This is a genuinely interesting single-block signal — the most encouraging Discovery-phase lead of this session under the trade-level/MAE-MFE standard.** It is explicitly **not yet evidence of anything**: single-block only (2020), no development/validation split, no replication check, no robustness/parameter-perturbation check, no cost-net analysis — none of the standing discipline (§9–§12) has been applied yet. It is parked here, undeveloped, rather than pursued further, per the owner's own explicit redirect away from MBO-dependent work for the time being.

## 5. Session status

MBO-dependent mechanism-inventory work is deprioritized as of this screen (RESEARCH_RULES.md v21.2) — not because this particular lead failed, but because MBO's own severe coverage gap (2020 + Jan-May 2026 only) makes genuine two-gate development/validation testing impossible for the foreseeable future, and OHLC(+options) data offers full 2020–2025 coverage for a properly powered test. If MBO coverage is ever extended, this specific lead (continuation after flow-fails-to-move-price, 2020) is the first candidate that should be revisited.
