# XAU/USD: Gold Futures Commercial (Producer/Merchant) COT Positioning — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.170)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. XAU/USD-OHLC ledger unaffected (1/60 used).

## 1. Motivation

The classic commodity-COT "smart money" hedger indicator, genuinely distinct in mechanism from the just-tested Managed Money screen (v22.169, NULL) even though drawn from the same weekly report. Never separately tested on gold under either the archived or the current program.

**Mechanism, named loser, both tested equally**: INFORMED-HEDGER (Commercials — miners, refiners, bullion banks hedging physical exposure — are widely regarded as the most fundamentally-informed commodity-market participants; extreme commercial SHORT positioning is the classic "hedgers selling into strength" contrarian-bearish signal in COT lore, with the momentum-chasing Managed Money crowd the structurally losing counterparty) vs. MECHANICAL-MIRROR (Commercial and Managed Money positions are substantially mirror images of each other by open-interest arithmetic, so this could simply restate the already-NULL Managed Money result under a relabeled sign). Both disclosed up front; the mirror correlation is reported explicitly rather than assumed.

## 2. Construction

`scripts/build_gold_cot_commercial_dataset_2019_2025.py` (extends the existing 2010-2018 Commercial file through 2025 from the already-downloaded raw CFTC archives, no new data acquisition), `scripts/xauusd_gold_commercial_cot_evidence_gathering.py` (reuses v22.169's own publish-lag/panel pattern verbatim, only the COT category differs).

## 3. Result

| Block | n | r | p | Lean |
|---|---|---|---|---|
| Development (2020-2022) | 156 | +0.0460 | 0.5684 | Continuation (contradicts informed-hedger account) |
| Validation (2023-2025) | 155 | −0.0912 | 0.2593 | Informed-hedger (extreme short → weakness) |

**Sign flips between blocks** — a genuine inconsistency (not the suspicious dev-insignificant/validation-significant same-sign asymmetry Part I §10 flags for escalation, since neither block is significant and the signs disagree). Neither approaches significance.

**Disclosure**: Commercial z-score vs. Managed Money z-score correlation over the full 2010-2025 history: r = −0.6641 — confirms substantial (not perfect) mirroring, as expected by open-interest arithmetic, but the two categories are not simply redundant restatements of each other.

## 4. Classification

**NULL.** No stable, replicated relationship in either direction. Closes out both major disaggregated-COT participant categories for gold (Managed Money v22.169, Commercial this screen) as direct XAU/USD predictors at the weekly-positioning-change frequency tested.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
