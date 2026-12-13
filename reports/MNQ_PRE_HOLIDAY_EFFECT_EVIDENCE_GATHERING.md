# MNQ Pre-Holiday Effect — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.155)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. MNQ-OHLC ledger unaffected (2/60 used).

## 1. Motivation

Continuing the fourth-independent-edge search. The classical "pre-holiday effect" (Lakonishok & Smidt 1988) — US equities have historically shown abnormally strong returns on the trading day immediately preceding an exchange holiday. Genuinely distinct from every already-tested calendar construction (day-of-week, turn-of-month, Santa Claus rally — NULL, OPEX, FOMC/CPI/NFP). Staleness-gate expectation disclosed up front.

## 2. Construction

`scripts/mnq_pre_holiday_effect_evidence_gathering.py`. Holiday-day detection is derived purely from the trading-date sequence itself (no external calendar needed): a trading day's own "ordinary" gap to the next trading day is 1 calendar day (Mon-Thu) or 3 (Friday, an ordinary weekend). Any day whose actual gap exceeds this ordinary gap is flagged pre-holiday.

## 3. Result — a genuine, disclosed power limitation, not a real test

Only **17 pre-holiday days flagged across 1,548 trading days (2020-2025)** — roughly 1.4/year, far fewer than the ~9 US cash-equity-market holidays/year. Investigation confirms this is a real, mechanical fact about the data, not a bug: MNQ/CME Globex continues trading RTH hours through most NYSE cash-market holidays (Columbus Day, Veterans Day, MLK, Presidents Day are not CME full-closure days) — only the small handful of true CME full-closure days (New Year's, Good Friday, Memorial Day, July 4th, Labor Day, Thanksgiving, Christmas) produce a genuine gap in this dataset.

| Block | n pre-holiday | n ordinary | pre-holiday mean | ordinary mean | diff | p |
|---|---|---|---|---|---|---|
| Dev (2020-2022) | 8 | 767 | +0.000443 | +0.000042 | +0.000401 | 0.8400 |
| Validation (2023-2025) | 9 | 764 | −0.000039 | +0.000394 | −0.000433 | 0.8267 |

Neither difference approaches significance, and the sign flips between blocks — but at n=8 and n=9, this test has essentially no statistical power to detect a real effect even if one exists.

## 4. Classification

**BLOCKED** (Part I §23) — cannot be reliably tested given the current data's own structure: MNQ's own near-continuous Globex trading schedule leaves too few genuine full-day closures per year to construct a meaningfully powered sample. Not classified NULL, since a null classification implies an adequately-powered test found no effect, which is not the case here. Revisiting this would require either a much longer sample period or accepting the small-n test as merely suggestive — neither pursued further this session.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
