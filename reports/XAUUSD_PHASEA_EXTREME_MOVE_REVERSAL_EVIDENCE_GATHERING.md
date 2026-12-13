# XAU/USD — Extreme-Move Reversal vs. Continuation — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v20.0+)
**Track:** XAU/USD — this track's own **first Discovery-phase screen under the current active program**.
**Data layer:** pure OHLC (Part I §3) — no volume (this feed's own volume column is genuinely zero for this vendor, verified, not usable as a tick-volume proxy).
**Status:** Discovery-phase screen. Not a formal pre-registered hypothesis; consumes no variant budget (XAU/USD-OHLC ledger, 0/60 used).
**Script:** `scripts/xauusd_phaseA_extreme_move_reversal_evidence_gathering.py`

## 1. Motivation

Per Part I §25's own independent XAU/USD research order ("short-term momentum and reversal" first) and Part I §2's explicit independence requirement (XAU/USD must not inherit MNQ's own parameters or assumptions), this mirrors the *shape* of MNQ's own first Phase A screen (extreme-move z-score → reversal/continuation, RESEARCH_RULES.md v19.1) but is constructed, parameterized, and tested entirely fresh on XAU/USD's own data — nothing assumed to transfer (Part II §II.11).

**Not a resumption of the archived, frozen FX/gold macro-causal-model track** (pre-v18/v18, ledger 65/65 used) — only already-verified data infrastructure (`engine/xauusd_corpus.py`, `engine/features/xauusd_sessions.py`) is reused (Part II §II.8), not any hypothesis or result from that ledger.

**Mechanism / named loser (Part II §II.6):** the same two competing stories tested on every extreme-move screen this program has run — reversal (overextension/exhaustion, late momentum-chasers the losing side) vs. continuation (informed flow persisting, contrarian fade-traders the losing side). Neither assumed.

## 2. Construction

- XAU/USD 1-minute Dukascopy corpus (bid-close OHLC, real spread column), resampled to 5-minute bars, restricted to the **New York session** (`session_label`, reused — the most directly comparable window to MNQ's own RTH framing; Asian/London/overlap sessions are natural follow-ups, not run here).
- 5-minute log return, z-scored against a trailing **2,000-bar rolling window** of the same return series (a deliberate, disclosed adaptation for a near-continuous-session instrument — avoids the day-boundary ambiguity a calendar-day measure would introduce for gold, unlike MNQ's single daily RTH session).
- Top/bottom decile = "extreme move." Forward 5/10/15-minute return (1/2/3 bars on the 5-minute series).
- Same dev 2020–2022 / validation 2023–2025 split as MNQ's own convention throughout.

**A construction bug caught and fixed before reporting**: the first run shifted forward returns by 5/10/15 *bars* on the already-5-minute series (yielding 25/50/75-minute horizons, not the intended 5/10/15-minute ones). Caught by noticing the print label didn't match the docstring's own stated intent; fixed by shifting 1/2/3 bars instead. Not escalated or silently corrected — disclosed here per this project's own standing practice of catching and reporting construction bugs before results are trusted.

## 3. Results

| Block | Horizon | n | r | Direction | p |
|---|---|---|---|---|---|
| Dev (2020–2022) | 5m | 20,244 | -0.0417 | reversal | 0.0000 |
| Dev | 10m | 20,244 | -0.0319 | reversal | 0.0000 |
| Dev | 15m | 20,244 | -0.0276 | reversal | 0.0000 |
| Validation (2023–2025) | 5m | 20,304 | -0.0005 | reversal | 0.9480 |
| Validation | 10m | 20,304 | -0.0010 | reversal | 0.8400 |
| Validation | 15m | 20,304 | -0.0047 | reversal | 0.5007 |

## 4. Interpretation

**Development is decisively significant and reversal-leaning at all three horizons** (p=0.0000, n=20,244 — a large, well-powered sample). **Validation stays correctly signed at every horizon but fades to essentially zero** (mean signed return ≈ 0.000000 at 5m; p ranges 0.50–0.95) — a genuine fade, not a sign reversal.

This is a striking, close parallel to MNQ's own very first Phase A screen (v19.1): the same construction shape (extreme-move z-score → reversal), the same result pattern (decisive development significance, complete validation fade with the correct sign preserved), on a structurally unrelated instrument and independent dataset. Per Part I §22, this is *not* treated as cross-market confirmation of anything — XAU/USD's own result stands entirely on its own evidence — but it is a genuinely interesting parallel for the research record: this program's own recurring "real development effect, fades in validation" shape now appears on the very first test of a second, independent instrument, under a materially different session/volatility-window construction.

**Classification: MARGINAL** — real development-block evidence, insufficient for SUPPORTED once validation is honestly checked, exactly matching Part I §10's own two-gate discipline. Not escalated or re-run with a different construction this session.

## 5. Session status

This is the XAU/USD track's first Discovery-phase result under the current active program (v20.0+). Natural next steps, not run this session: the same construction on other sessions (Asian, London, overlap) per Part I §19; a year-by-year replication check (per this program's own now-standard practice) if this candidate is revisited; genuinely distinct Phase A constructions (streak persistence, candle geometry, range compression) per Part I §25's own XAU/USD research order.
