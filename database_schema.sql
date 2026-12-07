-- ============================================================================
-- database_schema.sql
-- Home-Based Employment Preservation Accommodation (HBEPA)
-- Enterprise PostgreSQL / ANSI SQL DDL Schema with VLAN & Clinical Isolation
--
-- Principal Architect: Anna Rashae Adamina
-- Zenodo DOI Series: 10.5281/zenodo.24776986 (v7.0) | 10.5281/zenodo.24218019
--
-- ARCHITECTURAL ENFORCEMENT:
-- 1. Logical schema separation between Zone 3 (hbepa_clinical_vault) and
--    Zone 2 (hbepa_enterprise_core) with ZERO cross-zone foreign keys.
-- 2. Strict binary output constraints on Gate 1 -> Gate 2 routing.
-- 3. Database-level WORM trigger prohibiting UPDATE/DELETE on immutable_audit_log.
-- ============================================================================

CREATE EXTENSION IF NOT EXISTS "pgcrypto";

-- Separate logical schemas mirroring VLAN-40 (Clinical) and VLAN-20 (Enterprise)
CREATE SCHEMA IF NOT EXISTS hbepa_clinical_vault;
CREATE SCHEMA IF NOT EXISTS hbepa_enterprise_core;

-- ============================================================================
-- ZONE 3 (VLAN-40 AIR-GAPPED CLINICAL VAULT): Gate 1 Clinical Submissions
-- ============================================================================
CREATE TABLE IF NOT EXISTS hbepa_clinical_vault.clinical_submissions (
    vault_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    employee_id VARCHAR(32) NOT NULL,
    has_qualifying_condition BOOLEAN NOT NULL,
    functional_limitations_summary BYTEA NOT NULL, -- AES-256 HSM-encrypted ciphertext
    driver_education_completed BOOLEAN NOT NULL,
    expected_duration_days INTEGER NOT NULL CHECK (expected_duration_days IN (30, 60, 90)),
    binary_determination VARCHAR(32) NOT NULL CHECK (
        binary_determination IN ('Eligible', 'Additional Information Required', 'Not Eligible')
    ),
    created_at_utc TIMESTAMPTZ NOT NULL DEFAULT (NOW() AT TIME ZONE 'UTC'),
    retention_expires_utc TIMESTAMPTZ NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_clinical_employee_id
    ON hbepa_clinical_vault.clinical_submissions (employee_id);

-- ============================================================================
-- ZONE 2 (VLAN-20 CORE HRIS): Gate 2 Accommodation Profiles (Medical-Blind)
-- ============================================================================
CREATE TABLE IF NOT EXISTS hbepa_enterprise_core.accommodation_profiles (
    profile_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    employee_id VARCHAR(32) UNIQUE NOT NULL,
    op_verified SMALLINT NOT NULL CHECK (op_verified IN (0, 1)),
    accommodation_status VARCHAR(40) NOT NULL CHECK (
        accommodation_status IN (
            'Authorized',
            'Grace_Period_14d',
            'Paused_Anomaly',
            'Pending_Interactive_Review',
            'Completed'
        )
    ),
    approved_start_time TIME NOT NULL,
    approved_end_time TIME NOT NULL,
    time_zone VARCHAR(64) NOT NULL DEFAULT 'America/Indiana/Indianapolis',
    evaluation_interval_days INTEGER NOT NULL CHECK (evaluation_interval_days IN (30, 60, 90)),
    effective_date_utc TIMESTAMPTZ NOT NULL,
    review_date_utc TIMESTAMPTZ NOT NULL,
    production_duties_exempt BOOLEAN NOT NULL DEFAULT TRUE
);

-- ============================================================================
-- ZONE 2 (VLAN-20 TIMEKEEPING): Gate 3 Authenticated Presence Entries (FLSA)
-- ============================================================================
CREATE TABLE IF NOT EXISTS hbepa_enterprise_core.timekeeping_entries (
    entry_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    employee_id VARCHAR(32) NOT NULL,
    vpn_session_id VARCHAR(64) NOT NULL,
    mfa_assurance_level VARCHAR(32) NOT NULL CHECK (
        mfa_assurance_level IN ('NIST-800-63-AAL2', 'NIST-800-63-AAL3')
    ),
    clock_in_utc TIMESTAMPTZ NOT NULL,
    clock_out_utc TIMESTAMPTZ NULL,
    labor_classification_code VARCHAR(32) NOT NULL DEFAULT 'HBEPA-PRES' CHECK (
        labor_classification_code = 'HBEPA-PRES'
    ),
    hours_logged NUMERIC(5, 2) NOT NULL DEFAULT 0.00 CHECK (hours_logged >= 0),
    productive_work_certified BOOLEAN NOT NULL DEFAULT FALSE CHECK (
        productive_work_certified = FALSE
    ),
    flagged_for_review BOOLEAN NOT NULL DEFAULT FALSE
);

CREATE INDEX IF NOT EXISTS idx_timekeeping_employee_id
    ON hbepa_enterprise_core.timekeeping_entries (employee_id);

-- ============================================================================
-- ZONE 2 (VLAN-20 WORM SIEM): Tamper-Evident SHA-256 Append-Only Audit Log
-- ============================================================================
CREATE TABLE IF NOT EXISTS hbepa_enterprise_core.immutable_audit_log (
    event_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    timestamp_utc TIMESTAMPTZ NOT NULL DEFAULT (NOW() AT TIME ZONE 'UTC'),
    gate VARCHAR(48) NOT NULL,
    actor_role VARCHAR(64) NOT NULL,
    action VARCHAR(64) NOT NULL,
    previous_hash CHAR(64) NOT NULL,
    event_hash CHAR(64) UNIQUE NOT NULL
);

CREATE OR REPLACE FUNCTION hbepa_enterprise_core.prevent_audit_mutation()
RETURNS TRIGGER AS $$
BEGIN
    RAISE EXCEPTION 'HBEPA_WORM_VIOLATION: immutable_audit_log is strictly append-only.';
END;
$$ LANGUAGE plpgsql;

DROP TRIGGER IF EXISTS trg_prevent_audit_mutation
    ON hbepa_enterprise_core.immutable_audit_log;

CREATE TRIGGER trg_prevent_audit_mutation
    BEFORE UPDATE OR DELETE ON hbepa_enterprise_core.immutable_audit_log
    FOR EACH ROW EXECUTE FUNCTION hbepa_enterprise_core.prevent_audit_mutation();
