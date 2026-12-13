# "What are we missing?" review #2 (RESEARCH_RULES.md §30), 2026-10-01

**Why now:** several milestones landed together since review #1 (v23.8):
- three 2020s-era patterns (HVM, NFPR1, NDC2) **failed the independent-era (S3) test**;
- D2N was shown to depend on the volume value area (v23.21);
- the §5.1 information-state tests on owned macro sources (GDPNow, payrolls, claims) are done;
- Treasury auction information is **priced within one minute** (v23.22);
- the free breadth route is effectively blocked (Dukascopy throttling: 7 files in 6 hours, i.e. years for 28 stocks).

## Screens since review #1 (v23.9-23.23)
| Area | Result |
|---|---|
| States from owned daily/weekly layers (COT, rates, gamma × break) | NULL / UNDERPOWERED |
| §5.1 information state (GDPNow, payrolls first prints, weekly claims) | NULL; NFPR1 selected and then REJECTED on S3 |
| Scheduled flows with PIT values (Treasury auction strength, month-end rebalancing need) | NULL for tradable horizons; the auction reaction is real but inside the first minute |
| Independent-era confirmations (S3) | NFPR1 FAIL, NDC2 FAIL (HVM earlier). GXB and D2N deliberately not spent (power; proxy failed calibration) |

## The ten questions
| # | Question | Answer |
|---|---|---|
| 1 | Information MNQ responds to that we haven't measured | **What happens inside the first minute after information arrives.** Auction strength moves MNQ in the predicted direction (rho +0.15) within 12:59→13:01 and leaves nothing after. Releases (v22.510) show the same pattern. The information layers are not empty; they are fast. |
| 2 | Participant behaviour not observed | Who supplies liquidity in the first seconds (HFT/market makers), and its counterpart, slow participants. Also true breadth (blocked). |
| 3 | Historically unavailable data | **Sub-minute trade data (tick/trades, not MBO)**; true breadth; option chains/0DTE; NQ/ES 2012-19 futures bars with volume. |
| 4 | Exists but not PIT-reconstructed | Consensus forecasts (the only revival path for every §5.1 null); MOC imbalance publications. |
| 5 | Horizons ignored | **Sub-minute (seconds)**: the one horizon never measurable with our bars, and the only one where several layers show a real response. |
| 6 | Interactions not investigated | Largely covered for owned daily states × standard intraday families (v22.515, v23.9-11). |
| 7 | States not conditioned on | True breadth (blocked); consensus-surprise state (not owned). |
| 8 | Execution information missing | Real latency/fill data for 1-60 s entries. CAA1's entry-delay curve (v22.490) already showed its edge decays within ~1-5 minutes. |
| 9 | Prior validated edges and their information | Order flow, options and insider flow (archived). D2N, the strongest current candidate, depends on **volume** (v23.21): the price-only version loses ~80% of the effect. Again the edge sits in information beyond price. |
| 10 | Framework assumptions that could suppress discovery | (a) The 1-minute bar resolution is the binding constraint on fast effects. That is a **data** assumption, not a rule, and only an owner decision can change it. (b) S3 has no volume, so the volume-dependent candidates (CAA1, D2N) cannot be era-tested. The framework is not manufacturing edges either: S3 has rejected 3 of 3 patterns tested, i.e. it is doing its job. |

## Manufacturing check (audit Step 12)
- No candidate was promoted on inspected data.
- No S3 test was re-run or modified.
- Proxies were calibrated before use, and the one that failed was not used.
- Nulls are logged. The two deliberate non-spends (GXB, D2N) are recorded with reasons.

## Conclusions so far (A-E, information layers tested)
- **Minute-scale and longer, OHLC(+volume) plus owned daily states and PIT macro:** effects found in 2020-2025 have so far **not survived independent-era tests** (3/3 failed). The surviving candidates (CAA1, D2N) are volume-dependent and untested out of era.
- Current best statement: **B/C-leaning, not A.** Real reactions exist (auctions, releases), but they are realised within the first minute (C: real, not executable at our resolution). Session-scale candidates are VALIDATION PENDING.
- No conclusion D is established.

## Decision: information-value ranking (§29) and what it needs
1. **Forward MNQ OHLCV (S1)**, which unblocks CAA1/D2N confirmation. *Owner decision* (feed).
2. **Purchased NQ/ES 1-minute bars 2012-2019 with volume and pre-market**, which allow era tests of CAA1/D2N, the only remaining candidates. *Owner decision* (cost).
3. **Sub-minute trade data (trades/tick schema, not order book)** for 2020-25, to measure whether the first-minute reactions (auctions, releases) leave a capturable piece after realistic latency. *Owner decision*: the trades schema is not MBO, but the owner's data instructions should be confirmed before acquiring it.
4. Paid breadth/consensus data (lower priority).

**Until one of these exists:** further single tests on owned layers have low expected information value. Remaining owned-data work is limited to genuinely new mechanisms (none of high prior value is currently queued) and to keeping the forward infrastructure ready (live decision functions and ledger: done).
