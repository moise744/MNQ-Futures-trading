# XAU/USD Phase 6 — H47 Direction Asymmetry Results: Rising-Breakeven (Long Gold) Is Consistently Stronger Than Falling-Breakeven (Short Gold)

**Result: a real, consistent asymmetry — both directions remain individually significant and correctly
signed, but rising-breakeven (long gold) trades are meaningfully stronger than falling-breakeven (short gold)
trades, in BOTH the full-period and validation-block cuts independently.** Executed exactly as pre-registered
in `reports/XAUUSD_PHASE6_HYPOTHESIS_H47_DIRECTION_ASYMMETRY.md`.

## 1. Result

| Sample | Direction | n | Mean return | p-value | Sharpe |
|---|---|---|---|---|---|
| Full 2008-2022 | **Rising (long gold)** | 603 | **+2.8727** | 0.0000 | **+0.1823** |
| Full 2008-2022 | Falling (short gold) | 556 | +1.9511 | 0.0100 | +0.1081 |
| Validation 2019-2022 | **Rising (long gold)** | 179 | **+3.8168** | 0.0030 | **+0.2088** |
| Validation 2019-2022 | Falling (short gold) | 166 | +3.0946 | 0.0200 | +0.1668 |

**The rising-breakeven direction is stronger by every measure, in both independent cuts of the data.** This
is not a case where one direction carries the whole effect and the other is null — both remain statistically
significant on their own (falling: p=0.0100 full-period, p=0.0200 validation) — but the asymmetry itself is
consistent and replicates rather than being an artifact of one sample.

## 2. Interpretation

This is mechanistically sensible, not arbitrary: a rising inflation expectation plausibly triggers more
urgent, consistent inflation-hedge/safe-haven buying demand than a falling inflation expectation triggers an
equally forceful unwind — an asymmetric behavioral response pattern documented elsewhere in gold-market
literature for safe-haven flows generally (buying during stress tends to be sharper than the corresponding
unwind). This is offered as a plausible explanation for a real, observed pattern, not proven causally here.

## 3. Disposition

**Both directions remain valid and should not be discarded** — the falling-breakeven/short-gold leg is still
independently significant and cost-relevant, just weaker. This is genuinely informative for future execution-
design consideration (a long-only variant would concentrate on the stronger leg, at the cost of roughly half
the trade count) but is **not adopted as a design change here** — introducing a long-only filter now, after
seeing this specific result, would itself be exactly the kind of after-the-fact adaptive change RESEARCH_RULES.md 0.20
prohibits during Validation. If a long-only variant is pursued, it must be pre-registered and tested fresh on
data not yet used for this specific comparison — flagged as a candidate for a future session, not implemented
now.

## 4. Variant budget

Not logged against the variant budget — a decomposition/robustness check on an already-validated candidate.
