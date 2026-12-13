# MNQ — The "Santa Claus Rally" (Last 5 December + First 2 January Trading Days)

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.63)
**Status:** Discovery-phase screen. Budget-free (Part II §II.12) — no additional variant budget consumed.
**Script:** `scripts/mnq_santa_claus_rally_evidence_gathering.py`

## 1. Motivation

A genuinely fresh, well-documented calendar effect never tested in this program: the classic "Santa Claus Rally" (Yale Hirsch's definition — the last 5 trading days of December plus the first 2 of January), distinct from the already-tested turn-of-month effect (v19.29, MARGINAL, about ordinary month boundaries generally, not year-end specifically). Per the staleness gate (Part II §II.7), this is one of the most widely-cited calendar anomalies in finance — a strong prior expectation of a null or non-replicating result is disclosed here, before any result was seen.

## 2. Construction

RTH-only, pure OHLC. Full-session (open-to-close) return per trading day within the Santa Claus window, tested against a matched non-window comparison population. Standard dev 2020-2022 / validation 2023-2025 split.

## 3. Results

| Block | Group | n | mean | p |
|---|---|---|---|---|
| Dev | Santa Claus window | 19 | −0.000361 | 0.3107 |
| Dev | Rest of year | 756 | +0.000056 | 0.9067 |
| Val | Santa Claus window | 21 | −0.001856 | 0.1300 |
| Val | Rest of year | 752 | +0.000452 | 0.1587 |

## 4. Interpretation

**A clean null, with a mildly interesting, sign-consistent twist.** Neither block shows a significant effect. Notably, the Santa Claus window leans *negative* in both blocks (the opposite of the classic "rally" prediction), while the rest of the year leans positive in both blocks — a consistent direction across blocks, though the small window sample (n=19, n=21) means neither individually approaches significance. This should not be read as evidence of a genuine "Santa Claus Sell-off" — it is a small-sample, non-significant observation, disclosed honestly rather than escalated.

**Classified NULL.** The classic Santa Claus Rally does not show up on MNQ's own 2020-2025 data, consistent with the staleness-gate expectation for one of the most widely-known calendar anomalies in finance.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
