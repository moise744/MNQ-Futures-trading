# MNQ Edge Research

An honest, pre-registered search for a tradable intraday edge in **MNQ** (Micro E-mini Nasdaq-100 futures),
run as a quantitative research programme from August to December 2026.

The question was simple: *does MNQ contain an edge that survives realistic costs, execution and an
out-of-sample test?* About 450 hypotheses were tested. Most failed, and every failure is kept.

## What was found

| Result | Status |
|---|---|
| **Opening-move continuation (ODM1 / ODM1-T):** when the 09:30-09:34 New York move is unusually large, the rest of the session tends to continue in that direction; the bigger the move, the stronger the effect | Small, consistent effect (+0.135 R per trade after costs, 2020-25); never confirmed on unseen data; profit concentrated in a few large days |
| **Heavy volume at the prior day's high/low (CAA1)** | Real in backtests, but needs about one-second execution |
| Several 2020s patterns (Monday session, NFP fade, VIX-expiry, capitulation rebounds) | Failed on an independent 2012-2019 era |
| Minute-scale scalping, order-book (MBO) signals, chart patterns, Elliott waves, levels, indicators, machine learning, a foundation forecasting model | No edge after costs |

Working conclusion: **no deployable edge** with free data and retail execution speed. Effects exist, but
they are small, slow, or priced within seconds.

## How the research works

- **Pre-registration:** every test is written down (rule, data, pass bar, counterparty reasoning) before
  any result is computed. See `reports/PREREG_*.md`.
- **Separation of discovery and confirmation:** rules are chosen on one period and checked once on
  another. No re-tuning after seeing the check.
- **Costs and execution:** every result is net of commissions, spread and slippage; fills follow
  conservative rules (stop first when a bar touches both levels).
- **Multiple-testing control:** Holm / Benjamini-Hochberg, deflated Sharpe ratio, random-direction
  placebos.
- **Point-in-time data:** every non-price input is used only after it was publicly known
  (`engine/pit.py`, tested).
- **Full record:** the rule file `RESEARCH_RULES.md` holds the operating rules and a log of about 250 results;
  `reports/ledgers/` hold the candidate, null, artifact and seal ledgers.

## Repository layout

| Path | Contents |
|---|---|
| `RESEARCH_RULES.md` | Research rules and the complete results log |
| `engine/` | Reusable library: data loading, roll adjustment, point-in-time helpers, purged cross-validation, deflated Sharpe, triple-barrier labels, live-signal functions |
| `scripts/` | One script per study (each writes its own report) |
| `tests/` | Unit tests, including parity tests between research and live signal code |
| `reports/` | Pre-registrations, results, ledgers, archived rule versions |
| `strategies/`, `pine_scripts/` | Strategy notes and TradingView scripts |

## Data (not included)

Market data is **not** in this repository: the Databento MNQ data is licensed and cannot be
redistributed. Scripts expect it under `data/` (see `config/project_config.yaml` and `engine/corpus.py`).
Free public sources used (CBOE, FRED, SEC EDGAR, FINRA, Binance) can be re-downloaded with the
fetch scripts in `scripts/`.

## Running

```
pip install -r requirements.txt
python -m pytest -q
```

## Disclaimer

Research only, not financial advice. Backtests are not promises: the strongest result here is small,
unconfirmed on new data, and comes with long losing runs.
