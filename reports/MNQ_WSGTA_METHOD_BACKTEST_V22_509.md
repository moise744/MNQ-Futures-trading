# Wall Street Global Trading Academy method on MNQ (v22.509, 2026-09-28)

**Owner question:** WSGTA shows many intraday scalps; test them. No MBO data.

**Sources for the rules:**
- WSGTA's own public teaching: 10 masterclass replays from the @wsgta YouTube channel (2025-2026), about 900k characters of transcripts.
- Their public course curriculum.
- The paid lecture bodies are locked and were not accessed; parameters come from the public transcripts, stated in their own words.

**What they teach:**
- Setup: 5-minute chart; EMAs 9/15/30/65/200 ("in order of strength"); floor pivots; RSI; prior-day high/low; ORB.
- ATR = mean of the last 14 five-minute bars.
- Stop = ATR (sometimes 75% of ATR).
- Exits: take part off at about half the ATR, then move the stop to break even ("we are not here to hit home runs").
- No trades 11:45-13:00 except trend trades.
- Five setups:
  - trend trade (pullback to the 9/15 EMA);
  - regular moving-average/level trade (first touch after an approach of at least 2 ATR);
  - far-from-moving-average trade (5-minute RSI below 20 or above 80, then the first 1-minute reversal bar, stop at that bar);
  - momentum trade (break of the 200 EMA; ORB break);
  - double bottom/top.

**Harness** (fixed before any result; `scripts/wsgta_method_backtest.py`):
- Data: Databento MNQ 2020-2025 and MBO-reconstructed Jan-May 2026. Indicators use 24-hour bars, like their charts.
- Entries 09:35-15:30.
- Fills: 1-minute fill simulation; the stop is checked first within a bar; gap-aware stop fills.
- Cost: 1.5 pt round turn.
- Blocks: DEV 2020-22, VAL 2023-25, fresh 2026.

## Result: every setup loses money, in every block, at both stop sizes

Net points per trade with a 1-ATR stop (win rate in brackets):

| Setup | DEV 2020-22 | VAL 2023-25 | 2026 |
|---|---|---|---|
| Trend trade (n≈4,600/block) | -1.61 (66%) p<.001 | -1.52 (66%) p<.001 | -2.03 (65%) |
| Regular MA / level | -1.59 (65%) p .003 | -1.24 (67%) p .02 | -2.38 (67%) |
| Far from MA | -2.87 (39%) p<.001 | -1.89 (43%) p .005 | -3.54 (43%) |
| Momentum (200 EMA) | -1.67 (66%) p .001 | -2.27 (65%) p<.001 | -0.79 (66%) |
| ORB | -2.73 (62%) p<.001 | -0.78 (67%) p .28 | -4.95 (60%) |
| Double bottom/top | -2.74 (64%) p<.001 | -3.40 (63%) p<.001 | +1.96 (71%) |

A 0.75-ATR stop gives the same picture (`wsgta_summary_stop075atr.csv`). Before costs the setups are about zero (trend -0.1, level trade 0.0 to +0.3 pt).

**The 65% win rate is real, but it comes from the bracket, not the setups.**
- Boundary check (`scripts/wsgta_random_entry_baseline.py`): **random entry time and random direction with the same bracket** give a 66-68% win rate and -1.0 / -1.4 / -1.7 pt net (DEV/VAL/2026).
- That is the same as or better than the setups; gross is about zero, as it should be for random entries.
- A small target with a wide stop wins often and loses big. With no edge, expectancy equals minus the cost.
- This is exactly why these methods look convincing on a live screen.

**Conditioning on our one real edge** (a legitimate "does the state make the pattern informative" test):
- Long setups on capitulation-flag days (NDC2/D2N sessions, known before the open) improve from about -2 pt to about zero: DEV -1.12, VAL +0.12, 2026 +0.43 (not significant).
- The first long setup per flag day: +2.2 / +0.9 / +1.9 pt, p .31-.85.
- The same days held 10:00→close earn about +40 to +48 pt.
- **The scalp bracket cuts off the edge**: the capitulation drift unfolds over the whole session, and a 0.5-1 ATR target captures almost none of it.

## Classification
The WSGTA setups on MNQ are **NULL / REJECTED on cost**: gross about zero, net negative, no better than random entries under the same bracket.

The one useful finding: our edges live at the session scale, so **session-length holds, not scalps**, are how to capture them. This matches the v22.486 exit study, where no stop or target beat holding to the close.

Caveats:
- The paid lectures may contain filters we could not see.
- Their live trading uses discretion; discretion cannot be backtested.
- They mostly trade ES, gold and stocks, not MNQ.
- But their public rules, as stated, produce no edge on MNQ, and the win-rate evidence they show on screen is fully explained by the bracket.

No variant budget consumed.
