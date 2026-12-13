# Pre-registration: intraday breadth panel → MNQ (written 2026-09-30, BEFORE the constituent data was downloaded)

**Branch:** J (market internals), with K/L (state × move). **Layer:** H (true breadth via a 31-stock panel).
**Data:** Dukascopy 1-min BID CFDs (broker quotes; labelled as such) for 31 Nasdaq-100 constituents:
- already owned: NVDA, AAPL, MSFT;
- downloading: AMZN GOOGL AVGO TSLA COST NFLX AMD ADBE PEP CSCO INTC QCOM TXN AMGN INTU HON AMAT SBUX ISRG GILD MU ADP MDLZ PYPL LRCX CMCSA TMUS ORCL.

Plus MNQ OHLCV bars.

**Discovery layer:** 2020-2025 only. 2026 Jan-May (S2) is sealed and never computed on in discovery. Profitability is judged on NET returns (1.5 pt); p-values are descriptive.

**Membership caveat:** the panel uses today's large constituents, which introduces survivorship/composition bias. It is disclosed, and the robustness check below uses only the stocks that were top-40 NDX weights throughout 2020 (all 31 were large-caps in 2020; recorded in the report).

## Declared family (3 hypotheses, fixed now)
- **B = breadth at 11:59:** the share of panel stocks whose 09:30→11:59 return has the same sign as MNQ's 09:30→11:59 move (only stocks with valid quotes; ≥ 20 stocks required that day).
- **B1 (theory-guided, participation):** afternoon continuation net = sign(MNQ morning) × (MNQ 15:59 − 11:59) − 1.5 is **increasing** in B (Spearman ρ > 0). Terciles of B reported.
- **B2 (divergence):** days when MNQ's morning move and the **median** constituent's morning move have **opposite signs** (index carried by a few names). Prediction: the MNQ afternoon moves toward the median stock (MNQ reverses): net = −sign(MNQ morning) × afternoon − 1.5 > 0.
- **B3 (breadth thrust, natural horizon):** B ≥ 0.9 (near-unanimous morning) → afternoon continuation net > 0.

**Screens:** halves 2020-22 / 2023-25 same sign; year-by-year; baseline (unconditional morning→afternoon, known ~0 on calm days; HVM overlap reported via VIX>20 split); HAC-robust slope for B1.

**If interesting:** candidate selection, then a freeze with S2 (never touched by this family) or S1 as the sealed set. Never confirmed on 2020-2025.


## STATUS 2026-10-01: BLOCKED on the free route
Dukascopy throttling: 7 day-files per 6 hours (AMZN reached 2024-03 only). The 28-stock panel would take years. The pre-registration stays valid unchanged for any other breadth source (e.g. purchased constituent minute bars). The background download keeps running and costs nothing.

## ADDENDUM 2026-10-02 (v23.79), written BEFORE computing: partial-panel run, disclosed deviation
The free download completed for 10 names 2020-01..2026-05: AAPL AMD AMZN AVGO COST GOOGL MSFT NFLX NVDA TSLA (ADBE stops 2023-06, excluded). The declared family B1/B2/B3 is run UNCHANGED except: the panel is these 10 and the minimum is >= 8 stocks with valid quotes (instead of >= 20). This panel is the largest names (about half of NDX weight), so B measures **mega-cap** breadth, not market breadth; B2's "median constituent" is the median mega-cap. Overlap disclosed: v23.8 (NULL) used a 4-series agreement count; B1 here is close to it, B2 and B3 are new. Only 2020-2025 stock files are loaded (2026 S2 stays sealed). Results with this panel cannot close the full-breadth question; they are labelled DATA-LIMITED.

**Result (v23.79, 10-stock panel):** B1 NULL (rho +0.003), B2 wrong sign (-13.6 pt), B3 NULL (+3.4, p .58); Holm >= .87. The full-panel question remains open (DATA-LIMITED).
