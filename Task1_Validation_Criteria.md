# Task 1: Define Software Quality Validation Criteria

## System: Digital Oral History Archive

The following criteria translate the quality problems in the lab scenario into measurable conditions. Thresholds that are not specified in the task are proposed acceptance targets and should be confirmed with the project stakeholders.

| Quality attribute | Validation criterion | Expected result |
|---|---|---|
| Functional correctness | Attempt to publish an interview when the interviewee's publication permission is absent or has not been recorded. | The system blocks publication. No public URL or public listing is created. |
| Functional correctness | Submit a new interview record with each required field missing in turn (for example, title, interviewee, recording reference, or permission status). | The system rejects each incomplete record and identifies the missing required field. |
| Security | Search the archive through the public interface using a known private interview title, interviewee name, and unique test keyword. | No private interview metadata, recording link, or private search result is returned to an unauthenticated public user. |
| Security | Attempt to publish or change permissions using an unauthenticated account and an authenticated account without the administrator role. | Both unauthorized attempts are rejected; only an authorized administrator can perform the protected action. |
| Performance | Search a seeded collection of at least 10,000 interview records using representative common and specific search terms; measure response time over 30 runs. | The 95th-percentile search response time is no more than 2 seconds in the agreed test environment. |
| Reliability | Execute the core interview create, permission-check, publish, and search test sequence 100 consecutive times using valid test data. | All expected operations complete without an unhandled error, crash, or inconsistent permission state. |
| Maintainability | Run the project's configured static analysis and lint checks on every change. | No new critical/high-severity static-analysis findings and no lint errors are introduced. |
| Usability (where applicable) | Submit an incomplete interview form through the user interface. | A clear validation message identifies the missing field, and the entered valid information is retained for correction. |

## Notes on measurement

1. The 2-second search target and 10,000-record dataset are proposed measurable targets because the scenario identifies slow searching but does not give a numerical service-level target.
2. The 95th percentile is used so that the result reflects slower requests, not only the average.
3. The 100-run reliability test is a repeatable regression target; test data should be reset or isolated between runs where necessary.
4. Static-analysis severity thresholds should be configured in the selected tool (for example, the project's linter and static-analysis scanner).
5. All tests should use synthetic interview records and test accounts. Do not use real private recordings or personal interview data in public CI logs.

