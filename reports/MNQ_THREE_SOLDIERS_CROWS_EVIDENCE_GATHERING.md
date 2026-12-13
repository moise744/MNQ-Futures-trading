# MNQ: Three White Soldiers / Three Black Crows (Strong-Close Streaks)

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.120)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. MNQ-OHLC ledger unaffected (2/60 used).

## 1. Construction

A genuinely fresh candlestick construction never tested in this program: the classical "Three White Soldiers"/"Three Black Crows" pattern — distinct from every prior streak construction (which required only same-direction closes) because this additionally requires each bar's own close location within its own range to be extreme (a "strong close" on every bar, genuine conviction sustained through to each bar's own close, not merely net direction). `scripts/mnq_three_soldiers_crows_evidence_gathering.py`.

**Construction**: 3 consecutive bars, each bullish/bearish (close vs. open) AND each closing in the outer quartile of its own high-low range (top 25% for bullish, bottom 25% for bearish); event fires at the 3rd (final) bar — genuinely causal, requires only bars already observed (i-2, i-1, i), no future information (distinct from the shelved `MNQ_SMBR1`'s own retrospective-final-bar flaw, since "final" here means the pattern is complete as of this bar, not that a longer streak failed to continue afterward).

**Mechanism, named loser**: CONTINUATION account (genuine sustained pressure) vs. EXHAUSTION/CLIMAX account (a classical reading of this exact pattern as a reversal warning), both tested equally. Staleness-gate expectation disclosed up front — a decades-old, widely-taught candlestick pattern.

## 2. Result

| Block | n | 5m | 10m | 15m |
|---|---|---|---|---|
| Dev | 10,776 | **p=0.0093** (reversal) | **p=0.0007** (reversal) | **p=0.0107** (reversal) |
| Validation | 9,158 | not sig. (continuation) | not sig. (reversal) | not sig. (reversal) |

Development is decisively significant at all 3 horizons, exhaustion/reversal-leaning. Validation fades to non-significance — correctly signed (reversal) at 10m/15m but with tiny, non-significant magnitudes, and flips sign at 5m.

## 3. Classification

**MARGINAL** — a real, well-powered development effect (n≈10,800) that does not survive validation, the same recurring "real dev effect, validation fades" shape this program has repeatedly documented, consistent with the staleness gate for a widely-known classical pattern. Not escalated to year-by-year replication (reserved for gate-passing candidates per established practice).

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget.
