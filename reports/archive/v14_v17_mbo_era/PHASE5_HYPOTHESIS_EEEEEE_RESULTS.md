# Phase 5 — Hypothesis EEEEEE Results: H_DDDDDD's Own Design, With a Tightened (0.5×ATR) Stop

**Decision: ★ SUPPORTED ★** — both gates pass decisively, with results nearly identical to H_DDDDDD's own
1.5×ATR version. Both self-tests passed cleanly on the first run — no bug.

## Result

**Gate 1 (dev, 2020-2023, n=980)**: mean=+28.6804pt, p=0.0000 — **PASS**, essentially unchanged from
H_DDDDDD's own +28.8845pt at the wider stop.
**Gate 2 (dev materiality floor, 2.0pt)**: comfortably cleared. **PASS.**
**Gate 3 (validation, 2024, genuinely blind, n=213)**: mean=+40.2153pt, p=0.0000 — **PASS**, essentially
unchanged from H_DDDDDD's own +40.9002pt.

**Overall: ★ SUPPORTED ★**, again.

## The stop tightening barely moved the result — a genuinely informative finding in its own right

Tightening the stop from 1.5×ATR(20) to 0.5×ATR(20) (a 3× reduction) raised the stop-hit rate only modestly:
**0.0%→2.6% (dev), 0.0%→0.9% (validation)**. Mean stop distance fell from ≈380-417pt to ≈127-139pt. Despite
this materially tighter risk budget, the mean trade return barely changed (dev: +28.88→+28.68pt; validation:
+40.90→+40.22pt) — **the underlying edge does not depend on a wide safety margin across this range of stop
widths.** This is itself a valuable, disclosed finding: the edge's own robustness to stop width (at least
between 0.5× and 1.5× ATR(20)) suggests the continuation move, once it occurs, rarely experiences a large
adverse excursion first — consistent with, and now independently confirming from a different angle, the
already-published characterization finding that H_CCCCCC's own MAE profile is tight relative to every other
candidate tested this session.

**An honest caveat, not glossed over**: 0.5×ATR(20) is still a fairly wide stop in absolute point terms for
MNQ (mean ≈127-139pt) — this trial does **not** establish that a genuinely small, fixed-point scalp stop
(e.g., 15-25pt, in the range the earlier MAE characterization's own descriptive table suggested) would
similarly preserve the edge. Deliberately **not tested in this same round**: per RESEARCH_RULES.md 0.7/0.21's
discipline against continuing to search a threshold axis indefinitely once two consecutive supportive results
have been obtained (which would begin to resemble searching for the tightest stop that still "works," a
different and less disciplined question than the one this trial actually asked), further stop-tightening
along this axis is deliberately paused here rather than chased further this same session. A genuinely fixed,
small-point stop variant remains a legitimate, distinct future candidate, to be pre-registered fresh if
pursued.

## What does not change

H_CCCCCC's, H_DDDDDD's, and every other prior hypothesis's own frozen dispositions are unaffected (RESEARCH_RULES.md
0.7/0.22 — a single-variable isolation, not a re-test). No parameter was adjusted after seeing either gate's
result. **MNQ variant budget: 160 of 175 used, 15 remaining.**
