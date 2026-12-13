"""Adapter layer (RESEARCH_RULES.md 0.18).

The only package in this project permitted to import a vendor SDK. Every
module here converts one vendor's raw records into `engine.canonical`
events. Nothing outside this package may import `databento`,
`databento_dbn`, or (once it exists) a Rithmic client.
"""
