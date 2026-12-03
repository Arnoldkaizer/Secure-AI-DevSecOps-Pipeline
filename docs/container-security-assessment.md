# Container Security Assessment

## 1. Assessment Overview

### Objective

This assessment evaluates the security of the Docker container
used in the Secure AI DevSecOps Pipeline project.

The assessment focuses on:

- Docker image construction and execution.
- Container image vulnerability scanning using Trivy.
- Identification and remediation of vulnerable dependencies.
- Investigation of package attribution discrepancies.
- Documentation of unresolved security findings.

### Scope

The assessment covers:

- Base image: `python:3.14-slim`
- Application: Secure DevSecOps Pipeline
- Container scanner: Trivy 0.77.0
- Image versions:
  - `secure-devsecops-pipeline:v1` — Initial container image.
  - `secure-devsecops-pipeline:v2` — Image after Python package remediation.
  - `secure-devsecops-pipeline:v3` — Image after operating system package upgrades.

All three images were assessed using Trivy vulnerability scanning to compare findings and evaluate remediation effectiveness.

### Assessment Approach

The assessment follows an evidence-based approach.
Identified vulnerabilities are investigated before remediation
or suppression decisions are made.

Unverified findings remain documented until sufficient
evidence supports their classification.

## 2. Docker Image Construction and Testing

### Dockerfile

The application was containerized using the official
Python 3.14 slim base image.

The Dockerfile performs the following operations:

1. Pulls the Python 3.14 slim base image.
2. Upgrades pip to version 26.3.
3. Sets `/app` as the working directory.
4. Copies the application entry point into the image.
5. Configures the container to execute `main.py`.

### Container Execution

The image was successfully built and executed locally
using Docker Desktop.

The application produced the expected output:

    Secure DevSecOps Pipeline
    Container is running successfully.

The container exited with status code 0.

### Initial Assessment

The successful execution confirmed that:

- The Docker image could be built successfully.
- The application executed inside the container.
- The container completed its intended task without errors.

Successful execution does not establish that the image
is free from security vulnerabilities. Vulnerability
scanning was therefore performed separately using Trivy.

## 3. Vulnerability Scanner Installation and Verification

### Scanner

Trivy version 0.77.0 was selected to perform container
image vulnerability scanning.

### Installation Source

Trivy was downloaded from the official Aqua Security
Trivy GitHub release distribution.

### Integrity Verification

The downloaded release archive was verified using SHA-256.

Verified SHA-256:

    A9EDB7F1FA8CC1617368DC9012A949448F37E0649F3995028BF15D0915115CEB

The checksum matched the official release checksum.

### Verification Result

The checksum verification provided evidence that the
downloaded archive matched the published release artifact.

Trivy was then extracted and its version was confirmed
as 0.77.0.

## 4. Initial Vulnerability Assessment — v1

### Scan Results

The initial Docker image was scanned using Trivy 0.77.0.

The scan identified vulnerabilities in two areas:

#### Operating System Packages

| Severity | Findings |
|---|---:|
| Critical | 0 |
| High | 54 |
| Medium | 80 |
| Low | 84 |
| Unknown | 11 |
| **Total** | **229** |

#### Python Packages

| Severity | Findings |
|---|---:|
| Critical | 0 |
| High | 5 |
| Medium | 2 |
| Low | 1 |
| **Total** | **8** |

### Notable Python Dependency Findings

| Package | Detected Version | Vulnerability | Severity |
|---|---|---|---|
| msgpack | 1.1.2 | CVE-2026-114613 | High |
| msgpack | 1.1.2 | GHSA-6v7p-g79w-8964 | High |
| setuptools | 70.3.0 | CVE-2025-47273 | High |
| setuptools | 70.3.0 | CVE-2026-59890 | Medium |
| setuptools | 70.3.0 | GHSA-xmj3-9gf7-h52w | Low |
| urllib3 | 2.7.0 | CVE-2026-97687 | High |
| urllib3 | 2.7.0 | CVE-2026-97689 | High |
| urllib3 | 2.7.0 | CVE-2026-97688 | Medium |

### Initial Assessment

The scan identified outdated Python components,
including packages vendored within pip.

The findings established a baseline for remediation
and further investigation.

Operating system vulnerabilities were also detected
and remain a separate area requiring assessment.

## 5. Remediation and Comparative Assessment — v2

### Remediation Applied

The initial scan identified vulnerable versions of
msgpack and urllib3 within pip's vendored dependencies.

The Dockerfile was updated to upgrade pip from version
26.2.2 (provided by the original base image) to version
26.3.

The image was rebuilt as:

    secure-devsecops-pipeline:v2

### Verification

The updated image was inspected to confirm:

- pip version: 26.3
- msgpack version: 1.2.4
- urllib3 version: 2.8.0

### Comparative Scan Results

| Finding Category | v1 | v2 |
|---|---:|---:|
| Python vulnerabilities | 8 | 3 |
| High | 5 | 1 |
| Medium | 2 | 1 |
| Low | 1 | 1 |
| Critical | 0 | 0 |

### Remediation Outcome

The v2 scan no longer reported the previous msgpack
and urllib3 findings.

The Python vulnerability count decreased from 8 to 3.

This demonstrates that upgrading pip addressed the
reported vulnerabilities associated with its vendored
msgpack and urllib3 components.

However, the remaining setuptools findings required
additional investigation before any remediation or
suppression decision could be made.

## 6. Investigation of Remaining Setuptools Findings

### Reported Findings

The v2 Trivy scan continued to report setuptools version
70.3.0 with the following vulnerabilities:

| Vulnerability | Severity | Fixed Version |
|---|---|---|
| CVE-2025-47273 | High | 78.1.1 |
| CVE-2026-59890 | Medium | 83.0.0 |
| GHSA-xmj3-9gf7-h52w | Low | 84.1.0 |

### Investigation Performed

The following checks were performed:

1. Ran `pip show setuptools` inside the base image.
2. Inspected installed Python packages using `pip list`.
3. Inspected the base image Docker history.
4. Examined Trivy's JSON scan output.
5. Examined the CycloneDX SBOM generated by Trivy.
6. Inspected the relevant base image layer.
7. Searched the installed Python packages for standalone setuptools files.

### Investigation Evidence

The investigation found:

- `pip show setuptools` reported that the package was not found.
- The installed package listing did not show standalone setuptools.
- No standalone setuptools installation directory or
  `setuptools-70.3.0.dist-info` directory was found.
- Trivy's SBOM continued to identify setuptools 70.3.0.
- The SBOM attributed the finding to the same base image
  layer in both v1 and v2.

Layer digest:

    sha256:d8ff2d157126a8e681573358b140ea5a7f87ec9f16bf8ac9d161d9c706d77254

Layer DiffID:

    sha256:1d5b23e30cf63ea2c6cb303d3979cd0a8bd9e2c1ba62495189a4021d03885100

### Assessment

The investigation identified a discrepancy between
Trivy's setuptools package attribution and the installed
package information observed inside the container.

The available evidence suggests a possible SBOM
package-identification or attribution issue.

However, the exact package discovery mechanism has not
been established. Therefore, these findings are classified
as suspected false positives or unverified package
attribution, not confirmed false positives.

### Risk Treatment

- Retain all three findings in the vulnerability report.
- Do not suppress or silently ignore them.
- Do not claim that the image is free from these vulnerabilities.
- Reassess the findings when additional evidence becomes available.

## 7. Overall Assessment and Recommendations

### Assessment Summary

The container security assessment demonstrated that:

- The application was successfully containerized.
- Trivy 0.77.0 was installed and checksum-verified.
- The initial image contained 8 reported Python vulnerabilities.
- Upgrading pip to version 26.3 eliminated the reported
  msgpack and urllib3 findings.
- Three setuptools findings remain under investigation.
- The initial v2 operating system scan reported 223 findings.
- The v3 image reduced OS findings to 220 after package upgrades.
- Three vulnerability/package findings were no longer detected,
  with their corresponding fixed package versions verified.
- Zero CRITICAL OS vulnerabilities were reported in either scan.
- Remaining OS findings still require prioritization and investigation.

### Operating System Vulnerability Remediation (v2 → v3)

The initial v2 image was scanned using Trivy 0.77.0.

The v2 scan reported:

| Severity | Findings |
|---|---:|
| CRITICAL | 0 |
| HIGH | 54 |
| MEDIUM | 83 |
| LOW | 86 |
| **Total** | **223** |

The Dockerfile was updated to include an operating system package upgrade step:

```dockerfile
RUN apt-get update \
    && apt-get upgrade -y \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*
```

A new image, `secure-devsecops-pipeline:v3`, was built and scanned using the same Trivy version and vulnerability database.

The v3 scan reported:

| Severity | Findings |
|---|---:|
| CRITICAL | 0 |
| HIGH | 53 |
| MEDIUM | 83 |
| LOW | 84 |
| **Total** | **220** |

#### Verified Package Remediations

Three vulnerability/package findings disappeared between the v2 and v3 reports.

| Vulnerability | Package | v2 Version | v3 Version |
|---|---|---|---|
| CVE-2026-124851 | libzstd1 | 1.5.7+dfsg-1 | 1.5.7+dfsg-1+deb13u1 |
| CVE-2026-135901 | passwd | 1:4.17.4-2 | 1:4.17.4-2+deb13u1 |
| CVE-2026-135901 | login.defs | 1:4.17.4-2 | 1:4.17.4-2+deb13u1 |

The installed package versions were independently verified inside the v3 container using `dpkg-query`.

Trivy no longer reported these vulnerability/package combinations in the v3 scan.

#### Assessment

The operating system package upgrade reduced the reported findings from 223 to 220, representing a reduction of approximately 1.35%.

The remediation was successful for the three verified findings. However, the remaining 220 findings have not yet been individually assessed or remediated.

The absence of CRITICAL findings does not establish that the image is free from exploitable vulnerabilities.

### HIGH Severity Vulnerability Triage — v3

#### Investigation Scope

The v3 Trivy scan reported 53 HIGH package-level findings.

These findings were grouped by CVE and source package to avoid treating multiple affected binary packages as independent vulnerabilities.

The investigation covered 13 distinct CVEs across seven source-package groups.

#### Findings by Source Package

| Source Package | CVEs | Package-Level Findings |
|---|---:|---:|
| util-linux | 4 | 36 |
| openssl | 2 | 6 |
| sqlite3 | 3 | 3 |
| systemd | 1 | 2 |
| ncurses | 1 | 4 |
| perl | 1 | 1 |
| acl | 1 | 1 |
| **Total** | **13** | **53** |

#### Investigation Method

The following steps were performed:

1. Extracted all HIGH findings from the v3 Trivy JSON report.
2. Grouped findings by CVE and affected package.
3. Checked installed and candidate package versions using `apt-cache policy`.
4. Compared package versions against Debian's configured Trixie repositories.
5. Consulted Debian Security Tracker information for the identified CVEs.
6. Checked for selected vulnerable components inside the container.

#### Investigation Results

| Package Group | Investigation Result |
|---|---|
| util-linux | Four CVEs were reported by Trivy. The installed version matches the current Trixie repository candidate. |
| OpenSSL | Two CVEs were reported by Trivy. The installed version matches the current Trixie repository candidate. |
| SQLite | Three CVEs were reported by Trivy. The installed version matches the current Trixie repository candidate. |
| systemd | One CVE was reported by Trivy. The installed version matches the current Trixie repository candidate. The affected `systemd-homed` component requires exposure assessment. |
| ncurses | One CVE was reported by Trivy. The installed version matches the current Trixie repository candidate. The `infocmp` utility is present. |
| Perl | One CVE was reported by Trivy. The installed version matches the current Trixie repository candidate. The `Archive::Tar` Perl module was not found. |
| ACL | One CVE was reported by Trivy. The installed version matches the current Trixie repository candidate. Application-level use of the affected pathname-based functions has not been established. |

#### Package Availability and Remediation Assessment

For the investigated package groups, the installed versions matched the candidate versions available through the configured Debian Trixie repositories at the time of assessment. No newer candidate versions were available through the configured repositories during these checks.

This indicates that simply running `apt-get upgrade` again would not necessarily remediate these findings.

Some fixes were identified in newer Debian development packages. These packages were not manually installed because mixing packages from different Debian releases could introduce compatibility and stability risks.

No findings were suppressed or removed from the assessment.

#### Exposure Assessment Limitations

Package-level vulnerability detection does not independently establish application-level exploitability.

The investigation identified several exposure considerations:

- `Archive::Tar` was not installed, reducing exposure to the associated Perl functionality.
- `infocmp` was present, but use of its vulnerable functionality has not been established.
- `systemd-homed` exposure has not been verified.
- OpenSSL QUIC functionality and SQLite extension usage require further application-level assessment.
- The use of affected ACL pathname-based functions has not been established.

These observations are mitigating evidence or outstanding investigation items. They do not invalidate the original Trivy findings.

#### Risk Treatment

The 53 HIGH findings remain documented as unresolved package-level findings.

Recommended actions:

- Monitor Debian Trixie security updates for fixes.
- Reassess package versions when updates become available.
- Evaluate whether the affected functionality is reachable in the container.
- Avoid introducing packages from incompatible Debian releases solely to eliminate scanner findings.
- Retain all findings until remediation or a formally justified risk decision is supported by evidence.

#### Setuptools SBOM Attribution and Applicability Investigation

Trivy reported three setuptools-related vulnerability findings against setuptools 70.3.0. Further investigation identified the component as a vendored dependency declared in pip's internal `pip/_vendor/vendor.txt` file, rather than a separately installed setuptools distribution.

The container's pip vendoring documentation explicitly states that setuptools is stripped to retain only `pkg_resources`. It also explains that pip does not track every setuptools update because it relies only on this retained functionality.

Additional inspection confirmed:

- The container platform is Linux.
- No standalone setuptools distribution or `setuptools` installation directory was found.
- No `setuptools/wheel.py` or `_fix_namespace_packages` implementation was found.
- No setuptools `FileList` implementation was found.
- The `PackageIndex` search result belongs to pip's own `pip/_internal/models/index.py`, not setuptools.
- The reported version originates from pip's bundled CycloneDX SBOM and vendoring metadata.

**Assessment:** The findings are attributable to pip's SBOM representation of its stripped setuptools vendored component. The investigated vulnerable implementation paths were not found in the container. Based on the available evidence, the three findings are assessed as not applicable to the current image contents and runtime context. This is an applicability assessment, not a claim that the underlying upstream vulnerabilities have been remediated.

The original Trivy findings are retained in the scan results for transparency. No vulnerability suppression or artificial version override was applied.

### Outstanding Security Risks

The following areas require further work:

1. **Remaining Operating System Vulnerabilities**

   The v3 image contains 220 reported OS findings.

   The 53 HIGH package-level findings have undergone first-pass investigation. The installed versions matched the available Trixie repository candidates at the time of assessment. Their vulnerability status, application-level exposure, and remediation options require continued evaluation.

   The remaining MEDIUM and LOW findings have not yet been individually investigated.

2. **Setuptools SBOM Attribution and Applicability**

   Trivy reports three setuptools-related findings against the vendored setuptools 70.3.0 component in pip's SBOM. Investigation indicates that the vulnerable implementation paths are absent from the current container. These findings are assessed as not applicable to the current image contents and runtime context, while remaining visible in the original scan reports.

3. **Base Image Reproducibility**

   The Dockerfile currently references `python:3.14-slim`
   without pinning an immutable image digest.

   Pinning the base image digest would improve build
   reproducibility and supply-chain traceability.

### Recommended Next Actions

- Investigate and prioritize the 220 remaining OS findings.
- Retain the setuptools findings and supporting applicability assessment in the security records.
- Evaluate an updated and verified Python base image.
- Pin the selected base image by digest.
- Rebuild and rescan the container after remediation.
- Preserve scan reports to demonstrate security improvements.

### Conclusion

The assessment established a baseline, applied a
dependency remediation, and verified its impact through
a subsequent container scan.

Unresolved findings were retained rather than suppressed.
Further remediation and investigation are required before
the container can be considered sufficiently assessed.