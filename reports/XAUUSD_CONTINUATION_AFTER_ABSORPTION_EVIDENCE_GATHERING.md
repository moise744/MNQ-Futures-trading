# XAU/USD — Continuation After Absorption at the Prior-Day High/Low: An Independent Test

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.37)
**Status:** Discovery-phase screen. Budget-free (Part II §II.12) — no variant budget consumed (XAU/USD-OHLC ledger, 0/60 used). First XAU/USD screen since the track was paused at v20.16.
**Script:** `scripts/xauusd_continuation_after_absorption_evidence_gathering.py`

## 1. Motivation

Per the owner's own explicit strategic redirect (2026-09-05): after `MNQ_CAA1` (continuation-after-absorption, PROMISING/EXPLORATORY) was shown to have a genuinely modest standalone return on its own required capital, the search shifted from refining that one candidate to finding genuinely independent additional edges for eventual portfolio combination. A different underlying market (gold vs. a Nasdaq-100 equity index future) is structurally far more likely to produce real diversification than another MNQ-only signal, since any MNQ-only mechanism still shares MNQ's own market-wide shock days. This screen tests the *same general hypothesis* behind `MNQ_CAA1` — fresh, independently parameterized, on XAU/USD's own data — per Part I §2/§22's explicit cross-asset-independence requirement: nothing is assumed to transfer.

## 2. Mechanism and named loser (unchanged from MNQ_CAA1, tested fresh)

A heavy-volume test of a widely-referenced objective level that does not break the level may reflect the early stage of a still-unfolding move rather than a successfully defended level — continuation, not a fade.

## 3. Construction

XAU/USD 1-minute Dukascopy corpus, restricted to the New York session (the track's own established primary session). "Prior day" = the immediately preceding NY-session trading day (grouped by NY-local calendar date, DST-aware) — the natural analogue to MNQ's own prior RTH day. Volume is this feed's own broker-specific tick-count proxy (Dukascopy), disclosed per Part I §3, not equivalent to a consolidated tape. Parameters (10% tolerance of the prior day's own range, top-tercile volume) chosen fresh as independently reasonable defaults, not copied by assumption of transferability. Standard dev 2020-2022 / validation 2023-2025 split.

## 4. Results

| Block | n | 5m (p) | 10m (p) | 15m (p) | MAE/MFE ratio |
|---|---|---|---|---|---|
| Dev | 535 | −0.000012 (0.6707) | −0.000031 (0.4713) | −0.000026 (0.5167) | 1.003 |
| Val | 545 | −0.000104 (**0.0120**) | −0.000039 (0.5087) | +0.000018 (0.8867) | 0.940 |

## 5. Interpretation

**The continuation hypothesis does not replicate on XAU/USD.** Development shows no significant cell at any horizon, leaning (weakly, non-significantly) toward *reversal* at all three horizons — the opposite direction from MNQ's own validated result. Validation shows one significant cell (5m, p=0.012), also reversal-leaning, but this fades to non-significance by 10m and flips to a non-significant continuation lean by 15m — not a clean, sign-consistent effect. The MAE/MFE ratio sits almost exactly at parity in development (1.003) and mildly unfavorable-to-continuation in validation (0.940) — neither block shows the kind of favorable excursion profile that characterized `MNQ_CAA1`'s own record (1.14–1.09 across dev/validation).

**Classified NULL for the continuation hypothesis on XAU/USD.** The same general mechanism that produced this program's best MNQ candidate does not show the same behavior on gold — a genuinely informative negative result about the *scope* of the underlying idea, not merely a failed replication to discard. There is a disclosed, unconfirmed hint that XAU/USD may lean the *opposite* direction (fade) at short horizons — but given development shows no significance at all and validation's own effect does not hold past 5 minutes or replicate in sign at 15m, this is explicitly **not** escalated into a fresh fade hypothesis now (Part I §12's own anti-post-hoc-rescue discipline) — doing so immediately after seeing this specific, inconsistent pattern would be exactly the kind of after-the-fact re-specification that discipline exists to prevent. If a fade account is worth testing on XAU/USD, it should be pre-registered as its own independently-motivated candidate in a future session, not adopted reflexively from this one's own leftover signal.

**This does not yet supply the independent edge the current search is looking for** — the same conclusion as the pre-FOMC drift screen (v22.37), for a different reason (there, a null with a disclosed power limitation; here, a null with a real, decently-powered sample that plainly shows a different, if not fully coherent, directional tendency than MNQ's own). The search continues, now with two closed leads and a genuinely reopened, still-early XAU/USD track (this is only this track's own sixth screen).

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout (XAU/USD-OHLC ledger, 0/60 used).
