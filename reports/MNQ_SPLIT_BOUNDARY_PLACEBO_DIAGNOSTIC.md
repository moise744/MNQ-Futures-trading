# MNQ — Is the 2020-2022/2023-2025 Split Boundary Itself Diagnostic? — Placebo Diagnostic

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v20.0+)
**Status:** Methodology diagnostic (tests the research process, not the market). No variant budget consumed.
**Script:** `scripts/mnq_split_boundary_placebo_diagnostic.py`

## 1. Motivation

Directly pursues the v20.7 synthesis's own flagged open question: this program's recurring "real-looking development-block result, fades or flips in validation" pattern has now been observed across both the pure-OHLC cycle and the OHLC+MBO/options cycle, on structurally unrelated constructions — and even on the XAU/USD track's own very first test. Is this evidence of a genuine regime difference specifically at the 2020-2022/2023-2025 boundary this program has used throughout, or a more generic property of splitting a large, autocorrelated financial time series into two halves at all?

This directly extends the earlier `mnq_placebo_single_year_concentration_diagnostic.py` (RESEARCH_RULES.md v19.30), which tested a related but distinct question (single-*year* concentration within a pooled block) and found it was "substantially, though not entirely, a multiple-testing artifact." That diagnostic never tested the more fundamental two-block split itself — the one this program's entire two-gate methodology depends on.

## 2. Method

MNQ Phase A screen 1's own exact, unmodified construction (extreme-move z-score → reversal/continuation; dev p=0.0000 at all 3 horizons, validation p=0.49–0.82 — the flagship, most-documented instance of this pattern) is computed on the full 2020–2025 sample. Instead of the real chronological dev/validation boundary, five **genuinely distinct** economically-meaningless partitions split the same observations into two groups: ISO week parity, day-of-month parity, month parity, trading-day-index parity, and morning-vs-afternoon.

**A repeated construction bug caught and fixed**: the first attempt used ISO-week-parity at 5 different linear offsets, exactly reproducing the *same* bug the original v19.30 diagnostic caught and disclosed — `(week+offset) % 2` depends only on `offset % 2`, so all 5 "different" offsets collapsed to only 2 genuinely distinct groupings. Fixed by using five structurally different partition schemes instead (listed above), with no shared dependency.

## 3. Results

| Split | Group A significant | Group B significant | Asymmetry |
|---|---|---|---|
| **Real chronological (dev/validation)** | 3/3 | 0/3 | **3** |
| ISO week parity | 1/3 | 3/3 | 2 |
| Day-of-month parity | 1/3 | 2/3 | 1 |
| **Month parity** | **0/3** | **3/3** | **3** |
| Trading-day-index parity | 3/3 | 1/3 | 2 |
| Morning vs. afternoon | 1/3 | 3/3 | 2 |

## 4. Interpretation — correcting the script's own auto-generated conclusion

The script's own printed conclusion used a coarse rule (mean placebo asymmetry vs. real asymmetry) and reported the placebo mean (2.0) as "materially smaller" than the real split's asymmetry (3) — implying weak evidence the real boundary carries genuine information. **This is misleading and is corrected here.** The relevant comparison is not the mean but whether a meaningless split can reproduce the real result's own asymmetry level at all — and one clearly can: the **month-parity partition** (odd months vs. even months, a partition with no plausible market mechanism whatsoever) achieved the **exact same maximal asymmetry** as the real chronological split (0/3 significant in one group, 3/3 in the other).

**One of five genuinely distinct meaningless partitions (20%) matched the real split's own asymmetry exactly.** A 20% rate is not a rare, dismissible coincidence — it is a materially large fraction of a small sample of partitions. This directly weakens, rather than supports, any claim that the specific 2020-2022/2023-2025 boundary is uniquely diagnostic of a genuine regime shift. The honest reading: **the real chronological split's own strong asymmetry cannot currently be distinguished from what an arbitrary, economically meaningless split of this same data would also sometimes produce.**

## 5. What this does — and does not — imply for the project's own methodology

**This does not invalidate the two-gate dev/validation discipline** — quite the opposite. It reinforces exactly *why* the discipline exists: since even a meaningless partition regularly produces strong one-block-significant/other-block-not asymmetries on this kind of data, a single block's own apparent significance (development, in the real split) was never trustworthy on its own — which is precisely the two-gate standard's own founding premise (Part I §10). The diagnostic shows the failure mode is not specific to real candidates or to this particular chronological boundary; it is a structural property of testing correlated, autocorrelated 5-minute financial returns split into two large halves, regardless of how the halves are chosen.

**It does temper** the idea (raised as an open question in the v20.7 synthesis) that "2020-2022 was a genuinely different regime from 2023-2025" — that framing remains a reasonable hypothesis (Part VI), not evidence, and this diagnostic adds a further reason for skepticism beyond the earlier year-level placebo finding.

## 6. Session status

This closes the split-boundary open question flagged in the v20.7 synthesis, using the same honest, self-critical diagnostic standard this program applied to the single-year-concentration question in v19.30. No hypothesis about market behavior is being asserted; this is research-process calibration, exactly like its v19.30 predecessor.
