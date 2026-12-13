# Evidence-Gathering — VIX Futures Leveraged Money Positioning vs. MNQ Forward Return

**Not a pre-registered hypothesis test. Closed entirely at the Discovery stage (RESEARCH_RULES.md 0.15/0.20). No
variant-budget cost — MNQ budget remains 168/175 used, 7 remaining, unaffected.**

## Why this was checked

A genuinely new data type for this project's MNQ track: CFTC's own COT report for **VIX futures**
themselves (contract code 1170E1, CBOE Futures Exchange — confirmed present in the raw TFF files
already downloaded for this session's other COT work, no new download). Distinct from every already-
closed construction: H_XXXX uses the VIX **index level** (an implied-volatility reading); every other
COT check this session (Leveraged Money/Asset Manager/Dealer, level and flow) uses positioning in
**equity-index** futures. This checks speculative positioning in **volatility itself** — how crowded a
directional bet on VIX futures currently is.

**Mechanism**: leveraged/speculative funds systematically sell (go short) VIX futures for carry/yield
during calm periods — a well-documented, real crowded trade (the closest historical analogue: the
February 2018 "Volmageddon" episode, a short-volatility unwind coinciding with a sharp equity
drawdown). Predicted: extreme net-short leveraged-fund VIX futures positioning (a crowded "sell
volatility" trade) predicts a WORSE (more negative) MNQ forward return, since an unwind of that
positioning is disproportionately associated with sharp equity drawdowns.

## Method and result

Reused the already-established publish-lag/z-score/panel-construction convention from this session's
own Leveraged Money/Asset Manager equity-index COT checks. Restricted strictly to the 2020-2023
development block (2024 never touched).

- **Unconditioned correlation** (z-scored net positioning vs. forward 1-week move): r=-0.0286, p=0.6810,
  n=209 — a clean, weak, unstable null (year signs flip: 2020 negative, 2021 positive, 2022 negative,
  2023 positive, none individually significant).
- **Materiality check** (top tercile |z|, aligned to the predicted contrarian direction): mean=+27.10pt,
  p=0.5757 — not close to significant.
- **The mechanism's own sharpest, asymmetric prediction directly checked**: extreme net-SHORT
  positioning specifically (not merely extreme in either direction) should predict a NEGATIVE forward
  move. Result: mean forward move on the most-short-positioned tercile = **+84.31pt, p=0.0796** —
  **wrong-signed** relative to the prediction (a genuine near-miss in magnitude and significance, but
  pointing the opposite way).

## Interpretation

The specific, sharpest form of the mechanism (crowded short-vol positioning predicts near-term equity
weakness) is not supported by this data — if anything, weeks following the most crowded short-vol
readings in this dev-block sample leaned toward an *above-average* MNQ gain, not a crash-risk-elevated
one. Per RESEARCH_RULES.md 0.7's explicit discipline against re-specifying a hypothesis's sign after seeing a
result, this wrong-signed near-miss is disclosed honestly and **not** flipped into a same-session
"crowded short-vol predicts continuation" claim — a genuinely fresh, independently pre-registered test
of that specific reversed claim would require its own future session, not an on-the-spot flip here. One
plausible, undecided explanation, not chased further: a single "Volmageddon"-style event is a rare tail
occurrence that a routine tercile-based weekly test is not well-suited to detect — the mechanism may be
real but expressed only in genuine 2+ standard-deviation extremes far outside the top/bottom tercile
this quick check used, a distinct construction from what was tested here.

## Disposition

**Closed at the Discovery stage.** Not escalated to a formal hypothesis — neither the general
correlation nor the mechanism's own sharpest asymmetric prediction shows a result worth spending one of
this project's scarce remaining trials on (RESEARCH_RULES.md 0.7/0.21). A genuinely more extreme threshold
(2-sigma, matching this project's own already-established tail-extremity convention from the equity-
index COT and single-day-return-extreme families) is named as a legitimate, distinct future candidate
if this specific mechanism is revisited, given the disclosed power limitation above — not performed
here.

## What does not change

No prior hypothesis's own disposition is affected. MNQ variant budget: 168 of 175 used, 7 remaining,
unaffected.
