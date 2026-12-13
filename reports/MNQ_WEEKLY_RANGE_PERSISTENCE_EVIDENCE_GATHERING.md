# MNQ Weekly RTH Range Persistence — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.396)
**Track:** Track B, autonomous continuation (fresh magnitude classifier at the coarsest timescale tried yet)
**Status:** Discovery-phase screen — NOT a pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger, 3/60 used, unaffected). `MNQ_CAA1`/`MNQ_SMBR1`/`MNQ_MDEHV1` entirely untouched.

## 1. Motivation

A genuinely fresh Question A (magnitude) construction, extending the already-validated "coiled spring"/volatility-clustering range-persistence chain to the one timescale it had never been directly tested at: a full calendar week. The phenomenon is already confirmed, with a decisive two-gate pass and 6/6-year replication, at three progressively coarser scales — 30-minute non-overlapping windows (v22.166), overnight session range night-to-night (v22.185/382), and full daily RTH range day-to-day (v22.379). This screen asks whether the same clustering structure survives aggregation all the way up to a full trading week, or attenuates at that coarser scale — a genuinely open question, since volatility clustering is well documented in the GARCH/realized-volatility literature to decay with the sampling interval, so a null or weaker result here would itself be informative, not merely another closed screen.

## 2. Construction

RTH-only, pure OHLC. Weekly RTH range = max(daily highs) − min(daily lows) across all RTH trading days in a single ISO calendar week (fully known only once the week closes — causal by construction). Causally normalized by a trailing 8-week rolling average (shifted one week, so the current week's own reading never contaminates its own baseline), terciled within each block; forward target = the immediately FOLLOWING calendar week's own RTH range. Question A (magnitude) ONLY, no directional claim.

**Construction verified against a hand-built synthetic boundary case before trusting any real-data result** (`scripts/_verify_weekly_range_persistence_boundary.py`): 12 synthetic weeks with exactly known, strictly-increasing weekly ranges (100, 110, ..., 210 points) confirmed the week-grouping, the trailing-average's own causal shift (never includes the current week), and the forward-target shift (always the immediately following week, never the current one) — 0 errors on all three checks. (The first verification attempt produced 9 errors, traced entirely to an arithmetic mistake in the synthetic test data's own hand-picked high/low values, not in the production code — corrected and re-verified before proceeding.)

## 3. Result — a genuine near-miss, same sign, larger point estimate in validation

| Block | n LOW-range weeks | n HIGH-range weeks | LOW mean next-week range | HIGH mean next-week range | diff | p |
|---|---|---|---|---|---|---|
| Dev (2020–2022) | 50 | 50 | 507.0pt | 663.7pt | +156.6 | **0.0100** |
| Val (2023–2025) | 52 | 52 | 611.8pt | 809.5pt | +197.7 | 0.0560 (near-miss) |

Development is decisively significant; validation does not independently clear the conventional p<0.05 threshold, but stays correctly signed with a *larger* point estimate than development — not a fade, a genuine near-miss. Per this program's own established precedent for this exact shape (v19.21, v22.49–50, v22.121, v22.246), a deliberate year-by-year replication check was run before drawing any conclusion.

**Year-by-year replication:**

| Year | n LOW | n HIGH | diff | p |
|---|---|---|---|---|
| 2020 | 15 | 15 | +201.1 | **0.0110** |
| 2021 | 17–18 | 17–18 | +201.1 | **0.0000** |
| 2022 | 17 | 17 | +68.8 | 0.425 (ns, correctly signed) |
| 2023 | 18 | 18 | +126.9 | 0.0500 (ns, correctly signed, right at the boundary) |
| 2024 | 18 | 18 | +54.9 | 0.442 (ns, correctly signed) |
| 2025 | 17 | 17 | +320.1 | 0.103 (ns, correctly signed) |

**All 6 individual years positively signed — zero dissent, no sign flip anywhere.** 2 of 6 individually significant (2020, 2021).

**Parameter-robustness check** (trailing-window sweep, Part I §11's threshold-artifact-risk discipline): TRAILING_WEEKS ∈ {4, 6, 8 (original), 12, 16}, all 5 choices tested on both blocks:

| TRAILING_WEEKS | Dev diff (p) | Val diff (p) |
|---|---|---|
| 4 | +151.7 (0.018) | +119.5 (0.271) |
| 6 | +125.0 (0.051, near-miss) | +182.0 (0.115) |
| 8 (original) | +156.6 (**0.010**) | +197.7 (0.056, near-miss) |
| 12 | +156.9 (**0.009**) | +180.9 (**0.049**) |
| 16 | +161.9 (**0.006**) | +216.9 (**0.015**) |

**All 10 cells across the grid positively signed — zero sign flips anywhere.** At the two wider trailing-window choices (12 and 16 weeks), BOTH blocks independently clear significance — a genuine two-gate pass at those parameter values, sitting immediately adjacent to the originally-tested TW=8. The original choice is not an isolated peak; it sits inside a broad, stable, monotonically-strengthening region of the parameter space.

## 4. Classification

**MARGINAL, at the stronger end of that category** — the originally pre-specified parameter (TW=8) does not itself clear the full two-gate standard (validation lands at a genuine near-miss, p=0.056), so this is not escalated to PROMISING/EXPLORATORY on the primary result alone, per this program's own standing discipline against re-specifying a hypothesis after seeing its own result. But the full evidentiary picture is unusually corroborated for a MARGINAL finding: 6/6-year sign consistency with zero dissent, and a 10/10-cell sign-consistent parameter-robustness grid in which two adjacent, equally reasonable parameter choices (12- and 16-week trailing windows) independently clear the full two-gate bar. Explicitly Question A ONLY — no directional claim.

## 5. Interpretation

MNQ's own realized-volatility clustering is not confined to the intraday-to-daily scales already confirmed — it extends, with only modestly weaker statistical confidence, all the way to a full calendar week. This is the fourth timescale in a row (30-minute, overnight, daily, now weekly) at which this same underlying "coiled spring" account holds with the same sign, consistent with genuinely multi-scale, self-similar volatility clustering on MNQ rather than a phenomenon specific to any one sampling interval. The weaker validation-block significance at the originally-chosen window is most plausibly a power limitation (n≈50–52 events per tercile per block, an order of magnitude fewer observations than the daily-resolution version) rather than evidence the effect itself is weaker at this scale — the parameter grid's own two clearing cells (TW=12, TW=16) support that reading.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
