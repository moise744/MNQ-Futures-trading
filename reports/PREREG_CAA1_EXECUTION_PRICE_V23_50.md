# CAA1 execution study: entry and exit order placement (pre-registered 2026-10-02, before computing)

**CAA1's signal and 15-minute horizon are FROZEN.** Only the order placement varies. That is an execution-layer question (§20-21), not a new mechanism.

**Model (stored 1-minute paths, `reports/_intraday_cache/caa1_paths.pkl`; L = the signal-bar close; bar j = the j-th minute after the signal).**
- **Entry variants E(k, w):** a buy/sell limit k ticks BETTER than L (long: L − 0.25k). It fills only if some bar j < w trades THROUGH the limit by ≥ 1 tick (low ≤ limit − 0.25 for a long). No fill → no trade (P&L 0, a missed signal).
- Grid: k ∈ {0 (current), 1, 2, 4}, w ∈ {1, 2} minutes.
- **Exit:** market at the close of bar 15 (the same clock for all variants, which isolates the entry effect). Cost 1.10 pt per filled trade (fees 0.85 + exit slippage 0.25).
- **Exit variant X1:** with the k=0, w=1 entry, at the close of bar 14 place a passive limit at that close ± 0.25 in the favourable direction. It fills only if bar 15 trades through it by ≥ 1 tick (saving the 0.25 exit slippage and gaining 1 tick); otherwise market at the close of bar 15 (cost 1.10). Filled limit exits cost 0.85 and gain the tick.

**Metrics:** fill rate; mean net per FILLED trade; **mean net per SIGNAL** (the economically relevant figure, since missed winners count); totals by half (2020-22 / 2023-25); adverse selection = mean outcome of the filled trades minus that of all signals at the same price.

**Adoption bar** (for the live execution spec only; the signal is untouched):
- per-signal total higher in BOTH halves than E(0, 1);
- fill rate ≥ 85%.
- Inspected data → discovery evidence; a live demo would verify fills.


## RESULT (2026-10-02, `scripts/caa1_execution_price.py`; full table `reports/CAA1_EXECUTION_PRICE_RESULTS.md`)
- Base E(0,1): fill 98.0%, per-signal +5.57 pt, totals +1,104 / +1,396.
- Better-price limits (k = 1, 2, 4 ticks; windows 1 or 2 minutes) ALL beat base in both halves (fill 91.5-97.1%, per-signal +5.89..+6.03).
  - E(1,1): +1,226 / +1,441;
  - E(2,2): +1,170 / +1,538;
  - E(4,2): +1,108 / +1,577.
  - Missed signals are mostly winners that ran away (mean +4.5..+16 pt at L), already charged in the per-signal figures.
- **Adopted for the live execution spec: the SMALLEST passing change, E(1,1)** (a limit 1 tick better than the signal-bar close, cancelled after 1 minute). It is chosen as the least-deviation option to avoid best-cell selection bias. Gain is about +0.37 pt/signal, about +$60/yr per contract.
- **X1** (passive limit exit at minute 14): +964 / +1,451 vs +1,104 / +1,396. Worse in 2020-22 -> not adopted.
- **Caveats:**
  - 1-minute bars cannot show queue position or the intrabar order of moves; "through by 1 tick" is conservative but not proof.
  - The fill rate and adverse selection must be verified on a demo/forward feed before trusting the gain.
