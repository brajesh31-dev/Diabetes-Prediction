# Troubleshooting

| Symptom | Likely reason | Safe action |
|---|---|---|
| ModuleNotFoundError | Wrong environment or working directory | Activate the environment, install requirements, run from repository root |
| No matching NumPy distribution | Unsupported Python or incompatible minimum | Check interpreter; retain compatible requirement ranges |
| Output directory already exists | Fresh artifact guard | Build to a new directory |
| Unexpected aggregate keys | Schema changed or unintended data included | Review generator and schema; never bypass the guard |
| Missing metrics in browser | Opened file:// or incomplete build | Serve the generated output over loopback HTTP |
| Browser executable missing | Chromium not installed | Run Playwright Chromium installation |
| Broken documentation path | Renamed or missing target | Repair the relative link; rerun check_repository |
| CodeQL findings | Analysis detected a candidate issue | Inspect SARIF and fix or review the finding before publication |
| Pages workflow fails its gate | Missing, failed or incomplete required push run | Inspect exact-SHA workflows before dispatch |
| Live SHA mismatch | Old deployment or propagation/cache issue | Verify deployment target and exact build metadata; do not claim new SHA live |

Do not download the original CSV, loosen the publication allowlist or add credentials to solve a failed test. Report sanitized logs, exact commit and environment in a technical issue. See [installation](INSTALLATION.md), [testing](TESTING.md) and [deployment](DEPLOYMENT.md).
