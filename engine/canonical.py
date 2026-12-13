"""Canonical event model (RESEARCH_RULES.md 0.18).

Owned by this project, not by either vendor. The rule this module exists
to serve: no code outside the adapter layer ever touches a raw vendor
record, from either vendor. Everything downstream -- book builder, queue
tracker, feature library, decision function -- speaks only this model.

Status as of this writing (v14.0 reset, adapter_databento_pre first cut):
only the Databento side exists. RESEARCH_RULES.md 0.18 requires the canonical
model to eventually be defined at the *intersection* of what both
Databento and Rithmic can express -- a field Databento provides but
Rithmic cannot is untradeable in any live strategy rule (0.22). That
intersection cannot be determined until adapter_rithmic exists, which is
blocked on verification item V1 (does R|Protocol expose order-by-order
data?). Until then, every mutation below is necessarily Databento-shaped,
and every field is a candidate to be dropped or reclassified
research-only once the Rithmic side is built. `source_vendor` and
`raw_action` exist specifically so that day is auditable rather than a
silent assumption.
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum


class CanonicalAction(str, Enum):
    """Open enumeration (RESEARCH_RULES.md 0.18): new vendor action codes must
    decode to UNKNOWN, never crash and never silently coerce to a known
    member."""

    ADD = "ADD"
    CANCEL = "CANCEL"
    MODIFY = "MODIFY"
    TRADE = "TRADE"
    FILL = "FILL"
    CLEAR = "CLEAR"
    UNKNOWN = "UNKNOWN"


class CanonicalSide(str, Enum):
    BID = "BID"
    ASK = "ASK"
    NONE = "NONE"
    UNKNOWN = "UNKNOWN"


@dataclass(frozen=True, slots=True)
class Mutation:
    """One book mutation, in the intersection-pending canonical shape.

    price is in instrument points (e.g. MNQ index points), not the
    vendor's fixed-point integer representation -- that conversion is an
    adapter responsibility so nothing downstream ever sees vendor units.
    """

    action: CanonicalAction
    side: CanonicalSide
    price: float | None       # None when undefined (e.g. CLEAR, TRADE-without-price)
    size: int | None          # contracts; None when undefined
    order_id: int
    instrument_id: int
    channel_id: int
    ts_event: int              # exchange event time, ns since epoch (UTC)
    sequence: int              # vendor sequence number, scoped to channel_id
    source_vendor: str
    raw_action: str            # original vendor code, kept for open-enum audit
    raw_flags: int = 0
    is_snapshot: bool = False  # vendor-agnostic: this mutation is part of a
                                # book-state snapshot/replay, not the live
                                # incremental mutation stream. Verified
                                # empirically (Databento): sequence numbers
                                # within a snapshot are NOT guaranteed
                                # monotonic, since a snapshot is a state dump
                                # ordered by book structure, not by the
                                # original arrival order of the orders it
                                # describes. Consumers that enforce sequence
                                # monotonicity must exempt snapshot mutations.


@dataclass(frozen=True, slots=True)
class CanonicalEvent:
    """An ordered set of book mutations plus an explicit completion marker
    (RESEARCH_RULES.md 0.18). Features are computed and decisions made only at
    the boundary of a *complete* event -- never mid-event.
    """

    mutations: tuple[Mutation, ...]
    ts_event: int               # = last mutation's ts_event
    is_complete: bool
    source_vendor: str
    first_sequence: int
    last_sequence: int

    @property
    def instrument_ids(self) -> frozenset[int]:
        return frozenset(m.instrument_id for m in self.mutations)

    @property
    def channel_ids(self) -> frozenset[int]:
        return frozenset(m.channel_id for m in self.mutations)
