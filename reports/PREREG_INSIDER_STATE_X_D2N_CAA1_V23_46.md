# Insider-flow state (TTTTTT, PIT filing-date) × D2N / CAA1 (pre-registered 2026-10-02, before computing; 2020-2024, inspected)

**Why.**
- TTTTTT is a validated multi-day directional signal and was PIT-verified at v23.45.
- Its intraday translation failed earlier, so the question here is a different one: as a STATE, does it improve the two session/intraday candidates?
- Mechanism: informed insider buying tilts the multi-day drift. Long setups should do better when insiders are net buying, and short setups better when they are net selling.

**State (PIT).**
- S_t = 20-row rolling sum of the net P−S count, keyed by FILING_DATE + 1 day, using readings strictly before day t (as in `scripts/tttttt_filing_date_artifact_check.py`).
- Bullish = S_t > the median of the prior 250 readings (causal).

**Tests (family of 2, Holm, one-sided).**
- **T1 (D2N, long only):** mean net when bullish > mean net when not bullish.
- **T2 (CAA1-filtered):** aligned (LONG & bullish, or SHORT & not bullish) > misaligned.

**Screens:** halves (2020-22 / 2023-24), years. Adoption as a NEW candidate requires p < .05 after Holm and the same sign in both halves. The frozen candidates are never modified.


## RESULT (2026-10-02, `scripts/insider_state_x_d2n_caa1.py`): both predictions FAIL
- **T1 D2N:** bullish insider state -3.0 pt (n=53) vs not +41.5 (n=66): one-sided p .96, **the opposite sign to the prediction**. Halves (bull, not): (+1.1, +32.1), (-9.9, +52.8). Years: the not-bullish state is better in 4/5 (2022 is the exception for the bull state's sign, but not-bull is still higher there).
- **T2 CAA1:** aligned +5.17 vs misaligned +5.17 (p .50) -> NULL.
- Holm .999 / .999.
- **Post-hoc observation (NOT adopted; recorded only):** D2N, a buy-the-breakdown rebound, performed much better when insiders were NOT net buyers. A plausible reading: the rebound works in weak-tape/capitulation contexts, the same family as NDC2 (which failed its era test). It cannot be confirmed: insider data for 2025-26 is BLOCKED (SEC contact-email requirement), and S2 would need 2026 insider data.
