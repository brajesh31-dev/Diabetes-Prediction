"""Inspect generated SARIF, independently of native dashboard access."""
import json
import sys
from pathlib import Path


def main():
    reports = sorted(Path(sys.argv[1]).rglob("*.sarif"))
    if not reports:
        raise SystemExit("No SARIF reports")
    findings, runs = 0, 0
    for report in reports:
        for run in json.loads(report.read_text())["runs"]:
            runs += 1
            for result in run.get("results", []):
                if result.get("kind") not in ("pass", "notApplicable"):
                    findings += 1
                    print("CodeQL finding:", result.get("ruleId", "unknown"))
    if not runs:
        raise SystemExit("No analysis runs")
    print(f"CodeQL local SARIF: {len(reports)} reports, {runs} runs, {findings} findings")
    if findings:
        raise SystemExit("Review findings before publication")


if __name__ == "__main__":
    main()
