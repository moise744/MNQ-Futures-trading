"""Append-only paper-trading ledger (CSV) for the MNQ book -- the missing genuine out-of-sample record.

One row per SIGNAL/TRADE. Rows are only ever appended; an outcome is added by appending a SETTLE row that references the signal id (no edits in place).
Schema: id, ts_logged_utc, kind (SIGNAL|SETTLE), strategy, signal_date, planned_entry_date, direction, contracts, ref_entry, ref_exit, gross_points,
net_usd, note. Prices for SIGNAL rows are reference/planned (the realised paper fill is entered on SETTLE). No lookahead: a SIGNAL row's content must
be computable from data available at the moment it is logged (the day's close), which is enforced by the caller passing only completed-day inputs."""
from __future__ import annotations

import csv
import os
from datetime import datetime, timezone

FIELDS = ["id", "ts_logged_utc", "kind", "strategy", "signal_date", "planned_entry_date", "direction", "contracts",
          "ref_entry", "ref_exit", "gross_points", "net_usd", "note"]


def _next_id(path: str) -> int:
    if not os.path.exists(path):
        return 1
    with open(path, newline="") as f:
        rows = list(csv.DictReader(f))
    return (max(int(r["id"]) for r in rows) + 1) if rows else 1


def append(path: str, **row) -> int:
    """Append one row; returns its id. Raises if a SIGNAL for the same (strategy, signal_date) already exists (idempotent daily runs)."""
    exists = os.path.exists(path)
    if exists and row.get("kind") == "SIGNAL":
        with open(path, newline="") as f:
            for r in csv.DictReader(f):
                if r["kind"] == "SIGNAL" and r["strategy"] == row["strategy"] and r["signal_date"] == str(row["signal_date"]):
                    raise ValueError("signal already logged for %s on %s" % (row["strategy"], row["signal_date"]))
    rid = _next_id(path)
    out = {k: "" for k in FIELDS}
    out.update({k: row[k] for k in row if k in FIELDS})
    out["id"] = rid
    out["ts_logged_utc"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
    with open(path, "a", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        if not exists:
            w.writeheader()
        w.writerow(out)
    return rid


def read(path: str):
    if not os.path.exists(path):
        return []
    with open(path, newline="") as f:
        return list(csv.DictReader(f))
