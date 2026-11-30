# Task 3: Generate Continuous Validation Evidence

## Evidence to preserve for every CI pipeline execution

Whenever a developer submits a change, the CI pipeline should run the defined validation checks and retain the following evidence. Evidence should be associated with the exact commit and pipeline run so that results can be reproduced and audited.

| Evidence required | Information to be recorded |
|---|---|
| Validation test results | Total tests executed, number passed, number failed, number skipped/not run, test names, and execution duration. |
| Quality check outcomes | Each quality attribute checked, related criterion, measured value, acceptance threshold, and whether the criterion was satisfied. |
| Failed validation conditions | Failed test/check name, expected result, actual result, error message, relevant log excerpt, and link or reference to the detailed report. |
| Software version | Git commit identifier (full commit SHA), branch name, and—if used—release or build version. |
| Pipeline execution status | Pipeline/run identifier, trigger (push or pull request), start and finish timestamps, and final status (successful or failed). |
| Validation report | Overall validation summary, test totals, quality-check summary, failures, warnings, and final pass/fail decision. |

## Additional useful evidence

- Test environment details, such as runtime version, operating system, dependency versions, and test database version.
- Performance evidence, including dataset size, number of requests, individual or summarized response times, and 95th-percentile result.
- Security-test evidence showing the test identity/role and authorization outcome, without exposing passwords, tokens, or private interview data.
- Static-analysis and lint reports, including severity and comparison with the accepted baseline.
- CI logs needed to diagnose failures.

## Evidence handling and retention

1. Store reports as CI build artifacts and associate them with the corresponding pipeline run and commit SHA.
2. Use synthetic interview records and test accounts; never publish real private interview recordings or sensitive personal information in logs or artifacts.
3. Keep failure details sufficient for debugging, but redact credentials, access tokens, and other secrets.
4. Use consistent filenames, timestamps, and report formats so that results from different runs can be compared.
5. Retain evidence according to the organization's approved retention policy.

## Example validation report template

The following is a template. It is not a report of an actual pipeline execution.

| Field | Recorded value |
|---|---|
| Project | Digital Oral History Archive |
| Commit SHA | `<full-commit-sha>` |
| Branch | `<branch-name>` |
| Pipeline run ID | `<run-id>` |
| Execution date/time | `<timestamp-with-time-zone>` |
| Tests passed | `<number>` |
| Tests failed | `<number>` |
| Tests skipped/not run | `<number>` |
| Search dataset size | `<number-of-records>` |
| Search p95 response time | `<measured-time>` |
| Static-analysis outcome | `<pass/fail-and-findings>` |
| Pipeline status | `<successful/failed>` |
| Overall validation summary | `<summary-and-failure-references>` |

## Final acceptance rule

A pipeline execution provides acceptable validation evidence only when the required checks have actually run, their results are recorded, and the final status reflects those results. A check marked **Not Run** must never be reported as passed.