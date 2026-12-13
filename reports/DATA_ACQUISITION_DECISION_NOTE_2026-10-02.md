# Data-acquisition decision note for the owner (2026-10-02)

**Why this note:**
- Four 2020s patterns have now failed independent-era tests (HVM, NFPR1, NDC2, VXO1).
- The two remaining candidates (CAA1, D2N) need **exchange volume**, which the free 2012-19 CFD lacks (v23.21).
- **Confirmation data, not ideas, is the binding constraint** (review #2, v23.24).

## What is available and what it would cost
Source: Databento public pricing pages, checked 2026-10-02 ([pricing](https://databento.com/pricing), [GLBX.MDP3](https://databento.com/datasets/GLBX.MDP3)).

| Item | Fact |
|---|---|
| CME history | Since 2010 (all CME futures incl. NQ, ES, MNQ since 2019) |
| Pricing | Pay-as-you-go per GB, "from $0.50/GB" for CME; no subscription needed |
| Free credit | **$125** for a new account |
| Schemas | `ohlcv-1m` (1-minute bars with volume), `trades` (every trade, with aggressor side), `mbp-1`, `mbo` (order book; excluded by owner rule) |

**Size estimates** (engineering judgement; Databento's own cost endpoint gives the exact figure once an API key exists):

| Request | Rough size | Rough cost |
|---|---|---|
| **NQ `ohlcv-1m`, 2012-2019** (front month, incl. pre-market) | ~0.2 GB | **< $1, inside the free credit** |
| ES `ohlcv-1m`, 2012-2019 | ~0.2 GB | < $1 |
| MNQ `ohlcv-1m` Jan 2026 → today (forward / S1) | tiny | < $1 |
| NQ or MNQ `trades`, 2020-2025 (sub-minute) | ~10-20 GB | ~$10-$50 (rate varies by schema) |

## What each one unlocks
1. **NQ 1-minute bars 2012-2019 with volume.**
   - A genuine **futures** independent era, the same instrument family as MNQ and with real exchange volume.
   - It enables one-shot era tests of **CAA1** (volume absorption) and **D2N** (volume value area), which the CFD cannot do.
   - Highest value per dollar: essentially free.
2. **MNQ 1-minute bars from 2026-06 to now.**
   - The first slice of **S1 forward data**: about 4 months of never-inspected sessions.
   - It also lets the paper-trading infrastructure (v22.478-485) run on real forward data.
3. **Trades 2020-2025** (individual trades only, NOT the order book).
   - Measures whether the first-minute reactions (auctions, releases; v23.22) are capturable after realistic latency.
   - Higher cost.
   - **Needs the owner to confirm it is within the no-MBO rule** (it is trade prints, not book data).

## What the owner would need to do
- Create a Databento account (free) and give the API key, kept locally and never committed.
- Or download the files yourself and place them in `data/`.
- Everything after that (download, quality checks, pre-registered one-shot tests) can run autonomously under RESEARCH_RULES.md v23.
