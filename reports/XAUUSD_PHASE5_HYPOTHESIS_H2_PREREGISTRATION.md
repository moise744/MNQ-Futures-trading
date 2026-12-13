# XAU/USD Phase 5 — Hypothesis H2 Pre-Registration: Asian-Session → London-Session Return Relationship

**Track:** XAU/USD. **Phase:** 5. **Status:** FROZEN before any result is seen, per the same discipline as H1 (`reports/XAUUSD_PHASE5_HYPOTHESIS_H1_PREREGISTRATION.md`, now falsified — `reports/XAUUSD_PHASE5_HYPOTHESIS_H1_RESULTS.md`). No change to anything below may be made after results are observed (RESEARCH_RULES.md 0.20).

## 1. Candidate

Phase 1 candidate **#10** (session/time-of-day effects), ranked #2 in the Phase 4 prioritized queue.

## 2. Mechanism and named loser (0.6) — two competing directions, sign not presupposed

The Asian trading session has thinner liquidity than London (a session-dynamics fact, per RESEARCH_RULES.md 0.16's table). Two genuinely different, equally a-priori-plausible mechanisms follow from that fact, and **this test does not presuppose which is true** — pre-registering a directional assumption without evidence would violate 0.7's confirmation-bias check:

- **(a) Continuation**: thin Asian-session trading still contains real directional information (regional flows, overnight news absorption), but thin liquidity prevents it from being fully expressed in price; once deeper London liquidity arrives, the move continues/confirms. **Named loser**: Asian-session counterparties who faded the emerging move and are proven wrong once London liquidity restores full price discovery in the same direction.
- **(b) Reversal**: thin Asian-session moves are disproportionately a liquidity/noise artifact (a small order having an outsized price impact in thin conditions — RESEARCH_RULES.md 0.3's own liquidity caveat); once London's deeper liquidity arrives, the artifact partially unwinds. **Named loser**: participants who chased/extended the Asian-session move, whose direction fails to hold once real liquidity returns.

**The test itself determines which (if either) the data supports** — the sign of the discovered relationship IS the finding, reported honestly regardless of which direction it points, or if neither is distinguishable from zero.

## 3. Price construction and data (0.3)

Bid-close-based OHLC throughout (unchanged from H1). Session windows are computed via `engine/features/xauusd_sessions.py`'s `session_label` (DST-aware `Asia/Tokyo` and `Europe/London` local-hour conversion, never a fixed UTC offset).

## 4. Sample period — same as H1, same justification

**2008-01-01 → 2018-12-31** (development block, 2003–2007 excluded per Phase 2's own measured flat-bar/liquidity finding — same rationale as H1, restated here rather than silently assumed to carry over).

## 5. Session-pair construction — frozen, no parameter search

1. Label every bar `tokyo`, `london`, `new_york`, or `off_hours` via `session_label` (Tokyo local 00:00–08:00; London local 08:00–16:00; the stated, documented convention already built in Phase 3).
2. Detect **contiguous same-label blocks** in chronological order (not calendar-date grouping, which would incorrectly split a single Tokyo session across two different UTC dates given the UTC+9 offset — a genuine implementation subtlety checked and avoided here, not discovered after a wrong first attempt).
3. For each `tokyo` block, define `asian_return = close(last bar) − close(first bar)`.
4. Pair it with the **next** `london` block that begins strictly after the `tokyo` block ends, **only if the gap between them is ≤ 20 hours** (a data-hygiene bound to exclude pairing across an anomalous data gap or holiday — pre-registered as a sanity bound, not a result-shaping choice). Define `london_return = close(last bar) − close(first bar)` for that block.
5. Blocks that cannot be paired (no qualifying London block within 20 hours) are dropped from the sample — reported as a count, not silently discarded.

## 6. Statistical test — two gates, same structure as H1

**Gate 1 (statistical, decision-determining)**: `block_bootstrap_correlation` (already-existing, unmodified `engine/features/significance.py` function) between the paired `asian_return` and `london_return` series, block_size=5, n_bootstrap=2000, seed=0, two-sided, H0: correlation = 0.

**Gate 2 (economic, only evaluated if Gate 1 passes)**: the discovered correlation sign mechanically implies exactly one trading rule (no further parameter choice): `trade_side = sign(correlation) * sign(asian_return)`, applied to `london_return`. Mean of `trade_side * london_return` across all pairs, tested for cost-net survival against the mean worst-case round-trip spread cost (entry = London block's first bar spread, exit = London block's last bar spread, via `engine/features/xauusd_cost_model.py`, same worst-case inflation factor as H1: best-case × (1 + 1.0)).

## 7. Decision rule — frozen, applies exactly as stated regardless of outcome

- **Gate 1 p ≥ 0.05 → FALSIFIED.**
- **Gate 1 p < 0.05, Gate 2 mean return ≤ mean worst-case round-trip cost → Category B** (statistically real, not cost-net tradable).
- **Gate 1 p < 0.05, Gate 2 mean return > mean worst-case round-trip cost → Category C** (cost-net tradable at minimum size).

The sign and magnitude of the Gate 1 correlation are reported in full regardless of outcome — this is itself part of the honest result, not just the pass/fail verdict.

## 8. Variant-budget logging

`hypothesis_id="XAU_H2_asian_london_session_relationship"`, phase 5, logged at the moment the test is run (trial 2 of the declared 50).

## 9. What would make this a new hypothesis rather than a variant of this one (0.19)

Changing the session-hour boundaries, the 20-hour pairing bound, or the sample period after seeing results would each be a new, separately-logged variant, not a revision of this document.
