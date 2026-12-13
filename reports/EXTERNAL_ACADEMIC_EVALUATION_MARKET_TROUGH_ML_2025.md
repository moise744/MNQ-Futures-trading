# External Academic Source Evaluated: Market Trough Prediction via Causal ML (arXiv 2509.05922, 2025)

**Not a new hypothesis test.** Found via the owner-directed research pass — a genuinely sophisticated,
directly-relevant paper (E-mini S&P 500 futures, a close cousin of MNQ) using Double/Debiased Machine Learning
to predict market troughs/capitulation events. Read in full via WebFetch. Evaluated at rank-6 (RESEARCH_RULES.md §0.12
— hypothesis generator, never authority) and found genuinely not independently testable with this project's
own resources — documented honestly rather than forced into a low-fidelity partial replication.

## 1. What the paper actually found

Strong headline statistics (ROC AUC 0.89, Sharpe 2.0-2.03 at 10-12 day holding periods in a stylized backtest)
from a 15-feature Random Forest/DML ensemble, the two strongest features being "volatility of 63-day rate-of-
change in dealer Gamma Exposure" and "volatility of 63-day rate-of-change in credit spreads."

## 2. Why this is not pursued as a candidate here

**Three independent, sufficient reasons, stated plainly:**

1. **The core predictive features require options data this project does not have and has already confirmed
   genuinely paywalled** — dealer Gamma/Delta Exposure and put/call ratios need SPX options data (the paper's
   own source: paid Databento OPRA feeds), the same blocked category already disclosed multiple times this
   project's history (options-dealer gamma, per RESEARCH_RULES.md §0.18).
2. **The paper's own analysis explicitly states no single feature works in isolation** — a simple heuristic
   ("VIX > 40") only achieved 0.67 AUC, far below the full ensemble's 0.89; the authors' own SHAP analysis
   shows the top features have "non-monotonic, interaction-dependent relationships" that "cannot be isolated
   from market context." Testing one piece (e.g., the one freely-computable component, Amihud illiquidity)
   in isolation would not be a fair test of the paper's actual finding — and the paper's own reported
   coefficient for that specific feature **flipped sign** between their two model specifications (PLR vs.
   APE), a fragility signature this project has repeatedly treated as disqualifying in its own tests this
   session.
3. **Replicating the full methodology** (Double/Debiased ML, causal-inference sensitivity analysis, 200+
   engineered features reduced via Random Forest importance) is a substantial research engineering undertaking,
   disproportionate to a Discovery-stage evidence-gathering check, and the authors themselves caution that
   "conclusions... are critically sensitive to econometric model specification."

## 3. Disposition

**Filed as an evaluated, directly-relevant external source — not a new testable candidate.** Genuinely
different from the Mesfin (2026) corroboration (which confirmed this project's own findings); this paper
instead shows what a *working* modern approach to this problem actually requires (options data, sophisticated
causal ML, no isolable simple signal) — useful context for understanding why this project's own OHLCV-only,
simpler-signal approach has struggled to find a second edge, not a source of a new candidate to test today.
