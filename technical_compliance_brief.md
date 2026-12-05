# Technical Compliance & Feasibility Brief

**Home-Based Employment Preservation Accommodation (HBEPA) Model Appendix**  
**Principal Architect:** Anna Rashae Adamina  
**Primary Archival DOIs:** `10.5281/zenodo.24777602` | `10.5281/zenodo.24278485`

---

## Section 1: Digital Presence & Time-Logging Verification

### Q1: How can an employer verify remote presence if traditional production tasks are exempted?
**A:** Presence is verified through secure corporate IT network authentication. The employee logs into an enterprise Virtual Private Network (VPN) tunnel using multi-factor authentication (MFA) tokens. The central Identity Provider (IdP) logs session persistence, proving active remote network presence without needing production task metrics.

### Q2: Does this model align with federal wage-and-hour tracking legislation?
**A:** Yes. The system translates session login and logout timestamps into objective, auditable timecard entries. Under the Fair Labor Standards Act (FLSA), an authenticated active remote network presence is classified as compensable tracking time, establishing clear corporate alignment with labor law standards.

---

## Section 2: Governance, Eligibility & Risk Management Gates

### Q3: What safeguards are embedded to prevent system abuse or non-compliance?
**A:** The framework uses rigorous administrative gates. Program placement requires verified clinical documentation from a medical professional outlining specific functional limitations. Accommodations operate on fixed 30, 60, or 90-day evaluation intervals, and the status automatically pauses if network authentication flags lapse.

### Q4: What specific criteria govern candidate eligibility?
**A:** Candidates must submit disability medical records establishing severe task-related limitations or complex transportation barriers. Furthermore, the model specifies checking educational transcripts to confirm the candidate has never completed standard driver's education classes, validating the systemic transportation void.
