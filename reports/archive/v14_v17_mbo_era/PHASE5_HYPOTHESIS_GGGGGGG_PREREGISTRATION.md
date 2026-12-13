# Phase 5 Pre-Registration — Hypothesis GGGGGGG: TTTTTT's Same-Day Return, Jointly Conditioned on GEX-Amplifying AND High-VXN Regimes

**Status: FROZEN before the validation block is touched (RESEARCH_RULES.md 0.20).** Directly follows up on a
genuinely interesting, previously-disclosed-but-deliberately-deferred lead named in `reports/GEX_ORB_
CONTINUATION_FADE_EVIDENCE_GATHERING.md` ("A further, more targeted check... a genuine, disclosed near-miss
in the amplifying regime specifically (p=0.139)... named as a genuinely interesting, disclosed lead for a
future session with fresh budget"), now pursued with the owner's own fresh authorization and a genuinely
extended construction.

## 1. Motivation and novelty check

`GEX_ORB_CONTINUATION_FADE_EVIDENCE_GATHERING.md` found that TTTTTT's own already-known-null same-day
(open-to-close) return (unconditioned: mean +9.29pt, p=0.204, n=437) shows a real, non-trivial near-miss once
restricted to GEX's own amplifying (negative-gamma) regime specifically (n=250, mean=+16.87pt, p=0.139) —
disclosed explicitly as not yet worth a trial given the scarce budget at the time. **A free Discovery-phase
check this session extended this exact lead by ALSO restricting to VXN's own high (above-dev-median) regime**
— the intersection of both filters (n=191, mean=+23.31pt, p=0.0693) shows a materially stronger near-miss than
either filter alone, and all four individual dev years (2020/2021/2022/2023) are independently correctly
signed (positive), with no reversal in any year — a genuinely more encouraging, coherent picture than a single
filter alone provided. **Novelty confirmed**: no prior hypothesis combines GEX-regime AND VXN-regime as a
joint filter on TTTTTT's own signal — both filters have been used independently (RRRRRR's own regime
interaction with TTTTTT tested GEX alone; VXN has never been combined with TTTTTT at all).

## 2. Mechanism (RESEARCH_RULES.md 0.6)

Two independently-validated, non-redundant volatility-regime signals (RRRRRR/GEX: dealers short gamma
mechanically amplify directional moves via forced hedging flows; AAAAAAA/BBBBBBB/VXN: elevated options-implied
volatility predicts elevated realized range) both pointing the same way on the same day plausibly identifies a
genuinely higher-conviction session for TTTTTT's own already-validated informational edge (insider-flow-
implied accumulation/distribution) to express itself same-day, rather than only over its own full 10-day
horizon — a specific, mechanistic combination, not an arbitrary intersection of two unrelated filters. **Named
loser**: a trader treating every "go" day identically, missing that the same underlying informational edge is
measurably more likely to manifest same-day specifically when both dealer-hedging mechanics and options-
market-implied volatility independently point toward an active, amplifying regime.

## 3. Construction (frozen)

- **Base signal**: TTTTTT's own exact, unchanged "go" day definition — the 20-day rolling sum of net insider
  transaction count (`load_insider_signal`) exceeding its own trailing 252-day median (`ENTRY_MEDIAN_WINDOW`),
  reused verbatim (RESEARCH_RULES.md 0.11).
- **Filter 1**: GEX's own most recent reading strictly before day t is below RRRRRR's own dev-block-frozen
  median (the "amplifying"/negative-gamma regime).
- **Filter 2**: VXN's own most recent reading strictly before day t is at or above AAAAAAA's own dev-block-
  frozen median (the "high" regime).
- **Target**: `same_day_ret` = day t's own RTH close minus RTH open.
- **Predicted sign**: POSITIVE.
- **Test**: `block_bootstrap_mean` (block_size=1, matching this project's own established convention for this
  signal family).
- **Materiality floor**: 2.0pt (this project's own standard RTH-scale directional-trade floor).
- **Development block**: 2020-01-01 to 2023-12-31 (already examined during Discovery, disclosed above — the
  dev-block figure is not recomputed blind, but is reported fresh via the identical frozen construction for
  the formal record). **Validation block**: 2024-01-01 to 2024-12-31, genuinely blind — never computed for
  this exact joint construction before this trial.

## 4. Decision rule (frozen)

- **Gate 1 (dev)**: PASS iff mean ≥ 2.0pt (materiality) AND p < 0.05.
- **Gate 2 (validation, reached only if Gate 1 passes)**: PASS iff mean > 0 AND p < 0.05, reported for
  transparency regardless.
- **Overall SUPPORTED** iff both gates pass. No threshold, filter, or window may be adjusted after seeing any
  result (RESEARCH_RULES.md 0.7/0.20).

## 5. What this does and does not affect

Does not reopen or touch TTTTTT's own frozen ★ SUPPORTED ★ 10-day disposition, RRRRRR's own frozen ★
SUPPORTED ★ magnitude disposition, or AAAAAAA's/BBBBBBB's own frozen dispositions (RESEARCH_RULES.md 0.7/0.22 — a
genuinely new, additive joint-filter question). If SUPPORTED, this would identify a materially shorter
(same-day, ~6.5-hour) holding period than TTTTTT's own already-closed 10-day translation attempts — directly
relevant to this track's own standing scalp-execution search goal, though still not itself a scalp-speed
execution (that would be a distinct, later Stage 2 question per RESEARCH_RULES.md 0.2/0.25). Logged against the
205-trial MNQ variant budget (187 of 205 used before this trial).
