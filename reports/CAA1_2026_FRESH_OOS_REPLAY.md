# MNQ_CAA1 (LOW-overnight-range filtered, causal live thresholds) - fresh 2026 replay (v22.483)
Script: scripts/caa1_2026_oos_replay.py. Frozen rules unchanged (15-min exit, 276.04pt catastrophic stop, 1.5pt cost). 2026 Jan-May minute bars are MBO-reconstructed (volume = buy+sell trade tape); 2020-2025 from the roll-adjusted corpus.
Roll guard (disclosed, engineering judgment): 2026 days with open-vs-prior-close gap >1.5% excluded (2026-01-19, 03-03, 03-16, 04-02, 04-08).
| Period | n | mean net pt | win | total $ | stopped |
|---|---|---|---|---|---|
| 2020-2025 reference | 459 | +6.14 | 56.2% | 5,636 | 0 |
| 2026 fresh (Jan-May) | 31 | +1.98 | 58.1% | 123 | 0 |
2026 block-bootstrap p=0.951 (n=31): neither confirms nor refutes. Positive-signed, win rate in line, mean far below the historical mean (+$4/trade vs +$12); monthly P&L mixed (Feb -$757, Apr -$120; Jan/Mar/May positive). Caveats: reconstructed prices are not the corpus, the volume series differs in source (thresholds are relative so partly robust), roll guard is ad hoc. Classification unchanged (PROMISING/EXPLORATORY, frozen). Not a deployment decision; no variant budget.
