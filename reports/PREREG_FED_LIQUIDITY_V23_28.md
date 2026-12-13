# Fed "net liquidity" (balance sheet − TGA − reverse repo) → MNQ (pre-registered 2026-10-01, before fetching or computing)

**Why (§29, layer K liquidity; new vs the Null Ledger).**
- A widely repeated market claim: changes in Fed net liquidity (WALCL − Treasury General Account − overnight reverse repo) drive Nasdaq.
- Staleness gate (§4.12): it is famous, so it is presumed priced until shown otherwise.
- The components are public daily or weekly with known release times, so a PIT test is possible.

**Data and first-known times (conservative):**
- **RRP** (NY Fed reverse-repo operation, `markets.newyorkfed.org` API): results about 13:15 ET on day d → usable from the **13:30** bar of day d.
- **TGA** (Daily Treasury Statement, fiscaldata API, TGA closing balance; "Federal Reserve Account" before Oct 2021): the balance for day d is published about 16:00 ET on business day d+1 → usable from session d+2.
- **WALCL** (Fed H.4.1, Wednesday level): released Thursday 16:30 ET → usable from Friday's session. H.4.1 revisions are rare and small; this is disclosed, and the current FRED vintage is used.
- Fetched through 2025-12 only (S2 2026 stays sealed).

**Tests (family of 3, Holm).**
- **L1 (intraday event):** ΔRRP_d = RRP_d − RRP_{d−1} (in $bn, scaled by its trailing 60-day std, causal) → MNQ 13:30→15:59 on day d. Predicted rho < 0 (an RRP drain releases liquidity).
- **L2 (state → session):** NL5 = 5-business-day change of net liquidity, using each component's latest value known before 09:30 of day d → MNQ RTH open→close of day d. Predicted rho > 0.
- **L3 (state → overnight, mechanism only):** NL5 known before 18:00 of day d → close(d) → open(d+1). Predicted rho > 0. Objective-incompatible as a trade.

**Screens:** both halves (2020-22 / 2023-25) with the same sign; years; HAC (persistent state); any trade version net of 1.5 pt.

**Selection:** same as before. Any candidate gets the anomaly/staleness bar.


## RESULT (2026-10-01, `scripts/fetch_fed_liquidity.py`, `scripts/fed_liquidity_mnq.py`): NULL (L2, L3), MARGINAL (L1)
- **Data:** RRP 1,748 operation days (2019-2025, NY Fed API); TGA 2019-07..2025-12 (fiscaldata DTS; the account label changes in Oct 2021 and Apr 2022, all three mapped).
- **Disclosed deviation:** WALCL could not be fetched. FRED, ALFRED and federalreserve.gov were all unreachable on 2026-10-01, so WALCL is BLOCKED. Net liquidity was computed as -(TGA + RRP), the daily-varying components; WALCL changes only weekly and slowly. Rerun with WALCL when access returns.
- **L1** RRP daily change (z) -> 13:30-15:59: rho -0.049 (p .065), HAC -5.3 pt/SD (p .021). This is the predicted sign, but the halves are -0.098 / -0.004 and 2025 is +0.09. Concentrated in 2020-22 -> **MARGINAL**.
- **L2** 5-day net-liquidity change -> RTH session: rho +0.017 (p .52), halves -0.03 / +0.05 -> **NULL**.
- **L3** -> overnight: rho -0.024 (p .37), wrong sign -> **NULL**.
- Holm .20 / .73 / .73.
- Reading: the "net liquidity drives Nasdaq" claim shows no next-session or overnight effect on MNQ in 2020-2025 at daily resolution. The RRP afternoon tilt existed only in the 2020-22 QE/RRP-build-up era.
