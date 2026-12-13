# XAU/USD Phase 5 — Hypothesis H42 Pre-Registration: Extreme Swap-Dealer Positioning vs. Forward Gold Returns

**Status: pre-registered, frozen before any result is computed.** Per RESEARCH_RULES.md 0.20, construction and decision
rule fixed here before `scripts/xauusd_phase5_h42_swap_dealer_positioning.py` is run.

## 1. Novelty check

H26's own pre-registration explicitly named this candidate as a natural, anticipated future variant: "testing
the Swap Dealer category (the literature's own 'confirms how stretched the speculative side has become'
counterparty framing) instead of Managed Money would each be a new, separately-logged variant" (H26 §6).
Confirmed via full-text search this has never actually been run. Third and final CFTC Disaggregated-report
category for gold this track will test (after Managed Money, H26/H34, and commercial/Producer-Merchant, H41).

## 2. Mechanism and named loser (RESEARCH_RULES.md 0.6) — no direction presupposed

Swap dealers (banks running OTC gold derivative/structured-product books) are structurally intermediaries, not
directional speculators — their futures positioning largely reflects hedging flow from client-facing options
and swap books, making it an indirect, already-owned proxy for aggregate dealer-hedging activity (the same
reasoning already independently confirmed for MNQ's own analogous Dealer category this project's archive
documents: dealers trade *against* price moves, consistent with delta-hedging a short-options book, though that
was a different instrument and carries no evidentiary weight here per RESEARCH_RULES.md 0.12's non-transfer principle —
tested fresh). Two competing framings, genuinely undirected: (a) swap-dealer positioning at an extreme reflects
how "stretched" the speculative side of the market has become (a contrarian counterparty-exhaustion signal); (b)
swap-dealer positioning is purely a hedging-flow artifact with no forward-looking content, mirroring H41's own
pure-hedging-pressure finding for commercials.

## 3. Construction, fixed in advance

- **Data extraction**: extends the same already-downloaded raw CFTC archives (`data/cot_gold/fut_disagg_txt_*.zip`)
  to keep `Swap_Positions_Long_All` / `Swap__Positions_Short_All` (note CFTC's own double-underscore field name,
  confirmed by direct column inspection, not assumed). Output: `data/cot_gold/gold_cot_swapdealer_2010_2018.csv`.
- **`net_swap_dealer[t]`** = `Swap_Positions_Long_All − Swap__Positions_Short_All`.
- Every other parameter identical to H26/H41 (104-week lookback percentile, ≥80th/≤20th percentile extreme
  threshold, next-COT-week forward return) — reused verbatim for direct three-way comparability across all
  tested COT categories.

## 4. Statistical test

Identical to H41's own undirected, two-group structure: `block_bootstrap_mean` per extreme group, block_size=3,
n_bootstrap=2000, seed=0. SUPPORTED for a given group iff `p < 0.05`, reported honestly whichever direction.

## 5. Timeframe/data compatibility (RESEARCH_RULES.md 0.16)

Identical to H26/H41 — positioning/institutional-execution mechanism, weekly cadence.

## 6. Variant budget

XAU/USD trial 42 of the 50-trial budget (9 remaining before this trial; 8 after). Logged via `log_trial()`
regardless of outcome. **This is intended as the last COT-category variant on this track** — after Managed
Money (level + change) and commercial, Swap Dealer completes all four Disaggregated-report categories except
"Other Reportables" (a residual catch-all category, not analytically distinct enough to warrant a fourth
dedicated trial without a specific new reason).
