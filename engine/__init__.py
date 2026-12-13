"""Shared research/production engine (RESEARCH_RULES.md 0.13).

One canonical event model, one book builder, one queue tracker, one
feature library, one decision function -- imported identically by
research and (eventually) live code. Nothing in this package may import
a vendor SDK (`databento`, a future Rithmic client) except the adapter
modules under `engine.adapters`, which are the sole permitted boundary
(0.18).
"""
