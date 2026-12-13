# FX Macro Nowcasting Program — Phase A/B Discovery, Session 8: NFCI vs. USD/JPY

**RESEARCH_RULES.md Part I. Discovery-phase work only — no hypothesis pre-registered, no formal test run, not logged
against any variant budget.** Addresses the last genuinely untouched candidate from Session 7's own USD-side
audit: the Chicago Fed's National Financial Conditions Index (NFCI), a weekly, already-owned composite of
~105 financial-market indicators.

## Provenance check — not a reopening of the archived MNQ result

The archived pre-pivot document's own Hypothesis LLLLLLL (v17.469) already tested NFCI's week-over-week change
against **MNQ's** own forward RTH range and found it **NOT SUPPORTED** (a strong dev-block pass that largely
faded on validation). Testing NFCI against an FX pair is explicitly **not a reopening** of that closed result
(RESEARCH_RULES.md Part II §13: "starting research on a new instrument... is never itself a reopening of anything
closed under a prior one") — a different instrument, a different target (FX return, not equity-index range),
genuinely fresh Discovery-phase territory.

## Mechanism, with a named loser (Part II §II.6)

NFCI rising (financial conditions tightening) signals broad risk-off pressure. JPY-funded carry trades are
structurally the position most exposed to this regime — when conditions tighten, carry traders (the "loser,"
forced/liquidating) unwind JPY-funded positions, buying back JPY and pushing USD/JPY down. Predicted sign:
**negative** (NFCI up → USD/JPY down).

## Construction

`scripts/usdjpy_nfci_regime_nowcast_evidence_gathering.py`. NFCI's week-over-week change, correlated
(`block_bootstrap_correlation`) against USD/JPY's forward close-to-close log return at 1/5/10-trading-day
horizons, from the first trading day at or after each observation's own publish date. **Publication lag
verified via search, not assumed**: NFCI releases every Wednesday at 8:30am ET, covering data through the
prior Friday — a genuine, fixed **5-day lag**. Dev block 2008-01 to 2021-12 (n=731 weekly obs); validation
2022-01 to 2024-12 (n=156).

**One disclosed limitation**: FRED's own NFCI series is the *revised* series, not a point-in-time vintage
(unlike EUR's own ifo vintage matrix, Session 6) — confirmed via search that the most recent 2-3 weekly
readings can be revised after first publication. This test uses information that may not exactly match what
was originally published in real time — a modest, disclosed no-lookahead caveat, not corrected here.

## Result — a genuine dev-pass, decisive validation-reversal (not a fade)

| Block | Horizon | n | r | Sign | p |
|---|---|---|---|---|---|
| Dev (2008-2021) | 1d | 731 | -0.0666 | correct | 0.132 |
| Dev (2008-2021) | 5d | 731 | -0.0607 | correct | 0.160 |
| **Dev (2008-2021)** | **10d** | **731** | **-0.1615** | **correct** | **0.0068** |
| Val (2022-2024) | 1d | 156 | +0.0876 | **wrong** | 0.266 |
| Val (2022-2024) | 5d | 156 | +0.1405 | **wrong** | 0.114 |
| Val (2022-2024) | 10d | 156 | +0.1004 | **wrong** | 0.414 |

**The dev block's own 10-day result is a genuinely decisive pass** — correctly signed, significant (p=0.0068),
on a large sample (n=731). **But every validation-block horizon reverses sign entirely** (not merely fading
toward zero, as the archived MNQ result did) — a clean, unambiguous Gate 2 failure by this project's own
two-gate standard (dev pass alone is never sufficient; RESEARCH_RULES.md Part II).

## Honest interpretation — a real, disclosed cross-instrument consistency finding

**This independently echoes the exact same instability already documented for NFCI's own archived MNQ result**
(Hypothesis LLLLLLL, dev pass / validation fade, with the disclosed-but-undecided explanation that "2020-2023
spans two genuinely extreme financial-conditions episodes... 2024 offered comparatively less signal"). Finding
the same underlying pattern — strong pre-2022 relationship, unstable or reversed 2022-2024 relationship —
independently on a *second, unrelated instrument* (USD/JPY here, vs. MNQ's own RTH range there) is itself
informative: it strengthens the case that **NFCI's own predictive relationship is genuinely regime-dependent
across recent history**, not an instrument-specific artifact of either test. A plausible, undecided explanation
specific to this FX context: 2022-2024 was dominated by a globally synchronized, telegraphed central-bank
hiking cycle — tightening financial conditions in that period may have been anticipated and priced well before
NFCI's own weekly reading confirmed it, unlike the more surprise-driven stress episodes (2008 GFC, 2011 Euro
crisis, 2020 COVID) that dominate the dev window. **Not tested further here** — this is a hypothesis about
*why*, not a claim, and testing it would require a fresh, independently-motivated construction (e.g., a
regime-conditional split on realized vs. anticipated tightening), not attempted in this same pass (Part II
§15). **NFCI vs. USD/JPY, this specific construction, is now closed** — not escalated to a formal hypothesis
given the validation block's own decisive reversal.

## Next steps

- NFCI is now the fourth candidate this program has tested to closure this session (alongside CAD, GBP, and
  CHF's own deferred status) — all four honest nulls or reversals, none escalated.
- The regime-conditional idea named above (anticipated vs. surprise tightening) is a genuinely distinct future
  candidate for NFCI specifically, not pursued reflexively here.
- With every genuinely untouched USD-side candidate from Session 7 now tested, and CAD/GBP/CHF/JPY/EUR each
  carrying at least one closed or deferred result, the program's own most productive next direction is likely
  either (a) a first cross-sectional "daily economic map" synthesis (Part I §6) across everything found so
  far, honestly documenting that no single candidate has yet cleared the bar for a formal hypothesis, or (b)
  genuinely new currencies/mechanisms not yet touched (e.g. AUD's own still-unverified Pilbara Ports lead from
  Session 1, or additional EUR member states beyond Germany).
