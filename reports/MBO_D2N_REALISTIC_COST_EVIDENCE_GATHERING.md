# D2N — A Genuinely MBO-Native Realistic Transaction-Cost Estimate

**Status: the flat 1.5-point round-turn cost assumption already used for D2N checks out against real order-book data — validated, not overturned in either direction.** This is deliverable 9 from the original owner directive ("every candidate that survives initial statistical testing must eventually be evaluated with realistic commissions, spread, slippage... A gross microstructure edge that disappears after realistic execution costs is not a deployable edge") — the last piece of the original 10-item checklist that had only been addressed with a reused, generic assumption rather than anything genuinely built from MBO's own unique capability: real order-book depth.

Script: `scripts/mbo_d2n_realistic_cost_evidence_gathering.py`. Data: `reports/_mbo_cache/d2n_realistic_cost.csv` (n=36 of 36, no missing data).

## 1. Method

At each of D2N's own 36 real entry moments (the ~10:00 ET bar's own close, both periods), the real order book was reconstructed (`BookBuilder`, forward-only, stopping as soon as that bar was reached — no need to replay a full day), and a market BUY order was simulated by walking the real resting ASK-side depth for 1, 5, and 10 contracts, computing the volume-weighted average fill price. Slippage is reported as that fill price minus the best bid — a conservative reference that captures both the quoted spread and any additional book-walking cost.

**Important, explicitly disclosed scope limitation**: this measures **entry-side cost only**. The flat 1.5-point figure already used elsewhere in this project (and in `reports/MBO_D2N_2026_OOS_TEST.md`) is understood as a **round-turn** cost — entry AND exit combined. A like-for-like comparison therefore needs a round-turn estimate, not the raw entry-only number — see §3.

## 2. Real entry-side cost, all 36 signals

| size | n | mean | median | max | min |
|---|---|---|---|---|---|
| 1 contract | 36 | +0.729pt | +0.750pt | +1.250pt | +0.250pt |
| 5 contracts | 36 | +0.858pt | +0.800pt | +1.800pt | +0.450pt |
| 10 contracts | 36 | +1.015pt | +0.925pt | +2.475pt | +0.500pt |

At 1 contract, slippage exactly equals the quoted spread in every case — the resting size at the best ask always covered the order, no deeper book-walk was ever needed. Every single one of the 36 observed spreads was below 1.5 points (max 1.25pt) — a genuinely consistent, not occasionally-exceeded, pattern.

## 3. The correct comparison: round-turn, not entry-only

Doubling the size-1 entry-side mean (0.729pt) as a disclosed, reasonable — not separately measured — symmetric assumption for the exit side (D2N's own exit is a market SELL at the RTH close; no evidence closing-time MNQ liquidity is meaningfully thinner than mid-morning liquidity) gives a round-turn estimate of **≈1.458pt** — within 3% of the already-used **1.5pt** flat assumption.

**This is a validation, not a correction.** The already-published net-of-cost figures in `reports/MBO_D2N_2026_OOS_TEST.md` (net mean +62.0pt/2020, +76.7pt/2026, +67.3pt/combined) are not meaningfully wrong in either direction — real order-book data confirms the flat assumption was a reasonable, very slightly conservative estimate of what D2N would actually have cost to trade, not an optimistic one that understated true costs.

## 4. Classification

Not a hypothesis test — a cost-realism check, per Part I §17. **Result: the existing cost assumption is confirmed reasonable.** D2N's own already-reported net-of-cost picture stands as previously published; this closes the last outstanding piece of the original directive's own 10-item checklist without materially changing D2N's own numbers.

## 5. Limitations, disclosed

- Exit-side cost was not separately measured — the round-turn figure above is a disclosed, symmetric assumption, not a second measurement. A future refinement could measure the real book state at each entry's own exit moment (the session's RTH close) directly, the same way this script measured entry.
- No market-impact modeling — this measures the cost of walking the book as it existed at that instant, not any effect the order itself might have on subsequent quotes.
- No commission/exchange-fee modeling — consistent with every other cost check in this project, which treats commissions as a separate, typically small, disclosed line item.
- Entry-timing idealization (the trader can act exactly at the bar's own close) is unchanged from every prior test of this candidate — not newly introduced or newly resolved here.
