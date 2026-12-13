# PREREG v23.99: Overnight reversal of end-of-day pressure (owner: overnight holds allowed)

**Written 2026-10-11, before running.**

**Owner decision (2026-10-11):** for this investigation, overnight holds are allowed ("don't care about overnight"). This relaxes the §3 intraday-deployment objective for this family only; it is recorded in the revision log.

## Background (v23.97)
- The last-half-hour move (15:29 → 15:59) tends to **reverse overnight** (close → next 09:30 open).
- 2012-2019 CFD + MNQ 2020-2025: rho −0.048. By sub-period: 2012-15 −0.03, 2016-19 +0.003, 2020-22 −0.11, 2023-25 −0.05.
- **Known weakness, disclosed:** it was absent in 2016-19 (a 2020s-only risk, like 7 earlier patterns).
- **Mechanism (Baltussen, Da & Soebhag 2024):** forced end-of-day flows push the price and are later undone.
- **Mechanism prediction:**
  - Leveraged-ETF rebalancing is proportional to the **whole day's return**, so the full-day move should also reverse overnight.
  - Leveraged-Nasdaq ETF assets grew strongly after about 2018, so the effect should be larger in the 2020s.

## Data
- MNQ 24-hour 1-minute bars, 2020-2025 (`reports/_intraday_cache/mnq_1m_24h.pkl`, key `old`, front month, roll-adjusted per year).
- Nights spanning a year boundary are dropped (the yearly roll-adjusted pieces join there).
- 2026 Jan-May (key `new`) is **not loaded** in discovery. It is the sealed one-shot set (S2) for the frozen rule; this family has never touched it.

## Signals (known at the 15:59 close)
- **E:** last-half-hour return, 15:29 close → 15:59 close (bp).
- **D:** full-day return, 09:30 open → 15:59 close (bp; the leveraged-ETF mechanism).
- **Causal terciles:** cut-offs from the prior 250 nights. The trade **fades** the top tercile (short) and the bottom tercile (long).

## Trade
- **Entry:** the 16:00 bar's open (one minute after the signal).
- **Exit:** the next session's 09:30 bar open. The position is held through the 17:00-18:00 halt and, on Fridays, through the weekend (Friday nights reported separately).
- **Cost:** 2.0 MNQ points per round trip (the overnight rate, §20).
- **$ figure:** 1 micro = $2 per point.

## Discovery criteria (family = E and D; Holm across 2)
- Spearman rho(signal, overnight return) < 0, pooled one-sided p < .05 after Holm, negative in **both** 2020-22 and 2023-25.
- The fade trade is net > 0 in both halves.
- **Dose-response:** fade results by signal quintile should be largest at the extremes.

## Descriptive
- **Timing:** where the reversal happens:
  - 16:00-16:59 (post-close);
  - 18:00-02:59 (Asia);
  - 03:00-08:29 (Europe);
  - 08:30-09:29 (US pre-open).
- Monday-to-Thursday nights vs Friday nights.
- Win rate, worst night, drawdown, $ per night and per month.
- Overlap with D vs E.

## Freeze and confirmation
- **If at least one signal passes:** freeze the single rule with the larger pooled t, unchanged. Test it **once** on S2 (MNQ 2026 Jan-May, about 100 nights).
- **S2 pass criteria:** net > 0 and same sign. This is underpowered; a sign check only, not proof.
- **No rescue:** no other windows, entry times or thresholds after seeing results.

## Discovery result and freeze (written after discovery, before S2 is loaded)
- **Discovery (MNQ 2020-25, 1,475 nights).** E passes: rho −0.087 (Holm .0008); negative in both halves (−0.109 / −0.056). The fade trade is +7.59 pt per night, positive in both halves.
- **D fails:** no reversal of the full-day move. So the leveraged-ETF mechanism prediction is NOT supported → **MECHANISM UNRESOLVED**.
- **Frozen rule OER1:**
  - E = 15:29 → 15:59 return.
  - Causal tercile cut-offs from the prior 250 nights. For 2026, the warm-up uses the 2025 nights (causal).
  - Fade: short the top tercile, long the bottom tercile.
  - Entry at the 16:00 bar open; exit at the next 09:30 bar open; cost 2.0 points.
- **S2 run rules (fixed now):**
  - MNQ 2026 Jan-May (`new`), one shot.
  - **Roll guard:** nights from 2026-03-10 to 2026-03-20 inclusive are excluded (the March roll; the 2026 bars switch to each day's dominant contract). This rule is fixed by the calendar, not by outcomes.
  - Nights missing the 15:29/15:59/16:00/09:30 bars are skipped.
  - **Pass (sign check, underpowered):** net mean > 0 and rho(E, overnight) < 0.
