# Secure AI DevSecOps Pipeline

An AI-assisted DevSecOps and software supply-chain security project that combines automated security scanning, container hardening, vulnerability analysis, and structured AI-assisted security triage.

## Project Overview

The **Secure AI DevSecOps Pipeline** demonstrates how security checks can be integrated into a CI/CD workflow while using AI to assist with the analysis of high-priority vulnerabilities.

The project combines deterministic security tools with an AI-assisted analysis component. Security scanners identify vulnerabilities, while the AI component helps organize findings, explain potential impact, and suggest investigation and remediation directions.

AI-generated assessments are advisory and require human verification.

## Architecture

### CI/CD Security Pipeline

```text
Developer Changes
       |
       v
GitHub Repository
       |
       v
GitHub Actions
       |
       +--> Configuration Validation
       |
       +--> Bandit (Python SAST)
       |
       +--> Gitleaks (Secret Detection)
       |
       +--> pip-audit (Dependency Auditing)
       |
       +--> Docker Build and Runtime Verification
       |
       +--> Dockle (Container Security)
       |
       +--> Trivy (Container Vulnerability Scanning)
       |
       v
Security Artifacts
       |
       +--> Bandit JSON Report
       |
       +--> Trivy JSON Report
       |
       v
Consolidated Security Reporting
       |
       v
security-report.json
```

### Separate AI-Assisted Triage Workflow

```text
security-report.json
       |
       v
AI Security Triage
       |
       +--> Validate Scanner Findings
       |
       +--> Filter HIGH / CRITICAL Findings
       |
       +--> Group Findings by CVE
       |
       +--> Minimize and Validate AI Payload
       |
       +--> OpenRouter API
       |
       v
Structured AI Assessment
       |
       v
Human Security Review
```

The AI triage component currently runs separately from GitHub Actions. It processes the consolidated local security report and does not automatically receive Gitleaks or pip-audit results.

## Implemented Security Controls

### CI/CD Security

- GitHub Actions security workflows.
- Python static application security testing with Bandit.
- Secret detection with Gitleaks.
- Dependency vulnerability auditing with pip-audit.
- Container and operating-system vulnerability scanning with Trivy.
- Container security assessment with Dockle.
- Configuration validation.
- Hardened container runtime verification.

### Container Security

The application container is built and tested with the following security controls:

- Non-root execution using a dedicated application user.
- Reduced Linux capabilities.
- No-new-privileges runtime configuration.
- Updated system packages.
- Container filesystem permission hardening.

### AI-Assisted Vulnerability Triage

The Python-based triage component:

- Processes structured scanner reports.
- Prioritizes HIGH and CRITICAL findings.
- Groups findings by CVE and severity.
- Preserves affected package information.
- Sends an allowlisted set of vulnerability metadata to OpenRouter.
- Validates the structure and contents of AI responses.
- Supports resuming previously completed assessments.
- Preserves successful assessments when individual analyses fail.
- Uses atomic report-writing logic.

The implementation uses Python's standard library for its AI API integration.

## AI Security and Trust Boundaries

AI output is treated as untrusted advisory information.

Security safeguards include:

- API credentials are supplied through environment variables.
- Vulnerability metadata is minimized before transmission.
- Scanner reports remain unchanged by the triage process.
- AI responses must satisfy a strict validation schema.
- Unexpected fields and malformed assessments are rejected.
- Previously successful assessments are checked against current scanner findings.
- AI recommendations do not automatically modify source code, infrastructure, or security configurations.

AI-generated remediation suggestions must be independently verified against authoritative vulnerability and vendor information.

## Technology Stack

| Area | Technologies |
|---|---|
| Programming | Python |
| Cloud / DevSecOps concepts | Cloud security concepts, CI/CD, software supply-chain security |
| CI/CD | GitHub Actions |
| Static analysis | Bandit |
| Secret scanning | Gitleaks |
| Dependency auditing | pip-audit |
| Vulnerability scanning | Trivy |
| Container security | Docker, Dockle |
| AI integration | OpenRouter API |
| Configuration | YAML |
| Version control | Git, GitHub |

## Verified AI Triage Regression

The merged AI triage implementation has passed local regression testing.

| Validation | Result |
|---|---|
| Scanner findings processed | 235 |
| HIGH / CRITICAL findings | 54 |
| Unique CVE groups | 14 |
| Validated AI assessments | 14 |
| CVE identity consistency | Passed |
| Severity consistency | Passed |
| Affected package integrity | Passed |
| Duplicate assessment detection | Passed |
| Failure recovery | Passed |
| Resume behavior | Passed |
| Storage failure handling | Passed |

These results describe the locally tested scanner report and assessment artifact, not a guarantee that every AI-generated recommendation is correct.

## Project Structure

```text
Secure-AI-DevSecOps-Pipeline/
│
├── .github/
│   └── workflows/
│       └── security.yml
│
├── app/
│   └── main.py
│
├── config/
│   └── project-config.yml
│
├── scripts/
│   ├── ai_security_triage.py
│   ├── security_report.py
│   └── validate_config.py
│
├── Dockerfile
├── .dockerignore
├── .gitignore
├── requirements.txt
├── requirements-dev.txt
├── security-summary.md
└── README.md
```

## Development Workflow

The project follows a Git-based development workflow:

1. Create a feature branch.
2. Implement a focused change.
3. Run local validation and regression tests.
4. Push the feature branch.
5. Open a pull request.
6. Review GitHub Actions security checks.
7. Merge approved changes into `main`.

## Current Limitations

- AI assessments are advisory and may contain inaccuracies.
- External vulnerability intelligence must be independently verified.
- AI triage is currently separate from the CI workflow.
- Automated remediation is intentionally not implemented.
- SBOM generation and verification remain areas for further development.

## Future Development

- SBOM generation and software-component verification.
- Software supply-chain provenance and artifact integrity.
- AWS security integration.
- Cloud-native security posture monitoring.
- Improved vulnerability correlation and prioritization.
- Security monitoring and incident-response automation.

## Project Goal

To demonstrate practical skills in DevSecOps, application security, container hardening, vulnerability management, software supply-chain security, and responsible AI integration.

**Repository:** [Secure-AI-DevSecOps-Pipeline](https://github.com/Arnoldkaizer/Secure-AI-DevSecOps-Pipeline)
