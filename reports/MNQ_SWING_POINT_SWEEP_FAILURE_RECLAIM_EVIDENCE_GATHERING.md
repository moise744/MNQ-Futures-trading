# MNQ — Swing-Point Sweep-Failure-Reclaim (Last Pre-Book ACTIVE-List Item)

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.12)
**Status:** Discovery-phase screen. Budget-free (Part II §II.12) — NOT a pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger, 1/60 used by the already-logged `MNQ_CAA1` trial; this screen adds none).
**Script:** `scripts/mnq_swing_point_sweep_failure_reclaim_evidence_gathering.py`

## 1. Motivation

The final untested item from the original (pre-book) ACTIVE list, RESEARCH_RULES.md §25. Reuses the fractal-confirmed local swing-point detection (K=3) verbatim from Phase B screen 1 (v19.6/v19.7/v19.8, MARGINAL after its own year-by-year downgrade), combined with the sweep-failure-reclaim mechanism already tested against two fixed reference levels: prior RTH day's own high/low (v21.3, NULL) and overnight session high/low (v21.6, MARGINAL). A swing point is a locally-adaptive, re-arming level rather than a fixed once-per-day boundary — genuinely distinct from both.

## 2. Construction

MARKET STATE = a fractal-confirmed local swing high/low (K=3, same no-lookahead confirmation lag as v19.6). EVENT = price sweeps beyond the confirmed swing level intrabar. MICROSTRUCTURE REACTION = does the sweep fail (reclaim within 15 minutes) or hold? ENTRY = fade at the reclaim confirmation bar's own close. Real point-value MAE/MFE at 15 minutes. Dev 2020-2022/validation 2023-2025.

## 3. Results

Sweep-up: 27,394. Sweep-down: 25,766. Reclaims: 43,741 (82.3% of sweeps) — a dramatically more frequent signal than either prior sweep-failure-reclaim construction (v21.3: 60.0% reclaim rate, ~1,500 events total; v21.6: 79.0% reclaim rate, ~1,429 events total), since swing points recur far more often than a single daily or overnight boundary.

| Block | n | 5m (p) | 10m (p) | 15m (p) | MAE/MFE ratio |
|---|---|---|---|---|---|
| Dev | 21,752 | +0.000031 (**0.0020**) | +0.000022 (0.094) | +0.000031 (0.051) | 1.028 |
| Val | 21,989 | +0.000000 (0.977) | +0.000000 (0.995) | −0.000002 (0.838) | 0.996 |

Development shows a real but economically negligible effect at 5m (mean signed return ≈0.003bp) that does not hold at 10m and is right at the boundary at 15m (p=0.051). **Validation is essentially exactly zero at every horizon** — not merely non-significant, the point estimates themselves are indistinguishable from zero (mean_signed_ret to six decimal places rounds to 0.000000 at 5m and 10m). MAE/MFE ratio sits at parity in both blocks (1.028, 0.996).

## 4. Interpretation

A clean NULL, and a particularly decisive one given the sample size (n≈22,000 per block, among the largest of any screen this program has produced). The dramatically higher event frequency compared to the daily/overnight-level versions of this same mechanism is itself informative: swing points recur roughly 15–20× more often than a fixed daily or overnight boundary, and the diluted, near-zero effect found here is consistent with this program's own recurring finding (Part I §21, selectivity) that a less selective, more frequently-firing construction tends to carry less signal per occurrence, not more.

**Classified NULL.** This closes the very last item from the original (pre-book) ACTIVE list (RESEARCH_RULES.md §25) — every mechanism on both the original ACTIVE list and the four book-grounded directions has now been tested. The only genuinely promising, thoroughly-evidenced candidate to emerge from this entire chapter of work remains `MNQ_CAA1` (continuation after absorption), now formally pre-registered (Trial #1) and classified PROMISING/EXPLORATORY.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
