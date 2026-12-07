"""
database_cleanup_cron.py
Home-Based Employment Preservation Accommodation (HBEPA)
Gate 4 (TOM-2026-v1.5) T-14 Days Recertification & Data Retention Cron Daemon

Automates:
1. T-14 Days recertification boundary detection & 14-day administrative grace-window routing.
2. Immediate memory purge of ephemeral mTLS 1.3 Secure Messaging Broker tokens.
3. Cryptographic erasure of expired clinical records past statutory retention limits.
4. Strict preservation of immutable WORM attendance/payroll audit trails and enforcement
   of the Non-Termination Guardrail.
"""

from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from typing import Dict, List
import hashlib
import json
import uuid


@dataclass
class AccommodationBlockRecord:
    employee_id: str
    block_days: int
    expiration_utc: datetime
    status: str  # "Authorized", "Grace_Period_14d", "Pending_Interactive_Review"
    grace_window_active: bool = False


@dataclass
class EphemeralBrokerToken:
    token_id: str
    employee_id: str
    issued_at_utc: datetime
    handshake_completed: bool


@dataclass
class ClinicalVaultEntry:
    vault_id: str
    employee_id: str
    retention_expires_utc: datetime
    encrypted_blob_hash: str
    erased: bool = False


class HBEPADatabaseCleanupCron:
    """Scheduled maintenance & Gate 4 recertification daemon (TOM-2026-v1.5)."""

    def __init__(self):
        self.audit_trail: List[Dict[str, str]] = []

    def _log_event(self, action: str, target_id: str, details: str) -> None:
        prev_hash = self.audit_trail[-1]["event_hash"] if self.audit_trail else "0" * 64
        timestamp = datetime.now(timezone.utc).isoformat()
        payload = json.dumps(
            {
                "action": action,
                "target_id": target_id,
                "timestamp": timestamp,
                "details": details,
                "prev_hash": prev_hash,
            },
            sort_keys=True,
        )
        event_hash = hashlib.sha256(payload.encode("utf-8")).hexdigest()
        self.audit_trail.append(
            {
                "event_id": str(uuid.uuid4()),
                "timestamp": timestamp,
                "action": action,
                "target_id": target_id,
                "details": details,
                "prev_hash": prev_hash,
                "event_hash": event_hash,
            }
        )

    def evaluate_t14_recertification(
        self, blocks: List[AccommodationBlockRecord], now_utc: datetime
    ) -> List[AccommodationBlockRecord]:
        """
        Triggers T-14 Days Status Sync Daemon check.
        Enforces 14-day grace period and Non-Termination Guardrail on expiration.
        """
        for block in blocks:
            days_remaining = (block.expiration_utc - now_utc).days

            if days_remaining <= 0 and not block.grace_window_active:
                block.status = "Grace_Period_14d"
                block.grace_window_active = True
                self._log_event(
                    action="ACTIVATED_14_DAY_GRACE_WINDOW",
                    target_id=block.employee_id,
                    details="Block reached boundary; network persistence & HBEPA-PRES payroll kept active during 14-day telehealth grace window.",
                )
            elif days_remaining <= -14 and block.grace_window_active:
                block.status = "Pending_Interactive_Review"
                self._log_event(
                    action="MANDATORY_INTERACTIVE_REVIEW_TRIGGERED",
                    target_id=block.employee_id,
                    details="NON-TERMINATION GUARDRAIL: Grace window elapsed; routed to human-led HR interactive review (Form HBEPA-202). Auto-termination blocked.",
                )
            elif 0 < days_remaining <= 14:
                self._log_event(
                    action="T14_RECERTIFICATION_TOKEN_DISPATCHED",
                    target_id=block.employee_id,
                    details=f"{days_remaining} days remaining; dispatched anonymized mTLS 1.3 query to Isolated Occupational Health Broker.",
                )
        return blocks

    def purge_ephemeral_broker_tokens(
        self, tokens: List[EphemeralBrokerToken], now_utc: datetime
    ) -> List[EphemeralBrokerToken]:
        """Purges completed or expired (> 5 min) mTLS 1.3 broker tokens from memory."""
        retained: List[EphemeralBrokerToken] = []
        for token in tokens:
            age_seconds = (now_utc - token.issued_at_utc).total_seconds()
            if token.handshake_completed or age_seconds > 300:
                self._log_event(
                    action="PURGED_EPHEMERAL_BROKER_TOKEN",
                    target_id=token.token_id,
                    details="Zero persistent disk storage enforced; binary DPI handshake token wiped.",
                )
            else:
                retained.append(token)
        return retained

    def purge_expired_clinical_records(
        self, vault_entries: List[ClinicalVaultEntry], now_utc: datetime
    ) -> List[ClinicalVaultEntry]:
        """
        Applies cryptographic erasure to expired VLAN-40 clinical records while leaving
        VLAN-20 WORM attendance/payroll audit logs completely untouched.
        """
        for entry in vault_entries:
            if not entry.erased and now_utc >= entry.retention_expires_utc:
                entry.encrypted_blob_hash = "CRYPTO_ERASED_HSM_KEY_DESTROYED"
                entry.erased = True
                self._log_event(
                    action="CLINICAL_RECORD_CRYPTOGRAPHICALLY_ERASED",
                    target_id=entry.vault_id,
                    details="Expired Gate 1 clinical record purged via HSM key destruction; WORM payroll audit trail preserved intact.",
                )
        return vault_entries


if __name__ == "__main__":
    now = datetime.now(timezone.utc)
    daemon = HBEPADatabaseCleanupCron()

    sample_blocks = [
        AccommodationBlockRecord("EMP-2026-0042", 90, now + timedelta(days=10), "Authorized"),
        AccommodationBlockRecord("EMP-2026-0088", 60, now - timedelta(days=1), "Authorized"),
    ]
    sample_tokens = [
        EphemeralBrokerToken("TOK-9A1B2C", "EMP-2026-0042", now - timedelta(minutes=2), handshake_completed=True),
    ]
    sample_vault = [
        ClinicalVaultEntry("VAULT-001", "EMP-2025-0011", now - timedelta(days=1), "a94a8fe5ccb19ba61c4c0873d391e987982fbbd3"),
    ]

    daemon.evaluate_t14_recertification(sample_blocks, now)
    remaining_tokens = daemon.purge_ephemeral_broker_tokens(sample_tokens, now)
    daemon.purge_expired_clinical_records(sample_vault, now)

    print(f"[Cron] Active Ephemeral Tokens Remaining: {len(remaining_tokens)}")
    print(f"[Cron] Immutable Audit Events Recorded: {len(daemon.audit_trail)}")
    for event in daemon.audit_trail:
        print(f"  - {event['action']} ({event['target_id']}): {event['details']}")
