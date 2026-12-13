# MNQ — Order Flow at Swing-Structure Break (OHLC+MBO) — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v20.0+)
**Data layer:** `OHLC+MBO` (Part I §3)
**Status:** Discovery-phase screen. Not a formal pre-registered hypothesis; consumes no variant budget.
**Scripts:** `scripts/mnq_mbo_swing_break_order_flow_evidence_gathering.py` (2020 primary screen), `scripts/mnq_mbo_swing_break_order_flow_robustness_check.py` (within-2020 robustness), `scripts/mnq_mbo_2026_true_ohlc_extraction.py` (true-OHLC re-extraction from the 2026 MBO trade tape), `scripts/mnq_mbo_swing_break_order_flow_2026_replication.py` (second-period replication)
**Cache:** `reports/_mbo_cache/flow_2020.parquet` (reused), `reports/_mbo_cache/flow_2026_true_ohlc.parquet` (new — true intrabar OHLC, not the earlier close-only proxy)

## 1. Motivation

Independently motivated, not a rescue of the raw order-flow-imbalance null (`MNQ_OHLC_MBO_INTRADAY_ORDER_FLOW_IMBALANCE_EVIDENCE_GATHERING.md`, RESEARCH_RULES.md v20.1): that screen asked whether flow imbalance predicts direction *unconditionally*; this screen asks whether flow imbalance explains the *outcome* of an already-identified price-structure event — the swing-structure break originally tested in `MNQ_OHLC_PHASEB_SWING_STRUCTURE_BREAK_EVIDENCE_GATHERING.md` (RESEARCH_RULES.md v19.6–v19.8: MARGINAL after replication, reclaim/fade-leaning, concentrated in 2020). This is exactly the kind of OHLC+MBO combination Part I §3/§0's "be dynamic" instruction was written to enable, and follows Part II §II.2's own layering (mechanism first, entry-conditioning second).

**Mechanism / named loser (Part II §II.6):** a swing-structure break accompanied by genuine aggressive volume *in the break's own direction* could reflect real conviction — informed/momentum participants pushing through the level, with countertrend traders positioned for the old structure the losing side (continuation). A break on thin or opposing aggressor flow could instead reflect a stop-run/liquidity-grab through a temporarily thin book, reverting once absorbed, with breakout-chasers the losing side (reclaim/fade). Both tested, neither assumed.

## 2. Construction

- Swing-structure break detection identical to the original Phase B screen (`build_signal`, fractal K=3 confirmed swing points, reused unchanged).
- **Order-flow agreement** = aggressor buy/sell imbalance in a synchronous rolling window *ending at* the break bar itself (not shifted — the break bar's own accompanying flow is fully known once that bar's close is observed), signed onto the break's own direction. Positive = aggressive flow backs the break; negative = flow opposes or is absent.
- Forward return signed onto break direction (from the original Phase B construction), correlated against agreement via block-bootstrap correlation.

## 3. Data-coverage limitation (disclosed)

MBO covers only 2020 (full year) and Jan–May 2026. Real intrabar high/low (needed for the fractal swing detector to mean what it did in the original OHLC-only screen) requires true OHLC, not just last-traded price. The MNQ OHLCV corpus supplies this for 2020 but not 2026; 2026's true OHLC was therefore separately re-extracted directly from the MBO trade tape (open = first trade, high = max trade, low = min trade, close = last trade, per minute) — a proper reconstruction, not the earlier close-only proxy used in the raw-OFI screen. This is a single, disjoint two-period check (2020 full year vs. 2026 five months), not a matched two-gate dev/validation split.

## 4. Results

### 4.1 — 2020 primary screen (n=6,917 breaks)

| Horizon | r | Direction | p |
|---|---|---|---|
| 5m | -0.0207 | reversal | 0.1747 |
| 10m | -0.0211 | reversal | 0.0647 |
| 15m | -0.0387 | reversal | **0.0007** |

Secondary median-split (weak vs. strong agreement) confirms directionally at every horizon, with the gap between groups widening at longer horizons (15m: -0.000041 weak vs. -0.000230 strong).

**Notably, the sign is the opposite of the pre-registered mechanism**: supporting flow predicts *more reversal*, not more continuation. A plausible alternative account (not tested here, offered as a reasonable hypothesis): aggressive volume climaxing exactly at a break may mark exhaustion/a liquidity-grab rather than sustained informed continuation — closer to a "climax volume" reversal pattern than a momentum-confirmation one.

### 4.2 — Within-2020 robustness (Part I §11)

**OFI-window perturbation** (1/3/5-minute): sign never flips across any of 9 cells (3 windows × 3 horizons) — all lean reversal. 15m significant at all three windows (p=0.026, 0.0007, 0.0013); 5-minute window reaches significance at all three horizons.

**Half-year split** (H1 Jan–Jun vs. H2 Jul–Dec 2020, not a substitute for a genuine multi-year split — the only within-2020 check this dataset allows): both halves lean reversal at all 3 horizons (6/6, no sign flip). H1 significant at 15m (p=0.0060); H2 significant at 5m (p=0.0147). No cell in either half flips sign, though the specific horizon that reaches significance differs between halves.

**Read as of this point**: unusually clean internal consistency (18 of 18 tested cells lean the same direction) for this session — stronger than most MARGINAL/PROMISING candidates found under the OHLC-only cycle. Still confined to a single calendar year, which this session has repeatedly found insufficient on its own (§4.3).

### 4.3 — 2026 replication (n=2,721 breaks, true-OHLC reconstruction) — DOES NOT CONFIRM

| Horizon | r | Direction | p |
|---|---|---|---|
| 5m | +0.0028 | **continuation (sign flip)** | 0.8620 |
| 10m | -0.0121 | reversal | 0.6453 |
| 15m | -0.0076 | reversal | 0.7687 |

The 5-minute horizon **flips sign entirely**. The 10m/15m horizons stay reversal-leaning but are far from significant — critically, the 15m horizon (p=0.0007 in 2020, the strongest and most robust result of the whole screen) lands at p=0.7687 here, an order of magnitude weaker with a point estimate roughly one-fifth the 2020 magnitude.

## 5. Interpretation

This is the same shape this session has now encountered many times: a result that is genuinely, cleanly robust *within* 2020 (surviving both a parameter perturbation and a within-year split, with zero sign flips across 18 cells) still fails to generalize to the only other available period. The 2020 result cannot currently be distinguished from a period-specific effect, consistent with 2020's own repeated implication elsewhere this session as a possibly-unusual regime (COVID crash/recovery), and with the placebo diagnostic's own calibration that a single period's own internal consistency is not, by itself, strong freestanding evidence.

**Classification: MARGINAL.** A real, internally well-corroborated 2020 effect that does not survive the one cross-period check available. Not escalated further this session — a genuine third period would require either new MBO data collection (outside this session's control) or accepting the current state as the honest answer. Not evidence that order flow at structural breaks never matters — only that this specific construction, on the only two periods currently available, does not clear the bar.

## 6. Process notes

Extending the 2026 block's own price series from a close-only last-trade proxy (used in the earlier raw-OFI screen) to a proper true-OHLC reconstruction (open/high/low/close from the trade tape, ~69 minutes of extraction for 129 files) was necessary and worthwhile: it is what let this replication check happen on genuinely comparable footing to the 2020 screen (real intrabar highs/lows for swing detection in both blocks), rather than being blocked or forced into a lower-quality approximation.
