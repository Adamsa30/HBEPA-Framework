"""
test_integration_pipeline.py
Home-Based Employment Preservation Accommodation (HBEPA)
Cross-Module End-to-End Integration Pipeline Test Suite

Exercises all core HBEPA Python modules together using Python's built-in unittest:
1. mock_clinical_callback_server: Verifies Gate 1 -> Gate 2 DPI binary stripping.
2. process_hbepa_validation_gates: Verifies 4-gate cohort validation & routing.
3. process_hbepa_disconnect_events: Verifies non-punitive ISP drop Administrative Hold.
4. weekly_reconciliation: Verifies FLSA HBEPA-PRES payroll batching & retry logic.
5. database_cleanup_cron & simulate_end_to_end_session: Verifies T-14 grace windows,
   HSM cryptographic erasure, and tamper-evident SHA-256 WORM chain verification.
"""

from datetime import datetime, timedelta, timezone
import unittest

from database_cleanup_cron import (
    AccommodationBlockRecord,
    ClinicalVaultEntry,
    EphemeralBrokerToken,
    HBEPADatabaseCleanupCron,
)
from mock_clinical_callback_server import run_self_test as run_broker_self_test
from process_hbepa_disconnect_events import HBEPADisconnectProcessor, VPNDisconnectEvent
from process_hbepa_validation_gates import CandidateGateInput, HBEPABatchGateProcessor
from simulate_end_to_end_session import EndToEndHBEPASimulator
from weekly_reconciliation import WeeklyFLSAReconciliationEngine, WeeklyShiftRecord

class TestHBEPAIntegrationPipeline(unittest.TestCase):
    """End-to-end verification across clinical firewall, gates, disconnect triage, and payroll."""

    def test_01_clinical_broker_dpi_firewall(self) -> None:
        status_code, payload = run_broker_self_test()
        self.assertEqual(status_code, 200)
        self.assertEqual(payload["op_verified"], 1)
        self.assertEqual(payload["binary_determination"], "Eligible")
        self.assertNotIn("clinical_diagnosis", payload)

    def test_02_multi_gate_cohort_validation(self) -> None:
        processor = HBEPABatchGateProcessor()
        cohort = [
            CandidateGateInput("EMP-2026-0042", True, False, True, "NIST-800-63-AAL2", True, 8.0),
            CandidateGateInput("EMP-2026-0088", True, False, True, "NONE", False, 8.0),
        ]
        results = processor.process_batch(cohort)
        self.assertEqual(results[0].gate4_payroll_code, "HBEPA-PRES")
        self.assertEqual(results[0].approved_hbepa_pres_hours, 8.0)
        self.assertFalse(results[0].productive_work_certified)
        self.assertEqual(results[1].gate4_payroll_code, "PENDING_SUPPORTIVE_REVIEW")

    def test_03_non_punitive_disconnect_and_weekly_flsa_sync(self) -> None:
        now = datetime.now(timezone.utc)
        disc_proc = HBEPADisconnectProcessor()
        dispositions = disc_proc.process_events(
            [VPNDisconnectEvent("DISC-101", "EMP-2026-0088", "VPN-999", "ISP_LINK_DROP", now, True)]
        )
        self.assertEqual(dispositions[0].payroll_hold_status, "Administrative_Hold_HBEPA_PRES_Preserved")
        self.assertTrue(dispositions[0].auto_termination_blocked)

        reconciler = WeeklyFLSAReconciliationEngine(max_retries=2, base_delay_seconds=0.001)
        shifts = [
            WeeklyShiftRecord("S1", "EMP-2026-0042", "2026-12-07", 8.0, True, True, True),
            WeeklyShiftRecord("S2", "EMP-2026-0088", "2026-12-07", 8.0, False, True, True),
        ]
        batch = reconciler.reconcile_week("2026-12-11", shifts)
        self.assertTrue(reconciler.transmit_batch_with_retry("2026-12-11", batch, simulate_flaky=True))
        self.assertEqual(batch[0].verified_hbepa_pres_hours, 8.0)
        self.assertEqual(batch[1].held_entries_for_review, ["S2"])

    def test_04_t14_grace_window_and_e2e_worm_chain(self) -> None:
        now = datetime.now(timezone.utc)
        cron = HBEPADatabaseCleanupCron()
        blocks = [AccommodationBlockRecord("EMP-2026-0088", 60, now - timedelta(days=1), "Authorized")]
        tokens = [EphemeralBrokerToken("TOK-1", "EMP-2026-0042", now, handshake_completed=True)]
        vault = [ClinicalVaultEntry("V-1", "EMP-2025-0011", now - timedelta(days=1), "deadbeef")]

        cron.evaluate_t14_recertification(blocks, now)
        remaining = cron.purge_ephemeral_broker_tokens(tokens, now)
        cron.purge_expired_clinical_records(vault, now)

        self.assertEqual(blocks[0].status, "Grace_Period_14d")
        self.assertEqual(len(remaining), 0)
        self.assertTrue(vault[0].erased)

        sim = EndToEndHBEPASimulator()
        summary = sim.run_simulation()
        self.assertTrue(summary["worm_chain_verified"])

if __name__ == "__main__":
    unittest.main(verbosity=2)
