"""Causal streaming features (RESEARCH_RULES.md Phase 3 / Phase 7).

Every function/class here consumes `engine.canonical` events or
`engine.book_builder.BookBuilder` state only -- never a raw vendor
record, and never anything beyond the current point in a forward-only
replay (RESEARCH_RULES.md 0.13's forward-only discipline). This is shared
research/production code (0.13): nothing here may be reimplemented
separately for live use.
"""
