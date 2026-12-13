# MNQ_CAA1: final rule card (frozen; written 2026-10-02, v23.48)

**This is the only definition used for live, paper or forward evaluation.**
- Code: `engine/live_signals.py::mnq_caa1_signal` (parity-tested 459/459 against the research log, v22.485).
- Any change creates a NEW candidate ID (RESEARCH_RULES.md §4.5). Nothing on this card may be tuned using forward results.

## Instrument and session
- MNQ front month, 1-minute bars, RTH 09:30-15:59 ET only. Data layer: OHLC + exchange volume.

## Signal (evaluated at the close of each RTH 1-minute bar)
1. **Levels:** prior RTH day high (PDH) and low (PDL). Tolerance = 0.10 × (PDH − PDL).
2. **Heavy volume:** vol_ratio = bar volume / mean bar volume over the prior 20 × 390 RTH bars. The bar qualifies if vol_ratio ≥ the 2/3 quantile of vol_ratio over the prior 40 × 390 bars (causal, shifted).
3. **Absorption test:**
   - **Resistance (LONG):** PDH − tol ≤ bar high < PDH. Price tests the level from below without breaking it, on heavy volume.
   - **Support (SHORT):** PDL < bar low ≤ PDL + tol.
   - At most one test per side per day (the first one).
4. **Filter:** today's overnight-range ratio = (high − low from 16:00 the prior day to 09:30) / its prior 20-day mean. It must be ≤ the 1/3 quantile of that ratio over the prior 90 days (a quiet overnight session).
5. **Direction:** continuation. LONG on a resistance test, SHORT on a support test.

## Execution
- **Entry (execution spec updated v23.50; the signal is unchanged):** LIMIT order **1 tick (0.25 pt) better** than the signal-bar close (buy at close − 0.25 for LONG, sell at close + 0.25 for SHORT), sent immediately (automated), cancelled if not filled within 1 minute. (v23.50: per-signal +0.37 pt vs a limit at the close, in both halves; to be verified on demo fills.)
  - Research assumption: it fills only if the next minute trades ≥ 1 tick through the price.
  - An unfilled order is cancelled after 1 minute (no chasing).
- **Exit:** market order 15 one-minute bars after the fill. **No stop, no target** (about 90 exit variants were tested and none was better).
- **Costs (planning):** about 1.1 pt round turn with limit entry (commission and fees about 0.85 + exit slippage 0.25).
- **Latency:** the edge decays after about 1-2 minutes; entries later than about 60 s are not CAA1 trades.

## Expectations (inspected 2020-2025; NOT confirmed out of sample)
- About 79-83 trades/yr.
- Backtest mean +5.7 pt/trade (limit entry). **Planning (realistic) mean +3.0 pt/trade** (the robustness-grid median).
- Per contract, realistic: about $480/yr, P(losing month) about 43%, 1-year drawdown p99 about −$1,500.

## Risk rules (fixed)
- Size: 1 contract until the forward kill-switch checkpoints are passed. Capital ≥ about $7,000 per live contract.
- No martingale, no averaging down, no size-up after losses.
- **Forward monitoring and kill switch:** see `reports/CAA1_KILL_SWITCH_RULE.md` (fixed before any forward trade).

## Warning added 2026-10-18 (v23.169, second-resolution data)
On 2026 one-second trade data (30 signals), CAA1's net per trade is +0.75 pt with a 1-second market entry and negative from 2 seconds onward. The limit-1-tick-better entry is −2.64 pt per signal (adverse selection). In 2020 the edge lasted about 20-30 seconds. Treat CAA1 as needing about 1-second automated execution; a manual or slow robot entry is expected to lose. The forward test should record its actual latency per fill.
