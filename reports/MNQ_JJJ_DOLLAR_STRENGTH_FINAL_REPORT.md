# MNQ Dollar-Strength Strategy (Hypothesis JJJ) — Final Research Report and Frozen Design

**⚠ CRITICAL CORRECTION, 2026-08-14 — READ `reports/MNQ_HYPOTHESIS_JJJ_CRITICAL_SEQUENTIAL_BACKTEST_
CORRECTION.md` BEFORE TRUSTING ANY PERFORMANCE FIGURE BELOW.** Every P&L figure in this document was computed
by summing every qualifying day's 1-day return independently — a construction that implicitly assumes
overlapping positions, which a real single-position account cannot hold. Since this signal fires on ~80% of
trading days, positions overlap constantly. A corrected sequential (single-position) backtest — matching
exactly what the Pine Script itself already correctly implements — shows the strategy is **net NEGATIVE**
(−5,362 pts / Sharpe −0.032 over 2020-2025, vs. the +66,744 pts / Sharpe +0.1999 originally reported here).
**JJJ is no longer recommended for paper testing or any further consideration as a candidate strategy.** The
underlying correlation between dollar strength and MNQ returns may still be real as a descriptive statistical
fact — what is now known to be false is that a simple daily-signal, 1-day-hold strategy trading it is
profitable for a real account. The rest of this document is preserved for its own historical/diagnostic value
but should be read with this correction firmly in mind throughout.

**Status: Research concluded, then CRITICALLY CORRECTED.** Consolidates the full JJJ research arc
(`MNQ_HYPOTHESIS_JJJ_CONSOLIDATED_STATUS.md` and its linked reports) into one frozen design specification.
Read this document for the design; read the consolidated status doc for the full evidentiary trail, including
this correction.

---

## 1. The mechanism

The Nasdaq-100 is unusually concentrated in large multinational technology companies deriving substantial
revenue from outside the US. A strengthening US dollar mechanically reduces the dollar value of that overseas
revenue on translation, and can pressure export competitiveness — a well-documented narrative in equity-
analyst commentary, formalized and tested here for the first time on MNQ specifically, using the Federal
Reserve's own Broad Trade-Weighted Dollar Index (DTWEXBGS).

## 2. The frozen design

```
ENTRY SIGNAL:  DTWEXBGS daily change (no threshold -- pooled, unconditioned)
               direction = -sign(dollar_change)
               [dollar rises -> SHORT MNQ] [dollar falls -> LONG MNQ]
ENTRY:         at that day's close, once the day's dollar_change is known
HOLD:          1 trading day (confirmed optimal vs 2/3/5-day holds)
EXIT:          next day's close
STOP:          NONE -- confirmed best; every tested stop (1.0x/1.5x/2.0x realized vol) slightly
               worsened performance
```

**This design requires overnight exposure by construction** (enter at one day's close, exit the next) — see
§5 for what this means for deployment.

## 3. What has been validated, and how strongly

| Check | Result | Strength |
|---|---|---|
| Correlation (dev block, 2020-2023) | r=−0.2991, p=0.0000, n=995 | Strong |
| Correlation (validation block, 2024) | r=−0.1793, p=0.0060, n=249 | **Strong — independently significant, not a near-miss** |
| Cost-clearance (2.0pt materiality floor) | Cleared by 17-23x on both blocks | Very strong |
| CPCV (28 combinatorial dev-block paths) | **28/28 (100%) correctly signed and significant** | **Strongest stability result this project has produced, either track** |
| DSR (corrected benchmark, sr0=0.307) | Sharpe 0.16-0.24, DSR≈0.003-0.009 | **Decisive fail** |
| Monthly consistency | 89.6% profitable months (43/48) | Very strong |
| Vol-scaled position sizing | Does not resolve the DSR tension | — |
| Intraday-only translation (RTH-only, lagged signal) | **Effect collapses to noise (r=+0.04, p=0.24)** | **Settled negative — not RTH-native** |

**Honest bottom line**: JJJ is the single best-evidenced, most stable candidate this project has produced on
the MNQ track — its correlation, cost-clearance, and CPCV stability are all exceptional. It is held back from
an unqualified "validated" claim by two specific, disclosed gaps: **DSR is a clean, decisive fail** (not
merely marginal, per RESEARCH_RULES.md 0.5's full-toolkit requirement), and the effect has been **confirmed to live in
the overnight session**, not RTH — an intraday-only translation was directly tested and failed cleanly. This
is a real finding of record, not a strategy ready for confident live deployment.

## 4. Performance summary (dev block, 2020-2023)

| Metric | Value |
|---|---|
| n trades | 995 |
| Total return | +45,770.00 pts |
| Mean per trade | +46.00 pts |
| Win rate | 57.8% |
| Sharpe (per-trade) | +0.2371 |
| Profitable months | 89.6% (43 of 48) |
| Worst single month | −1,022.50 pts (2022-01) |
| Max cumulative (peak-to-trough) monthly drawdown | −1,368.75 pts |
| Worst single trade | −532.25 pts (≈ −$1,064.50 at 1 contract) |
| Same-day closeout | **No — requires overnight exposure, and confirmed not translatable to RTH-only** |

## 5. The MNQ-specific deployment gap — read this before treating JJJ as tradable

**RESEARCH_RULES.md 0.23 makes intraday-only a hard requirement for the MNQ track's *final deployed* strategy** —
unlike XAU/USD, where same-day closeout is a disclosure item, not a gate. JJJ's own overnight exposure has
been directly, specifically tested for an intraday translation and found not to work: shifting the signal to
use only pre-session-known information and restricting the response to RTH-only collapsed the effect from a
strong, highly significant relationship (r=−0.30 dev, r=−0.18 validation) to noise (r=+0.04, r=+0.01). This
means **JJJ does not currently qualify for final MNQ deployment**, exactly the same status H_S already holds,
for a different underlying reason (H_S's own multi-day hold vs. JJJ's overnight-concentrated effect).

**What this Pine Script is, and is not.** The script below implements JJJ's own frozen, overnight-exposed
design faithfully — useful for paper-testing, monitoring, and further research, and consistent with how this
project has handled H_S's own not-yet-intraday-deployable Pine Script. **It is not a claim that this is ready
for live capital or that it satisfies this project's own MNQ deployment bar.**

## 6. Known limitations, stated plainly

1. **DSR is a decisive fail**, not a marginal one — this project's own multiple-testing correction does not
   support treating JJJ's realized Sharpe as clearing what 87 logged MNQ trials would produce by chance.
2. **Overnight exposure is confirmed necessary** — no RTH-only translation captures the effect.
3. **Same-day contemporaneous construction** — the signal and the captured return both use the same trading
   day's data, so part of the relationship could reflect both series reacting to the same macro news rather
   than one genuinely anticipating the other (the same caveat already disclosed for XAU/USD's H47).
4. **The 2025 one-shot holdout has never been touched** — every figure above is from 2020-2024 data.
5. **Capital/position sizing is reported in raw price points and MNQ's own known tick value only** — actual
   account sizing should account for the disclosed drawdown figures, not just the average trade.

## 7. Recommendation — SUPERSEDED

**This recommendation is withdrawn.** Per the critical correction linked at the top of this document, JJJ's
naively-computed daily-signal strategy is net negative once corrected for the fact that a real account cannot
hold overlapping 1-day positions on ~80% of trading days. **Do not paper-test or deploy this design.** The
underlying correlation (dollar strength vs. MNQ same-day return) remains a real, well-evidenced statistical
fact — CPCV's own 28/28 path stability is a legitimate finding about the *correlation's* stability, not
invalidated by this correction — but no version of "trade it daily, hold 1 day" as specified here is currently
known to be profitable for a real account. If this candidate is revisited in a future session, the natural
next step is testing whether a genuinely SEQUENTIAL, single-position version (skip-ahead entry logic, exactly
as corrected here) can be re-optimized on its own terms — a different, not-yet-attempted research question,
requiring its own fresh trial and pre-registration, not a re-interpretation of this document's own now-
superseded figures.
