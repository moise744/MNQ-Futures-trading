# MNQ — Swing-Break Order Flow: MAE/MFE Trade-Level Reconsideration

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v21.0)
**Status:** Owner-directed MAE/MFE reconsideration of an already-classified candidate. **Not a new hypothesis test, not a re-test of the original directional finding.** No variant budget consumed.
**Script:** `scripts/mnq_swing_break_order_flow_mae_mfe_reconsideration.py`

## 1. Why this candidate, and what this is

Per RESEARCH_RULES.md v21.0's own economic-materiality reframing (§6/§15): before any candidate is dismissed based on raw unconditional magnitude, its own trade-level MAE/MFE distribution should be computed at its *conditional* occurrences. This reconsiders `MNQ_OHLC_MBO_SWING_BREAK_ORDER_FLOW_EVIDENCE_GATHERING.md` (RESEARCH_RULES.md v20.2, MARGINAL) — chosen because it is the single most internally-robust MBO finding this session (zero sign flips across 18 within-2020 perturbation/split cells) and maps naturally onto the v21.0 conversion shape: MARKET STATE (a confirmed swing point exists) → EVENT (price breaks it) → MICROSTRUCTURE REACTION (order flow supports or fails to support the break).

**This does not alter v20.2's own result, classification, or its 2026-replication failure** — those stand exactly as originally reported. This asks a genuinely different question the original screen never asked: what does the actual trade-level shape (real MNQ point-value MAE/MFE on 1-minute bars, not the 5/10/15-minute log-return endpoints the original screen measured) look like at these events, split by the same order-flow-agreement tercile already computed there?

## 2. Method

For each 2020 swing-break event with valid order-flow agreement, a hypothetical position is entered in the **break's own direction** at the break bar's own close. Real point-value MAE and MFE are tracked over the following 15 one-minute bars (genuine intrabar high/low, not bar-close endpoints). Reported unconditionally and split into terciles of the same order-flow agreement metric from v20.2.

## 3. Results

### Unconditional (all 6,917 breaks, entering in the break's own direction)

| | MFE (pts) | MAE (pts) |
|---|---|---|
| Mean | 20.052 | 21.745 |
| Median | 12.750 | 13.500 |
| p75 | 25.500 | 26.500 |
| p90 | 44.750 | 49.500 |

MFE/MAE ratio (mean/mean): **0.922**

### By agreement tercile

| Tercile | n | MFE mean | MAE mean | MFE/MAE ratio | MFE≥2pts & MAE<1pt within 15min |
|---|---|---|---|---|---|
| Low agreement | 2,306 | 14.218 | 13.681 | **1.039** | 5.7% |
| Mid agreement | 2,305 | 19.811 | 21.674 | 0.914 | 3.6% |
| High agreement | 2,306 | 26.125 | 29.880 | 0.874 | 3.3% |

(The 2-point/1-point illustrative check is explicitly not a stop/target recommendation — per RESEARCH_RULES.md §6's own caution against treating illustrative numbers as thresholds — it is a single, disclosed, fixed cutoff used only to compare terciles against each other, chosen before seeing this specific breakdown.)

## 4. Interpretation

**The naive breakout-direction trade does not show a meaningfully favorable MAE/MFE profile in any tercile.** All three ratios sit close to 1.0 (0.87–1.04) — adverse and favorable excursion are roughly balanced, not skewed toward favorable. The best-performing tercile by this measure (low agreement, ratio 1.039) barely exceeds parity. High-agreement breaks show the *worst* ratio (0.874) despite the *largest* absolute point moves — consistent with v20.2's own original finding that high agreement predicts more reversal (worse follow-through in the break's own direction), now visible in genuine trade-level terms rather than only as a correlation coefficient.

This candidate also fires very frequently (6,917 times in a single year, roughly 27 times per RTH day) — a low-selectivity signal by RESEARCH_RULES.md §21's own standard, independent of its own MAE/MFE shape.

**Honest conclusion**: entering naively in the swing-break's own direction is not, on this evidence, a favorable scalp setup in any agreement regime — this MAE/MFE reconsideration does not surface a viable small-stop scalp for the *continuation* trade.

## 5. Follow-up: fade trade on high-agreement breaks

Directly motivated by the continuation-direction result above (high-agreement breaks showed the worst continuation-direction ratio) — computed immediately after seeing that result, **explicitly disclosed as a post-hoc observation, not a frozen a priori test** (RESEARCH_RULES.md §9/§12). Fading the break's own direction specifically when agreement is high (n=2,306):

| | MFE (pts) | MAE (pts) |
|---|---|---|
| Mean | 29.880 | 26.125 |
| Median | 18.750 | 16.500 |
| p75 | 37.750 | 31.500 |

MFE/MAE ratio (mean/mean): **1.144** — the most favorable ratio found anywhere in this reconsideration, modestly better than parity and better than any continuation-direction tercile. Illustrative check (MFE≥2pts & MAE<1pt within 15min): 5.4% of trades.

**This is not evidence of a scalp edge.** It is a directionally interesting observation surfaced by looking at the data a second way, disclosed honestly as exactly that — a candidate for a properly designed, independently frozen future test (its own pre-specified construction, dev/validation split, replication check), not a discovery in itself. Per RESEARCH_RULES.md §12, this must not be treated as a rescue of the original candidate or used to justify skipping the standard Discovery→Freeze→Confirm pipeline if pursued further.

## 6. Session status

This is the first MAE/MFE trade-level reconsideration performed under RESEARCH_RULES.md v21.0's own new standard. It produced an honest, informative negative result for the specific trade shape examined (naive continuation), while surfacing the fade-trade variant as the more promising next angle implied by the same data — exactly the kind of reconsideration the new framework calls for, without rescuing or altering the original candidate's own status.
