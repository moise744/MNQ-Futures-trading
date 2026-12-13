# OHLC-Based Technical Edge Discovery Program — Literature-Grounded Screen: Intraday Momentum (Gao, Han, Li & Zhou 2018)

**RESEARCH_RULES.md v19.17. Discovery-phase screen — NOT a pre-registered hypothesis, no variant budget consumed.**
At the owner's own explicit direction this session to ground further research in academic literature, this
screen replicates (with a disclosed, deliberate adaptation) the core finding of **Gao, Han, Li & Zhou, "Market
Intraday Momentum," *Journal of Financial Economics* 129 (2018): 394–414** — a peer-reviewed, well-cited
finding, not an internally-generated construction. Part II §II.11's own source hierarchy treats published
academic literature as a hypothesis generator, evaluated fresh on this project's own instrument and data, never
assumed to transfer without being tested.

## The published finding

Using SPY half-hourly data, 1993–2013: the return from the previous close to 10:00 AM ET ("first half-hour")
positively predicts the return from 3:30–4:00 PM ET ("last half-hour") — scaled slope 6.94, p<0.01, R²=1.6%
unconditionally, rising to R²=3.3% when first-half-hour volatility is high. Two named theoretical mechanisms:
Bogousslavsky's (2016) infrequent-portfolio-rebalancing model, and a late-informed-trading model (investors who
process morning information more slowly trade on it later, near the close).

## Adaptation for this program (disclosed)

The published construction's own "first half-hour" spans the **prior day's close to 10:00 AM**, including the
overnight gap — appropriate for SPY, which has no continuous overnight session. This program's own primary
research restricts to RTH-only (Part I §3/§19). The version tested here uses **RTH open (09:30) to 09:59** as
the first window and **15:30 to RTH close (16:00)** as the last window — entirely within a single session, no
overnight information — a deliberate, disclosed adaptation, not an identical replication.

## Mechanism, named loser (Part II §II.6)

As stated in the original paper: early, fast/informed traders acting on the first-half-hour's own information
are on the winning side of counterparties who trade later, near the close, on the same information — whether
due to slower information processing (late-informed trading) or scheduled/mechanical institutional rebalancing
flow concentrated near the close.

## Construction

`scripts/mnq_phaseC_intraday_momentum_literature_evidence_gathering.py`. RTH-only, pure OHLC. Correlation
between the first-30-minute return and the last-30-minute return, one observation per trading day. Same dev
2020-2022 / validation 2023-2025 split used throughout this program. **A pre-specified volatility-regime
extension**, motivated directly by the original paper's own finding that the effect strengthens on high-vol
days: the same daily-volatility-regime conditioning variable already built for Phase D, median-split within
each block.

## Result — the unconditional effect does not replicate significantly; a different pattern emerges in the volatility split

| Block | Test | n | r | Lean | p |
|---|---|---|---|---|---|
| Dev | Unconditional | 750 | +0.0101 | momentum (matches GHLZ) | 0.9113 |
| Dev | HIGH-vol | 365 | +0.0479 | momentum | 0.6720 |
| Dev | LOW-vol | 366 | -0.0989 | reversal | 0.0527 |
| Val | Unconditional | 744 | +0.0347 | momentum (matches GHLZ) | 0.4673 |
| Val | HIGH-vol | 372 | +0.0892 | momentum | 0.1467 |
| Val | LOW-vol | 372 | -0.0903 | reversal | 0.0813 |

**The unconditional effect is directionally consistent with the published finding in both blocks** (positive,
momentum-leaning) but far from significant in either (p=0.91, p=0.47) — MNQ's own RTH-only version of this
effect does not show anything close to the statistical strength reported for SPY's own close-to-10am
construction. **The HIGH-vol regime is also directionally consistent with GHLZ's own vol-amplification finding**
in both blocks (momentum-leaning, stronger point estimate than the unconditional test) but again not
significant (p=0.67, p=0.15).

**The more statistically notable result is unpredicted by the original paper**: the **LOW-vol regime shows a
consistent reversal lean in both blocks**, both borderline (dev p=0.0527, validation p=0.0813) — neither
clears the conventional 0.05 threshold, but both point in the same direction with broadly similar magnitude
(r=-0.099, r=-0.090), a pattern GHLZ's own paper does not report testing for (they document vol-amplified
momentum, not a low-vol reversal counterpart).

## Classification (Part I §23)

**NULL** for the primary literature-replication test (unconditional and HIGH-vol conditioned) — MNQ's own
RTH-only version of the published SPY effect does not clear significance in either block, at either
specification. **MARGINAL, noted but not escalated**, for the LOW-vol reversal pattern — it is consistently
signed across both blocks and borderline-significant in both, but since neither individually clears p<0.05,
this does not pass both gates and, per this session's own pre-specified rule, is not sent to a year-by-year
replication check. It is reported honestly as a directionally-interesting near-miss, not as encouraging
evidence, per Part I §10's own standard.

## What this adds to the program's own record

A genuine test of a well-cited, peer-reviewed academic finding against this project's own MNQ 1-minute OHLC
data does not replicate significantly in its most literature-faithful (RTH-only, unconditional) form. This is
itself a useful, honestly-reported negative result — MNQ's own intraday return structure around the open/close
windows does not show the same momentum pattern documented for SPY, at least not at a magnitude detectable in
this sample. The unpredicted low-vol reversal pattern is worth keeping in mind as a candidate for a future,
purpose-built test (with its own pre-specified construction, not a retrofit of this one), rather than chased
further within this same screen.

## Next steps

- This specific construction (RTH-only first/last 30-minute correlation, with vol-regime extension) is closed
  for now.
- A genuinely distinct, pre-specified follow-up candidate: test the low-vol reversal pattern directly and
  purpose-built (not as an ex-post extension of this screen), with its own year-by-year replication built in
  from the start, given the recurring pattern this session has found where pooled block-level results can
  overstate a year-concentrated effect.
- Continue the literature-review approach per the owner's own direction: further published, peer-reviewed
  findings (overnight-return effects, VWAP-reversion, volatility-risk-premium-conditioned reversal) remain
  worth researching and testing fresh on this project's own data.

Sources: [Market Intraday Momentum (SSRN)](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2440866),
[Market intraday momentum (ScienceDirect/JFE)](https://www.sciencedirect.com/science/article/abs/pii/S0304405X18301351)
