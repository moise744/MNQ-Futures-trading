# XAUUSD_ARLB1 — Stage 2: Exit Method Comparison

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.97)
**Status:** Stage 2 strategy-engineering work (Part II §II.9) on the formally-registered `XAUUSD_ARLB1` (Trial #1, XAU/USD-OHLC ledger). Not a new formal trial — no variant budget consumed.
**Script:** `scripts/xauusd_arlb1_stage2_exit_comparison.py`

## 1. Method

Mirrors the exact methodology already applied to `MNQ_CAA1` and `MNQ_SMBR1`: the stop distance is derived from the DEVELOPMENT block's own 60-minute MAE distribution ONLY (75th percentile), frozen, applied unchanged to validation. Two exit methods compared head-to-head, both net of the corpus's own REAL bar-level bid/ask spread (Part II §II.3).

## 2. Derived stop and initial comparison

Development block's own 60-minute MAE distribution (n=982): median 1.810, p75 3.420, p90 5.405, **max 39.160** price units. Frozen stop distance = 3.420.

| Block | Method | n | net mean | p | win rate | worst case |
|---|---|---|---|---|---|---|
| Dev | A — baseline (no stop) | 982 | +0.2015 | 0.1267 | 55.1% | −38.537 |
| Dev | B — stop 3.42 + time backstop | 982 | +0.0887 | 0.4980 | 51.7% | −6.787 |
| Val | A — baseline (no stop) | 952 | +0.5782 | **0.0000** | 54.6% | −26.537 |
| Val | B — stop 3.42 + time backstop | 952 | +0.2640 | 0.0533 | 47.0% | −5.024 |

**The 75th-percentile stop HURTS expectancy here, matching `MNQ_CAA1`'s own pattern, not `MNQ_SMBR1`'s.** Critically, validation LOSES statistical significance entirely under this stop (p=0.0000 → 0.0533) — an unacceptable cost. This design is rejected.

## 3. Catastrophic-only stop, mirroring `MNQ_CAA1`'s own successful v22.33 approach

A stop set far outside normal variation (a multiple of the dev-block's own 95th-percentile MAE, 7.210), explicitly designed to almost never fire on an ordinary trade:

| Multiple × p95 | Stop | Dev mean (p) | Val mean (p) | Dev stopped | Val stopped |
|---|---|---|---|---|---|
| 2× | 14.42 | +0.2044 (0.092) | +0.5179 (0.0010) | 10/982 | 22/952 |
| **3×** | **21.63** | **+0.2208 (0.082)** | **+0.5328 (0.0010)** | **3/982** | **6/952** |
| 4× | 28.84 | +0.2064 (0.126) | +0.5751 (0.0000) | 2/982 | 1/952 |
| 5× | 36.05 | +0.2034 (0.125) | +0.5782 (0.0000) | 1/982 | 0/952 |

**3× dev-p95 (21.63 points) is the recommended choice** — the same multiplier that emerged independently for `MNQ_CAA1`'s own catastrophic stop (also 3× dev-p95). At this level: development's own mean and significance both improve slightly (+0.2015→+0.2208, p 0.1267→0.0820); validation stays decisively significant (+0.5782→+0.5328, p 0.0000→0.0010 — a modest reduction, not a loss of significance); and worst-case loss is meaningfully capped in development (−38.537→−22.337, a 42% reduction) and in validation (−26.537→−22.427, a genuine improvement, only 6 events triggered).

**A disclosed nuance, not glossed over**: at the wider 4×/5× multiples, the validation block's own reported "worst case" can occasionally be numerically WORSE than the no-stop baseline's — this happens when a rare trade that would have recovered to a smaller loss (or even a gain) by the 60-minute close instead gets stopped out at the fixed stop level, while a different, untouched trade's own natural close was already better than that capped level. This is a real, if rare (n=1 event at 4×), edge case of capping individual-trade outcomes rather than guaranteeing a monotonically improved population worst-case — it does not occur at the recommended 3× level.

## 4. Concurrent-exposure check

Sweep-line analysis over the full event stream (60-minute holding period):

| Block | n events | Overlapping pairs | Same-direction | Max concurrent (either direction) | Max total open |
|---|---|---|---|---|---|
| Dev | 982 | 69 (7.0%) | **0** | 1 | 2 |
| Val | 952 | 59 (6.2%) | **0** | 1 | 2 |

**A reassuring result, matching `MNQ_CAA1`'s own overlap check, not `MNQ_SMBR1`'s.** Overlap is rare (~6-7% of events) and, critically, EVERY overlap is opposite-direction — never same-direction stacking. A naive "1 contract per signal" sizing convention is safe here; no stacking adjustment is required.

## 5. Position sizing

Max loss per contract under the recommended 3× catastrophic stop: 21.63 price units + the entry bar's own real spread (median ≈0.38) ≈ **22.0 price units**.

**A disclosed gap, not resolved in this document**: unlike MNQ (a standardized futures contract at $2/point), XAU/USD position sizing in dollar terms depends entirely on the broker's own lot-size convention (standard 100oz, mini 10oz, micro 1oz lots all trade this program has not yet fixed a convention for). The maximum loss is reported here in raw XAU/USD price units; converting to an implied account size requires the owner's own choice of lot size/contract specification, which has not yet been made for this track. This is flagged as an explicit open item for a future session or the owner's own direct input, not assumed.

## 6. Standing convention

**Recommended for adoption**: the catastrophic-only stop at 3× dev-p95 (21.63 points) alongside the pure 60-minute time exit, with no position-stacking adjustment needed (overlap is rare and always offsetting). Dollar-denominated position sizing awaits a lot-size convention decision.

`XAUUSD_ARLB1`'s own Stage 1 classification (PROMISING/EXPLORATORY) is unaffected — this is Stage 2 execution/risk engineering, not a re-test of the mechanism.

Full pytest suite reconfirmed 270 passed. No variant budget consumed — Stage 2 work on an already-registered Stage 1 trial.
