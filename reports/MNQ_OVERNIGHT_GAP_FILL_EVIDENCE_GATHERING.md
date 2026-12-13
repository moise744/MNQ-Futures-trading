# MNQ — Overnight RTH-to-RTH Gap: Fill (Reversion) or Gap-and-Go (Continuation)?

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.25)
**Status:** Discovery-phase screen. Budget-free (Part II §II.12) — NOT a pre-registered formal hypothesis, no additional variant budget consumed (MNQ-OHLC ledger, 1/60 used by the already-logged `MNQ_CAA1` trial).
**Script:** `scripts/mnq_overnight_gap_fill_evidence_gathering.py`

## 1. Motivation

A genuinely fresh mechanism-inventory candidate, opened after the `MNQ_CAA1` line of inquiry (5 conditioning attempts, 2 level-generalization replications) and the VWAP-deviation screen (v22.25) were both judged sufficiently explored. Part I §5 explicitly lists "gap behavior" as its own technical-analysis family — never tested as its own dedicated screen in this program. The closest prior work (v19.21, the Liu & Tse overnight-return literature replication, MARGINAL) tested whether the overnight *return* predicts the first/last RTH half-hour return, a related but distinct question from whether the specific open-vs-prior-close *gap* itself tends to fill.

## 2. Mechanism and named loser (Part II §II.6)

**Gap-fill (reversion) account**: MNQ trades on a near-continuous Globex session, but overnight/premarket liquidity is thin relative to RTH. An overnight move, occurring in a thinner, less-competitive liquidity environment, may push price to a level that does not reflect genuine RTH-session equilibrium value; once the deeper, more competitive RTH liquidity pool opens, informed RTH participants and arbitrage-style flow partially unwind that move, closing the gap. **Gap-and-go (continuation) account**: a gap may instead reflect genuine overnight information (index constituent news, macro data releases, overseas market moves for a global-benchmark-tracking index) that RTH participants continue trading in the same direction as it gets fully priced in. Both tested with equal seriousness.

## 3. Construction

RTH-only, pure OHLC. Gap = today's own RTH open minus yesterday's own RTH close (deliberately distinct from the already-tested overnight-*level* construction, v21.6/v22.23, which uses the Globex session's own high/low range, not a single point-to-point jump). Forward return measured from the RTH open at 5/10/15/30/60-minute horizons, signed onto the gap's own direction (positive = gap-and-go/continuation, negative = gap-fill/reversion). One observation per trading day; daily-level significance via block-bootstrap with a block size of 5 (≈1 trading week), matching this program's own established convention for daily series (e.g. the closing-window screen, v19.13). Standard dev 2020-2022 / validation 2023-2025 split from the first run. A purely descriptive (not significance-tested) statistic is also reported: the fraction of gaps that fully retrace to the prior close at some point during the session.

## 4. Results

| Block | n | 5m (p) | 10m (p) | 15m (p) | 30m (p) | 60m (p) | Descriptive fill rate |
|---|---|---|---|---|---|---|---|
| Dev | 773 | −0.000283 (**0.0040**) | −0.000180 (0.1547) | −0.000141 (0.2853) | −0.000090 (0.5760) | −0.000082 (0.6860) | 61.3% (474/773) |
| Val | 773 | −0.000023 (0.7220) | −0.000080 (0.3467) | −0.000004 (0.9740) | −0.000082 (0.6047) | −0.000076 (0.6987) | 61.1% (472/773) |

Every one of the ten cells (5 horizons × 2 blocks) leans gap-fill/reversion — no sign flip anywhere. Only the development block's own 5-minute horizon clears conventional significance.

## 5. Interpretation

**A real, sign-consistent effect that does not survive validation at any horizon — the program's own recurring shape, but with a notably cleaner directional signature than most prior screens.** Development shows a genuine, if narrow, gap-fill tendency concentrated in the first few minutes after the open (significant only at 5m, fading steadily and monotonically through 60m as the initial reversion completes and dissipates — a sensible shape for a short-lived liquidity-driven reversion, not an arbitrary pattern). Validation stays correctly signed at every single horizon but never approaches significance (best p=0.35).

**Ten of ten cells leaning the same direction is a stronger directional consistency than this program typically finds** (compare: the swing-structure candidate, v19.6/v19.7, showed sign consistency across a parameter grid but not across dev/validation at every horizon simultaneously; most conditioning/regime-split attempts on `MNQ_CAA1` showed outright sign reversals). This does not by itself clear the two-gate standard — no validation cell is significant — but it is a materially more encouraging shape than a mixed-sign near-miss would be.

**The descriptive fill-rate statistic (61.3% dev / 61.1% val) is disclosed as descriptive only, explicitly not treated as evidence of a mechanism on its own** (per this program's own §14 "a single summary statistic is never sufficient" discipline, extended here): a sufficiently wide full-session trading range can produce a high raw "did price ever touch this level" rate purely from ordinary intraday volatility, independent of any genuine pull toward the prior close. Its own remarkable stability across blocks (61.3% vs. 61.1%, a 0.2-point difference) is noted as an interesting, stable property of MNQ's own gap behavior, but is not itself significance-tested against a random-walk baseline and should not be over-read.

**Classified MARGINAL** — real development-block evidence (significant at 5m, sign-consistent across all horizons and both blocks), insufficient for SUPPORTED or PROMISING/EXPLORATORY once validation is honestly checked (Part I §10). Not escalated to a year-by-year replication this session (reserved, per established practice, for candidates that clear both gates at least at one horizon) — noted as a candidate for one if revisited.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
