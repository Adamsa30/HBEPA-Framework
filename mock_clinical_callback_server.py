"""
mock_clinical_callback_server.py
Home-Based Employment Preservation Accommodation (HBEPA)
Sandbox Gate 1 Clinical Vault & DPI Binary String Broker HTTP Server

Implements the Operational Data Firewall contract (api_specification.md):
1. Accepts minimum-necessary clinical certifications at POST /v1/clinical/evaluations
   into an isolated in-memory VLAN-40 vault (never exposed downstream).
2. Exposes GET /v1/broker/eligibility/{employee_id}, applying a Deep Packet Inspection
   (DPI) schema filter that strips all diagnostic/transcript fields and returns
   STRICTLY {"employee_id", "op_verified", "binary_determination",
   "recommended_block_days", "evaluated_at_utc"}.
3. Includes a self-contained --self-test mode using only Python's standard library.
"""

from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, HTTPServer
from typing import Any, Dict, Tuple
import hashlib
import json
import sys
import threading
import urllib.request

ALLOWED_BROKER_SCHEMA = {
    "employee_id",
    "op_verified",
    "binary_determination",
    "recommended_block_days",
    "evaluated_at_utc",
}

ISOLATED_CLINICAL_VAULT: Dict[str, Dict[str, Any]] = {}

def apply_dpi_binary_filter(employee_id: str, vault_record: Dict[str, Any]) -> Dict[str, Any]:
    """
    Deep Packet Inspection (DPI) outbound boundary filter:
    Strips all raw diagnoses, clinician notes, and driver-education transcripts,
    emitting strictly the flat binary schema allowed into Zone 2 (Core HRIS).
    """
    is_eligible = bool(vault_record.get("has_qualifying_condition")) and not bool(
        vault_record.get("driver_education_completed", False)
    )
    raw_outbound = {
        "employee_id": employee_id,
        "op_verified": 1 if is_eligible else 0,
        "binary_determination": "Eligible" if is_eligible else "Additional Information Required",
        "recommended_block_days": int(vault_record.get("recommended_block_days", 90)),
        "evaluated_at_utc": vault_record.get("evaluated_at_utc"),
        # Simulated internal PHI fields intentionally stripped below:
        "clinical_diagnosis": vault_record.get("clinical_diagnosis"),
        "driver_education_transcript_hash": vault_record.get("transcript_hash"),
    }
    return {k: v for k, v in raw_outbound.items() if k in ALLOWED_BROKER_SCHEMA}

class HBEPAClinicalBrokerHandler(BaseHTTPRequestHandler):
    """HTTP request handler enforcing Gate 1 -> Gate 2 Operational Data Firewall."""

    def _send_json(self, status_code: int, payload: Dict[str, Any]) -> None:
        body = json.dumps(payload, indent=2).encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("X-HBEPA-Firewall", "DPI-Binary-Enforced")
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format: str, *args: Any) -> None:
        return  # Suppress noisy stderr HTTP access logs during CI tests

    def do_POST(self) -> None:
        if self.path != "/v1/clinical/evaluations":
            self._send_json(404, {"error": "HBEPA_ENDPOINT_NOT_FOUND"})
            return

        content_length = int(self.headers.get("Content-Length", 0))
        raw_body = self.rfile.read(content_length).decode("utf-8")
        data = json.loads(raw_body)
        employee_id = data.get("employee_id", "").strip()
        if not employee_id:
            self._send_json(400, {"error": "HBEPA_MISSING_EMPLOYEE_ID"})
            return

        transcript_digest = hashlib.sha256(
            str(data.get("driver_education_notes", "")).encode("utf-8")
        ).hexdigest()

        ISOLATED_CLINICAL_VAULT[employee_id] = {
            "has_qualifying_condition": bool(data.get("has_qualifying_condition", False)),
            "driver_education_completed": bool(data.get("driver_education_completed", False)),
            "recommended_block_days": int(data.get("recommended_block_days", 90)),
            "clinical_diagnosis": data.get("clinical_diagnosis", "REDACTED_PHI"),
            "transcript_hash": transcript_digest,
            "evaluated_at_utc": datetime.now(timezone.utc).isoformat(),
        }
        self._send_json(
            201,
            {
                "status": "STORED_IN_ISOLATED_VLAN40_VAULT",
                "employee_id": employee_id,
                "phi_exposed_to_hris": False,
            },
        )

    def do_GET(self) -> None:
        prefix = "/v1/broker/eligibility/"
        if not self.path.startswith(prefix):
            self._send_json(404, {"error": "HBEPA_ENDPOINT_NOT_FOUND"})
            return

        employee_id = self.path[len(prefix) :].strip()
        record = ISOLATED_CLINICAL_VAULT.get(employee_id)
        if not record:
            self._send_json(
                200,
                {
                    "employee_id": employee_id,
                    "op_verified": 0,
                    "binary_determination": "Additional Information Required",
                    "recommended_block_days": 0,
                    "evaluated_at_utc": datetime.now(timezone.utc).isoformat(),
                },
            )
            return

        filtered_payload = apply_dpi_binary_filter(employee_id, record)
        assert set(filtered_payload.keys()) == ALLOWED_BROKER_SCHEMA
        self._send_json(200, filtered_payload)

def run_self_test() -> Tuple[int, Dict[str, Any]]:
    """Starts an ephemeral local HTTP server, submits PHI, and verifies DPI stripping."""
    server = HTTPServer(("127.0.0.1", 0), HBEPAClinicalBrokerHandler)
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()

    try:
        base_url = f"http://127.0.0.1:{port}"
        clinical_payload = json.dumps(
            {
                "employee_id": "EMP-2026-0042",
                "has_qualifying_condition": True,
                "driver_education_completed": False,
                "recommended_block_days": 90,
                "clinical_diagnosis": "SENSITIVE_DIAGNOSIS_MUST_NOT_LEAK",
                "driver_education_notes": "Secondary transcript confirms zero driver education",
            }
        ).encode("utf-8")

        req_post = urllib.request.Request(
            f"{base_url}/v1/clinical/evaluations",
            data=clinical_payload,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req_post) as resp_post:
            assert resp_post.status == 201

        with urllib.request.urlopen(f"{base_url}/v1/broker/eligibility/EMP-2026-0042") as resp_get:
            broker_data = json.loads(resp_get.read().decode("utf-8"))
            assert "clinical_diagnosis" not in broker_data
            assert "driver_education_transcript_hash" not in broker_data
            assert broker_data["op_verified"] == 1
            assert broker_data["binary_determination"] == "Eligible"
            return resp_get.status, broker_data
    finally:
        server.shutdown()
        server.server_close()

if __name__ == "__main__":
    if "--serve" in sys.argv:
        srv = HTTPServer(("127.0.0.1", 8080), HBEPAClinicalBrokerHandler)
        print("[HBEPA Broker] Listening on http://127.0.0.1:8080 (DPI Binary Filter Active)")
        srv.serve_forever()
    else:
        status, result = run_self_test()
        print(f"[HBEPA Broker Self-Test] HTTP {status} | DPI Binary Payload: {json.dumps(result)}")
