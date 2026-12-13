# MNQ — Clustering-Ratio Entry Filter on the Overnight-Level Sweep (Owner-Directed Follow-Up)

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.4)
**Status:** Discovery-phase screen. Budget-free (Part II §II.12) — NOT a pre-registered formal hypothesis, no variant budget consumed (MNQ-OHLC ledger, 0/60 used throughout).
**Script:** `scripts/mnq_overnight_sweep_clustering_ratio_entry_filter.py`
**Motivation:** Owner-directed follow-up (2026-09-04, chosen via AskUserQuestion after the four book-grounded directions closed): "Use clustering-ratio as an entry filter" on v21.6's overnight-level sweep-failure-reclaim candidate (MARGINAL, best ACTIVE-list MAE/MFE ratio, 1.133 pooled).

## 1. Why this is a genuinely different test from v22.2's own regime split (NULL)

v22.2 recomputed clustering-ratio **tercile boundaries separately within each block's own distribution** — a within-block analysis of whether the fade edge differs by regime, but not directly equivalent to a tradeable rule, since a live trader deciding whether to take a signal cannot know a future period's own clustering-ratio distribution in advance. This screen instead **freezes a single numeric threshold from development only** (the median `clustering_ratio` among development-block reclaim events) and applies that same frozen number, unchanged, to validation — a genuine out-of-sample application of a decision rule learned from a different period, structurally identical to how an entry filter would actually operate live. It also uses a two-way median split rather than v22.2's own three-way tercile split, to preserve more power in an already power-constrained event population.

**Honest, pre-registered expectation, stated before running**: v22.2's own LOW-clustering tercile (the closest existing analogue) already showed an unfavorable validation-block MAE/MFE ratio (0.887). There was a real, disclosed possibility this frozen-threshold version would replicate that.

## 2. Results

Frozen threshold (development-block median clustering_ratio among reclaim events): **614.85**.

| Block | Population | n | MAE/MFE ratio | Significant cells |
|---|---|---|---|---|
| Dev | Unfiltered (= v21.6's own pooled dev result) | 718 | 1.133 | 10m (p=0.024), 15m (p=0.011), both favorable |
| Dev | Filtered (CR < 614.85) | 359 | **1.222** | 15m only (p=0.0007, favorable) — strengthened; 10m lost significance |
| Val | Unfiltered (= v21.6's own pooled validation result) | 711 | 1.007 | none |
| Val | Filtered (SAME frozen threshold) | 183 | **0.842** | 10m (p=0.049), **unfavorable sign** (the fade loses) |

**Development**: the filter modestly improves the MAE/MFE ratio (1.133 → 1.222) and sharpens the 15m signal (p=0.0007 vs 0.0107 unfiltered), though it costs the 10m cell its own significance.

**Validation**: the filter makes the candidate *worse*, not better — MAE/MFE degrades from 1.007 (already only marginal) to 0.842 (genuinely unfavorable, adverse excursion now exceeds favorable excursion on average), and the filter's own single significant cell (10m) is significant in the *wrong* direction — the fade trade loses money on average within the filtered validation subset.

## 3. Interpretation

This is a clean, honest, disconfirming result, obtained with the most rigorous version of this question this program has asked to date (a threshold learned only from development, never re-fit on validation — the strongest form of the split-sample discipline, Part I §10). **The clustering-ratio entry filter does not improve v21.6's own candidate — it actively degrades it in validation**, both in MAE/MFE terms and by producing a statistically significant loss at one horizon where the unfiltered population showed no significant effect at all. This reinforces, with a more decision-relevant methodology, v22.2's own already-NULL finding on the discrimination hypothesis: low clustering-ratio at the sweep event does not identify a more reliable fade opportunity on out-of-sample data, and here, filtering on it specifically hurts rather than helps.

**Classified REJECTED for the entry-filter hypothesis specifically** (the filtered validation result actively contradicts, not merely fails to confirm, the premise that restricting to low-clustering-ratio windows improves the candidate) — this does **not** reopen or alter v21.6's own pooled MARGINAL classification for the underlying mechanism itself, which stands exactly as reported.

## 4. Where this leaves v21.6 and the clustering-ratio classifier

Two independent tests now (v22.2's tercile split, and this frozen-threshold filter) have asked whether clustering-ratio discriminates the overnight-sweep candidate's own edge, using two methodologically distinct approaches, and both point the same direction: it does not, and attempting to use it as a filter actively hurts out-of-sample performance. This specific combination (v21.6 × clustering-ratio) is now reasonably considered closed without further variants. The clustering-ratio classifier's own PROMISING/EXPLORATORY magnitude finding (v22.1) is entirely unaffected by this — it remains a genuine, well-replicated Question A result; it simply does not, on this evidence, transfer into a useful Question B (direction) filter for this particular candidate.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
