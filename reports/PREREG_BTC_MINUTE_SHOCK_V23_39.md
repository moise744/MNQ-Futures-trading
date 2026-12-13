# Bitcoin 1-minute shocks during US RTH → MNQ next minutes (pre-registered 2026-10-02, before fetching)

**Why.**
- The Null Ledger's minute-scale cross-market family covers S&P, NVDA, AAPL, MSFT, gold, FX and T-bond, but **not crypto**.
- BTC is retail- and leverage-driven on separate venues. If MNQ under-reacts to a BTC risk-sentiment jump, MNQ should follow within minutes. If BTC jumps are idiosyncratic crypto noise, MNQ won't follow.
- Two-sided; continuation is the named primary.

**Data.** Binance BTCUSDT 1-minute klines (official API, not Yahoo), RTH minutes 09:30-15:59 ET, 2020-2025. MNQ 2020-2025 corpus only (S2 sealed).

**Event (shock defined from BTC alone, per the v23.1 artifact lesson):**
- z_btc = BTC 1-minute log return over the std of the prior 60 RTH-minute BTC returns.
- Event when |z_btc| ≥ 4 **and** MNQ's same-minute |z| < 1 (MNQ has not yet moved; observable at the minute close).
- Events must be at least 15 minutes apart.

**Outcome:** MNQ close(t) → close(t+5) in the BTC-shock direction, net 1.5 pt. Also t+15 (descriptive).

**Tests (family of 2, Holm):** the t+5 mean, two-sided; the t+15 mean, two-sided.

**Screens:** halves, years, and the same rule at the |z| ≥ 3 and ≥ 5 thresholds (descriptive, threshold-artifact check).


## RESULT (2026-10-02, `scripts/btc_minute_shock_mnq.py`): NULL (at the cost floor)
- 1,070 events (|z_btc| >= 4 while MNQ |z| < 1), RTH 2020-2025.
- **t+5:** gross +0.45 pt, net -1.05 (p .034, i.e. significantly NEGATIVE net), win 44%; halves -1.19 / -0.84.
- **t+15:** gross +1.12, net -0.38 (p .61).
- Holm .068 / .605.
- Threshold check: |z| >= 3 n=2,840, gross +0.18; |z| >= 5 n=529, gross +0.20. A tiny continuation that does not grow with shock size.
- Reading: MNQ barely follows BTC minute jumps, far below the 1.5 pt cost. Crypto joins the exhausted minute-scale cross-market family.
