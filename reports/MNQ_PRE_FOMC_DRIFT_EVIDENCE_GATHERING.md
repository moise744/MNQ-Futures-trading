# MNQ — Pre-FOMC Announcement Drift (Lucca & Moench 2015 Replication)

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.66)
**Status:** Discovery-phase screen. Budget-free (Part II §II.12) — no additional variant budget consumed.
**Script:** `scripts/mnq_pre_fomc_drift_evidence_gathering.py`

## 1. Motivation

A genuinely fresh, literature-grounded candidate never tested in this program: the "Pre-FOMC Announcement Drift" (Lucca & Moench, *Journal of Finance*, 2015) — the well-documented finding that US equity index returns are abnormally positive in the ~24 hours preceding a scheduled FOMC rate decision, largely independent of the decision's own content.

**Adaptation disclosed**: the original paper's own window spans roughly 14:00 ET the day before the decision to 14:00 ET on the decision day (the Fed's own standard 2:00pm ET announcement time). Since 14:00 ET falls within MNQ's own RTH session (09:30–16:00 ET) on both the prior trading day and the decision day, this window is fully constructible from RTH-only 1-minute bars with no overnight/Globex data required — a faithful, not merely approximate, replication of the published window.

**FOMC dates**: compiled from the public Federal Reserve meeting calendar, 2020–2025 (46 scheduled decision days). The two 2020 unscheduled emergency rate cuts (March 3, March 15) are explicitly excluded, since the mechanism is specifically about anticipation of a known, scheduled event.

## 2. Mechanism (named loser, Part II §II.6)

Lucca & Moench's own account: informed traders (and market makers pricing informational risk) demand a return premium for holding risk into a known, scheduled source of resolvable uncertainty; uninformed/liquidity traders who do not systematically position ahead of FOMC are the structurally likely losing counterparty. Per the staleness gate (Part II §II.7): this is now a decade-old, heavily-cited academic finding on a heavily-monitored index — a real prior expectation of decay/arbitrage exists, disclosed here before any result was seen, though the effect has also been reported to persist in some post-publication samples.

## 3. Construction

RTH-only, pure OHLC. For each scheduled FOMC decision day, drift return = log(close at 14:00 ET on decision day) − log(close at 14:00 ET on the immediately preceding RTH trading day). Compared against a matched control population built identically from every non-FOMC trading day. Standard dev 2020-2022 / validation 2023-2025 split.

## 4. Results

| Block | Group | n | mean | p |
|---|---|---|---|---|
| Dev | FOMC decision-day drift | 23 | +0.004920 | 0.0533 |
| Dev | Non-FOMC control | 751 | +0.000031 | 0.9467 |
| Dev | **Difference (FOMC − control)** | | **+0.004890** | **0.0620** |
| Val | FOMC decision-day drift | 22 | +0.002962 | 0.0253 |
| Val | Non-FOMC control | 751 | +0.000758 | 0.0413 |
| Val | **Difference (FOMC − control)** | | **+0.002204** | **0.1713** |

**Per-year sign check** (FOMC-day mean vs. non-FOMC control mean): 2020 FOMC>control, 2021 FOMC<control (the one dissenting year), 2022 FOMC>control, 2023 FOMC>control, 2024 FOMC>control, 2025 FOMC>control — **5 of 6 years** lean the predicted direction.

## 5. Interpretation

**A genuinely close near-miss, not a clean pass.** Both blocks' own unconditioned FOMC-day drift is positive and non-trivial in magnitude (49bp dev, 30bp validation) — but the *properly controlled* test (the difference vs. the matching non-FOMC control population, since the general market also drifted positively over both multi-year windows, especially 2023-2025's own bull run) is the correct comparison, and it does not clear conventional significance in either block, though development comes close (p=0.0620). The 5-of-6-year sign consistency is a modestly encouraging supplementary signal, though with only ~7-8 events per year, no individual year is well-powered enough for its own significance test to be meaningful — this is reported as a directional lean, not a replication claim.

**Classified MARGINAL** — a real, sign-consistent difference in both blocks (matching the published direction), development close to the two-gate bar but neither block's own difference test formally clears it. Not escalated further; the small event count (~23/block by construction, since only ~8 scheduled FOMC meetings occur per year) is a genuine, disclosed power limitation, not glossed over.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
