# FINRA daily short-volume ratio as a next-session MNQ state (pre-registered 2026-10-01, before fetching or computing)

**Why (§29, layer I/B, a new reading of an owned-free source).**
- The prior pilot (`FINRA_SHORT_VOLUME_RATIO_NDX_PILOT_EVIDENCE_GATHERING.md`) tested only the "informed short sellers" story, on 2022 only, with a 20-day sum and a 10-day forward horizon. Its primary was a wrong-signed null.
- The competing, documented reading is untested: Reg SHO short volume is dominated by **market makers shorting to fill buy orders**, so a high ratio measures same-day buying pressure. That predicts the opposite sign.
- Both readings are named before looking, so the test is **two-sided**.
- Natural horizon here: overnight and next session (the state is first-known in the evening).
- The prior pilot's near-miss (raw daily ratio vs 10-day return, r -0.12) is acknowledged. It is not used to choose a sign.

**Data.**
- FINRA CNMS daily files `CNMSshvol{YYYYMMDD}.txt` for 2019-10 to 2025-12, keeping only the symbols below.
- First-known: the file is posted the same evening (about 18:00 ET), so it is used for the NEXT session only.
- 2026 files are **not fetched now**: S2 (2026 Jan-May) is the reserved sealed set for this family, which has never computed on 2026.

**State (fixed now).**
- Primary: QQQ ratio = ShortVolume / TotalVolume, z-scored vs the prior 60 trading days (causal).
- Secondary: an aggregate ratio over a FIXED list (AAPL, MSFT, NVDA, AMZN, GOOGL, META, AVGO, TSLA, COST) = Σshort / Σtotal, same z-score. Survivorship caveat: the list is today's mega-caps, so it is labelled secondary.

**Outcomes** (MNQ OHLCV RTH cache; day d+1 = the next MNQ session after FINRA date d):
- W0 overnight: close(d) → open(d+1). Mechanism only; objective-incompatible for intraday.
- W1: open(d+1) → close(d+1).
- W2: 10:00 bar close (d+1) → 15:59 close.

**Family.** 2 states × 3 windows = 6 Spearman tests, two-sided, Holm.

**Screens.**
- Halves 2020-22 / 2023-25 with the same sign;
- years;
- for any trade version (sign set by the dev half only, then checked on the other half): net of 1.5 pt.

**If selected:** frozen, then a one-shot test on S2 (2026 Jan-May, ~100 sessions; power checked first).


## RESULT (2026-10-01; `scripts/fetch_finra_short_volume.py`, `scripts/finra_short_volume_state.py`)
- **Fetch note:** the first fetch silently returned nothing because FINRA refuses urllib's default user agent (403, which the script read as "no file"). Fixed with a browser user agent and refetched. Duplicate rows from restarts are dropped in the analysis. Final coverage: 2019-12-11..2025-12-31, 1,522 FINRA days, 1,489 MNQ sessions.
- **A first run on incomplete data (through 2025-02) was not used.** The reported numbers are the full-coverage run.

| State -> window | rho | p | Holm | halves | years |
|---|---|---|---|---|---|
| QQQ -> W0 overnight | +0.030 | .25 | .41 | +.04/+.03 | mixed ~0 |
| QQQ -> W1 session | +0.033 | .20 | .41 | +.04/+.03 | 5/6 >= 0 |
| QQQ -> W2 10:00->close | +0.051 | .048 | .18 | +.06/+.04 | 6/6 >= 0 |
| **AGG -> W0 overnight** | **-0.084** | **.001** | **.007** | -.06/-.11 | **6/6 negative** |
| **AGG -> W1 session** | **+0.058** | .026 | .13 | +.03/+.08 | **6/6 positive** |
| AGG -> W2 | +0.052 | .044 | .18 | +.02/+.09 | 5/6 >= 0 |

- **Confound check** (HAC OLS with the prior-day RTH return, close-to-close return, volume surprise and range as controls): the AGG state is nearly uncorrelated with the prior-day return (rho 0.03). AGG->W1 = +10.3 pt per SD (p .017; halves +7.2/+13.7). AGG->W0 = -11.4 pt per SD (p .002). Both survive the controls.
- **Reading:** a high mega-cap short-volume ratio (consistent with market makers shorting to fill heavy buying) is followed by a weaker overnight, then a stronger next RTH session. This fits the buying-pressure reading, not the informed-short reading.
- **As a trade** (sign of the AGG z, open->close next session; sign fixed from the first half): net +1.1 (H1) / +12.8 (H2) pt. All years together: mean +7.0 pt, sd 182, p .14, win 51%, years +9/-4/-2/+12/+7/+20. Economically thin.
- **Classification:** AGG->W1 is EXPLORATORY / PROMISING-UNRESOLVED (UNDERPOWERED, MECHANISM UNRESOLVED). AGG->W0 is a real-looking overnight state effect, OBJECTIVE-INCOMPATIBLE as a trade; it may serve as a state.
- **Power:** a one-sided test of rho .058 has 14% power on S2 (~100 sessions), 28% on the pre-2020 FINRA window on the CFD (2018-08..2019, ~340), 33% on both together, and 58% at n=1,000. **No sealed set spent.** Power plan: S1 forward data, combined with S2 and pre-2020 later.
