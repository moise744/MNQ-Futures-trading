# XAU/USD — Extreme-Move Reversal Across Sessions — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v20.0+)
**Track:** XAU/USD — fifth Discovery-phase screen, first Phase C (time/session) construction.
**Data layer:** pure OHLC (Part I §3)
**Status:** Discovery-phase screen. Not a formal pre-registered hypothesis; consumes no variant budget (XAU/USD-OHLC ledger, 0/60 used).
**Script:** `scripts/xauusd_phaseC_session_comparison_evidence_gathering.py`

## 1. Motivation

Per Part I §19's own explicit instruction ("investigate the Asian, London, New York... sessions... do not assume any one session is best without testing it"), this applies the track's own first screen's *identical, unmodified* construction (extreme-move z-score reversal/continuation, MARGINAL on the New York session) to the Tokyo (Asian) and London sessions, to test whether that result is NY-specific or a more general property of XAU/USD's own price behavior. Genuinely distinct question from screens 1–4 (which varied construction on a fixed session): here construction is held fixed and session varies.

## 2. Construction

Identical to the track's first screen (`build_signal`, `run_block`, reused verbatim) — only the session filter changes. Same dev 2020–2022 / validation 2023–2025 split, applied independently within each session.

## 3. Results

| Session | Block | Horizon | n | r | Direction | p |
|---|---|---|---|---|---|---|
| Tokyo | Dev | 5m/10m/15m | 5,936 | -0.011/-0.005/-0.003 | reversal | 0.37/0.71/0.78 |
| Tokyo | Val | 5m/10m/15m | 5,982 | -0.006/-0.022/-0.019 | reversal | 0.60/0.058/0.075 |
| London | Dev | 5m/10m/15m | 11,084 | -0.021/-0.017/-0.018 | reversal | **0.028**/0.079/0.091 |
| London | Val | 5m/10m/15m | 11,122 | -0.004/-0.005/-0.003 | reversal | 0.68/0.56/0.79 |
| New York | Dev | 5m/10m/15m | 20,244 | -0.042/-0.032/-0.028 | reversal | **0.0000**/**0.0000**/**0.0000** |
| New York | Val | 5m/10m/15m | 20,304 | -0.001/-0.001/-0.005 | reversal | 0.95/0.84/0.50 |

(New York reproduces screen 1's own result exactly, confirmed as a consistency check on identical construction and data.)

## 4. Interpretation

**Every one of the 18 tested cells (3 sessions × 2 blocks × 3 horizons) leans reversal — zero sign flips anywhere.** Individually, only New York's development block clears significance decisively (all 3 horizons, p=0.0000), and London's development block clears it narrowly at 5m (p=0.028) with near-misses at 10m/15m. Tokyo never individually reaches significance (closest: validation 10m, p=0.058). Every validation block, across all three sessions, fades to non-significance — the same "development real, validation fades" shape documented throughout this program, now replicated across three independent session windows.

**The cross-session sign-consistency is itself a genuinely notable secondary finding, reported with the same caution this program has applied to similar sign-consistency checks on MNQ** (e.g., the swing-structure and Monday-effect candidates' own 6/6-year sign-consistency checks): under a naive independent-coin-flip null, 18/18 same-signed cells would occur with probability ≈2×0.5¹⁸≈0.0000076 — but this is presented as a rough, informal indicator, not a rigorous test, since the 18 cells are far from independent (horizons within the same session/block are highly correlated with each other, and the three sessions themselves overlap partially in the underlying calendar days). The honest reading: XAU/USD's own extreme-5-minute-move-reversal tendency appears directionally consistent across every session and period tested, even though only two of six session/block combinations individually clear formal significance, and none clear a genuine two-gate (both dev and validation significant) standard in any single session.

**Classification: MARGINAL** for each session individually, unchanged from the original NY-only result — no session passes the full two-gate standard. The cross-session sign-consistency does not on its own justify escalation to PROMISING/EXPLORATORY per this program's own conservative precedent (a formal two-gate pass, later confirmed by replication, is the established bar), but is flagged as the most consistent directional signal found on the XAU/USD track so far, worth a dedicated future test if pursued (e.g., a pooled cross-session model, with its own multiple-testing accounting).

## 5. Session status

**Five Discovery-phase screens now run on the XAU/USD track**: 4 MARGINAL (extreme-move reversal ×1 base + this session-comparison follow-up, streak persistence, rejection candle), 1 NULL (range compression, post data-quality fix). This is the first screen using more than one session and the first to surface a directionally consistent (if not individually significant) pattern spanning the track's entire tested session space.
