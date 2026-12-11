
import json
from pathlib import Path
import sys

required_reports = [
    Path("bandit-report.json"),
    Path("trivy-report.json")
]

for report_path in required_reports:
    if not report_path.is_file():
        print(
            f"ERROR: Required security report not found: {report_path}",
            file=sys.stderr
        )
        sys.exit(1)

def load_report(report_path):
    try:
        with open(report_path, "r", encoding="utf-8") as file:
            return json.load(file)

    except json.JSONDecodeError:
        print(
            f"ERROR: Invalid JSON in report: {report_path}",
            file=sys.stderr
        )
        sys.exit(1)

report = load_report("bandit-report.json")

if not isinstance(report, dict):
    print("ERROR: Bandit report must contain a JSON object.", file=sys.stderr)
    sys.exit(1)

if "results" not in report or "errors" not in report:
    print("ERROR: Bandit report is missing required fields.", file=sys.stderr)
    sys.exit(1)


if not isinstance(report["results"], list) or not isinstance(report["errors"], list):
    print("ERROR: Bandit results and errors must be lists.", file=sys.stderr)
    sys.exit(1)

findings = report["results"]
errors = report["errors"]

for finding in findings:
    if not isinstance(finding, dict):
        print("ERROR: Each Bandit finding must be a JSON object.", file=sys.stderr)
        sys.exit(1)

    required_fields = [
        "test_id",
        "issue_severity",
        "issue_confidence",
        "filename",
        "line_number",
        "issue_text"
    ]

    for field in required_fields:
        if field not in finding:
            print(
                f"ERROR: Bandit finding is missing required field: {field}.",
                file=sys.stderr
            )
            sys.exit(1)

normalized_findings = []


for finding in findings:
    normalized = {
        "tool": "Bandit",
        "rule_id": finding["test_id"],
        "severity": finding["issue_severity"],
        "confidence": finding["issue_confidence"],
        "file": finding["filename"].replace("\\", "/").replace("./", ""),
        "line": finding["line_number"],
        "description": finding["issue_text"]
    }

    normalized_findings.append(normalized)

trivy_report = load_report("trivy-report.json")

if not isinstance(trivy_report, dict):
    print("ERROR: Trivy report must contain a JSON object.", file=sys.stderr)
    sys.exit(1)

if "Results" not in trivy_report:
    print("ERROR: Trivy report is missing the Results field.", file=sys.stderr)
    sys.exit(1)

if not isinstance(trivy_report["Results"], list):
    print("ERROR: Trivy Results must be a list.", file=sys.stderr)
    sys.exit(1)

for result in trivy_report["Results"]:
    if not isinstance(result, dict):
        print("ERROR: Each Trivy result must be a JSON object.", file=sys.stderr)
        sys.exit(1)

    if "Target" not in result:
        print("ERROR: Trivy result is missing the Target field.", file=sys.stderr)
        sys.exit(1)

    if "Vulnerabilities" in result and result["Vulnerabilities"] is not None:
        if not isinstance(result["Vulnerabilities"], list):
            print("ERROR: Trivy Vulnerabilities must be a list.", file=sys.stderr)
            sys.exit(1)

trivy_findings = []

for result in trivy_report["Results"]:
    for vulnerability in result.get("Vulnerabilities") or []:
        if not isinstance(vulnerability, dict):
            print("ERROR: Each Trivy vulnerability must be a JSON object.", file=sys.stderr)
            sys.exit(1)

        required_fields = [
            "VulnerabilityID",
            "Severity",
            "PkgName",
            "InstalledVersion"
        ]

        for field in required_fields:
            if field not in vulnerability:
                print(
                    f"ERROR: Trivy vulnerability is missing required field: {field}.",
                    file=sys.stderr
                )
                sys.exit(1)

        normalized = {
            "tool": "Trivy",
            "rule_id": vulnerability["VulnerabilityID"],
            "severity": vulnerability["Severity"],
            "asset": result["Target"],
            "package": vulnerability["PkgName"],
            "installed_version": vulnerability["InstalledVersion"],
            "fixed_version": vulnerability.get("FixedVersion"),
            "description": vulnerability.get("Title", "")
        }

        trivy_findings.append(normalized)

normalized_findings.extend(trivy_findings)

severity_counts = {
    "CRITICAL": 0,
    "HIGH": 0,
    "MEDIUM": 0,
    "LOW": 0,
    "UNKNOWN": 0
}

for finding in normalized_findings:
    severity = finding["severity"]

    if severity in severity_counts:
        severity_counts[severity] += 1

if severity_counts["CRITICAL"] > 0:
    risk_level = "CRITICAL"
elif severity_counts["HIGH"] > 0:
    risk_level = "HIGH"
elif severity_counts["MEDIUM"] > 0:
    risk_level = "MEDIUM"
elif severity_counts["LOW"] > 0:
    risk_level = "LOW"
else:
    risk_level = "CLEAN"

print("\nSecurity assessment completed.")
print("Findings:", len(normalized_findings))
print("Errors:", len(errors))
print("Risk level:", risk_level)
print("Severity breakdown:", severity_counts)

output = {
    "summary": {
        "total_findings": len(normalized_findings),
        "total_errors": len(errors),
        "severity_breakdown": severity_counts,
        "risk_level": risk_level
    },
    "findings": normalized_findings
}

with open("security-report.json", "w", encoding="utf-8") as file:
    json.dump(output, file, indent=4)

print("\nSecurity report saved to security-report.json")

markdown = f"""# Security Assessment Summary

## Overall Risk: {risk_level}

## Summary

- Total findings: {len(normalized_findings)}
- Scanner errors: {len(errors)}

## Severity Breakdown

| Severity | Count |
|---|---:|
| Critical | {severity_counts["CRITICAL"]} |
| High | {severity_counts["HIGH"]} |
| Medium | {severity_counts["MEDIUM"]} |
| Low | {severity_counts["LOW"]} |
| Unknown | {severity_counts["UNKNOWN"]} |

## Findings

| Tool | Rule | Severity | Resource | Package | Installed Version | Fixed Version | Line | Description |
|---|---|---|---|---|---|---|---:|---|
"""
def escape_markdown_cell(value):
    return str(value or "").replace("|", "\\|").replace("\n", " ").replace("\r", " ")
for finding in normalized_findings:
    markdown += (
        f'| {escape_markdown_cell(finding["tool"])} '
        f'| {escape_markdown_cell(finding["rule_id"])} '
        f'| {escape_markdown_cell(finding["severity"])} '
        f'| {escape_markdown_cell(finding.get("file", finding.get("asset", "")))} '
        f'| {escape_markdown_cell(finding.get("package", ""))} '
        f'| {escape_markdown_cell(finding.get("installed_version", ""))} '
        f'| {escape_markdown_cell(finding.get("fixed_version", ""))} '
        f'| {escape_markdown_cell(finding.get("line", ""))} '
        f'| {escape_markdown_cell(finding["description"])} |\n'
    )

with open("security-summary.md", "w", encoding="utf-8") as file:
    file.write(markdown)

print("Markdown report saved to security-summary.md")

