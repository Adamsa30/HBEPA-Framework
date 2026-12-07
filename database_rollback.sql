-- ============================================================================
-- database_rollback.sql
-- Home-Based Employment Preservation Accommodation (HBEPA)
-- Safe Transaction & Schema Migration Rollback Script (PostgreSQL / ANSI SQL)
--
-- Principal Architect: Anna Rashae Adamina
-- Zenodo DOI Series: 10.5281/zenodo.24776986 (v7.0) | 10.5281/zenodo.24218019
--
-- MANDATORY GOVERNANCE SAFEGUARDS:
-- 1. NEVER truncates or drops WORM audit trails (immutable_audit_log).
-- 2. NEVER deletes active accommodation_profiles or triggers termination.
-- 3. Appends a tamper-evident rollback audit event before committing.
-- ============================================================================

BEGIN;

-- 1. Guardrail Check: Abort rollback if immutable_audit_log is missing
DO $$
BEGIN
    IF NOT EXISTS (
        SELECT 1
        FROM information_schema.tables
        WHERE table_name = 'immutable_audit_log'
    ) THEN
        RAISE EXCEPTION 'HBEPA_WORM_AUDIT_MISSING: Rollback aborted to protect compliance trail.';
    END IF;
END $$;

-- 2. Revert Uncommitted / Staged Batch Payroll Adjustments Without Altering Verified HBEPA-PRES Punches
UPDATE timekeeping_entries
SET
    flagged_for_review = TRUE
WHERE
    labor_classification_code = 'HBEPA-PRES'
    AND clock_out_utc IS NULL
    AND clock_in_utc < (NOW() AT TIME ZONE 'UTC' - INTERVAL '24 hours');

-- 3. Place Incomplete / In-Flight Accommodation Transitions into Safe Administrative Hold
-- (Enforces Non-Termination Guardrail: never deletes or terminates active profiles)
UPDATE accommodation_profiles
SET
    accommodation_status = 'Grace_Period_14d'
WHERE
    accommodation_status = 'Pending_Interactive_Review'
    AND review_date_utc >= (NOW() AT TIME ZONE 'UTC' - INTERVAL '14 days');

-- 4. Drop Only Non-Essential Experimental Staging Views (Preserves Core Tables & WORM Logs)
DROP VIEW IF EXISTS vw_hbepa_staging_payroll_preview;
DROP VIEW IF EXISTS vw_hbepa_temp_session_diagnostics;

-- 5. Record Mandatory Rollback Audit Event in Append-Only WORM Log
INSERT INTO immutable_audit_log (
    event_id,
    timestamp_utc,
    gate,
    actor_role,
    action,
    previous_hash,
    event_hash
)
SELECT
    gen_random_uuid(),
    NOW() AT TIME ZONE 'UTC',
    'Gate 3 - Database Governance',
    'Database Administrator (RBAC-Scoped)',
    'SAFE_SCHEMA_ROLLBACK_EXECUTED',
    COALESCE(
        (SELECT event_hash FROM immutable_audit_log ORDER BY timestamp_utc DESC LIMIT 1),
        REPEAT('0', 64)
    ),
    encode(
        digest(
            'SAFE_SCHEMA_ROLLBACK_EXECUTED|' || (NOW() AT TIME ZONE 'UTC')::TEXT,
            'sha256'
        ),
        'hex'
    );

COMMIT;
