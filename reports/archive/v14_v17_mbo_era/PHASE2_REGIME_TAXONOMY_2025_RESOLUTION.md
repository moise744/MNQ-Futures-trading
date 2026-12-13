# Resolution of the `regime_taxonomy_gap` Open Item — 2025 Regime Research

**Status: APPROVED WITH AMENDMENTS by the owner and APPLIED to RESEARCH_RULES.md §0.8 as v15.3.** Editing RESEARCH_RULES.md's
regime language is a framework-document change; per this project's established practice (the Phase 1
synthesis's 12 proposed edits were presented and explicitly approved/amended by the owner before being
applied — see RESEARCH_RULES.md's REVISION LOG v15.2), this report's §4 proposal was presented rather than applied
unilaterally, and the owner approved it with three amendments, all applied exactly as directed:

1. **Renamed** "2025 Q1–Q2 tariff-policy shock" → **"2025 March–April tariff-policy shock episode"**, since
   the documented structural-break dates concentrate specifically in that window, not more broadly across Q1–Q2.
2. **Softened the causal wording**: "fully accounts for" → **"provides a coherent macro explanation consistent
   with"** — the external macro account is a plausible explanation, not a causal mechanism established by
   this project's own research.
3. **Preserved and sharpened the descriptive-only restriction**: the applied RESEARCH_RULES.md text explicitly states
   the label must never be used as a predictive feature, a strategy-selection input, or a validation shortcut,
   and does not change the one-shot-holdout discipline in any way.

See RESEARCH_RULES.md's REVISION LOG, v15.3, for the owner-approval record. §2 and §4 below are updated to match the
applied wording; §1 and §3 are left as originally written (restating the problem and its scope, not affected
by the amendments).

## 1. The open item, restated

Flagged since Phase 2 (`reports/PHASE2_FFD_CORWINSCHULTZ_REGIME.md` §3, `config/project_config.yaml`'s
`regime_taxonomy_gap`): a CUSUM+rolling-ADF structural-break check found that RESEARCH_RULES.md §0.8's four named
regime windows (COVID crash, 2021 trend, 2022 bear/rate-hiking, 2023-24 recovery) do not cover 2025 at all,
and that 2025 (specifically Q1 2025) contains a real, statistically notable instability episode — 6 of the
corpus's top-15 most-explosive rolling-ADF dates fall in March–April 2025.

**Why this is being picked up now, and why it does not violate the holdout discipline**: this uses only
already-completed Phase 2 structural-break output (a corpus-wide data-integrity/regime-characterization audit,
not a strategy-selection exercise) plus externally-verified macro history — it does not use 2025's OHLCV data
to select, tune, or evaluate any trading mechanism, so it does not touch RESEARCH_RULES.md §0.8's one-shot holdout in
the sense that discipline is meant to protect. This is a documentation/labeling task, not a Phase 5-10
research act.

## 2. What was found — verified via WebSearch against contemporaneous news reporting, not asserted from memory

The exact dates the Phase 2 diagnostic flagged as most locally explosive (2025-03-10, 2025-03-11, 2025-03-13,
2025-04-04, 2025-04-06, 2025-04-08) all fall within a single, well-documented, continuous macro episode:

- **March 3–4, 2025**: the Trump administration raised tariffs on Chinese imports (10%→20%) and imposed 25%
  tariffs on Canada and Mexico.
- **March 10, 2025**: the Nasdaq Composite fell 4% intraday — its biggest one-day loss since September 2022 —
  on tariff-driven recession fears, after President Trump declined to rule out a recession.
- **April 2, 2025** ("Liberation Day"): a much larger reciprocal-tariff package was announced (10% minimum on
  all imports, 34% on Chinese imports).
- **April 3–4, 2025**: the Nasdaq-100's 4th-worst 2-day loss since 2007.
- **April 7–8, 2025**: the VIX spiked to a closing high of 52.33 (intraday peak 60.13) — the highest close
  since March 2020 — while the Nasdaq Composite continued falling.
- **April 9, 2025**: a 90-day pause on reciprocal tariffs (excluding China) triggered the Nasdaq-100's
  2nd-best day since 2007.

**This is a single, coherent macro narrative** — escalating US tariff policy and recession fears from early
March through the April 2 "Liberation Day" shock and its partial reversal — not an arbitrary or unexplained
statistical artifact. It provides a coherent macro explanation consistent with both the March and April
clusters in the Phase 2 diagnostic's top-15 list (per the owner's amendment, this is stated as a plausible,
consistent external account, not a claim that this project's own research has established causality).

Sources: [NPR — markets selloff tariff recession fears](https://www.npr.org/2025/03/10/nx-s1-5323152/markets-stocks-selloff-tariff-recession-fears-wall-street-trump),
[Fortune — stock market implodes tariffs recession](https://www.fortune.com/2025/03/10/stock-market-implodes-trump-tariffs-recession-nightmares-spook-investors),
[CNBC — stock market news April 8 2025](https://www.cnbc.com/2025/04/07/stock-market-today-live-updates.html),
[CNBC — stock market news April 10 2025](https://www.cnbc.com/2025/04/09/stock-market-today-live-updates.html)

## 3. What is NOT established, and is not claimed

This resolves *what* the statistically-detected episode corresponds to, not whether it has any bearing on any
Phase 5 mechanism (none has been tested against it, and none should be, since 2025 remains the untouched
holdout for strategy purposes). It also does not characterize the remainder of 2025 (post-April) — the Phase
2 diagnostic's top-15 list is dominated by the March–April episode specifically, not evidence about later
2025 months, which remain unlabeled and are not addressed by this note.

## 4. Applied RESEARCH_RULES.md addition (owner-approved with amendments, now live in §0.8)

A fifth regime-window entry, added to RESEARCH_RULES.md §0.8 alongside the existing four ("COVID crash, 2021 trend,
2022 bear/rate-hiking, 2023-24 recovery") — exact text as applied:

> **2025 March–April tariff-policy shock episode** (added v15.3, within the 2025 one-shot holdout — named
> for completeness and future holdout-analysis use, not used in any Stage 1 development-block research):
> this project's own CUSUM/rolling-ADF diagnostic (`reports/PHASE2_FFD_CORWINSCHULTZ_REGIME.md`) flagged
> March 10–13 and April 4–8, 2025 among the corpus's most statistically explosive local structural breaks
> outside the 2020 COVID crash. Verified (this document) against contemporaneous financial reporting, not
> asserted from memory: escalating US tariff policy from early March 2025 through the April 2, 2025
> "Liberation Day" reciprocal-tariff announcement and its partial reversal (a 90-day pause announced
> April 9) **provides a coherent macro explanation consistent with** the flagged dates — this is a
> plausible external account of the episode, not a proven causal mechanism established by this project's
> own research. **This label is descriptive only.** It exists so a future Phase 10 holdout analysis has a
> name for this period, not as a predictive feature, a strategy-selection input, or a validation shortcut
> of any kind — it must never be used to condition, filter, tune, or otherwise inform any pre-holdout
> research decision, and its existence does not change the one-shot-holdout discipline above in any way.

## 5. Disposition — CLOSED

**Owner-approved with three amendments (listed at the top of this document) and applied to RESEARCH_RULES.md §0.8 as v15.3.**
`config/project_config.yaml`'s `regime_taxonomy_gap` updated to reflect the approved, applied state. This
item, open since Phase 2, is now closed.
