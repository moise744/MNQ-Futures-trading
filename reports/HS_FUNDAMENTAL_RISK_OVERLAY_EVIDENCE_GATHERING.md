# H_S — Point-in-Time Fundamental Risk Overlay (NULL, no overlay adopted)

**Program:** RESEARCH_RULES.md v22.427. Owner-directed (2026-09-23): apply the FX program's fundamental-data
principle to H_S risk management — only data known at decision time, never released-then-revised data.
`scripts/hs_fundamental_risk_overlay.py`; per-trade flags in `reports/hs_fundamental_flags_trade_log.csv`.
H_S's entry signal, 2×ATR stop, trailing stop and inverse-vol sizing are unmodified.

## 1. Point-in-time discipline
- **Used:** FRED DFII10 (real yield) and DTWEXBGS (trade-weighted dollar), both market-priced, never
  revised, each lagged one observation (self-tested); the scheduled FOMC calendar (published in advance).
- **Excluded on purpose:** every revised series (NFCI, PAYEMS, INDPRO, CFNAI, M2, JOLTS…) and actual CPI/NFP
  values. CPI/NFP release calendars end 2024-12, so they were excluded rather than let 2025 read as "no event".
- **Excluded for coverage:** HY credit spread (usable only from 2023-08).

## 2. Pre-registered (3 variables, sign rules only, no fitted thresholds)
RY_UP (20-obs real-yield change > 0), USD_UP (20-obs dollar change > 0), FOMC_WIN (FOMC date inside the
≤5-trading-day hold). Prediction for all three: flagged trades do WORSE. Population: all 193 signals
2020–2025 under the adopted trail + inverse-vol design; dev 2020–22 / validation 2023–25.

## 3. Result (mean $/trade, flagged vs unflagged, block-bootstrap difference)
| Flag | DEV | VAL | Verdict |
|---|---|---|---|
| RY_UP | −$31 vs +$305, diff −$336, p=0.043 | +$310 vs +$274, diff **+$37**, p=0.77 | dev-only; sign flips in validation → NULL |
| USD_UP | +$204 vs +$21, diff +$183, p=0.29 | +$417 vs +$190, diff +$227, p=0.19 | **opposite of prediction in both blocks** (pooled +$206, p=0.107); not significant, not adopted |
| FOMC_WIN | +$36 vs +$118, diff −$82 | +$593 vs +$245, diff +$349 | sign flips (n=13/15) → NULL |

## 4. Overlay on the adopted hybrid (2021–2025), all reported
| | n | Total | Max DD | Losing months |
|---|---|---|---|---|
| Base hybrid | 114 | +$41,575 | −$3,989 | 8/44 |
| skip RY_UP | 58 | +$26,178 | −$1,462 | 7/32 |
| skip USD_UP | 58 | +$15,903 | −$3,989 | 9/30 |
| skip FOMC_WIN | 99 | +$34,927 | −$3,125 | 12/44 |

Every overlay costs return; skip-RY_UP's drawdown cut is the dev-block effect that reverses in validation, so
it is not adopted. Skip-USD_UP removes the *better* trades.

## 5. Interpretation (labeled)
- *Statistical evidence:* no fundamental variable discriminates H_S trades in both blocks in the predicted direction.
- *Reasonable hypothesis (untested, not chased per Part I §12):* the contradicted USD_UP sign may mean H_S's
  reversion works best when the breakdown is macro-driven noise rather than a calm regime; testing it would need
  its own pre-registration.
- H_S already carries a volatility regime filter that absorbs much of what macro stress would proxy.

## 6. Conclusion
The adopted calibrated hybrid remains H_S's leading risk-managed design; fundamental data added nothing
that survives validation. Reusable outputs: the point-in-time flagging pipeline and trade-level flag log.
Not logged against any variant budget.
