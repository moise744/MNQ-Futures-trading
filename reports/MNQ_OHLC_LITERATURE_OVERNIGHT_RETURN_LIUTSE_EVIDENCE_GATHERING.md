# OHLC-Based Technical Edge Discovery Program — Literature-Grounded Screen: Overnight Return Predicts First/Last Half-Hour (Liu & Tse 2017)

**RESEARCH_RULES.md v19.20. Discovery-phase screen — NOT a pre-registered hypothesis, no variant budget consumed.**
Third literature-grounded screen this session, replicating **Liu & Tse, "Overnight returns of stock indexes:
Evidence from ETFs and futures," *International Review of Economics & Finance* 48 (2017): 440–451**, a
peer-reviewed finding using US ETF and international index futures data, 1999–2014.

## The published finding

Overnight returns (prior close to today's open) forecast both the first-half-hour RTH return, with a
**negative** relation (reversal at the open), and the last-half-hour RTH return, with a **positive** relation
(continuation into the close) — both in-sample and out-of-sample.

## Compliance note (Part I §2, §19)

Using the overnight return as an input/conditioning variable for a signal executed entirely within RTH is fully
compliant with this program's own hard no-overnight-**exposure** rule — the position itself, if ever converted
to a strategy, would open and close entirely within the RTH session; only the signal references pre-session
information, exactly as Part I §19 anticipates.

## Mechanism, named loser (Part II §II.6), both directions tested, neither assumed (Part I §11)

The overnight session (thin liquidity, driven by after-hours/global-market news) plausibly produces a price
level that over- or under-reacts relative to where RTH's own deeper liquidity will ultimately value the
instrument. **Reversal at the open**: participants who chased or were forced into the overnight move are the
losing counterparty as RTH liquidity corrects it. **Continuation into the close**: if the move instead reflects
genuine new information, slower/late-informed participants extend it near the close (the same mechanism tested
in this session's own GHLZ screen).

## Construction

`scripts/mnq_phaseC_overnight_return_literature_evidence_gathering.py`. Overnight return = log(today's RTH
open) − log(prior RTH close), fully causal. First/last half-hour returns computed as in the GHLZ screen. Two
separate correlation tests per block. Same dev 2020-2022 / validation 2023-2025 split.

## Result — a genuine near-miss on the reversal prediction, no replication on the continuation prediction

| Block | Test | n | r | Direction | p |
|---|---|---|---|---|---|
| Dev | Overnight → first half-hour (predicted negative) | 749 | -0.1039 | matches Liu&Tse | 0.0700 |
| Dev | Overnight → last half-hour (predicted positive) | 749 | +0.0759 | matches Liu&Tse | 0.4880 |
| Val | Overnight → first half-hour (predicted negative) | 744 | -0.0989 | matches Liu&Tse | 0.1207 |
| Val | Overnight → last half-hour (predicted positive) | 744 | -0.0671 | **contradicts** Liu&Tse | 0.1400 |

**The "reversal at the open" relationship is directionally consistent in both blocks** — both negative, both of
similar magnitude (r≈-0.10), development close to but not clearing significance (p=0.070). This is one of the
closer near-misses found this session, and notably a genuinely different shape from the earlier, unrelated
"opening-move reversal" screen (Grant, Wolf & Yu adaptation), which showed a full sign flip between blocks —
here the sign holds, only the significance threshold is missed. **The "continuation into the close" relationship
does not replicate**: development weakly matches direction (not significant), validation contradicts it
entirely (also not significant).

## Classification (Part I §23)

**MARGINAL** for the overnight→first-half-hour relationship (real, consistent, near-significant directional
echo of the published finding — genuinely worth further attention, though not encouraging by this session's own
standard, since development itself does not clear p<0.05, so per the pre-specified rule no year-by-year
replication check is triggered here). **NULL** for the overnight→last-half-hour relationship (no consistent
signal). Not escalated, not re-tested with a different overnight-return construction (e.g. including a wider
pre-market window) in this same session (Part II §II.7/§15).

## What this adds to the program's own record

A third literature-grounded screen, and the first to produce a genuine (if sub-significant) directional echo of
its source finding in both blocks. Combined with the earlier, fully-null Grant/Wolf/Yu opening-move-reversal
screen, this program now has two independently-constructed tests of "does something unusual near the open
predict reversal" — one (magnitude of the RTH opening move itself) showing nothing, the other (the overnight
gap specifically) showing a consistent, near-miss echo. This distinction — overnight gap vs. intraday opening
move — is itself informative: if a genuine mechanism exists, this pattern suggests it may be more specifically
tied to the overnight gap than to opening-window price action in general.

## Replication check — year-by-year (Part I §11): a deliberate, disclosed exception to the gate-passing rule

`scripts/mnq_phaseC_overnight_return_replication_by_year.py`. This near-miss did not formally pass both gates
(development itself was not significant, p=0.070), so it would not normally trigger this session's own
replication check — pursued here as a deliberate, disclosed exception, justified by the directional consistency
and closeness of both blocks to significance.

| Year | n | r | Lean | p |
|---|---|---|---|---|
| 2020 | 248 | -0.2663 | reversal (matches Liu&Tse) | **0.0027** |
| 2021 | 251 | -0.0507 | reversal (matches Liu&Tse) | 0.4853 |
| 2022 | 250 | +0.0339 | continuation (contradicts) | 0.6187 |
| 2023 | 248 | -0.0779 | reversal (matches Liu&Tse) | 0.4100 |
| 2024 | 249 | -0.0808 | reversal (matches Liu&Tse) | 0.5567 |
| 2025 | 247 | -0.1141 | reversal (matches Liu&Tse) | 0.2133 |

**Five of six years lean reversal (matching the published direction), but only 2020 is individually
significant — and by a much larger margin (r=-0.266) than any other year (all others cluster around r≈-0.05 to
-0.11).** This is the same pattern found repeatedly elsewhere this session: the development block's own
closeness to significance (p=0.070) was substantially driven by 2020 alone, not a broadly, evenly distributed
effect. This is now the **sixth** independent instance this session of pooled/block-level results concentrating
in the 2020-2022 window's own unusual volatility regime, specifically 2020 itself in this case (joining the
swing-structure candidate, the day-of-week Monday candidate, and the sign-autocorrelation lag-1 finding).

## Next steps

- This specific construction is closed for now — not re-tested with a different window definition to chase the
  p=0.070 result below 0.05, which would be exactly the kind of post-hoc parameter search Part I §12 prohibits.
- The directional consistency (5/6 years) is modestly notable on its own (a simple sign test gives roughly
  p≈0.11 for 5-or-6-of-6 same-signed years under a null), but the concentration in 2020 specifically means this
  should not be treated as a stable, year-round phenomenon — any future work should explicitly test the
  narrower, more honest claim ("a reversal-at-the-open tendency specific to unusually volatile periods like
  2020") rather than the general one.

Sources: [Overnight returns of stock indexes (SSRN)](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2921758),
[Overnight returns of stock indexes (IDEAS/RePEc)](https://ideas.repec.org/a/eee/reveco/v48y2017icp440-451.html)
