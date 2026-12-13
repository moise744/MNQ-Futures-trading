"""Best-case/worst-case fill-price brackets for OHLCV-bar-resolution execution
research (RESEARCH_RULES.md 0.4).

Mechanism-agnostic, general-purpose infrastructure -- built now, ahead of any
specific validated strategy, because RESEARCH_RULES.md 0.4 states an unconditional
requirement that has never been operationalized: *"any fill assumption... is
an approximation, and the size of that approximation's uncertainty must be
estimated and reported (e.g., a best-case/worst-case bracket on the fill
price)... not silently assumed away."* Flagged as an open requirement since
Phase 1 (`reports/PHASE1_KNOWLEDGE_MAP.md`, `reports/PHASE1_AFML_NOTES.md`)
and never built. This module does not assume, and is not tied to, any
particular Phase 5 mechanism -- it takes an order type, a trigger/limit
price, and a bar's OHLC, and returns a bracket. Whichever mechanism
eventually validates, if any, needs exactly this when Phase 7 (execution-
method research) begins.

**What OHLCV bars cannot resolve, and this module does not pretend to**:
intra-bar fill *timing*, queue position, partial fills, and (for limit
orders specifically) fill *probability* at all. The brackets below bound the
*price* uncertainty only, for a fill assumed to have occurred; they are not
a substitute for Phase 7's own eventual honest treatment of whether a
realistic order would have filled at all.
"""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class FillBracket:
    triggered: bool                  # did this bar's range cross the trigger/limit price at all?
    best_case: float | None          # most favorable plausible fill price, or None if not triggered
    worst_case: float | None         # least favorable plausible fill price, or None if not triggered
    gapped: bool = False             # True if the bar OPENED already past the trigger (no fill at the
                                      # trigger price was ever possible -- the open itself is the anchor)


def stop_order_fill_bracket(
    open_: float, high: float, low: float, close: float, trigger_price: float, side: int,
) -> FillBracket:
    """`side`: +1 for a buy-stop (triggers on price rising to `trigger_price`,
    "worse" = higher fill), -1 for a sell-stop (triggers on price falling to
    `trigger_price`, "worse" = lower fill). Once triggered, a stop order
    becomes a market order -- the actual fill can be anywhere between the
    trigger price and the bar's extreme in the adverse direction, since
    OHLC alone cannot reveal exactly when within the bar the trigger was
    first touched relative to how far price ran afterward.
    """
    if side not in (1, -1):
        raise ValueError("side must be +1 (buy-stop) or -1 (sell-stop)")

    if side == 1:
        triggered = high >= trigger_price
        gapped = open_ >= trigger_price
        if not triggered:
            return FillBracket(triggered=False, best_case=None, worst_case=None)
        if gapped:
            return FillBracket(triggered=True, best_case=open_, worst_case=high, gapped=True)
        return FillBracket(triggered=True, best_case=trigger_price, worst_case=high, gapped=False)
    else:
        triggered = low <= trigger_price
        gapped = open_ <= trigger_price
        if not triggered:
            return FillBracket(triggered=False, best_case=None, worst_case=None)
        if gapped:
            return FillBracket(triggered=True, best_case=open_, worst_case=low, gapped=True)
        return FillBracket(triggered=True, best_case=trigger_price, worst_case=low, gapped=False)


def limit_order_fill_bracket(
    high: float, low: float, limit_price: float, side: int,
) -> FillBracket:
    """`side`: +1 for a buy-limit (rests below market, fills if the bar's low
    reaches it or better), -1 for a sell-limit (rests above market, fills if
    the bar's high reaches it or better). A limit order that fills, by
    definition, fills AT ITS LIMIT PRICE OR BETTER -- so the price bracket
    collapses to a single point (no price-slippage uncertainty), unlike a
    stop order. **This says nothing about whether it would actually have
    filled in reality** (queue position, size available at that price,
    partial fills) -- that fill-PROBABILITY uncertainty is real, likely
    material for a passive order, and is NOT resolvable from OHLC bars at
    all; it is a documented limitation of this bracket, not something this
    function computes or estimates.
    """
    if side not in (1, -1):
        raise ValueError("side must be +1 (buy-limit) or -1 (sell-limit)")

    triggered = (low <= limit_price) if side == 1 else (high >= limit_price)
    if not triggered:
        return FillBracket(triggered=False, best_case=None, worst_case=None)
    return FillBracket(triggered=True, best_case=limit_price, worst_case=limit_price)
