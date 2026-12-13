# PREREG v23.137: two systematic scans (owner: "do all possible research, combinations, scan")

**Written 2026-10-18, before running.**
- **Discovery:** era A (USATECH CFD 2012-19; frozen-quote sessions dropped).
- **Validation:** era B (MNQ 2020-25).
- **Not touched:** 2026.
- **Costs:** CFD 0.942 bp; MNQ 1.5 pt.
- **Signals:** every trigger uses a causal threshold (the prior 250 sessions of the same cell).

## Scan A: whole-session momentum / reversal map (576 cells)
- **Cells:** start s ∈ {09:30, 09:45, ..., 15:15} (24) × signal length L ∈ {5, 15, 30} min × direction ∈ {follow, fade} × hold H ∈ {30, 60, 120 min, to the 15:59 close}.
  - Signal = the return from the s open to the (s + L − 1) close.
  - Trade only if |signal| is in the causal top tercile.
  - Enter at the (s + L) open; exit at the close H minutes later (capped at 15:59).
  - A cell whose entry falls after 15:58 is dropped.
- **Selection (era A only):** one-sided t on net per trade, Benjamini-Hochberg FDR q = 0.05 across all valid cells; a survivor must also be net > 0 in both era-A sub-periods (2012-15, 2016-19).
- **Validation (era B, each survivor once):** net > 0 in both era-B sub-periods (2020-22, 2023-25), and Holm-corrected one-sided p < .05 across the survivors.
- **Control:** the ODM1 cell (09:30, L = 5, follow, to close) must reproduce about +9.3 bp (A) and +8.0 bp (B).

## Scan B: ODM1-T settings plateau (81 cells)
- **Cells:** signal length {3, 5, 10 min} × trigger quantile {0.5, 0.67, 0.8} × trail distance k {0.75, 1.0, 1.5} × R fraction of ADR20 {0.2, 0.25, 0.33}. Entry, trailing logic and costs as in v23.132; the initial stop = k × R.
- **Report:**
  - the share of cells whose per-trade Sharpe beats frozen no-stop ODM1 in **both** eras;
  - the ODM1-T 1R cell's rank;
  - the median cell.
- **Selection:** the best cell by era-A Sharpe is validated once on era B: its Sharpe must exceed the ODM1-T 1R cell's in era B (paired bootstrap, one-sided p < .05).

**Family sizes are logged (576 + 81) for any deflated-Sharpe use. No rescue.**
