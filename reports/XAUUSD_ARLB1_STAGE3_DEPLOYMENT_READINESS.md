# XAUUSD_ARLB1 — Stage 3 Deployment Readiness

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.99)
**Status:** Consolidation document only (Part II §II.9, Stage 3 framing). Not a hypothesis test, not itself evidence, consumes no variant budget. Every claim below is labeled by kind per Part VI's own five-category communication standard.

## 1. Purpose

`XAUUSD_ARLB1` is the first candidate on the XAU/USD track to survive Stage 1 discovery/validation through to Stage 2 strategy engineering — the XAU/USD-OHLC ledger's own first formal trial. This document consolidates the full evidentiary chain into one place, states plainly what is settled vs. still open, and lays out what genuine deployment readiness would require — without making the deployment decision itself.

## 2. What `XAUUSD_ARLB1` is (established fact + statistical evidence)

**The mechanism** (the "Judas swing"): the London session's own first close beyond the Asian/Tokyo session's own intraday high/low tends to fade/reverse — London's much larger participation is believed to sweep stops resting beyond the thinner Asian session's own range before reversing. Entry at the breakout bar's own close, fade direction; 60-minute forecast horizon.

**The evidence chain, in the order it was built:**

| Stage | Result | Kind of claim |
|---|---|---|
| Two-gate pass | Dev p=0.0000 (n=982), Validation p=0.0000 (n=952), same sign, all 6 cells across the full 3-horizon grid independently significant | Statistical evidence |
| Year-by-year replication | 6 of 6 years sign-consistent, 5 of 6 individually significant (only 2020 misses, still correctly signed) | Statistical evidence |
| Trade-level MAE/MFE | Favorable AND IMPROVING from development to validation (1.238→1.314) — the opposite of decay | Statistical evidence |
| Timing-concentration check | ~90% of breakout events occur specifically at the London open, where the effect is even stronger — exactly the timing the underlying theory predicts | Statistical evidence |
| Realistic costs | Net of the corpus's own REAL bar-level bid/ask spread (not a flat assumption): validation significant (p=0.0000), development real but power-limited (p=0.1267 via block-bootstrap) | Statistical evidence |
| Parameter robustness | 4-window-definition grid × 2 blocks, all 8 cells significant, same sign | Statistical evidence |
| Generalization boundary | Does NOT extend to the London/NY session pair — sharpens rather than weakens the finding's own specificity to the Asian→London liquidity-gap handoff | Statistical evidence |
| Formal pre-registration | XAU/USD-OHLC Trial #1 (1/60 used, 59 remaining) — the ledger's first-ever trial | Statistical evidence |
| PSR | Dev 0.9445, validation 0.9997, pooled 0.9999 (net of real spread cost) — PSR reads more favorably than the block-bootstrap for development specifically, the same divergence pattern already documented for `MNQ_CAA1` | Statistical evidence |
| DSR | NOT computed — this is the ledger's first formal trial, the same situation `MNQ_CAA1` was in at MNQ-OHLC's own first trial | Explicitly not available |

**Classification: PROMISING/EXPLORATORY throughout — never inflated to SUPPORTED.** The itemized gaps are PBO and CPCV (neither run yet — the same gap `MNQ_CAA1` disclosed at its own equivalent stage before its own later addendum) and DSR (not computable with only one trial on this ledger).

## 3. What Stage 2 established (statistical evidence + engineering judgment)

| Question | Finding | Kind of claim |
|---|---|---|
| Fixed-percentile stop (75th pct. of dev MAE = 3.42 price units) | HURTS expectancy in both blocks, and validation LOSES statistical significance entirely (p=0.0000→0.0533) — rejected | Statistical evidence |
| Catastrophic-only stop (3× dev-p95 = 21.63 price units) | The SAME multiplier that independently emerged for `MNQ_CAA1`'s own catastrophic stop. Development's mean/significance both improve slightly; validation stays decisively significant (p=0.0000→0.0010); worst-case loss meaningfully capped in both blocks (dev −38.537→−22.337, 42% reduction; validation −26.537→−22.427, a genuine improvement) | Statistical evidence |
| A disclosed nuance | At wider stop multiples (4×/5×), the reported validation worst-case can occasionally be numerically worse than no-stop — a rare recovering trade gets capped while an untouched trade's own natural close was already better. Does not occur at the recommended 3× level | Statistical evidence |
| Concurrent-exposure check | Rare (~6-7% of events) and EVERY overlap is opposite-direction — zero same-direction stacking in either block, matching `MNQ_CAA1`'s own reassuring result, not `MNQ_SMBR1`'s | Statistical evidence |
| **Standing risk convention** | Deploy the 3× dev-p95 catastrophic stop (21.63 price units) + 60-minute time backstop; no position-stacking adjustment needed (overlap is rare and always offsetting) | **Engineering judgment**, adopted this session |
| Dollar-denominated position sizing | **Not resolved** — depends on a broker lot-size convention (standard 100oz / mini 10oz / micro 1oz) this program has not yet fixed for the XAU/USD track | Explicitly left open |

## 3a. UPDATE (2026-09-06, RESEARCH_RULES.md v22.101) — CPCV, PBO, and the lot-size gap are now closed

Per the owner's own explicit instruction to close these gaps without changing the registered hypothesis (see `XAUUSD_ARLB1_FORMAL_PREREGISTRATION_AND_GATE_RESULTS.md` §8 for full detail):

- **CPCV**: 28/28 combinatorial paths correctly signed, 13/28 also individually significant — a clean pass, stronger than `MNQ_CAA1`'s own equivalent check.
- **PBO (as-if)**: 0.0000 (0/70) — well below the 0.50 no-skill baseline, and the actual registered parameters were the in-sample-best variant in 87% of splits. A genuine positive, unlike `MNQ_CAA1`'s own elevated as-if PBO (0.6143).
- **Position sizing**: resolved with a disclosed default (mini lot, 10oz, ≈$22,010 implied account @1% risk) and a full conversion table across standard/mini/micro lot conventions, so any broker's own actual specification can be read off directly.

**Also discovered during this same session's live-data-parity work on the sibling MNQ_SMBR1 candidate**: `XAUUSD_ARLB1`'s own entry (a close beyond an already-completed prior session's own range) was checked for the same causal-executability issue that blocked `MNQ_SMBR1` — and found to be genuinely causal. The Asian session's own high/low is fully known before the London session even begins; the breakout check uses only the current bar's own close against that already-known level. No retrospective/look-ahead dependency exists in this construction.

## 4. What remains genuinely open before real deployment

1. ~~PBO and CPCV have not been run~~ — **CLOSED (§3a above)**: both complete, both clean.
2. **DSR is not computable** — this is the XAU/USD-OHLC ledger's first trial; no comparable trial-Sharpe distribution exists yet on this specific ledger (mirroring `MNQ_CAA1`'s own identical situation at MNQ-OHLC's first trial). This will resolve naturally once a second XAU/USD-OHLC trial exists.
3. **Development's own net-of-cost significance is established only via PSR (0.9445), not the block-bootstrap standard this program applies elsewhere** (p=0.1267) — a genuine, disclosed power/methodology-divergence limitation, not a sign-instability problem.
4. ~~Dollar-denominated position sizing is unresolved~~ — **CLOSED (§3a above)**: a disclosed default (10oz mini lot, ≈$22,010 implied account) is adopted, with a full conversion table for any other broker convention.
5. **XAU/USD's own broker-specific execution realities beyond the historical Dukascopy spread** (e.g., a live broker's own actual fill behavior at the London-open volatility spike specifically, when spreads often widen) have not been separately verified.
6. **No live-data parity check has been performed**, and **no paper-trading or small-size monitoring period has occurred** — the same two standing gaps already disclosed for `MNQ_CAA1` and `MNQ_SMBR1`. **Unlike `MNQ_SMBR1`, this candidate's own entry logic has been checked and confirmed genuinely causal (§3a)** — the remaining live-parity work here is verifying a real feed's own conventions match the research corpus (session/timezone handling, spread realism), not a fundamental executability question.

## 5. What this document is not

This is not a recommendation to deploy, and not a recommendation to hold. Statistical profitability alone is explicitly not sufficient for deployment (Part II §II.9). The honest state of this candidate is: **the XAU/USD track's own first genuinely thoroughly-evidenced result, on record as XAU/USD-OHLC Trial #1, with a resolved point-based risk convention and a reassuring concurrent-exposure profile — but with dollar-denominated sizing, PBO, and CPCV all still open, and no live-data or paper-trading verification yet attempted.**

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — consolidation document, not a hypothesis test.
