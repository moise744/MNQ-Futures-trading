# OHLC-Based Technical Edge Discovery Program — Literature-Grounded Screen: Opening-Move Reversal (Grant, Wolf & Yu 2005)

**RESEARCH_RULES.md v19.18. Discovery-phase screen — NOT a pre-registered hypothesis, no variant budget consumed.**
Second literature-grounded screen this session, following the owner's own explicit direction to ground further
research in academic literature. Replicates (with a disclosed adaptation) the core finding of **Grant, Wolf &
Yu, "Intraday price reversals in the US stock index futures market: A 15-year study," *Journal of Banking &
Finance* 29(5) (2005): 1311–1327**.

## The published finding

Using US stock index futures data spanning November 1987–September 2002 (15 years), the paper documents highly
significant intraday price reversals following large price changes at the market open, more pronounced after
large positive opens. **Significance is sharply reduced once results are adjusted for a bid-ask transaction-cost
proxy** — an important, honestly-reported caveat in the original paper itself, consistent with this project's
own standing cost-realism discipline (Part I §17).

## Adaptation for this program (disclosed)

The paper's own full-text methodology (exact "large price change" threshold, exact measurement windows) was not
accessible in this environment (full text is paywalled; only the abstract and general findings were retrievable
via search). This screen uses a **disclosed, reasonable adaptation** rather than an unverified guess at the
paper's own exact numbers: the "opening move" is the RTH first-15-minute return (matching this program's own
Phase C screen 1 definition of the opening window, for internal consistency); "large" is defined via the same
top/bottom-decile z-score convention already used throughout this program (Phase A screen 1); the reversal
window is the remainder of the RTH session (from the end of the opening window to the RTH close).

## Mechanism, named loser (Part II §II.6), both tested, neither assumed (Part I §11)

A large opening move plausibly reflects overreaction to overnight/pre-market information, or an order-flow
imbalance concentrated in the auction-like opening minutes. Late/slower participants entering in the opening
move's own direction, after the initial overreaction, are the structurally slow counterparty once the session
reverts toward a more balanced price. Continuation (genuine new information being incorporated) is tested as an
equally valid alternative, not assumed away.

## Construction

`scripts/mnq_phaseC_opening_move_reversal_literature_evidence_gathering.py`. RTH-only, pure OHLC. Two tests per
block: (1) a full-sample correlation between the opening-window return and the rest-of-session return; (2) the
same relationship restricted to the top/bottom decile of opening moves by their own causal z-score (a more
literal match to "large price change"). Same dev 2020-2022 / validation 2023-2025 split.

## Result — a clean null, sign flips between blocks

| Block | Test | n | Estimate | Lean | p |
|---|---|---|---|---|---|
| Dev (2020-2022) | Full-sample correlation | 775 | r=-0.0145 | reversal (matches GWY) | 0.7593 |
| Dev (2020-2022) | Extreme-decile opens | 144 | -0.000302 | reversal (matches GWY) | 0.6480 |
| Val (2023-2025) | Full-sample correlation | 773 | r=+0.0704 | continuation | 0.1727 |
| Val (2023-2025) | Extreme-decile opens | 156 | +0.000497 | continuation | 0.5460 |

No test reaches significance in either block, at either specification, and the sign itself flips between
blocks (development weakly leans reversal, matching the published direction; validation weakly leans
continuation, contradicting it). This is a weaker replication than even the original paper's own gross,
pre-cost result — here there is no detectable signal at all, not merely one that fails to survive costs.

## Classification (Part I §23)

**NULL.** No development-block signal exists, and the validation block does not even lean the same direction.
Not escalated, not re-tested with a different opening-window length or z-score lookback in this same session
(Part II §II.7/§15) — a different, disclosed threshold could in principle be tried as a genuinely new,
independently-motivated candidate, but not as a retrofit chasing this specific result.

## What this adds to the program's own record

A second consecutive literature-grounded screen (after the GHLZ intraday-momentum replication) that does not
replicate on MNQ's own RTH-only 1-minute data. Both published findings originate from equity index instruments
(SPY, broad US index futures) over multi-decade historical windows substantially predating this program's own
2020-2025 sample — a reasonable, disclosed candidate explanation for the non-replication, alongside the genuine
possibility that MNQ's own more modern, more efficient, more heavily-arbitraged market simply does not exhibit
these older, well-documented anomalies at a detectable magnitude any longer (a form of the staleness gate,
Part II §II.7, operating over a period_longer than this program's own sample).

## Next steps

- This specific construction is closed for now.
- Continue the literature-review approach per the owner's own explicit direction: further published findings
  remain worth researching and testing fresh. One additional source surfaced during this research pass — an
  arXiv preprint ("Structural Limits of OHLCV-Based Intraday Signals in MNQ Futures: A Systematic Falsification
  Study," Mesfin, 2026) — claims to have independently tested 14 momentum-family OHLCV signals on MNQ itself and
  found none survive cost-net walk-forward validation, broadly consistent with this program's own findings so
  far. **This source is flagged explicitly as unverified**: it is a non-peer-reviewed preprint by a single
  author with no listed institutional affiliation, its full text could not be extracted for methodology
  verification in this environment, and its suspiciously exact topical match to this program's own research
  raises a reasonable question about its reliability that has not been resolved. It is noted here as
  directionally consistent context only, per Part II §II.11's own source hierarchy — not treated as evidence,
  and no methodology or specific claim from it has been relied upon in this session's own testing.

Sources: [Market Intraday Momentum (SSRN)](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2440866),
[Intraday price reversals — Grant, Wolf & Yu (ResearchGate)](https://www.researchgate.net/publication/222520781_Intraday_price_reversals_in_the_US_stock_index_futures_market_A_15-year_study),
[Intraday price reversals — Montclair State repository](https://digitalcommons.montclair.edu/acctg-finance-facpubs/70/)
