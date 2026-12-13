# Earn2Trade Deployment Compatibility — Deep Check on Every Validated/Leading Candidate

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.158)
**Status:** Stage 3 deployment-environment-fit analysis (Part II §II.9). Not a hypothesis test. No variant budget consumed. Mirrors and supersedes the archived, pre-v18 precedent `reports/PHASE11_HYPOTHESIS_S_EARN2TRADE_COMPATIBILITY.md` (that report's own numbers are stale and explicitly flagged there as needing fresh review — this is that fresh review, done properly, against the program's own current candidates).

**Per Part VI's communication standard, every figure below is one of: an established fact (Earn2Trade's own published rules, sourced), statistical evidence (this project's own trade-level simulations), or engineering judgment (position-sizing conventions) — labeled as encountered. Earn2Trade's own rules were verified via web search on 2026-09-06 and could change; before any real capital or evaluation fee is committed, verify current rules directly with Earn2Trade.**

## 1. Earn2Trade rules used (established fact, sourced 2026-09-06)

Earn2Trade offers two evaluation product lines, Trader Career Path (TCP) and Gauntlet Mini (GAU), at several account-size tiers. This report uses the GAU tiers as the reference (TCP's own daily/EOD limits are numerically identical at matching sizes — TCP50 = GAU50, etc.):

| Tier | Profit target | Daily loss limit | EOD trailing drawdown | Max contracts |
|---|---|---|---|---|
| GAU50 | $3,000 | $1,100 | $2,000 | 6 |
| GAU100 | $6,000 | $2,200 | $3,500 | 12 |
| GAU150 | $9,000 | $3,300 | $4,500 | 15 |
| GAU200 | $11,000 | $4,400 | $6,000 | 16 |

**Other binding rules, established fact:**
- **No overnight positions**: "you CANNOT hold overnight positions in the Trader Career Path/Gauntlet Mini and all positions must be closed by 15:50 CT (3:50pm CT)" (Earn2Trade Help Center, verbatim). No exception by instrument is stated in the source consulted — treated conservatively here as applying to every instrument unless confirmed otherwise directly with Earn2Trade.
- **Allowed instruments**: all CME/CBOT/NYMEX/COMEX futures, including the Micros — explicitly includes MNQ and NQ (Nasdaq), and GC/MGC (COMEX Gold futures). **"There is no Forex trading on any of the Trader Career Path or Gauntlet Mini products."**
- **Consistency rule**: no single trading day's profit should exceed 30% of total net profit at the time the evaluation is completed.
- **Minimum trading days**: sources conflict — one states 10 days is required, another states Earn2Trade removed this requirement in mid-2026. Flagged as unresolved; does not change the dollar-figure analysis below, only the calendar time needed to complete an evaluation.
- **Fees**: recurring monthly subscription ($150–$550 depending on tier), not a one-time fee; a $100 reset fee on Gauntlet Mini after a failed evaluation (Trader Career Path includes one free reset per renewal).

## 2. Candidate-by-candidate deep check

### 2a. `MNQ_CAA1` (continuation-after-absorption) — DEPLOYABLE, but not at the smallest tier

**Instrument match: YES** — MNQ is directly, natively tradeable on Earn2Trade. No adaptation needed.

**No-overnight rule: COMPLIANT** — MNQ_CAA1's own Stage 2 design (15-minute time exit + catastrophic stop) is fully intraday; every trade closes same-session, well before the 3:50pm CT cutoff (RTH closes 4:00pm ET = 3:00pm CT, before the deadline even without the mechanism's own fast exit).

**Daily loss limit — statistical evidence, computed directly from the existing trade-level simulation (`reports/mnq_caa1_daily_pnl_2020_2025.csv`, 1,185 trading days, 1 contract):**

| Tier | Daily limit | Worst historical day | % of limit | Days that would have breached |
|---|---|---|---|---|
| **GAU50** | $1,100 | **−$1,110.16** | **100.9%** | **1 of 1,185 (0.08%)** |
| GAU100 | $2,200 | −$1,110.16 | 50.5% | 0 |
| GAU150 | $3,300 | −$1,110.16 | 33.6% | 0 |
| GAU200 | $4,400 | −$1,110.16 | 25.2% | 0 |

**GAU50 specifically would have failed outright, once, in 6 years of simulated history** (2023-08-16) — not from a catastrophic-stop event (only 2 of 1,408 trades ever hit that stop across the whole sample) but from ordinary trade-outcome variance on that particular day. This is a real, historically-occurring tail event, not a hypothetical.

**EOD trailing drawdown:** worst peak-to-trough drawdown across the whole sample was −$1,466.00 — 73.3% of GAU50's $2,000 limit (uncomfortably close but not breaching), 41.9% of GAU100's $3,500 (comfortable).

**Consistency rule:** not formally simulated, but the mechanism's own trade granularity (mean $5.08/trade, 51.3% win rate, ~1.19 signals/active day) makes a single day plausibly exceeding 30% of cumulative profit unlikely once a reasonable number of trading days have accumulated toward the $3,000/$6,000 profit target — a reasonable hypothesis, not directly tested here.

**Verdict: `MNQ_CAA1` is compatible with GAU100 or larger, NOT safely compatible with the smallest/cheapest GAU50 tier** — its own historical worst day would have failed a GAU50 evaluation or funded account outright. There is no smaller MNQ contract to reduce position size further (MNQ is already the Micro). The practical resolution is tier selection, not a design change to the strategy itself.

### 2b. `XAUUSD_ARLB1` (Asian-range/London-breakout fade) — dollar figures look excellent, but the INSTRUMENT ITSELF IS NOT WHAT WAS TESTED

**Instrument match: NO — this is the decisive issue.** `XAUUSD_ARLB1` was researched entirely on **spot XAU/USD** (the Dukascopy retail/OTC feed, with that broker's own real bid/ask spread as the cost model). Earn2Trade explicitly does not offer forex/spot trading — it trades COMEX Gold futures (GC, full-size, or MGC, Micro Gold). These are genuinely different instruments: different venue, different liquidity provision, different quote/spread dynamics, and — while GC/MGC trade nearly continuously like spot gold and plausibly exhibit a similar Asian/London/NY session structure — this has never been tested. **Per Part I §22's own cross-asset-independence discipline, a finding validated on one instrument is not evidence for a different one until independently tested fresh; this applies here exactly as it would to any other cross-instrument transfer this program has always required (e.g., MNQ_CAA1's own mechanism was independently tested and found NOT to replicate on spot XAU/USD, v22.38).**

**If a fresh, independent validation on GC/MGC futures data were to replicate similarly** (not established, purely illustrative), the dollar-figure fit would be excellent: MGC's own contract specification (10 troy oz, $10/point) happens to closely match the "mini lot" sizing convention already used in this program's own research (`reports/xauusd_arlb1_daily_pnl_2020_2025.csv`, 1,547 trading days):

| Tier | Daily limit | Worst historical day (spot-XAU convention) | % of limit |
|---|---|---|---|
| GAU50 | $1,100 | −$294.48 | 26.8% |
| GAU100 | $2,200 | −$294.48 | 13.4% |

Worst trailing drawdown −$804.90 (40.2% of GAU50's $2,000). These numbers would comfortably fit even the smallest tier — **but they describe spot XAU/USD, not the futures contract Earn2Trade actually requires, and must not be read as a deployment-readiness signal until GC/MGC futures data is independently tested.**

**Verdict: NOT currently deployable on Earn2Trade.** The path to deployability is a genuinely new Discovery-phase research task (re-validate the identical Judas-swing mechanism on COMEX Gold futures OHLCV data, fresh two-gate test, its own MAE/MFE, its own cost model using the futures market's own bid/ask or exchange-fee structure) — not a trivial "same numbers, different label" substitution.

### 2c. Multi-day HIGH-volume MNQ extreme-move reversal — DISQUALIFIED, structurally

**No-overnight rule: VIOLATED BY DESIGN.** This candidate's own core mechanism (v22.128-135) holds a position for **up to 3 trading days**, entering at one day's close and exiting 3 sessions later. Earn2Trade's own rule requires every position closed by 3:50pm CT the same day. This is not a marginal or borderline case — the strategy's own holding period is fundamentally incompatible with the product, independent of any dollar-figure analysis.

**For completeness, the dollar figures also fail badly even setting the overnight-hold problem aside** (`reports/mnq_multiday_highvol_daily_pnl_2020_2025.csv`, 100 trading days, 1 contract):

| Tier | Daily limit | Days breaching | EOD limit | Days at/below EOD limit |
|---|---|---|---|---|
| GAU50 | $1,100 | **4 of 100 (4.0%)** | $2,000 | **21 of 100 (21.0%)** |
| GAU100 | $2,200 | 0 | $3,500 | 7 of 100 (7.0%) |
| GAU150 | $3,300 | 0 | $4,500 | 1 of 100 (1.0%, exceeds — worst dd was $4,607) |
| GAU200 | $4,400 | 0 | $6,000 | 0 |

Worst single day: −$1,549.50. Worst trailing drawdown: −$4,607.00. Only the largest, most expensive GAU200 tier would have survived on pure dollar terms across this (small, n=100-trading-day) sample — and this candidate is also still only Discovery-phase MARGINAL, not formally validated to this program's own two-gate standard for the validation block individually.

**Verdict: not deployable on Earn2Trade in its current form, for two independent, each-individually-disqualifying reasons** (the overnight hold, and the drawdown/daily-loss profile at every tier below the most expensive one).

### 2d. `MNQ_SMBR1` (streak monotonic-body reversal) — already BLOCKED, trivially blocked here too

Already independently confirmed BLOCKED for **any** live deployment (RESEARCH_RULES.md v22.100): the registered construction depends on retrospective knowledge (whether a bar IS the streak's own final bar is only knowable after the fact), a look-ahead flaw confirmed on two separate instruments (v22.104). This is not a platform-specific problem — it cannot be executed live on Earn2Trade, a personal account, or anywhere else, in its currently-registered form. No further Earn2Trade-specific analysis is meaningful until (if ever) a genuinely causal reformulation of the underlying idea is found and separately validated as a new hypothesis.

## 3. Summary verdict

| Candidate | Instrument on Earn2Trade | No-overnight compliant | Fits GAU50 | Fits GAU100+ | Overall |
|---|---|---|---|---|---|
| `MNQ_CAA1` | ✅ MNQ native | ✅ | ❌ (breaches once historically) | ✅ | **Deployable at GAU100+, not GAU50** |
| `XAUUSD_ARLB1` | ❌ tested on spot, not futures | ✅ (if futures replicate) | n/a — untested instrument | n/a | **Not deployable — needs fresh GC/MGC validation first** |
| Multi-day HIGH-volume MNQ | ✅ MNQ native | ❌ holds 3 days | ❌ | ❌ (except GAU200) | **Disqualified — structural holding-period conflict** |
| `MNQ_SMBR1` | n/a | n/a | n/a | n/a | **BLOCKED for all live deployment, unconditionally** |

**Bottom line**: of the program's four leading candidates, exactly one (`MNQ_CAA1`) is genuinely, currently deployable on Earn2Trade — and only at the GAU100 tier or larger, not the cheapest GAU50 entry point, because its own historical worst day would have failed a GAU50 account outright. `XAUUSD_ARLB1`'s excellent numbers do not transfer automatically to the futures market Earn2Trade actually requires and would need its own fresh validation. The multi-day candidate is structurally incompatible regardless of tier. `MNQ_SMBR1` remains unconditionally blocked.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Stage 3 deployment-environment analysis, not a hypothesis test.

## Sources

- [Earn2Trade Rules 2026 – 6% Profit Target and EOD Drawdown](https://tradingfinder.com/props/earn2trade/rules/)
- [Earn2Trade Trader Career Path: How It Works (2026)](https://www.eltraderfinanciado.com/en/blog/earn2trade-trader-career-path)
- [Earn2Trade Rules: Trader Career Path & Gauntlet Mini](https://tradetanto.com/learn/earn2trade-rules-a-complete-breakdown)
- [Earn2trade Rules 2026: Complete Payouts Guide | Lune](https://lunefi.com/blog/earn2trade-complete-guide-to-rules-and-payouts)
- [Earn2Trade Updates Evaluation Rules and Profit Split Structure - Earn2Trade Blog](https://www.earn2trade.com/blog/earn2trade-evaluation-rules-profit-split-update/)
- [Earn2Trade Blog: E-Mini Nasdaq Futures](https://www.earn2trade.com/blog/e-mini-nasdaq-futures/)
- [What Assets Can I Trade? | Earn2Trade Help Center](https://help.earn2trade.com/en/articles/3320460-what-assets-can-i-trade)
- [Can I hold Positions Overnight on the Trader Career Path/Gauntlet Mini? | Earn2Trade Help Center](https://help.earn2trade.com/en/articles/2090496-can-i-hold-positions-overnight-on-the-trader-career-path-gauntlet-mini)
- [What is the Cost of your Packages? | Earn2Trade Help Center](https://help.earn2trade.com/en/articles/2159050-what-is-the-cost-of-your-packages)
