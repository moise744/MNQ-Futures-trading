# MNQ: AAII Weekly Sentiment Survey — a Classic Contrarian Indicator, Tested Fresh

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.141)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. MNQ-OHLC ledger unaffected (2/60 used). Tested on independent merit — a genuinely fresh, well-known data source never yet applied to this program's own active track, not chosen for portfolio fit.

## 1. Construction

The AAII (American Association of Individual Investors) weekly sentiment survey (already owned, full 1987-2026 coverage), a classic retail-sentiment contrarian indicator never applied to MNQ before. `scripts/mnq_aaii_sentiment_contrarian_evidence_gathering.py`. Bull-Bear spread (Bullish% − Bearish%), top/bottom decile of the FULL 1987-2026 history defines an extreme reading (consistent with AAII's own well-known long-run calibration); MNQ's own forward 1/2/4-week return signed onto the NEGATIVE of the spread (contrarian: fade the crowd's own extreme reading). Conservative 1-week publish lag applied.

**Mechanism, named loser**: CONTRARIAN (retail sentiment as a "dumb money" proxy, extremes marking exhaustion) vs. MOMENTUM/INFORMATION (the crowd is reading genuine, still-unfolding information correctly), both tested equally. Staleness-gate expectation disclosed up front — a decades-old, widely-followed survey.

## 2. Result

| Block | 1w | 2w | 4w |
|---|---|---|---|
| Dev (n=51) | not sig. (contrarian) | not sig. (contrarian) | not sig. (contrarian) |
| Validation (n=29) | not sig. (contrarian) | not sig. (contrarian) | not sig. (contrarian) |

No cell approaches significance (best p=0.289) — but all 6 cells lean the same direction (contrarian), with magnitude increasing monotonically with horizon in both blocks (0.4-0.7% at 1 week, up to 1.5-1.9% at 4 weeks) — a sensible, internally consistent shape for a slow-building contrarian effect, though far too weak statistically to escalate.

## 3. Classification

**NULL** — consistent with the staleness gate for a decades-old, widely-followed retail-sentiment survey. The directional consistency across all 6 cells is noted honestly but not escalated (Part I §12's anti-fishing discipline — no significance to chase, and this doesn't meet the bar for a deliberate replication-check exception, unlike closer near-misses elsewhere in this program).

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget.
