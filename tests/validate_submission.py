from pathlib import Path
import json
import os
import re
import sys
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = {
    "README.md": ["Continuous Validation Evidence", "Task1_Validation_Criteria.md", "Task2_Automated_Validation_Checks.md", "Task3_Continuous_Validation_Evidence.md"],
    "Task1_Validation_Criteria.md": ["Quality attribute", "Validation criterion", "Expected result", "Functional correctness", "Security", "Performance", "Reliability", "Maintainability"],
    "Task2_Automated_Validation_Checks.md": ["Automated validation check", "Expected result", "Actual result", "Pass/Fail", "Not Run"],
    "Task3_Continuous_Validation_Evidence.md": ["Evidence required", "Information to be recorded", "Git commit", "Pipeline execution status", "Validation report"],
}
results = []

def check(name, condition, detail):
    results.append({"check": name, "status": "PASS" if condition else "FAIL", "detail": detail})
    print(f"[{'PASS' if condition else 'FAIL'}] {name}: {detail}")

contents = {}
for filename, required_terms in REQUIRED.items():
    path = ROOT / filename
    exists = path.is_file()
    check(f"File exists: {filename}", exists, "present" if exists else "missing")
    if exists:
        contents[filename] = path.read_text(encoding="utf-8")
        missing = [term for term in required_terms if term.lower() not in contents[filename].lower()]
        check(f"Required content: {filename}", not missing, "all required terms found" if not missing else "missing: " + ", ".join(missing))

task1 = contents.get("Task1_Validation_Criteria.md", "")
task2 = contents.get("Task2_Automated_Validation_Checks.md", "")
task3 = contents.get("Task3_Continuous_Validation_Evidence.md", "")

# Validate the documented criteria/checks/evidence tables have substantive rows.
criteria_rows = [line for line in task1.splitlines() if line.startswith("|") and not re.match(r"^\|\s*:?-{3,}", line)]
check_rows = [line for line in task2.splitlines() if line.startswith("|") and not re.match(r"^\|\s*:?-{3,}", line)]
evidence_rows = [line for line in task3.splitlines() if line.startswith("|") and not re.match(r"^\|\s*:?-{3,}", line)]
check("Task 1 criteria table", len(criteria_rows) >= 7, f"{max(0, len(criteria_rows)-1)} data rows detected; minimum 5")
check("Task 2 automated checks table", len(check_rows) >= 7, f"{max(0, len(check_rows)-1)} data rows detected")
check("Task 3 evidence table", len(evidence_rows) >= 7, f"{max(0, len(evidence_rows)-1)} data rows detected")
check("No fabricated application test results", "not run" in task2.lower(), "application-level checks are explicitly marked Not Run because no application was supplied")

passed = sum(x["status"] == "PASS" for x in results)
failed = len(results) - passed
report = {
    "project": "Digital Oral History Archive",
    "generated_at_utc": datetime.now(timezone.utc).isoformat(),
    "commit": os.getenv("GITHUB_SHA", "local-or-unspecified"),
    "workflow_run_id": os.getenv("GITHUB_RUN_ID", "local-or-unspecified"),
    "checks_passed": passed,
    "checks_failed": failed,
    "status": "SUCCESS" if failed == 0 else "FAILED",
    "checks": results,
}
Path("validation-report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
lines = [
    "# CI Documentation Validation Report", "",
    f"- **Status:** {report['status']}",
    f"- **Checks passed:** {passed}",
    f"- **Checks failed:** {failed}",
    f"- **Commit:** {report['commit']}",
    f"- **Workflow run:** {report['workflow_run_id']}",
    f"- **Generated (UTC):** {report['generated_at_utc']}", "",
    "| Check | Result | Details |",
    "|---|---|---|",
]
for item in results:
    lines.append(f"| {item['check']} | {item['status']} | {item['detail']} |")
lines += ["", "> Scope: this job validates the completeness and structure of the submitted Markdown documentation. It does not execute the archive application’s functional, security, reliability, or performance tests because no application source code or runnable test environment was provided.", ""]
Path("validation-report.md").write_text("\n".join(lines), encoding="utf-8")
sys.exit(1 if failed else 0)
