# MNQ Alternative-Sampling Directional Discovery Track — Closure Assessment

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.319)
**Status:** Track B sub-track, opened v22.307, closed here. **Honest NULL closure, as explicitly authorized by the owner as a fully acceptable outcome.**

## 0. The question this track set out to answer

"Has our use of fixed 1-minute clock bars been hiding directional OHLC information that becomes visible when the market is sampled by activity rather than time?" Scope: MNQ, OHLC+volume only (no macro, no cross-asset, no MBO, no options-positioning), treating the sampling method itself — not any one construction — as the research variable. `MNQ_CAA1`/`XAUUSD_ARLB1` frozen throughout, untouched.

## 1. What was built

`engine/features/alt_bars.py` — a permanent, causal, day-boundary-respecting bar-construction module: volume bars, dollar bars, and BVC-imbalance bars (a disclosed, BVC-based signed-volume proxy — genuine tick-imbalance bars are BLOCKED, since the project's canonical corpus has no trade-count field). Boundary-case-validated (`scripts/alt_bars_boundary_case_validation.py`) before any hypothesis testing. This infrastructure remains in the codebase, reusable for any future work.

## 2. What was tested

**14 distinct screens** across two phases:

*Phase 1 (v22.307–316, one-bar-type-per-screen design)*: streak persistence (NULL), extreme-move reversal on 3 bar types (MARGINAL ×3), speed-of-approach continuation (MARGINAL fast / NULL slow), failed breakout (MARGINAL), compression→expansion via fill-speed transitions (NULL), acceptance vs. rejection close-quality (MARGINAL/NULL discrimination). Plus 2 synthesis checkpoints.

*Phase 2 (v22.317–319, redesigned per the owner's own explicit instruction — representation as part of the registered hypothesis, all 4 representations tested identically in one run, no cherry-picking)*: the three remaining mechanism families the owner specified, in the order given —
1. **Exhaustion → reversal** (v22.317): streak range-deceleration. Volume bars produced the cleanest in-sample theory match anywhere in this track, but validation's own matching subset flipped to significantly the OPPOSITE sign — the same genuine instability signature already documented at the very first screen of the pure-OHLC cycle (v19.20). Dollar and BVC-imbalance bars: no discrimination signal at all. **NULL.**
2. **Repeated tests of a level → subsequent response** (v22.318): touch-number buckets on a rolling channel. No representation showed the predicted monotonic diminishing/strengthening ordering. A genuinely representation-dependent secondary texture was found and disclosed (2nd-touch leans BREAK on activity-based bars, FADE on time bars) but was not pre-registered and does not constitute a validated finding. **NULL for the registered hypothesis.**
3. **Sequence / price-path structure** (v22.319): runs of consecutive one-sided rejection wicks. The one representation with an apparent validation-block pass (time bars) failed the mandatory year-by-year escalation check — the pooled significance traced substantially to a single unusual year (2024), the identical single-year-concentration artifact this program calibrated against as far back as v19.30. **NULL.**

## 3. What survived

**Nothing reached a genuine two-gate pass anywhere in this track, on any of the four representations.** The one recurring positive finding is not a directional discovery but a methodological one: **the flagship extreme-move-reversal mechanism's own development-block signal strengthens monotonically as the sampling metric moves from total activity (volume) toward one-sided order-flow pressure (dollar → BVC-imbalance)** — a real, theoretically coherent in-sample gradient (documented at v22.313) that never once translated into validation-stage robustness for any representation, including the original time-bar version. This is a genuine, reportable piece of knowledge about how sampling scheme shapes in-sample signal strength — it is not a discovery of a tradable edge.

## 4. What repeatedly failed, and the shape of the failure

Every screen in this track — regardless of mechanism family, regardless of representation — showed one of three shapes: (a) a real development-block effect that faded to non-significance in validation, same sign (the majority case); (b) a real development-block effect that flipped to a significantly OPPOSITE sign in validation (exhaustion/volume-bars, v22.317; several other screens across the whole program); or (c) no development-block effect at all. Two additional pooled-significance-traces-to-one-year artifacts were caught and correctly de-escalated by the standing year-by-year discipline (Monday-effect-style patterns, now documented dozens of times across this entire program). None of this is a new failure mode — it is the identical shape this program has documented across the pure-OHLC cycle (v19), the OHLC+MBO/options chapter (v20), the OHLC+volume ACTIVE-list chapter (v21), the book-grounded chapter (v22.0–4), and the entire Track B search (v22.107 onward) — now confirmed a further time under activity-based sampling specifically.

## 5. Did alternative sampling materially change the conclusion?

**Partially, but not decisively, and never toward a tradable edge.** Two genuine, non-trivial findings emerged that fixed time-bars alone would not have surfaced:
- The signal-strength gradient toward order-flow-weighted sampling (§3, above) — a real in-sample phenomenon, informative about *which* representation makes a given development-block pattern look strongest, but not about whether that pattern is real.
- The representation-dependent sign divergence in the repeated-level-tests screen (v22.318 §4) — 2nd-touch reactions lean opposite directions on time bars vs. activity-based bars, a genuine qualitative difference, though not one that cleared a pre-registered, single-horizon two-gate standard.

Neither finding changes the track's own headline answer: **no, alternative sampling did not reveal a robust, cost-surviving directional imbalance that fixed 1-minute clock bars were hiding.** The book's own competitive-liquidity-erosion account (v22.0), already invoked repeatedly across this program to explain why naive constructions on fixed time bars get priced away, extends cleanly to the sampling dimension as well — a pattern built on a bar's own recent, detectable structure is no less detectable (and no less arbitraged) merely because the bars themselves are drawn by volume, dollar value, or signed order flow rather than by the clock.

## 6. What information appears to be missing

The one representation genuinely absent from this entire investigation is **true tick/trade-count bars** — BLOCKED throughout, since the canonical MNQ OHLCV corpus carries no trade-count field. The BVC-imbalance proxy used here is a reasonable, disclosed substitute for signed order flow, but it is not literal tick-level information, and a genuine trade-by-trade tick-imbalance construction (or true MBO order-flow data) remains untested. This is consistent with the project's own long-standing, repeatedly reconfirmed finding (v20.0 onward) that the binding constraint on this specific line of inquiry is data scope (MBO coverage gaps: 2020 + Jan–May 2026 only), not insufficient rigor or an exhausted hypothesis space.

## 7. Disposition

**Track closed, NULL, honestly.** No further arbitrary OHLC constructions will be invented to keep this specific sub-track alive, per the owner's own explicit instruction. The `engine/features/alt_bars.py` infrastructure remains available for reuse should a future, genuinely new hypothesis call for it. Per the owner's own already-specified next step, research now proceeds to the previously shelved **multi-day extreme-move reversal risk-engineering problem** (the MNQ candidate characterized at v22.128–135, v22.153–154, v22.236–237 — MARGINAL, real cost-surviving magnitude, favorable and cost-confirmed MAE/MFE under high-volume conditioning, 10/10 CPCV sign-consistency, but validation individually underpowered at n=52). A separate future decision about whether to reopen MBO/order-flow or options data remains the owner's own call.

`MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched throughout this track. Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used).
