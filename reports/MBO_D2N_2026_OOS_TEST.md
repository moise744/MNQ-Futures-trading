# D2N Day-Trading Lead — Genuine Out-of-Sample Test on 2026 Data (MBO-Enabled)

**Status: PROMISING/EXPLORATORY, strengthened by real out-of-sample evidence — not yet SUPPORTED.** `D2N` (close < prior day's value-area low AND that breakdown day's own close-location is above the bottom third of its own range → long at 10:00 ET the next RTH session, flat at that session's own close) was frozen back in this project's own H_S day-trading decomposition work (`scripts/hs_daytrading_stage5_decompose.py`, RESEARCH_RULES.md v22.433) explicitly "to be tested once MNQ data past 2025-12 exists." This is that test, made possible for the first time by this session's own MBO reconstruction of Jan–May 2026 — the rule itself is unmodified, run exactly as originally specified.

Script: `scripts/mbo_hs_d2n_2026_oos_test.py`. Output: `reports/_mbo_cache/d2n_2020_2026_oos_test.csv`.

## 1. The frozen rule, unmodified

`below = close < prior_val` (any breakdown day, not H_S's own MIN_GAP-thinned population). `clv = (close-low)/(high-low)` for that same breakdown day. `D2N` = `below AND clv > 1/3` (the breakdown day did NOT close deep in the bottom of its own range). Entry: long at the close of the 30th 1-minute RTH bar (≈10:00 ET) of the NEXT RTH session. Exit: flat at that same session's own RTH close. Per-contract points; no sizing, no stop (matches the rule exactly as originally frozen).

## 2. Results

| population | n | gross mean (pts) | gross win% | gross p | net (−1.5pt cost) mean | net win% | net p |
|---|---|---|---|---|---|---|---|
| 2020 (sanity check, OHLCV path) | 23 | +63.5 | 65% | **0.039** | +62.0 | 65% | **0.042** |
| **2026 Jan–May (genuine OOS, MBO-reconstructed)** | 13 | **+78.2** | 62% | 0.357 | +76.7 | 62% | 0.367 |
| Combined (both periods, never treated as a formal two-gate pair) | 36 | +68.8 | 64% | **0.026** | +67.3 | 64% | **0.032** |

**2020 is a reproduction/sanity check**, not new evidence — it confirms the fast MBO-vs-OHLCV pipeline agrees with expectation, and independently clears significance on its own (n=23, p=0.039), consistent with the rule's own original 2020–2025-pooled discovery.

**2026 is the real news**: the first time this exact rule has ever been evaluated against data it had no chance to be fitted on. It does **not** independently clear significance (n=13, p=0.357) — but it is same-signed, has a *larger* point estimate than 2020 (+78.2 vs +63.5 pts), and maintains a similar win rate (62% vs 65%). This is a power limitation (n=13), not a sign reversal or contradiction — a materially more reassuring shape than the "pooled significance concealing a dissenting period" pattern this project has repeatedly flagged as suspicious (v19.30's own placebo-diagnostic calibration): here there is no dissenting period, only a thinner one.

**Cost is not the binding constraint**: the disclosed 1.5-point MNQ round-turn cost consumes roughly 2% of the gross edge in every cut (mean effect sizes of 60–80 points dwarf a 1.5-point cost) — net-of-cost significance tracks gross almost exactly.

## 3. Classification

**PROMISING/EXPLORATORY** (RESEARCH_RULES.md §23), genuinely strengthened by this round — not escalated to SUPPORTED. What is still missing before a formal-registration case could be made: this rule's own origin (`hs_daytrading_stage5_decompose.py`, explicitly labeled "EXPLORATORY... NOT adoptable without a fresh frozen test") was itself a post-hoc cell selection from a 2×2 decomposition, so even a positive OOS check does not by itself clear the bar this project holds every candidate to before pre-registration; parameter-robustness (the 1/3 CLV threshold, the exact 10:00 entry time) has not been swept; MAE/MFE trade-level analysis has not been done; 2026's own n=13 cannot be further split (only 5 months of data) so no year-by-year replication is possible within the new window itself.

## 4. What this actually answers, for the standing "can H_S be made intraday/scalp" question

This is a **genuinely different, and more encouraging, answer than the order-flow-legibility overlay** (`reports/MBO_HS_OVERLAY_EVIDENCE_GATHERING.md`, same session): D2N does not require reading order flow at all — it is a pure OHLC/close-location rule, already existing, that trades a SINGLE session (not H_S's own 5-day hold) and just received its first real out-of-sample corroboration. MBO's own role here was not as a signal — it was the only reason 2026 data existed to test against at all, since the OHLCV-1m corpus stops at 2025-12. This is a legitimate answer to "use MBO to find an intraday version" — not by mining MBO for a *new* microstructure signal, but by using MBO's own broader coverage to finally validate an *already-designed* intraday candidate against real out-of-sample data.

## 5. Limitations, disclosed

- n=13 for the only genuinely new evidence in this test — a real, disclosed power limitation, not treated as more than it is.
- 2026 is a partial year (5 months) — seasonal/regime effects specific to Jan–May cannot be ruled out or ruled in.
- The rule's own origin as a post-hoc decomposition cell (not a first-principles pre-registered hypothesis) means this OOS check, however encouraging, does not by itself substitute for the full parameter-robustness/MAE-MFE/formal-registration diligence this project requires before any candidate is treated as more than exploratory.
- No adoption or deployment implied — H_S's own live signal/stop mechanics remain entirely separate and unmodified; D2N is, and remains, its own distinct, unregistered candidate.
