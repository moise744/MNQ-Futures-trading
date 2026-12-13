# PRE-REGISTRATION v24.12: volume-confirmed whole-session map (family VSM), Databento only

Written 2026-11-05, before any VSM number.

**Why it is new:** the v23.137 session map (Scan A) used price only, because its discovery era was the volume-less CFD (now excluded). Databento MNQ has real exchange volume. The question is whether a big move on **unusually heavy volume** at a given time of day continues or reverses, when a price-only move does not. This is the oldest market idea in the book (volume confirms price), so the staleness gate applies.

**Data:** Databento MNQ 1-minute RTH bars (`reports/_intraday_cache/rth_days.pkl`). Discovery **2020-2022**; validation **2023-2025**; sealed one-shot **2026 Jan-May (S2)** for the single best validated cell, provided it does not start at 09:30 (the ODM1 family opened S2).

**Cells (fixed now):**
- signal window start: 09:30, 10:00, 10:30, …, 15:00 (12 starts);
- window length L: 5, 15 or 30 minutes;
- move M = close at the window's last bar / open at the window's first bar − 1;
- relative volume RV = window volume / the mean volume of the same clock window over the prior 20 sessions;
- trigger: |M| above its causal 2/3 quantile (prior 250 sessions, minimum 120 sessions);
- volume gate: ALL (price trigger only) or HEAVY (also RV above its own causal 2/3 quantile);
- side: FOLLOW or FADE;
- entry at the open of the bar after the window; hold H: 30 minutes, 60 minutes, or to the 15:59 close (cut at 15:59 if earlier);
- cost 1.5 MNQ points per trade, converted to bp at the entry price.

That gives 12 × 3 × 2 × 2 × 3 = **432 cells** (cells whose entry would fall at or after 15:59 are dropped).

**Selection (discovery 2020-22):** day-level net bp per trade; one-sided t-test; Benjamini-Hochberg FDR at q = 0.10 over all valid cells. **Survivors** must also be positive in each of 2020, 2021 and 2022.

**Validation (2023-25), on survivors only:** net > 0 with one-sided p < .05, Holm-adjusted over the survivors. For HEAVY cells, the HEAVY cell must also beat its own ALL cell in both periods (otherwise volume adds nothing).

**Sealed one-shot (2026 S2):** only the single validated cell with the highest validation t (non-09:30 start). Pass = net > 0. With about 100 sessions this is a sign check that can only catch gross failure.

**Reporting:** the number of discovery survivors, the full survivor table and the validation results. A random-direction placebo (same days and times, random side; 95th percentile) is reported for any validated cell. Results are labelled exploratory until S1.

**No rescue:** if nothing survives, the volume-confirmed time-of-day family is NULL on owned data.
