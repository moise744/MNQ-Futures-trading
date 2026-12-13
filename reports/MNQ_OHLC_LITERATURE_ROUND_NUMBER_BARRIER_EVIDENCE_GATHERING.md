# OHLC-Based Technical Edge Discovery Program — Literature-Grounded Screen: Round-Number Price Barriers

**RESEARCH_RULES.md v19.24. Discovery-phase screen — NOT a pre-registered hypothesis, no variant budget consumed.**
Grounded in the well-established literature on round-number psychological price barriers (e.g. Donaldson & Kim
1993, "Price Barriers in the Dow Jones Industrial Average," *Journal of Financial and Quantitative Analysis*,
documenting multiples of 100/1000 as temporary support/resistance; a broader literature on round-number order
clustering across equity indices, FX, and commodities). Genuinely distinct from every prior screen this
session: uses **fixed, static** round-number price levels (multiples of 100 index points), not a dynamically-
computed level — every earlier level-based screen used a level that moves with recent price action.

## Mechanism, named loser (Part II §II.6), both tested, neither assumed (Part I §11)

Round numbers act as cognitive shortcuts/reference points for a meaningful fraction of participants, with limit
orders disproportionately clustering at round levels (a documented finding, not assumed). **Rejection**: a
round-number level attracts resting orders on both sides, causing price to fail to cross more often than a
comparably-sized non-round level would; late participants anticipating a clean break are the losing
counterparty when it fails. **Acceleration**: if a round level is eventually broken, absorbing a disproportionate
concentration of resting orders may signal genuine conviction, and the break accelerates.

## Construction

`scripts/mnq_phaseB_round_number_barrier_evidence_gathering.py`. RTH-only, pure OHLC. Round levels = multiples
of 100 index points. The first bar whose close crosses a round-100 level relative to the immediately preceding
bar's own close defines the event. Forward 5/10/15-minute return signed onto the crossing's own direction. Same
dev 2020-2022 / validation 2023-2025 split. Sample price range 9,723.5–26,545.2 (a wide range across the full
period, consistent with a continuous front-month contract spanning several years of underlying index growth).
16,772 dev crossings, 17,747 validation crossings.

## Result — a narrow development effect, not confirmed in validation

| Block | Horizon | n | mean signed ret | Lean | p |
|---|---|---|---|---|---|
| Dev (2020-2022) | 5m | 16,772 | -0.000005 | rejection | 0.6467 |
| Dev (2020-2022) | 10m | 16,772 | -0.000017 | rejection | 0.2167 |
| Dev (2020-2022) | 15m | 16,772 | -0.000047 | rejection | **0.0013** |
| Val (2023-2025) | 5m | 17,747 | +0.000006 | acceleration | 0.5673 |
| Val (2023-2025) | 10m | 17,747 | +0.000001 | acceleration | 0.9747 |
| Val (2023-2025) | 15m | 17,746 | -0.000003 | rejection | 0.8027 |

Development shows a real effect at 15m only (p=0.0013, rejection-leaning — price crossing a round level tends
to fade back through it over the following 15 minutes); 5m and 10m show no significance. Validation's own 15m
cell stays correctly signed (rejection) but is far from significant (p=0.80), and the 5m/10m cells flip to a
weak acceleration lean. This is the same overall shape found repeatedly this session: a real, if narrow (single-
horizon), development effect that does not survive validation.

## Classification (Part I §23)

**MARGINAL**, at the weaker end — development significance is confined to one of three horizons, and validation
does not confirm it there or anywhere else. Per this session's own pre-specified rule, no year-by-year
replication check is triggered (validation does not pass at the matching horizon). Not escalated, not re-tested
with a different round increment (e.g. 50 or 250 points) in this same session (Part II §II.7/§15).

## What this adds to the program's own record

A fifth literature-grounded screen this session, and the third to produce a real, if narrow or non-surviving,
development-block effect (after GHLZ's own low-vol reversal near-miss and Liu & Tse's overnight-return near-
miss) — none has yet cleared both gates. Round-number barriers, tested at their most literal (fixed multiples
of 100), do not show a robust effect in MNQ's own 1-minute OHLC data over 2020-2025.

## Next steps

- This specific construction (100-point round increment) is closed for now.
- Given the accumulating record (now roughly 22 distinct constructions and diagnostics across manual phases and
  literature replication, none surviving to SUPPORTED), further individual screens face genuinely diminishing
  returns without either a materially different research angle or a decision to formally close this specific
  Discovery-phase search and record its own conclusion.
