# PRE-REGISTRATION v24.13 (hunt loop #1): dealer gamma (GEX) and dark-pool index (DIX) as states, Databento MNQ

Written 2026-11-05, before any number.

**Data:** SqueezeMetrics DIX/GEX daily (`data/external_macro/squeezemetrics_dix_gex.csv`, free). PIT: the value for date d is used only from session d+1 (Information-Availability Ledger). Caveat: the file was downloaded later, so vendor back-revision or methodology changes are possible and cannot be checked; disclosed. MNQ: Databento 1-minute RTH bars. Discovery 2020-2022, validation 2023-2025.

**Novelty:** GEX was tested as a regime for scalps (v22.515), for morning→afternoon momentum (v23.63) and for prior-day-level breaks (v23.11), but not for the opening-move strategy ODM1-T. DIX has never been tested in this project.

**G1 (theory-guided): ODM1-T is stronger when dealer gamma is low.** Mechanism: dealers short (or less long) gamma hedge in the direction of the move, amplifying trends; long-gamma dealers dampen them. State = prior-day GEX rank vs the prior 250 sessions (causal); LOW = bottom tercile, HIGH = top tercile. Statistic: mean ODM1-T R on LOW days minus HIGH days (frozen ODM1-T, `odm1t_mid_tier.tiers` TOP). Pass: LOW − HIGH > 0 in BOTH 2020-22 and 2023-25, and a pooled one-sided Welch p < .05.

**G2 (published claim, staleness gate flagged): high DIX → better next RTH session for a long.** DIX z = (DIX − its prior-60-day mean) / prior-60-day sd, as of the prior day; HIGH = above its causal 2/3 quantile (prior 250 sessions). Trade: long the RTH session (09:30 open → 15:59 close), cost 1.5 pt. Statistic: mean net on HIGH days minus mean net on all other days (Welch). Pass: excess > 0 and HIGH net > 0 in BOTH halves, and a pooled one-sided p < .05.

**Family:** G1 and G2, Holm over 2 on the pooled p-values. Year-by-year shown.

**Sealed:** G1 uses the ODM1 family, so S2 is not available. If G2 passes, its single frozen rule gets one shot on 2026 Jan-May (sign check: HIGH net > 0).

**No rescue:** no other tercile cut, lag or window is tried if these fail.
