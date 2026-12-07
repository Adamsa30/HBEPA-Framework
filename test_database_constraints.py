"""
test_database_constraints.py
Home-Based Employment Preservation Accommodation (HBEPA)
Automated SQL Constraint, Binary Firewall & WORM Immutability Test Suite

Executes live SQL verification using Python's built-in sqlite3 engine:
1. Enforces binary op_verified IN (0, 1) and fixed (30, 60, 90)-day block intervals.
2. Enforces FLSA HBEPA-PRES pay code and productive_work_certified = 0 constraints.
3. Verifies BEFORE UPDATE / BEFORE DELETE WORM triggers block any mutation or deletion
   of historical audit records in immutable_audit_log.
"""

from datetime import datetime, timezone
import hashlib
import sqlite3
import unittest
import uuid

DDL_STATEMENTS = """
CREATE TABLE accommodation_profiles (
    profile_id TEXT PRIMARY KEY,
    employee_id TEXT UNIQUE NOT NULL,
    op_verified INTEGER NOT NULL CHECK (op_verified IN (0, 1)),
    evaluation_interval_days INTEGER NOT NULL CHECK (evaluation_interval_days IN (30, 60, 90)),
    production_duties_exempt INTEGER NOT NULL DEFAULT 1 CHECK (production_duties_exempt = 1)
);

CREATE TABLE timekeeping_entries (
    entry_id TEXT PRIMARY KEY,
    employee_id TEXT NOT NULL,
    labor_classification_code TEXT NOT NULL DEFAULT 'HBEPA-PRES' CHECK (
        labor_classification_code = 'HBEPA-PRES'
    ),
    hours_logged REAL NOT NULL CHECK (hours_logged >= 0),
    productive_work_certified INTEGER NOT NULL DEFAULT 0 CHECK (
        productive_work_certified = 0
    )
);

CREATE TABLE immutable_audit_log (
    event_id TEXT PRIMARY KEY,
    timestamp_utc TEXT NOT NULL,
    action TEXT NOT NULL,
    previous_hash TEXT NOT NULL,
    event_hash TEXT UNIQUE NOT NULL
);

CREATE TRIGGER trg_prevent_audit_update
BEFORE UPDATE ON immutable_audit_log
BEGIN
    SELECT RAISE(ABORT, 'HBEPA_WORM_VIOLATION: immutable_audit_log is strictly append-only.');
END;

CREATE TRIGGER trg_prevent_audit_delete
BEFORE DELETE ON immutable_audit_log
BEGIN
    SELECT RAISE(ABORT, 'HBEPA_WORM_VIOLATION: immutable_audit_log records cannot be deleted.');
END;
"""

class TestHBEPADatabaseConstraints(unittest.TestCase):
    """Verifies database-level privacy, FLSA, and WORM tamper-evidence invariants."""

    def setUp(self) -> None:
        self.conn = sqlite3.connect(":memory:")
        self.conn.executescript(DDL_STATEMENTS)

    def tearDown(self) -> None:
        self.conn.close()

    def test_valid_accommodation_and_timekeeping_insert(self) -> None:
        self.conn.execute(
            "INSERT INTO accommodation_profiles VALUES (?, ?, ?, ?, ?)",
            (str(uuid.uuid4()), "EMP-2026-0042", 1, 90, 1),
        )
        self.conn.execute(
            "INSERT INTO timekeeping_entries VALUES (?, ?, ?, ?, ?)",
            (str(uuid.uuid4()), "EMP-2026-0042", "HBEPA-PRES", 8.0, 0),
        )
        row = self.conn.execute(
            "SELECT labor_classification_code, productive_work_certified FROM timekeeping_entries"
        ).fetchone()
        self.assertEqual(row, ("HBEPA-PRES", 0))

    def test_rejects_non_binary_op_verified_and_invalid_block_days(self) -> None:
        with self.assertRaises(sqlite3.IntegrityError):
            self.conn.execute(
                "INSERT INTO accommodation_profiles VALUES (?, ?, ?, ?, ?)",
                (str(uuid.uuid4()), "EMP-2026-0088", 2, 90, 1),
            )
        with self.assertRaises(sqlite3.IntegrityError):
            self.conn.execute(
                "INSERT INTO accommodation_profiles VALUES (?, ?, ?, ?, ?)",
                (str(uuid.uuid4()), "EMP-2026-0089", 1, 45, 1),
            )

    def test_rejects_false_certification_of_productive_work(self) -> None:
        with self.assertRaises(sqlite3.IntegrityError):
            self.conn.execute(
                "INSERT INTO timekeeping_entries VALUES (?, ?, ?, ?, ?)",
                (str(uuid.uuid4()), "EMP-2026-0042", "HBEPA-PRES", 8.0, 1),
            )
        with self.assertRaises(sqlite3.IntegrityError):
            self.conn.execute(
                "INSERT INTO timekeeping_entries VALUES (?, ?, ?, ?, ?)",
                (str(uuid.uuid4()), "EMP-2026-0042", "REG-PROD", 8.0, 0),
            )

    def test_worm_triggers_block_audit_update_and_delete(self) -> None:
        ev_id = str(uuid.uuid4())
        ts = datetime.now(timezone.utc).isoformat()
        prev_h = "0" * 64
        ev_h = hashlib.sha256(f"{ev_id}|{ts}|{prev_h}".encode("utf-8")).hexdigest()

        self.conn.execute(
            "INSERT INTO immutable_audit_log VALUES (?, ?, ?, ?, ?)",
            (ev_id, ts, "AUTHENTICATED_VPN_MFA_CLOCK_IN", prev_h, ev_h),
        )

        with self.assertRaises(sqlite3.IntegrityError):
            self.conn.execute(
                "UPDATE immutable_audit_log SET action = 'TAMPERED_ACTION' WHERE event_id = ?",
                (ev_id,),
            )

        with self.assertRaises(sqlite3.IntegrityError):
            self.conn.execute(
                "DELETE FROM immutable_audit_log WHERE event_id = ?",
                (ev_id,),
            )

if __name__ == "__main__":
    unittest.main(verbosity=2)
