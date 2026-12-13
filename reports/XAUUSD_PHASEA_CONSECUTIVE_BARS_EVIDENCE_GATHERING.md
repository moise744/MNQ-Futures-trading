# XAU/USD — Consecutive Same-Direction Bars — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v20.0+)
**Track:** XAU/USD — second Discovery-phase screen under the current active program.
**Data layer:** pure OHLC (Part I §3)
**Status:** Discovery-phase screen. Not a formal pre-registered hypothesis; consumes no variant budget (XAU/USD-OHLC ledger, 0/60 used).
**Script:** `scripts/xauusd_phaseA_consecutive_bars_evidence_gathering.py`

## 1. Motivation

Owner-authorized continuation of the XAU/USD track (explicit confirmation via AskUserQuestion, same session as the earlier v20.8 self-correction). Genuinely distinct construction from the track's first screen (extreme-move *magnitude* z-score, MARGINAL): consecutive same-direction bar *persistence count*, mirroring the shape of MNQ's own second Phase A screen (v19.2) but built and parameterized fresh on XAU/USD's own data — nothing assumed to transfer (Part I §2/§25).

**Mechanism / named loser (Part II §II.6):** the same two competing mechanisms tested on every streak screen this program has run — momentum persistence (genuine order-flow imbalance, underreacted to by slower participants) vs. short-term exhaustion (forced/urgent flow running out of counterparties, late momentum-chasers the losing side on reversal). Neither assumed.

## 2. Construction

Same New York-session 5-minute bars established in the track's first screen (a stated, disclosed convention, not re-derived). Consecutive same-direction 5-minute bar count (streak lengths 3/4/5 — 15/20/25 minutes of wall-clock persistence, a disclosed, independently-chosen unit from MNQ's own 1-minute-bar convention). Forward 5/10/15-minute return signed onto the streak's own direction. Same dev 2020–2022 / validation 2023–2025 split.

## 3. Results

| Block | Streak | Horizon | n | mean signed ret | Direction | p |
|---|---|---|---|---|---|---|
| Dev | 3 | 5m | 9,929 | -0.000021 | reversal | 0.0227 |
| Dev | 3 | 10m | 9,929 | -0.000033 | reversal | 0.0053 |
| Dev | 3 | 15m | 9,929 | -0.000024 | reversal | 0.0953 |
| Dev | 4 | 5m | 4,708 | -0.000049 | reversal | 0.0000 |
| Dev | 4 | 10m | 4,708 | -0.000042 | reversal | 0.0213 |
| Dev | 4 | 15m | 4,708 | -0.000052 | reversal | 0.0127 |
| Dev | 5 | all | 2,160 | — | reversal (weak) | 0.13–0.45 |
| Val | 3 | all | 10,152 | ~0 | continuation (weak) | 0.36–0.79 |
| Val | 4 | all | 4,919 | ~0 | mixed | 0.76–0.94 |
| Val | 5 | all | 2,351 | — | reversal (weak) | 0.35–0.37 |

## 4. Interpretation

**Development is decisively reversal-leaning and significant at streak lengths 3 and 4** across most horizons (streak-4 significant at all 3 horizons, including p=0.0000 at 5m). Streak-5 shows the same directional lean but doesn't reach significance (smaller sample). **Validation is genuinely patternless** — zero cells significant anywhere, with the sign flipping between reversal- and continuation-leaning depending on streak length (streak-3 flips to weak continuation; streak-4 is essentially zero/mixed; streak-5 stays weakly reversal-leaning).

This is a close parallel to MNQ's own second Phase A screen (v19.2), which showed the identical shape: real, significant development-block reversal-leaning at streak lengths 3–4, and a validation block that is not merely non-significant but genuinely patternless (sign-inconsistent across streak lengths), a materially weaker validation than even a clean fade would be. As with the track's first screen, this is *not* treated as cross-market confirmation (Part I §22) — XAU/USD's own result stands on its own evidence — but it adds a second data point to this program's own recurring cross-instrument pattern record.

**Classification: MARGINAL**, at the weaker end (patternless validation, not merely a fade). Not escalated or re-run with different streak lengths this session.

## 5. Session status

**Two Discovery-phase screens now run on the XAU/USD track**, both MARGINAL, both showing the same "real development effect, no validation confirmation" shape already extensively documented on MNQ. Natural next steps: a genuinely distinct Phase A construction (candle geometry, range compression) or other sessions (Asian, London, overlap) per Part I §19/§25.
