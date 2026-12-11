# Automation reference

| Workflow | Trigger | Purpose |
|---|---|---|
| ci.yml | push/PR main, dispatch | Python 3.11/3.12 tests, repository checks, aggregate build, Chromium |
| dependency-audit.yml | push/PR main, dispatch, weekly | Resolved dependencies in separate environments, pip check and pip-audit |
| codeql.yml | push/PR main, dispatch, weekly | Python, JavaScript and Actions analysis, local SARIF gate |
| secret-scan.yml | push/PR main, dispatch, weekly | Redacted Gitleaks scan of reachable Git history |
| pages.yml | manual main dispatch | Exact-SHA push gate, isolated static build, upload, deploy and live verification |
| dependabot.yml | weekly | Pip and GitHub Actions update proposals |

Workflow default permissions are contents: read. CodeQL adds security-events: write to its analysis job. Pages build adds actions: read to query checks; deployment uses pages: write and id-token: write, with github-pages environment. Checkout does not persist credentials. Deployment must not run from an untrusted PR branch.

The CI and audit jobs install independently resolved packages within requirements ranges; a passing audit is evidence for the actual versions resolved in that run, not a guarantee for future resolutions. CodeQL SARIF and Gitleaks checks supplement native GitHub settings; admin alert dashboards and rulesets require separate review. Dependabot proposals are not automatically merged.

Pages artifacts contain only the eight documented files. The build inserts the repository MIT notice into HTML; no package dependencies are bundled. Browser tests verify exact source SHA and the request allowlist. See [deployment](DEPLOYMENT.md), [verification](VERIFICATION.md) and [security policy](../SECURITY.md).
